import streamlit as st
from api_calling import note_generator,  audio_transcript, quiz_generator
from PIL import Image
#title
st.title("note summary and quize generator")
st.markdown("upload upto 3 images")
st.divider()






#sidebar
with st.sidebar:
    st.header("Controls")
    #images
    images=st.file_uploader(
       "upload the photos of your notes",
       type=["jpg","jpeg","png"],
       accept_multiple_files=True
    )
    pil_images=[]

    for img in images:
        pil_img=Image.open(img)
        pil_images.append(pil_images)

    if images:
        if len(images)>3:
            st.error("upload at max 3 images only")

        else:
            col=st.columns(len(images)) #placing images
            st.subheader("uploaded images")

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty
    selected_option= st.selectbox(
        "enter the difficulty level you want for the quiz",
        ("easy","medium","hard"),
        index=None
    )

    #if selected_option:
       # st.markdown(f"you have selected {selected_option} as difficulty")
    
    #else:
      #  st.error("you must select one")

    pressed=st.button("click the button to initiate the ai", type="primary")
                      
if pressed:
    if not images:
        st.error("you must select one image")
    if not selected_option:
        st.error("you must select one difficulty level")


    if images and selected_option:
        #note
        with st.container(border=True):
            st.subheader("your notes")
            with st.spinner("Ai is generating notes for you"):
            #this portion below will be replaced by API call
                generated_notes= note_generator(pil_images)
                st.markdown(generated_notes)


        #audio transcription
        with st.container(border=True):
            st.subheader("audio transcript")
            #this portion below will be replaced by API call
            #st.text("audio will be shown here")
            with st.spinner("Ai is generating the audio for you"):
                generated_notes=generated_notes.replace("#","")
                generated_notes=generated_notes.replace(":","")
                generated_notes=generated_notes.replace("-","")
                generated_notes=generated_notes.replace("","")

                audio_transcript=audio_transcript(generated_notes)
                st.audio(audio_transcript)
                

        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz with ({selected_option}) difficulty")
            #this portion below will be replaced by API call
            #st.text("quiz will be shown here")
            with st.spinner("Ai is generating your quiz"):
                quiz=quiz_generator(pil_images, selected_option)
                st.markdown(quiz)