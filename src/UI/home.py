# Imports
import streamlit as st
import time
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from src.core.pipeline import Backend


st.header('Summarize AI 🖥️')
input_text = st.text_area('Enter text to summarize:')
if st.button('Summarize 📃'):
    answer = Backend(input_text)
    with st.spinner("Wait for it...", show_time=True):
        time.sleep(1)
        st.success("Summarize Done!")
        st.write(f'Summary: {answer[0]}')
        # Feature in json format display
        st.json(answer[1])
