import streamlit as st

# 1. Page config - keep this at the top!
st.set_page_config(
    page_title="Hello THERE! IM COZYCHEESE", page_icon="🫡", layout="wide"
)

# ------ HEADING AND SUBHEADING ------
st.title("Hello THERE! IM COZYCHEESE")

# ------- About Me Section -------
with st.container():
    st.write("---")
    st.subheader("About Me")
    st.write(
        "I am a 15-year-old student trying to learn and develop myself. "
        "Learning Python might start my career as a software developer or a computer engineer. "
        "This is my first website and I'm constantly trying to improve my skills."
    )

# ------- Contact Info -------
st.write("---")
st.write("📧 **Contact me:** cozycheeszz@gmail.com")

st.subheader("📺 I HAVE A YOUTUBE CHANNEL TOO CHECK IT OUT")
st.write("[YouTube Channel](https://youtube.com/@surisuri6806?si=l85HWPnaviN9H0gt)")
