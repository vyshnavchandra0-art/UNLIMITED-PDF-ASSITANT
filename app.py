from urllib import response

import streamlit as st
from google import genai
import tempfile
import os


client = genai.Client(api_key=st.secrets["GENAI_API_KEY"])

st.title("AI PDF STUDY ASSISTANT")
uploaded_file = st.file_uploader("Upload Any PDF (Textbooks , scanned notes , Slides)", type=["pdf"])
text = ""

if uploaded_file is not None:
   st.success(f"uploaded: {uploaded_file.name} ({round(uploaded_file.size/(1024*1024) ,2)}  MB"))

   if st.button("Generate complete Notes & Quiz"):
       with st.spinner("Uploading PDF to gemini & reading every page ..."):
           with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
               tmp_file.write(uploaded_file.getvalue())
               tmp_path = tmp_file.name
                                             
         try:
           gemini_file = client.files.upload(file=temp_path)

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=[
                        gemini_file,
                        "Read the PDF and generate complete study notes and a quiz with answers.",
                    ],
                )

                st.subheader("Study Notes & Quiz")
                st.markdown(response.text)
            except Exception as exc:
                st.error(f"Could not process the PDF: {exc}")
            finally:
                if temp_path:
                    os.unlink(temp_path)


        
