import streamlit as st

# ─────────────────────────────────────────
# Gemini API 함수 (그대로 사용)
# ─────────────────────────────────────────
def gemini_api(guideline, data, model_name="gemini-2.5-flash"):
    import google.generativeai as genai

    API_KEY = "AIzaSyAZiGN4t7euTku_RmxW0HCSwam7iNo35VY"
    genai.configure(api_key=API_KEY)

    available_models = [
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
        "gemini-3-flash-preview",
        "gemini-3.1-flash-lite-preview"
    ]

    if model_name not in available_models:
        raise ValueError(f"사용 가능한 모델명: {available_models}")

    model = genai.GenerativeModel(model_name)

    prompt = f"""
    지침:
    {guideline}

    데이터:
    {data}
    """

    response = model.generate_content(prompt)

    return response.text.strip()


# ─────────────────────────────────────────
# Streamlit UI
# ─────────────────────────────────────────
st.set_page_config(page_title="Gemini 테스트", layout="wide")

st.title("Gemini API 테스트")

# 입력 영역
guideline = st.text_area("지침 입력", height=150)
data = st.text_area("데이터 입력", height=200)

model_name = st.selectbox(
    "모델 선택",
    [
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
        "gemini-3-flash-preview",
        "gemini-3.1-flash-lite-preview"
    ]
)

# 실행 버튼
if st.button("실행"):
    if guideline.strip() == "" or data.strip() == "":
        st.warning("지침과 데이터를 모두 입력하세요.")
    else:
        with st.spinner("생성 중..."):
            try:
                result = gemini_api(guideline, data, model_name)
                st.success("완료")
                st.text_area("결과", result, height=300)
            except Exception as e:
                st.error(f"에러 발생: {e}")