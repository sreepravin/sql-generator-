import streamlit as st
from controller import process

st.title("AI Text to SQL")

question = st.text_input("Ask something")

if st.button("Run"):
    sql, result = process(question)

    st.subheader("Generated SQL")
    st.code(sql, language="sql")

    st.subheader("Result")
    st.write(result)
