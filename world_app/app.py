import streamlit as st
import random

st.set_page_config(page_title="단어 암기 앱", page_icon="📚")

DEFAULT_WORDS = [
    {"word": "abandon", "meaning": "버리다, 포기하다", "example": "He abandoned his car on the highway."},
    {"word": "benefit", "meaning": "이익, 혜택", "example": "Exercise has many health benefits."},
    {"word": "candidate", "meaning": "후보자", "example": "She is a candidate for president."},
    {"word": "diligent", "meaning": "근면한", "example": "He is a diligent student."},
    {"word": "evaluate", "meaning": "평가하다", "example": "Teachers evaluate student progress."},
    {"word": "fundamental", "meaning": "근본적인", "example": "Trust is fundamental to relationships."},
    {"word": "genuine", "meaning": "진짜의, 진실한", "example": "She gave a genuine smile."},
    {"word": "hesitate", "meaning": "주저하다", "example": "Don't hesitate to ask questions."},
]

if "words" not in st.session_state:
    st.session_state.words = DEFAULT_WORDS.copy()
if "wrong_words" not in st.session_state:
    st.session_state.wrong_words = []
if "score" not in st.session_state:
    st.session_state.score = 0
if "quiz_word" not in st.session_state:
    st.session_state.quiz_word = None

st.title("📚 영어 단어 암기 앱")

menu = st.sidebar.radio("메뉴", ["단어 추가", "학습하기", "퀴즈 풀기", "오답 노트"])

if menu == "단어 추가":
    st.header("단어 추가")
    w = st.text_input("단어")
    m = st.text_input("뜻")
    e = st.text_input("예문")
    if st.button("추가"):
        if w and m:
            st.session_state.words.append({"word": w, "meaning": m, "example": e})
            st.success(f"'{w}' 추가완료!")
        else:
            st.error("단어와 뜻은 필수입니다.")
    st.write(f"현재 단어 수: {len(st.session_state.words)}개")

elif menu == "학습하기":
    st.header("학습하기")
    for item in st.session_state.words:
        with st.expander(f"📌 {item['word']}"):
            st.write(f"**뜻:** {item['meaning']}")
            st.write(f"**예문:** {item['example']}")

elif menu == "퀴즈 풀기":
    st.header("퀴즈 풀기")
    st.write(f"현재 점수: {st.session_state.score}")

    if st.button("다음 문제") or st.session_state.quiz_word is None:
        if st.session_state.wrong_words and random.random() < 0.7:
            st.session_state.quiz_word = random.choice(st.session_state.wrong_words)
        else:
            st.session_state.quiz_word = random.choice(st.session_state.words)

    q = st.session_state.quiz_word
    if q:
        st.write(f"### 다음 단어의 뜻은? **{q['word']}**")
        answer = st.text_input("뜻을 입력하세요", key=f"ans_{q['word']}")
        if st.button("제출"):
            if answer.strip() == q["meaning"].strip():
                st.success("정답입니다! 🎉")
                st.session_state.score += 1
                if q in st.session_state.wrong_words:
                    st.session_state.wrong_words.remove(q)
            else:
                st.error(f"오답입니다. 정답: {q['meaning']}")
                if q not in st.session_state.wrong_words:
                    st.session_state.wrong_words.append(q)

elif menu == "오답 노트":
    st.header("오답 노트")
    if not st.session_state.wrong_words:
        st.write("오답이 없습니다! 👏")
    for item in st.session_state.wrong_words:
        st.write(f"❌ **{item['word']}** — {item['meaning']}")
