import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

st.title('Language Translation App')
grop_api_key=st.sidebar.text_input('Enter Your API Key',type='password')
translate_language=st.sidebar.selectbox('Select Language',['French','Spanish','German','Italian','Hindi'])
input_message_app=st.text_input('Enter text to translate')

if grop_api_key and input_message_app:
    model=ChatGroq(model='gemma2-9b-it', api_key=grop_api_key)


    system_template='Translate the following to {language} in formal way and only return the translated text without any additional information or explanation.'
    prompt=ChatPromptTemplate.from_messages(
        [
            ("system", system_template),
            ("user", "{text}")
        ])

    parser=StrOutputParser()
    chain=prompt | model | parser

    op_answer=chain.invoke({
        "language": translate_language,
        "text": input_message_app
    })

    st.write(f'Translated text: {op_answer}')
elif not grop_api_key:
    st.warning('Please enter your Groq API key.')
elif not input_message_app:
    st.warning('Please enter text to translate.')



