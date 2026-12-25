
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Loading API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Page setup
st.set_page_config(
    page_title="Fun Fact Generator",
    page_icon="💡"
)

st.title(" Simple Fun Fact Generator")
st.write("Discover something interesting everyday!")

# User chooses the category
category = st.selectbox(
    "Choose a category:",
    ["Science", "Technology", "Animals", "Space", "History", "Economics", "Art","General"]
)

# User chooses the difficulty level
difficulty = st.selectbox(
    "Choose the complexity:",
    ["Simple", "Moderate", "Interesting"]
)

# Generating fact
if st.button("Generate Fun Fact"):

    if not api_key:
        st.error("API key not found. Please check your .env file.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
            Generate one interesting and accurate fun fact about {category}.
            The complexity should be {difficulty}.
            Keep it engaging and easy to understand.
            Do not make up information.
            """

            with st.spinner("Discovering a fun fact..."):
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

            st.success("Here's your fun fact!")
            st.write(response.text)

        except Exception as e:
            st.error(f"Something went wrong: {e}")
