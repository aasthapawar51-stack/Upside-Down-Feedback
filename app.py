import streamlit as st
import re
import gspread
from datetime import datetime


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="The Upside Down | Feedback Portal",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------------- SESSION STATE ----------------

if "page" not in st.session_state:
    st.session_state.page = "welcome"

if "responses" not in st.session_state:
    st.session_state.responses = []


# ---------------- STRANGER THINGS DESIGN ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Special+Elite&display=swap');

.stApp {
    background:
    radial-gradient(ellipse at center, #321018 0%, #16090e 55%, #050505 100%);
    color: white;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1050px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

.title {
    font-family: 'Oswald', sans-serif;
    color: #e50914;
    font-size: 65px;
    font-weight: 700;
    text-align: center;
    letter-spacing: 7px;
    text-shadow: 0 0 10px red, 0 0 30px darkred;
    animation: flicker 3s infinite;
}

.subtitle {
    font-family: 'Special Elite', cursive;
    color: #f2dada;
    text-align: center;
    font-size: 22px;
    letter-spacing: 5px;
}

.message {
    font-family: 'Special Elite', cursive;
    color: #d4b0b0;
    text-align: center;
    font-size: 17px;
    line-height: 2;
}

.section-title {
    font-family: 'Oswald', sans-serif;
    color: #ff3333;
    font-size: 27px;
    letter-spacing: 3px;
    text-align: center;
    text-shadow: 0 0 12px red;
}

.info {
    text-align: center;
    color: #c9a5a5;
    font-family: 'Special Elite', cursive;
    font-size: 13px;
}

@keyframes flicker {
    0%, 18%, 22%, 25%, 53%, 57%, 100% {
        opacity: 1;
    }
    20%, 24%, 55% {
        opacity: 0.55;
    }
}

div.stButton > button {
    background: #9b0000;
    color: white;
    border: 1px solid #ff3333;
    border-radius: 4px;
    font-weight: bold;
    letter-spacing: 2px;
    padding: 12px;
    transition: 0.3s;
}

div.stButton > button:hover {
    background: #e50914;
    box-shadow: 0 0 20px red;
    color: white;
    border-color: red;
}

div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    background-color: #24151a;
    color: white;
}

label, .stMarkdown p {
    color: #f2dada;
}

[data-testid="stRadio"] label {
    color: #f2dada;
}

</style>
""", unsafe_allow_html=True)


# ---------------- GOOGLE SHEETS CONNECTION ----------------

def save_to_google_sheets(response):

    credentials = dict(st.secrets["gcp_service_account"])

    client = gspread.service_account_from_dict(credentials)

    spreadsheet = client.open("Upside Down Feedback Database")

    worksheet = spreadsheet.worksheet("Feedback")

    worksheet.append_row(
        [
            response["Timestamp"],
            response["Student Name"],
            response["CC Code"],
            response["Website Rating"],
            response["Team Behaviour Rating"],
            response["Question Difficulty"],
            response["Faced Difficulties"],
            response["Difficulty Description"],
            response["Overall Event Rating"],
            response["Suggestions"]
        ],
        value_input_option="RAW"
    )


# ---------------- WELCOME PAGE ----------------

def welcome_page():

    st.markdown("""
    <div class="title">TECHSTORM</div>

    <div class="subtitle">THE UPSIDE DOWN</div>

    <br>

    <div class="message">
        Something strange is happening in Hawkins, isn't it
        <br>
        A transmission is waiting for your voice. Your voice will be heard, noted and implemented.
        <br><br>
        Your experience and voice matters.
        <br>
        Are you ready to rise your voice?
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:

        if st.button(
            "ENTER THE UPSIDE DOWN",
            use_container_width=True
        ):

            st.session_state.page = "feedback"
            st.rerun()


# ---------------- FEEDBACK PAGE ----------------

def feedback_page():

    st.markdown("""
    <div class="section-title">
        HAWKINS LABORATORY
    </div>

    <div class="subtitle">
        CONFIDENTIAL FEEDBACK
    </div>

    <br>

    <div class="info">
        CLASSIFIED TRANSMISSION
        <br>
        Your feedback helps us improve.
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # STUDENT DETAILS

    st.markdown("### STUDENT INFORMATION")

    name = st.text_input(
        "Student Name",
        placeholder="Enter your full name",
        key="student_name"
    )

    cc_code = st.text_input(
        "CC-code/PRNC",
        placeholder="Enter your CC-code/PRNC",
        key="cc_code"
    )

    st.divider()


    # QUESTION 1

    st.markdown("### 1. How would you rate the website?")

    website_rating = st.feedback(
        "stars",
        key="website_rating"
    )


    # QUESTION 2

    st.markdown(
        "### 2. How was the behavior of our respected team?"
    )

    team_rating = st.feedback(
        "stars",
        key="team_rating"
    )


    # QUESTION 3

    st.markdown(
        "### 3. How was the difficulty level of questions asked?"
    )

    difficulty = st.radio(
        "Select the difficulty level",
        [
            "Very Easy",
            "Easy",
            "Moderate",
            "Difficult",
            "Very Difficult"
        ],
        index=None,
        key="question_difficulty"
    )


    # QUESTION 4

    st.markdown(
        "### 4. Did you face any kind of difficulties during competition?"
    )

    faced_difficulties = st.radio(
        "Select your answer",
        ["Yes", "No"],
        index=None,
        key="faced_difficulties"
    )

    difficulty_description = ""

    if faced_difficulties == "Yes":

        difficulty_description = st.text_area(
            "If yes, please describe the difficulties",
            placeholder="Type your experience here...",
            key="difficulty_description"
        )


    # QUESTION 5

    st.markdown("### 5. How was the overall event?")

    overall_rating = st.feedback(
        "stars",
        key="overall_rating"
    )


    # QUESTION 6

    st.markdown("### 6. Do you have any suggestions for us?")

    suggestions = st.text_area(
        "Share your suggestions (Optional)",
        placeholder="Tell us how we can improve...",
        key="suggestions"
    )

    st.divider()

    st.caption(
        "Your identity is visible only to the event organizer. "
        "Your feedback will remain confidential."
    )


    # SUBMIT BUTTON

    submitted = st.button(
        "SUBMIT TRANSMISSION",
        use_container_width=True
    )


    # ---------------- VALIDATION AND SUBMISSION ----------------

    if submitted:

        if not name.strip():

            st.error("Please enter your name.")

        elif not re.fullmatch(r"[A-Za-z ]+", name.strip()):

            st.error(
                "Name should contain only alphabets and spaces."
            )

        elif not cc_code.strip():

            st.error("Please enter your CC-code/PRNC.")

        elif website_rating is None:

            st.error("Please rate the website.")

        elif team_rating is None:

            st.error("Please rate the team.")

        elif difficulty is None:

            st.error("Please select question difficulty.")

        elif faced_difficulties is None:

            st.error("Please answer the difficulties question.")

        elif (
            faced_difficulties == "Yes"
            and not difficulty_description.strip()
        ):

            st.error("Please describe the difficulties you faced.")

        elif overall_rating is None:

            st.error("Please rate the overall event.")

        else:

            # CREATE RESPONSE DICTIONARY

            response = {

                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

                "Student Name": name.strip(),

                "CC Code": cc_code.strip(),

                "Website Rating": website_rating + 1,

                "Team Behaviour Rating": team_rating + 1,

                "Question Difficulty": difficulty,

                "Faced Difficulties": faced_difficulties,

                "Difficulty Description": difficulty_description.strip(),

                "Overall Event Rating": overall_rating + 1,

                "Suggestions": suggestions.strip()

            }


            # SAVE RESPONSE TO GOOGLE SHEETS

            try:

                save_to_google_sheets(response)

                st.success(
                    "Your feedback has been saved successfully!"
                )

                st.session_state.responses.append(response)

                st.session_state.page = "success"

                st.rerun()

            except Exception as e:

                st.error(
                    "Unable to save feedback. Please try again."
                )

                st.error(f"Error type: {type(e).__name__}")

                st.error(f"Error details: {str(e)}")


# ---------------- SUCCESS PAGE ----------------

def success_page():

    st.markdown("""
    <div class="title">TRANSMISSION RECEIVED</div>

    <br>

    <div class="subtitle">
        YOU HAVE SUCCESSFULLY CONNECTED
    </div>

    <br>

    <div class="message">
        Your feedback has crossed dimensions.
        <br><br>
        Thank you for being a part of this event!
        <br>
        Hawkins appreciates your contribution.
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:

        if st.button(
            "RETURN TO HAWKINS",
            use_container_width=True
        ):

            st.session_state.page = "welcome"
            st.rerun()


# ---------------- PAGE NAVIGATION ----------------

if st.session_state.page == "welcome":

    welcome_page()

elif st.session_state.page == "feedback":

    feedback_page()

elif st.session_state.page == "success":

    success_page()

