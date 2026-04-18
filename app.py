import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image
from gtts import gTTS


st.title("SHOKALs Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary and Quizzes")
st.divider()

with st.sidebar:
    st.header("controls")

    
    images=st.file_uploader("Upload the photos of your note",type=['jpeg','jpg','png'],accept_multiple_files=True)
    
    pil_images=[]
    
    for img in images:
        pil_image=Image.open(img)
        pil_images.append(pil_image)
    
    if images:
        if(len(images)>3):
            st.error("upload upto 3 images")
        else:
            st.subheader("Uploaded image")

            col=st.columns(len(images))
            

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)
    selected_option=st.selectbox("Enter the difficulty of your quiz",('Easy','Medium','Hard'),index=None)
    #st.button("Click the butto to initiate AI",type="primary")
    #if (selected_option):
        #st.markdown(f"**{selected_option}**")
    #else:
        #st.error("You must select a difficulty")
    pressed=st.button("Click the butto to initiate AI",type="primary")

    if pressed:
        if not images:
            st.error("You must upload 1 photo")
        if not selected_option:
            st.error("You must select a difficulty")
     #note
if images and selected_option:
    with st.container(border=True):
        st.subheader("Your note")
        with st.spinner("SHOKAL is writing notes for you"):
            generated_notes=note_generator(pil_images)
    
            st.markdown(generated_notes)


     #audio
    with st.container(border=True):
        st.subheader("Audio transcription")
        with st.spinner("A girl will speak for u"):
            generated_notes = generated_notes.replace("#","")
            generated_notes = generated_notes.replace("*","")
            generated_notes = generated_notes.replace("-","")
            generated_notes = generated_notes.replace("`","")
            audio_transcript=audio_transcription(generated_notes)

            st.audio(audio_transcript)
     #quiz
    with st.container(border=True):
        st.subheader(f"Quiz{selected_option}")
        quizzes=quiz_generator(pil_images,selected_option)

        st.markdown(quizzes)