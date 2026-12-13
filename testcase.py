import streamlit as st

st.title("Smart Student Planner")
subject = st.slider("Number of students",1,10,5)
hours = st.slider("Daliy study hours",1,8,3)
days = st.slider("Days until exams",1,60,15)

total = hours * days
per_student = total / subject

st.metric("Total study hours",total)
st.metric("Hours per subject",round(per_student,2))

st. success("Happy Learning!")