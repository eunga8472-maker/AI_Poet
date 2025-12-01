import streamlit as st
import os
from langchain_openai import ChatOpenAI

st.title("인공지능 시인")

if "OPENAI_API_KEY" in st.secrets:
    os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]

# API 키가 제대로 로드되었는지 확인
if not os.getenv("OPENAI_API_KEY"):
    st.error("OpenAI API 키를 찾을 수 없습니다. Streamlit Cloud 설정(Secrets)에 키를 등록해주세요.")
    st.stop() # 키가 없으면 앱을 중단합니다.

# 모델 초기화
chat_model = ChatOpenAI()

subject = st.text_input("시의 주제를 입력해주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    with st.spinner("시 작성중 ..."):
        try:
            result = chat_model.invoke(subject + "에 대한 시를 써줘")
            st.write(result.content)
        except Exception as e:
            # 에러 발생 시 사용자에게 이유를 보여줍니다.
            st.error(f"오류가 발생했습니다: {e}")
