import streamlit as st
import io, os
from gtts import gTTS

text="hello, welcome to this course"
speech= gTTS(text,lang="bn", slow=False)
audio_buffer=io.BytesIO()
speech.write_to_fp(audio_buffer)
st.audio(audio_buffer)
