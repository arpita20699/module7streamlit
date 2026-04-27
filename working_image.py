import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
from PIL import Image

#loading the environment variable
load_dotenv()

my_api_key=os.getenv("GEMINI_API_KEY")

#initializing a client
client=genai.Client(api_key=my_api_key)

images=st.file_uploader(
       "upload the photos of your notes",
       type=["jpg","jpeg","png"],
       accept_multiple_files=True
    )
print(type(images))

if images:
    pil_images= []

    for img in images:
        pil_img=Image.open(img)
        pil_images.append(pil_images)

    prompt="""summarize the picture in note at max 100 words, 
      make sure to add necessary markdown to differentiate different sections"""


    response=client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[pil_images, prompt]
    )

    st.text(response.text)