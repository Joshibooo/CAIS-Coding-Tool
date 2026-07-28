import streamlit as st
from datetime import time
from models import variables, observation, session
import pandas as pd

st.set_page_config(
    page_title="CIAS Coding Tool",
)
if "coding_session" not in st.session_state:
    st.session_state.coding_session = session.CodingSession()

st.title("CAIS Coding Tool")

with st.form("observation_form", clear_on_submit=True, enter_to_submit=False):

    # Input the timestamp of the event
    col1, col2, col3 = st.columns(3)

    with col1:
        hour = st.number_input(
            "Hour",
            min_value=0,
            max_value=5,
            step=1
        )

    with col2:
        minute = st.number_input(
            "Minute",
            min_value=0,
            max_value=59,
            step=1
        )

    with col3:
        second = st.number_input(
            "Second",
            min_value=0,
            max_value=59,
            step=1
        )

    primary_behaviours = st.pills(
        "Primary Behaviour",
        options=variables.PRIMARY_BEHAVIOURS,
        selection_mode="multi",
    )

    training_state = st.pills(
        "Training state",
        options=variables.TRAINING_STATES,
        selection_mode="single"
    )

    phase_of_play = st.pills(
        "Phase of play",
        options=variables.PHASES_OF_PLAY,
        selection_mode="multi"
    )

    recipient = st.pills(
        "Recipient",
        options=variables.RECIPIENTS,
        selection_mode="single"
    )

    timing = st.pills(
        "Timing",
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

    # Form submit button
    submitted = st.form_submit_button("Save Instance")


# This runs after the form has been submitted
if submitted:
    if not primary_behaviours:
        st.error("Please select at least one primary behaviour.")
    elif (hour, minute, second) == (0, 0, 0):
        st.error("Please check the inputted video time")

    else:

        obs = observation.Observation(
            timestamp=time(
                hour=hour,
                minute=minute,
                second=second
            ),
            primary_behaviour=primary_behaviours,
            training_states=training_state,
            phase_of_play=phase_of_play,
            recipient=recipient,
            timing=timing,
            content=content,
            questions_and_silence=questions_and_silence
        )

        st.session_state.coding_session.add_observation(obs)
        st.success("Observation saved.")



# Show table of current observations that have been recorded
if len(st.session_state.coding_session) != 0:
    df = pd.DataFrame(st.session_state.coding_session.get_data())
    df.rename(columns={
    "timestamp": "Timestamp",
    "primary_behaviour": "Primary Behaviour",
    "training_states": "Training State",
    "phase_of_play": "Phase of Play",
    "recipient": "Recipient",
    "timing": "Timing",
    "content": "Content",
    "questions_and_silence": "Question / Silence Type"
    },
    inplace=True)

    st.subheader("Event Log")

    # inverse dataframe so that most recent addition is at the top
    display_df = df.iloc[::-1]
    event = st.dataframe(
        display_df,
        width="stretch",
        on_select="rerun",
        selection_mode="single-row",
    )

    if event.selection.rows:
        selected_position = event.selection.rows[0]

        # get original index from the row selected
        original_index = display_df.index[selected_position]

        if st.button("Delete selected observation"):
            st.session_state.coding_session.remove_observation(original_index)
            st.rerun()