import streamlit as st
import datetime
from models import variables

st.title("CAIS Coding tool")
hour = st.number_input("input the hour", min_value=0, max_value=5, step=1)
minute = st.number_input("input the minute", min_value=0, max_value=59, step=1)
second = st.number_input("input the second", min_value=0, max_value=59, step=1)


primary_behaviours = st.pills(
    "Primary Behaviour",
    options=variables.PRIMARY_BEHAVIOURS,
    selection_mode="multi"
)

training_state = st.pills(
    "Training state",
    options=variables.TRAINING_STATES,
    selection_mode="single"
)

phase_of_play = st.pills(
    "Phase of play",
    options=variables.TRAINING_STATES,
    selection_mode="multi"
)

recipient = st.pills(
    "Recipient",
    options=variables.RECIPIENTS,
    selection_mode="single"
)

timing = st.pills(
    "timing",
    options=variables.TIMINGS,
    selection_mode="single"
)

content = st.pills(
    "Content",
    options=variables.CONTENTS,
    selection_mode="single"
)

questions_and_silence = st.pills(
    "Question/silence type",
    options=variables.QUESTIONS_AND_SILENCE,
    selection_mode="single"
)