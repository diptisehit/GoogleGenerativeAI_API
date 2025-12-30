import streamlit as st
import requests

def get_googleai_response(input_text):
    response=requests.post("http://localhost:8000/essay/invoke",
                           json={'input':{'topic':input_text}})
    return response.json()["output"]["content"]

st.title("Langchain demo googleai API")
input_text=st.text_input("Write an essay on :")

if input_text:
    st.write(get_googleai_response(input_text))