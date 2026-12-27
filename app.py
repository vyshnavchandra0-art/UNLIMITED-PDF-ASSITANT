import streamlit as st
from google import genai
import tempfile
import os

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("📚 Unlimited AI PDF Study Assistant")

uploaded_file = st.file_uploader("Upload ANY PDF (Textbooks, Scanned Notes, Slides)", type="pdf")

if uploaded_file is not None:
    st.success(f"Uploaded: {uploaded_file.name} ({round(uploaded_file.size / (1024*1024), 2)} MB)")
    
    if st.button("Generate Complete Notes & Quiz"):
        with st.spinner("Uploading PDF to Gemini & reading every page..."):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_path = tmp_file.name

            try:
                gemini_file = client.files.upload(file=tmp_path)

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[
                        gemini_file,
                        "Create detailed, well-structured study notes covering all major topics in this PDF, followed by 5 multiple-choice quiz questions with answers."
                    ]
                )
                st.write(response.text)

                client.files.delete(name=gemini_file.name)
            finally:
                os.remove(tmp_path)
