# STEP 1 — LOAD ENV VARIABLES

from dotenv import load_dotenv
load_dotenv()

import os

# Put your Gemini API key here
os.environ["GOOGLE_API_KEY"] = "AIzaSyD5LWLw75uWaf8Jbqy3DmTB2LM-vtCsHuA"


# STEP 2 — IMPORT LIBRARIES

# Streamlit
import streamlit as st

# Gemini LLM
from langchain_google_genai import ChatGoogleGenerativeAI

# Image Library
from PIL import Image

# Base64 Conversion
import base64


# STEP 3 — PAGE SETTINGS

st.set_page_config(
    page_title="Vision AI Image Analyzer",
    page_icon="🖼️",
    layout="centered"
)

st.title("🖼️ Vision AI Image Analyzer")
st.write("Upload an image and generate an intelligent description.")


# STEP 4 — LOAD GEMINI MODEL

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2
)


# STEP 5 — UPLOAD IMAGE

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg","jpeg","png"]
)


if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )


    # STEP 6 — CONVERT IMAGE TO BASE64

    image_bytes = uploaded_file.getvalue()

    image_data = base64.b64encode(
        image_bytes
    ).decode("utf-8")


    # STEP 7 — GENERATE BUTTON

    if st.button("Generate Description"):


        question = """
        You are an intelligent Vision AI image analyzer.

        Analyze the uploaded image carefully and generate the output in exactly this format:

        Description:
        - Write exactly 4 lines
        - Make it detailed and visually rich
        - Mention objects, people, colors, surroundings, actions and mood
        - Use professional and natural language

        Summary:
        - Write exactly 2 lines
        - Give a concise overall understanding

        Tag:
        - Write exactly 1 line
        - Generate a meaningful hashtag beginning with #

        Keep the response attractive and presentation-ready.
        """


        # STEP 8 — SEND IMAGE TO GEMINI

        message = [
            (
                "human",
                [
                    {
                        "type":"text",
                        "text":question
                    },

                    {
                        "type":"image_url",
                        "image_url":
                        f"data:image/jpeg;base64,{image_data}"
                    }
                ]
            )
        ]


        with st.spinner("Analyzing image..."):

            response = llm.invoke(
                message
            )


        # STEP 9 — SHOW OUTPUT

        st.subheader("Vision AI Output")

        st.write(response.content)