import streamlit as st
import pandas as pd

# ============================================================
# PUZZLE 3 - LOGIC PUZZLE APPLICATION
# Course: Discrete Structures
# Technology: Python, Streamlit, and Pandas
#
# This application organizes the puzzle clues and displays
# deductions that can be supported by the supplied clues.
# It does not use Google Sheets or an external database.
# ============================================================


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Puzzle 3 | Logic Puzzle Solver",
    page_icon="🧩",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. APPLICATION THEME - GREEN AND BLUE
# ============================================================

st.markdown(
    """
    <style>
    :root {
        --green: #159B72;
        --green-dark: #087653;
        --green-soft: #E3F6EF;
        --blue: #2878C7;
        --blue-dark: #17558F;
        --blue-soft: #E8F2FC;
        --ink: #183044;
        --muted: #647789;
        --background: #F3F8FA;
        --white: #FFFFFF;
        --border: #DCE8EC;
    }

    .stApp {
        background: var(--background);
        color: var(--ink);
    }

    .block-container {
        max-width: 1180px;
        padding-top: 1.5rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3 {
        color: var(--ink) !important;
        font-weight: 800 !important;
    }

    p, label, li {
        color: var(--ink);
    }

    [data-testid="stSidebar"] {
        background: #EAF5F2;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] * {
        color: var(--ink);
    }

    .hero {
        background: linear-gradient(
            120deg,
            #087653 0%,
            #159B72 45%,
            #2878C7 100%
        );
        border-radius: 24px;
        padding: 28px 30px;
        color: white;
        margin-bottom: 22px;
        box-shadow: 0 12px 28px rgba(25, 89, 105, 0.13);
    }

    .hero * {
        color: white !important;
    }

    .hero-kicker {
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.8px;
        opacity: 0.9;
    }

    .hero-title {
        font-size: 32px;
        font-weight: 900;
        margin: 7px 0;
    }

    .hero-subtitle {
        font-size: 14px;
        opacity: 0.94;
    }

    .info-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 18px 20px;
        margin: 8px 0;
        box-shadow: 0 5px 16px rgba(27, 70, 86, 0.04);
    }

    .info-card h4 {
        margin: 0 0 7px 0;
        color: var(--green-dark);
    }

    .small-muted {
        color: var(--muted);
        font-size: 13px;
    }

    .answer-card {
        background: linear-gradient(135deg, #E3F6EF, #E8F2FC);
        border: 1px solid #B9DFD5;
        border-radius: 20px;
        padding: 22px;
        margin: 12px 0;
    }

    .answer-name {
        font-size: 26px;
        font-weight: 900;
        color: #087653;
    }

    .answer-caption {
        color: #36566C;
        font-size: 13px;
    }

    .warning-card {
        background: #FFF7E6;
        border: 1px solid #F2D28C;
        border-radius: 16px;
        padding: 16px 18px;
        margin: 12px 0;
    }

    .success-card {
        background: #E8F6EF;
        border: 1px solid #B9DFCA;
        border-radius: 16px;
        padding: 16px 18px;
        margin: 12px 0;
    }

    div.stButton > button,
    div.stDownloadButton > button {
        border-radius: 12px;
        font-weight: 800;
        min-height: 42px;
        border: 1px solid #159B72;
    }

    div.stButton > button[kind="primary"] {
        background: #159B72;
        color: white;
        border: 1px solid #159B72;
    }

    div.stButton > button[kind="primary"]:hover {
        background: #087653;
        border-color: #087653;
        color: white;
    }

    [data-testid="stMetric"] {
        background: white;
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 13px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 12px;
    }

    hr {
        border-color: var(--border);
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 3. PUZZLE CLUES
# ============================================================

# Store all 23 clues from Puzzle 3 in a Python list.
# The clue numbers are kept in the same order as the assignment.

PUZZLE_CLUES = [
    "Nur Aisyah Iskandar and her husband work as Shop Assistants.",
    "Hikayat Hang Tuah was brought by the couple who drive a Proton Saga and like red.",
    "Amir and his wife, Siti Hajar, belong to the Abdullah family. They are Traders, like brown, and borrowed Sulalatus Salatin.",
    "Haziq Hamzah and his wife, Maryam, like white and borrowed Hikayat Hang Tuah.",
    "Farah Yusof and her husband are Heritage Curators. They drive a Perodua Kancil and like green.",
    "Zulaikha and her husband, Ibrahim, belong to the Rahman family. They drive a Proton Wira, like blue, and borrowed Sejarah Melayu.",
    "Danish and his wife, Mariam, belong to the Karim family. They like pink, drive a Perodua Myvi, and brought Sejarah Melayu.",
    "Hanan and her husband, Yusuf, belong to the Salleh family. They are Doctors and borrowed Hikayat Raja-Raja Pasai.",
    "Bustan al-Salatin was brought by the couple who drive a Proton Wira.",
    "The Karim couple are both Ticket Collectors.",
    "The Salleh couple brought Hikayat Hang Tuah.",
    "Syafiq and his wife belong to the Iskandar family. They drive a Honda Civic and like violet.",
    "The couple who work as Teachers borrowed Tuhfat al-Nafis.",
    "The couple who work as Agriculturalists drive a Nissan Sunny.",
    "Tajus Salatin was brought by the couple who drive a Toyota Corolla.",
    "The Yusof couple brought Hikayat Amir Hamzah.",
    "The couple who drive a Honda Civic brought Tuhfat al-Nafis and borrowed Hikayat Amir Hamzah.",
    "Sulalatus Salatin was brought by the couple who drive a Proton Iswara.",
    "Imran and his wife belong to the Osman family. They are Teachers and like yellow.",
    "The Karim couple borrowed the book that the Rahman couple brought.",
    "The Abdullah couple drive a Toyota Corolla.",
    "Hikayat Raja-Raja Pasai was brought by the couple who drive a Nissan Sunny.",
    "The couple who drive a Proton Saga belong to the Salleh family."
]


# ============================================================
# 4. DEDUCTIONS THAT CAN BE IDENTIFIED FROM THE CLUES
# ============================================================

# The records below summarize information that can be connected
# through the clues. "Not determined" is used when the supplied
# clues do not identify a value with enough certainty.
#
# This is a deduction summary, not a complete backtracking solver.

KNOWN_DEDUCTIONS = [
    {
        "family": "Iskandar",
        "couple": "Syafiq and Nur Aisyah",
        "occupation": "Shop Assistants",
        "vehicle": "Honda Civic",
        "colour": "Violet",
        "book_brought": "Tuhfat al-Nafis",
        "book_borrowed": "Hikayat Amir Hamzah",
        "explanation": (
            "Clues 1, 12, and 17 connect the Iskandar couple with "
            "Shop Assistants, a Honda Civic, violet, and the stated book exchange."
        )
    },
    {
        "family": "Abdullah",
        "couple": "Amir and Siti Hajar",
        "occupation": "Traders",
        "vehicle": "Toyota Corolla",
        "colour": "Brown",
        "book_brought": "Tajus Salatin",
        "book_borrowed": "Sulalatus Salatin",
        "explanation": (
            "Clues 3, 15, and 21 identify the Abdullah couple, "
            "their occupation, colour, vehicle, and book exchange."
        )
    },
    {
        "family": "Yusof",
        "couple": "Farah and her husband",
        "occupation": "Heritage Curators",
        "vehicle": "Perodua Kancil",
        "colour": "Green",
        "book_brought": "Hikayat Amir Hamzah",
        "book_borrowed": "Not determined",
        "explanation": (
            "Clues 5 and 16 identify the Yusof couple and the book they brought."
        )
    },
    {
        "family": "Rahman",
        "couple": "Zulaikha and Ibrahim",
        "occupation": "Not determined",
        "vehicle": "Proton Wira",
        "colour": "Blue",
        "book_brought": "Bustan al-Salatin",
        "book_borrowed": "Sejarah Melayu",
        "explanation": (
            "Clues 6 and 9 identify the Rahman couple, their vehicle, "
            "colour, and books."
        )
    },
    {
        "family": "Karim",
        "couple": "Danish and Mariam",
        "occupation": "Ticket Collectors",
        "vehicle": "Perodua Myvi",
        "colour": "Pink",
        "book_brought": "Sejarah Melayu",
        "book_borrowed": "Bustan al-Salatin",
        "explanation": (
            "Clues 7, 10, and 20 identify the Karim couple. "
            "The Rahman couple brought Bustan al-Salatin, so the Karim "
            "couple borrowed that book."
        )
    },
    {
        "family": "Salleh",
        "couple": "Hanan and Yusuf",
        "occupation": "Doctors",
        "vehicle": "Proton Saga",
        "colour": "Red",
        "book_brought": "Hikayat Hang Tuah",
        "book_borrowed": "Hikayat Raja-Raja Pasai",
        "explanation": (
            "Clues 2, 8, 11, and 23 identify the Salleh couple, "
            "their vehicle, colour, occupation, and books."
        )
    },
    {
        "family": "Osman",
        "couple": "Imran and his wife",
        "occupation": "Teachers",
        "vehicle": "Not determined",
        "colour": "Yellow",
        "book_brought": "Not determined",
        "book_borrowed": "Tuhfat al-Nafis",
        "explanation": (
            "Clues 13 and 19 identify the Osman couple as Teachers, "
            "their favourite colour, and the book they borrowed."
        )
    },
    {
        "family": "Not determined",
        "couple": "Haziq Hamzah and Maryam",
        "occupation": "Not determined",
        "vehicle": "Not determined",
        "colour": "White",
        "book_brought": "Not determined",
        "book_borrowed": "Hikayat Hang Tuah",
        "explanation": (
            "Clue 4 identifies their favourite colour and the book they borrowed."
        )
    }
]


# ============================================================
# 5. SIDEBAR NAVIGATION
# ============================================================

st.sidebar.markdown("## 🧩 Puzzle 3")
st.sidebar.caption("Discrete Structures | Group Assignment")

# The radio button lets users move between the application pages.
selected_page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Puzzle Clues",
        "Solve and Results",
        "Mini Quiz",
        "About Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Application Theme**")
st.sidebar.markdown("🟢 Green  |  🔵 Blue")
st.sidebar.caption("Python + Streamlit")
st.sidebar.caption("No Google Sheets or external database")


# ============================================================
# 6. APPLICATION HEADER
# ============================================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-kicker">
            DISCRETE STRUCTURES | GROUP ASSIGNMENT
        </div>
        <div class="hero-title">
            Logic Puzzle Application
        </div>
        <div class="hero-subtitle">
            Puzzle 3 - Malay and Islamic Civilization Heritage Exhibition
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 7. DASHBOARD PAGE
# ============================================================

if selected_page == "Dashboard":

    st.subheader("Welcome to Puzzle 3")

    st.write(
        "This application organizes the puzzle clues and presents "
        "deductions based on the information provided in the assignment."
    )

    # Display a short overview of the puzzle.
    metric_col1, metric_col2, metric_col3 = st.columns(3)

    metric_col1.metric("Married Couples", "8")
    metric_col2.metric("Puzzle Clues", "23")
    metric_col3.metric("Known Violet Answer", "Syafiq")

    # Highlight the answer to the first question.
    st.markdown(
        """
        <div class="answer-card">
            <div class="answer-caption">
                ANSWER TO THE QUESTION: WHO LIKES VIOLET?
            </div>
            <div class="answer-name">
                Syafiq and his wife, Nur Aisyah
            </div>
            <div class="answer-caption">
                Iskandar Family | Honda Civic
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### How to use this application")

    dashboard_steps = [
        (
            "01 | Read the clues",
            "Open the Puzzle Clues page to review all 23 facts."
        ),
        (
            "02 | Process the information",
            "Open Solve and Results and press the process button."
        ),
        (
            "03 | Review the deductions",
            "View the information that can be connected from the clues."
        ),
        (
            "04 | Test your understanding",
            "Open Mini Quiz and answer the question about the puzzle."
        )
    ]

    # Display each instruction in a separate information card.
    for step_title, step_description in dashboard_steps:
        st.markdown(
            f"""
            <div class="info-card">
                <h4>{step_title}</h4>
                <div>{step_description}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.info(
        "This version displays supported deductions. It does not claim "
        "that every attribute for all eight couples has been uniquely solved."
    )


# ============================================================
# 8. PUZZLE CLUES PAGE
# ============================================================

elif selected_page == "Puzzle Clues":

    st.subheader("Puzzle Clues")

    st.write(
        "The 23 clues from Puzzle 3 are listed below. "
        "Use the search box to find a specific name, vehicle, colour, or book."
    )

    # Allow users to search for words inside the clues.
    search_keyword = st.text_input(
        "Search clues",
        placeholder="Example: Honda Civic, Karim, Teachers..."
    )

    # Filter the clues based on the search keyword.
    matching_clues = [
        (clue_number, clue_text)
        for clue_number, clue_text in enumerate(PUZZLE_CLUES, start=1)
        if search_keyword.lower() in clue_text.lower()
    ]

    if not matching_clues:
        st.warning("No matching clue was found.")
    else:
        # Show each matching clue with its original clue number.
        for clue_number, clue_text in matching_clues:
            st.markdown(
                f"""
                <div class="info-card">
                    <h4>CLUE {clue_number:02d}</h4>
                    {clue_text}
                </div>
                """,
                unsafe_allow_html=True
            )

    # Allow users to save the clue list as a text file.
    clue_text_file = "\n".join(
        f"{number}. {clue}"
        for number, clue in enumerate(PUZZLE_CLUES, start=1)
    )

    st.download_button(
        label="Download All Clues",
        data=clue_text_file,
        file_name="Puzzle3_Clues.txt",
        mime="text/plain"
    )


# ============================================================
# 9. SOLVE AND RESULTS PAGE
# ============================================================

elif selected_page == "Solve and Results":

    st.subheader("Solve Puzzle")

    st.write(
        "Press the button to display the deductions currently "
        "identified from the puzzle clues."
    )

    # Store the button state so that the results remain visible
    # after Streamlit refreshes the page.
    if st.button(
        "🧠 Process Puzzle Clues",
        type="primary",
        use_container_width=True
    ):
        st.session_state["results_visible"] = True

    # Display the results only after the user presses the button.
    if st.session_state.get("results_visible", False):

        st.success(
            "Clue processing completed. Review the deductions below."
        )

        # Convert the deduction records into a Pandas DataFrame.
        results_dataframe = pd.DataFrame(KNOWN_DEDUCTIONS)

        # Select only the columns needed for the main results table.
        table_columns = [
            "family",
            "couple",
            "occupation",
            "vehicle",
            "colour",
            "book_brought",
            "book_borrowed"
        ]

        results_table = results_dataframe[table_columns].copy()

        # Rename the columns to make the table easier to understand.
        results_table.columns = [
            "Family",
            "Couple",
            "Occupation",
            "Vehicle",
            "Favourite Colour",
            "Book Brought",
            "Book Borrowed"
        ]

        st.dataframe(
            results_table,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Deduction Explanations")

        # Each expandable section explains how the information was obtained.
        for deduction in KNOWN_DEDUCTIONS:
            section_title = (
                f'{deduction["family"]} Family - {deduction["couple"]}'
            )

            with st.expander(section_title):
                st.write(deduction["explanation"])

        # Explain the limitation in the original assignment clues.
        st.markdown(
            """
            <div class="warning-card">
                <b>Important note about the puzzle information</b><br><br>
                The assignment states that all eight couples have different
                occupations. However, the 23 clues explicitly mention only
                seven occupation types: Shop Assistants, Traders,
                Heritage Curators, Doctors, Ticket Collectors, Teachers,
                and Agriculturalists.<br><br>
                The eighth occupation is not stated in the supplied question.
                Some other attributes are also not fully identified by the
                deductions displayed here. Missing information is therefore
                shown as "Not determined" instead of being invented.
            </div>
            """,
            unsafe_allow_html=True
        )

        # Convert the results table into a downloadable CSV file.
        csv_file = results_table.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            label="Download Results as CSV",
            data=csv_file,
            file_name="Puzzle3_Deductions.csv",
            mime="text/csv"
        )

    else:
        st.info(
            "Press Process Puzzle Clues to display the deduction table."
        )


# ============================================================
# 10. MINI QUIZ PAGE
# ============================================================

elif selected_page == "Mini Quiz":

    st.subheader("Mini Quiz")

    st.write(
        "Test your understanding of Puzzle 3 by answering the question below."
    )

    # Use a form so the answer is checked only after submission.
    with st.form("violet_colour_quiz"):

        selected_answer = st.radio(
            "Which couple likes the colour violet?",
            [
                "Amir and Siti Hajar",
                "Syafiq and Nur Aisyah",
                "Danish and Mariam",
                "Imran and his wife"
            ],
            index=None
        )

        quiz_submitted = st.form_submit_button(
            "Check Answer",
            use_container_width=True
        )

    # Check the selected answer after the form is submitted.
    if quiz_submitted:

        if selected_answer == "Syafiq and Nur Aisyah":
            st.success(
                "Correct! Clue 12 identifies Syafiq's couple as the "
                "Iskandar family, who like violet."
            )

        elif selected_answer is None:
            st.warning("Please select an answer first.")

        else:
            st.error(
                "That answer is not correct. Review Clue 12 and try again."
            )

    # Provide a hint without immediately revealing the answer.
    with st.expander("Show Hint"):
        st.write(
            "Look for the clue that mentions the Honda Civic and the colour violet."
        )


# ============================================================
# 11. ABOUT PROJECT PAGE
# ============================================================

elif selected_page == "About Project":

    st.subheader("About This Project")

    st.markdown(
        """
        <div class="info-card">
            <h4>Project Objective</h4>
            The objective is to represent the given logic puzzle in a Python
            application, organize the clues, connect related facts, and
            display the deductions clearly.
        </div>

        <div class="info-card">
            <h4>Programming Tools</h4>
            Python is used for the application logic. Streamlit is used to
            create the user interface, while Pandas is used to organize
            the result data into a table.
        </div>

        <div class="info-card">
            <h4>Data Storage</h4>
            The puzzle clues and deduction records are stored directly in
            the Python source code. Google Sheets and an external database
            are not required for this version.
        </div>

        <div class="info-card">
            <h4>Interactive Features</h4>
            The application includes page navigation, clue searching,
            a process button, a results table, CSV downloads, and a mini quiz.
        </div>

        <div class="info-card">
            <h4>Future Improvement</h4>
            The next improvement is to implement a complete constraint-based
            search algorithm, such as backtracking, after confirming the
            incomplete or ambiguous information in the original puzzle.
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# 12. APPLICATION FOOTER
# ============================================================

st.markdown("---")

st.caption(
    "Puzzle 3 Logic Puzzle Application | Discrete Structures Group Assignment"
)
