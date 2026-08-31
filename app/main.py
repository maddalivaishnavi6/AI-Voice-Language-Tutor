from dotenv import load_dotenv
from pydantic import BaseModel
import os
import base64
import wave
import json
import time
import mimetypes

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from moviepy import VideoFileClip


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


app = FastAPI(
    title="AI Voice Language Tutor",
    description="AI-powered language learning assistant",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------
# CORS
# ---------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:8001",
        "http://localhost:8001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------
# BASIC ROUTES
# ---------------------------------------------------------

@app.get("/")
async def home():
    return {
        "message": "AI Voice Language Tutor is running!"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }


@app.get("/config-check")
async def config_check():
    return {
        "gemini_key_loaded": bool(API_KEY)
    }


@app.get("/gemini-test")
async def gemini_test():
    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents="Say hello to my AI Voice Language Tutor in one short sentence.",
        )

        return {
            "response": response.text
        }

    except Exception as e:
        return {
            "error_type": type(e).__name__,
            "error": str(e)
        }


# ---------------------------------------------------------
# SENTENCE ASSESSMENT
# ---------------------------------------------------------

class SentenceRequest(BaseModel):
    sentence: str


@app.post("/assess-sentence")
async def assess_sentence(request: SentenceRequest):

    try:

        prompt = f"""
You are an English language tutor.

Analyze this learner's sentence:

"{request.sentence}"

Return ONLY valid JSON in exactly this structure:

{{
  "corrected_sentence": "corrected sentence",
  "grammar_feedback": "grammar explanation",
  "vocabulary_feedback": "vocabulary explanation",
  "overall_feedback": "short overall feedback"
}}

Do not use markdown.
Do not add text outside the JSON.

If the sentence is already correct,
keep corrected_sentence essentially the same.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt,
        )

        data = json.loads(response.text)

        return {
            "corrected_sentence": data["corrected_sentence"],
            "grammar_feedback": data["grammar_feedback"],
            "vocabulary_feedback": data["vocabulary_feedback"],
            "overall_feedback": data["overall_feedback"],
        }

    except Exception as e:

        return {
            "error_type": type(e).__name__,
            "error": str(e)
        }


# ---------------------------------------------------------
# TEXT TO SPEECH
# ---------------------------------------------------------

class TTSRequest(BaseModel):
    text: str


@app.post("/text-to-speech")
async def text_to_speech(request: TTSRequest):

    try:

        response = client.interactions.create(
            model="gemini-3.1-flash-tts-preview",
            input=request.text,
            response_format={
                "type": "audio"
            },
            generation_config={
                "speech_config": [
                    {
                        "voice": "Kore"
                    }
                ]
            }
        )

        audio_data = base64.b64decode(
            response.output_audio.data
        )

        output_file = "corrected_sentence.wav"

        with wave.open(output_file, "wb") as wav_file:

            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(24000)

            wav_file.writeframes(audio_data)

        return FileResponse(
            output_file,
            media_type="audio/wav",
            filename="corrected_sentence.wav"
        )

    except Exception as e:

        return {
            "error_type": type(e).__name__,
            "error": str(e)
        }


# ---------------------------------------------------------
# WAIT FOR GEMINI FILE
# ---------------------------------------------------------

def wait_for_file(file_name):

    for _ in range(30):

        current_file = client.files.get(
            name=file_name
        )

        if current_file.state.name == "ACTIVE":
            return current_file

        if current_file.state.name == "FAILED":
            raise RuntimeError(
                "Gemini failed to process the uploaded file."
            )

        time.sleep(1)

    raise TimeoutError(
        "Gemini file processing timed out."
    )


# ---------------------------------------------------------
# VIDEO → AUDIO
# ---------------------------------------------------------

def extract_audio_from_video(
    video_path,
    audio_path
):

    video = VideoFileClip(video_path)

    if video.audio is None:

        video.close()

        raise ValueError(
            "The uploaded video does not contain an audio track."
        )

    try:

        video.audio.write_audiofile(
            audio_path,
            codec="pcm_s16le",
            logger=None
        )

    finally:

        video.close()


# ---------------------------------------------------------
# MAIN AUDIO PROCESSING
# ---------------------------------------------------------

@app.post("/process-audio")
async def process_audio(
    audio: UploadFile = File(...)
):

    temp_input = None
    extracted_audio = None

    try:

        # ---------------------------------------------
        # Read uploaded recording
        # ---------------------------------------------

        audio_data = await audio.read()

        if not audio_data:

            return {
                "error": "The uploaded recording is empty."
            }


        original_name = (
            audio.filename or "recording"
        )

        extension = os.path.splitext(
            original_name
        )[1].lower()


        if audio.content_type:

            uploaded_mime = audio.content_type

        else:

            uploaded_mime = (
                mimetypes.guess_type(
                    original_name
                )[0]
                or "application/octet-stream"
            )


        temp_input = (
            f"temp_{os.path.basename(original_name)}"
        )


        with open(
            temp_input,
            "wb"
        ) as f:

            f.write(audio_data)


        # ---------------------------------------------
        # If video → extract audio
        # If microphone audio → use directly
        # ---------------------------------------------

        if (
            uploaded_mime.startswith("video/")
            or extension in {
                ".mp4",
                ".mov",
                ".avi",
                ".mkv",
                ".mpeg",
                ".mpg"
            }
        ):

            extracted_audio = (
                "extracted_"
                + os.path.splitext(
                    os.path.basename(original_name)
                )[0]
                + ".wav"
            )


            extract_audio_from_video(
                temp_input,
                extracted_audio
            )


            upload_path = extracted_audio

            upload_mime = "audio/wav"


        else:

            upload_path = temp_input

            upload_mime = uploaded_mime


        # ---------------------------------------------
        # Upload audio to Gemini
        # ---------------------------------------------

        audio_file = client.files.upload(
            file=upload_path,
            config={
                "mime_type": upload_mime
            }
        )


        # ---------------------------------------------
        # Wait for Gemini
        # ---------------------------------------------

        audio_file = wait_for_file(
            audio_file.name
        )


        print(
            "FILE MIME TYPE:",
            audio_file.mime_type
        )

        print(
            "FILE URI:",
            audio_file.uri
        )


        # ---------------------------------------------
        # Speech → Text
        # ---------------------------------------------

        transcription_result = (
            client.interactions.create(
                model="gemini-3.5-transcribe",

                input=[
                    {
                        "type": "audio",
                        "uri": audio_file.uri,
                        "mime_type": audio_file.mime_type,
                    }
                ]
            )
        )


        transcription = (
            transcription_result.output_text
        )


        # ---------------------------------------------
        # AI Grammar + Vocabulary Assessment
        # ---------------------------------------------

        prompt = f"""
You are an English language tutor.

Analyze this learner's spoken English:

"{transcription}"

Return ONLY valid JSON in exactly this structure:

{{
  "corrected_sentence": "the corrected version of the learner's sentence",
  "grammar_feedback": "clear explanation of grammar mistakes or confirmation that grammar is correct",
  "vocabulary_feedback": "clear vocabulary feedback and useful alternatives if appropriate",
  "overall_feedback": "short encouraging overall feedback"
}}

Rules:

- corrected_sentence must contain ONLY the sentence the learner should say.
- If the learner's English is already correct, keep corrected_sentence essentially the same.
- Do not put headings inside corrected_sentence.
- Do not put markdown inside corrected_sentence.
- Do not give multiple options inside corrected_sentence.
- Do not add any text outside the JSON.
"""


        assessment = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )


        assessment_data = json.loads(
            assessment.text
        )


        corrected_sentence = (
            assessment_data[
                "corrected_sentence"
            ]
        )


        # ---------------------------------------------
        # TTS — ONLY corrected sentence
        # ---------------------------------------------

        tts_result = (
            client.interactions.create(
                model="gemini-3.1-flash-tts-preview",

                input=corrected_sentence,

                response_format={
                    "type": "audio"
                },

                generation_config={
                    "speech_config": [
                        {
                            "voice": "Kore"
                        }
                    ]
                }
            )
        )


        # ---------------------------------------------
        # Save TTS audio
        # ---------------------------------------------

        audio_output = base64.b64decode(
            tts_result.output_audio.data
        )


        output_file = (
            "processed_correction.wav"
        )


        with wave.open(
            output_file,
            "wb"
        ) as wav_file:

            wav_file.setnchannels(1)

            wav_file.setsampwidth(2)

            wav_file.setframerate(24000)

            wav_file.writeframes(
                audio_output
            )


        # ---------------------------------------------
        # Return complete result
        # ---------------------------------------------

        return {

            "transcription": transcription,

            "corrected_sentence":
                corrected_sentence,

            "grammar_feedback":
                assessment_data[
                    "grammar_feedback"
                ],

            "vocabulary_feedback":
                assessment_data[
                    "vocabulary_feedback"
                ],

            "overall_feedback":
                assessment_data[
                    "overall_feedback"
                ],

            "audio_url":
                "/audio"
        }


    except Exception as e:

        return {

            "error_type":
                type(e).__name__,

            "error":
                str(e)
        }


    finally:

        # Clean temporary files

        for path in [
            temp_input,
            extracted_audio
        ]:

            if (
                path
                and os.path.exists(path)
            ):

                try:

                    os.remove(path)

                except OSError:

                    pass


# ---------------------------------------------------------
# SERVE GENERATED AUDIO
# ---------------------------------------------------------

@app.get("/audio")
async def get_audio():

    if not os.path.exists(
        "processed_correction.wav"
    ):

        return {
            "error":
                "No correction audio has been generated yet."
        }


    return FileResponse(
        "processed_correction.wav",
        media_type="audio/wav",
        filename="processed_correction.wav"
    )