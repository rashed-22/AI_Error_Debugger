import streamlit as st
from api_calling import error_debugger
from PIL import Image


# Main section
st.title("Code Debugger")
st.markdown("Upload the image of your code error")
st.divider()

# Sidebar Section
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your error code",
        type=["jpg", "jpeg", "png"],
    )

    # Pillow images
    if images:
        pillow_image = Image.open(images)
        st.subheader("Uploaded images")
        st.image(pillow_image)
           

    # Difficulty
    selected_option = st.selectbox(
        "How you want to solve the problem",
        ("Hints", "Full solution code"),
        index = None
    )
  
    # Button
    pressed = st.button("Debug code", type="primary")

# Main Section
if pressed:
    if not images:
        st.error("You must upload your image")
    if not selected_option:
        st.error("You must select a solution type")

    # Hints Container
    if images and selected_option ==  "Hints":
        with st.container(border=True):
            st.subheader("Hints")
            #replaced by API call
            with st.spinner("AI is writing the problem hints"):
                hints = error_debugger(pillow_image, "Hints")
                st.markdown(hints)

    
    # Full Solution code Container
    if images and selected_option ==  "Full solution code":
        with st.container(border=True):
            st.subheader("Solution Codes")
            #replaced by API call
            with st.spinner("AI is writing full solution code"):
                solution_code = error_debugger(pillow_image, "Full solution code")
                st.markdown(solution_code)


        






