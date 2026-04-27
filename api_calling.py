from google import genai
from dotenv import load_dotenv
import os,io
from gtts import gTTS

#loading the environment variable
load_dotenv()

my_api_key=os.getenv("GEMINI_API_KEY")

#initializing a client
client=genai.Client(api_key=my_api_key)

#note generator
def note_generator(images):
    prompt="""summarize the picture in note at max 100 words, 
    make sure to add necessary markdown to differentiate different sections"""


    response=client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[images, prompt]
    )

    return response.text

#audio
def audio_transcript(text):
    speech=gTTS(text, lang="bn", slow= False)
    audio_buffer=io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

#quiz
def quiz_generator(image, difficulty):
    prompt= f"""Generate 5 quizzes based on the {difficulty}.
      Make sure to addd necessary markdown to differentiate the options. Add correct answer too,after the quiz"""
    response= client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt]
    )
    return response.text