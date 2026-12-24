import streamlit as st
import pandas as pd

# ============================================================
# PUZZLE 3 - INTERACTIVE LOGIC PUZZLE
# ============================================================


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Puzzle 3 | Logic Puzzle",
    page_icon="🧩",
    layout="centered"
)


# ============================================================
# 2. PUZZLE DATA
# ============================================================

CLUES = [
    "Nur Aisyah Iskandar and her husband are Shop Assistants.",
    "Hikayat Hang Tuah was brought by the Proton Saga couple who like red.",
    "Amir and his wife, Siti Hajar, are the Abdullah family. They are Traders, like brown, and borrowed Sulalatus Salatin.",
    "Haziq Hamzah and his wife, Maryam, like white and borrowed Hikayat Hang Tuah.",
    "Farah Yusof and her husband are Heritage Curators. They drive a Perodua Kancil and like green.",
    "Zulaikha and her husband, Ibrahim, are the Rahman family. They drive a Proton Wira, like blue, and borrowed Sejarah Melayu.",
    "Danish and his wife, Mariam, are the Karim family. They like pink, drive a Perodua Myvi, and brought Sejarah Melayu.",
    "Hanan and her husband, Yusuf, are the Salleh family. They are Doctors and borrowed Hikayat Raja-Raja Pasai.",
    "Bustan al-Salatin was brought by the Proton Wira couple.",
    "The Karim couple are Ticket Collectors.",
    "The Salleh couple brought Hikayat Hang Tuah.",
    "Syafiq and his wife are the Iskandar family. They drive a Honda Civic and like violet.",
    "The Teachers borrowed Tuhfat al-Nafis.",
    "The Agriculturalists drive a Nissan Sunny.",
    "Tajus Salatin was brought by the Toyota Corolla couple.",
    "The Yusof couple brought Hikayat Amir Hamzah.",
    "The Honda Civic couple brought Tuhfat al-Nafis and borrowed Hikayat Amir Hamzah.",
    "Sulalatus Salatin was brought by the Proton Iswara couple.",
    "Imran and his wife are the Osman family. They are Teachers and like yellow.",
    "The Karim couple borrowed the book brought by the Rahman couple.",
    "The Abdullah couple drive a Toyota Corolla.",
    "Hikayat Raja-Raja Pasai was brought by the Nissan Sunny couple.",
    "The Proton Saga couple are the Salleh family."
]

FAMILIES = [
    "Iskandar", "Abdullah", "Rahman", "Karim",
    "Yusof", "Salleh", "Osman", "Haziq Hamzah"
]

COUPLES = {
    "Iskandar": "Syafiq & wife (Nur Aisyah is named in Clue 1)",
    "Abdullah": "Amir & Siti Hajar",
    "Rahman": "Ibrahim & Zulaikha",
    "Karim": "Danish & Mariam",
    "Yusof": "Farah & husband",
    "Salleh": "Yusuf & Hanan",
    "Osman": "Imran & wife",
    "Haziq Hamzah": "Haziq Hamzah & Maryam"
}

OCCUPATIONS = [
    "Shop Assistants", "Traders", "Heritage Curators", "Doctors",
    "Ticket Collectors", "Teachers", "Agriculturalists",
    "Not stated in the supplied clues"
]

VEHICLES = [
    "Proton Saga", "Toyota Corolla", "Proton Wira", "Perodua Myvi",
    "Perodua Kancil", "Honda Civic", "Proton Iswara", "Nissan Sunny"
]

COLOURS = [
    "Red", "Brown", "White", "Green",
    "Blue", "Pink", "Violet", "Yellow"
]

BOOKS = [
    "Hikayat Hang Tuah", "Sulalatus Salatin", "Sejarah Melayu",
    "Bustan al-Salatin", "Tajus Salatin", "Hikayat Amir Hamzah",
    "Tuhfat al-Nafis", "Hikayat Raja-Raja Pasai"
]

CATEGORIES = {
    "Occupation": OCCUPATIONS,
    "Vehicle": VEHICLES,
    "Favourite Colour": COLOURS,
    "Book Brought": BOOKS,
    "Book Borrowed": BOOKS
}

# Directly stated facts and facts obtained by combining clues.
# Each item is: family, category, expected answer, clue numbers.
KNOWN_FACTS = [
    ("Iskandar", "Occupation", "Shop Assistants", "1"),
    ("Iskandar", "Vehicle", "Honda Civic", "12"),
    ("Iskandar", "Favourite Colour", "Violet", "12"),
    ("Iskandar", "Book Brought", "Tuhfat al-Nafis", "17"),
    ("Iskandar", "Book Borrowed", "Hikayat Amir Hamzah", "17"),

    ("Abdullah", "Occupation", "Traders", "3"),
    ("Abdullah", "Vehicle", "Toyota Corolla", "21"),
    ("Abdullah", "Favourite Colour", "Brown", "3"),
    ("Abdullah", "Book Borrowed", "Sulalatus Salatin", "3"),

    ("Rahman", "Vehicle", "Proton Wira", "6"),
    ("Rahman", "Favourite Colour", "Blue", "6"),
    ("Rahman", "Book Brought", "Bustan al-Salatin", "9"),
    ("Rahman", "Book Borrowed", "Sejarah Melayu", "6"),

    ("Karim", "Occupation", "Ticket Collectors", "10"),
    ("Karim", "Vehicle", "Perodua Myvi", "7"),
    ("Karim", "Favourite Colour", "Pink", "7"),
    ("Karim", "Book Brought", "Sejarah Melayu", "7"),
    ("Karim", "Book Borrowed", "Bustan al-Salatin", "20"),

    ("Yusof", "Occupation", "Heritage Curators", "5"),
    ("Yusof", "Vehicle", "Perodua Kancil", "5"),
    ("Yusof", "Favourite Colour", "Green", "5"),
    ("Yusof", "Book Brought", "Hikayat Amir Hamzah", "16"),

    ("Salleh", "Occupation", "Doctors", "8"),
    ("Salleh", "Vehicle", "Proton Saga", "23"),
    ("Salleh", "Favourite Colour", "Red", "2"),
    ("Salleh", "Book Brought", "Hikayat Hang Tuah", "11"),
    ("Salleh", "Book Borrowed", "Hikayat Raja-Raja Pasai", "8"),

    ("Osman", "Occupation", "Teachers", "19"),
    ("Osman", "Favourite Colour", "Yellow", "19"),
    ("Osman", "Book Borrowed", "Tuhfat al-Nafis", "13"),

    ("Haziq Hamzah", "Favourite Colour", "White", "4"),
    ("Haziq Hamzah", "Book Borrowed", "Hikayat Hang Tuah", "4")
]


# ============================================================
# 3. SIMPLE GREEN AND BLUE DESIGN
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background: #F5F8FA;
    }

    .block-container {
        max-width: 900px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: #183B56;
    }

    .hero {
        background: linear-gradient(120deg, #176B55, #2679B8);
        color: white;
        padding: 25px;
        border-radius: 18px;
        margin-bottom: 20px;
    }

    .hero h1, .hero p {
        color: white !important;
    }

    .soft-card {
        background: white;
        border: 1px solid #DCE7ED;
        border-radius: 14px;
        padding: 16px;
        margin-bottom: 12px;
    }

    .small-note {
        color: #617587;
        font-size: 13px;
    }

    div.stButton > button {
        border-radius: 10px;
        min-height: 42px;
        font-weight: 600;
    }

    div.stButton > button[kind="primary"] {
        background: #176B55;
        border: 1px solid #176B55;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 4. SESSION STATE
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "answers" not in st.session_state:
    st.session_state.answers = {
        family: {category: "Not selected" for category in CATEGORIES}
        for family in FAMILIES
    }

if "checked" not in st.session_state:
    st.session_state.checked = False

if "hint_open" not in st.session_state:
    st.session_state.hint_open = False


def go_to(page_name):
    """Change the current application page."""
    st.session_state.page = page_name


def reset_puzzle():
    """Clear all user selections and checking results."""
    st.session_state.answers = {
        family: {category: "Not selected" for category in CATEGORIES}
        for family in FAMILIES
    }
    st.session_state.checked = False
    st.session_state.hint_open = False


def get_selected_count():
    """Count all fields that the user has completed."""
    total = 0
    for family in FAMILIES:
        for category in CATEGORIES:
            if st.session_state.answers[family][category] != "Not selected":
                total += 1
    return total


def check_known_facts():
    """Compare user selections with facts explicitly supported by clues."""
    correct = []
    incorrect = []
    unanswered = []

    for family, category, expected, clue_number in KNOWN_FACTS:
        selected = st.session_state.answers[family][category]

        item = {
            "Family": family,
            "Category": category,
            "Your Answer": selected,
            "Expected Answer": expected,
            "Clue": clue_number
        }

        if selected == "Not selected":
            unanswered.append(item)
        elif selected == expected:
            correct.append(item)
        else:
            incorrect.append(item)

    return correct, incorrect, unanswered


# ============================================================
# 5. APP HEADER AND NAVIGATION
# ============================================================

st.markdown(
    """
    <div class="hero">
        <p style="font-size:12px; letter-spacing:2px; margin-bottom:5px;">
            DISCRETE STRUCTURES
        </p>
        <h1 style="margin:0;">Puzzle 3</h1>
        <p style="margin-top:8px;">
            Malaysian and Islamic Civilization Heritage Exhibition
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

nav1, nav2, nav3, nav4 = st.columns(4)

with nav1:
    if st.button("Home", use_container_width=True):
        go_to("Home")

with nav2:
    if st.button("Clues", use_container_width=True):
        go_to("Clues")

with nav3:
    if st.button("Solve", use_container_width=True):
        go_to("Solve")

with nav4:
    if st.button("Results", use_container_width=True):
        go_to("Results")

st.divider()


# ============================================================
# 6. HOME PAGE
# ============================================================

if st.session_state.page == "Home":

    st.title("Solve the Mystery")
    st.write(
        "Eight couples exchanged books at a heritage exhibition. "
        "Use the 23 clues to identify their details and discover "
        "which couple likes Violet."
    )

    completed = get_selected_count()
    total_fields = len(FAMILIES) * len(CATEGORIES)

    st.markdown(
        f"""
        <div class="soft-card">
            <h3 style="margin-top:0;">Your Puzzle Progress</h3>
            <p style="margin-bottom:5px;">{completed} of {total_fields} fields completed</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.progress(completed / total_fields)

    st.subheader("How to play")
    st.write("1. Read all 23 clues.")
    st.write("2. Open the Solve page.")
    st.write("3. Select the details for each couple.")
    st.write("4. Click Check Answers to review your selections.")
    st.write("5. Visit Results to see the confirmed Violet answer.")

    if st.button("Start Solving", type="primary", use_container_width=True):
        go_to("Clues")
        st.rerun()

    st.info(
        "Tip: You do not need to fill every field at once. "
        "You can return to your answers and continue later."
    )


# ============================================================
# 7. CLUES PAGE
# ============================================================

elif st.session_state.page == "Clues":

    st.title("Puzzle Clues")
    st.write("Read the clues carefully before entering your answers.")

    search_text = st.text_input(
        "Search clues",
        placeholder="Search a name, vehicle, colour or book..."
    )

    for number, clue in enumerate(CLUES, start=1):
        if search_text.lower() in clue.lower():
            with st.expander(f"Clue {number}"):
                st.write(clue)

    st.divider()

    if st.button("Go to Solve Puzzle", type="primary", use_container_width=True):
        go_to("Solve")
        st.rerun()


# ============================================================
# 8. SOLVE PAGE
# ============================================================

elif st.session_state.page == "Solve":

    st.title("Solve Puzzle")
    st.write(
        "Select the details you think belong to each couple. "
        "You can change your selections at any time."
    )

    selected_count = get_selected_count()
    total_fields = len(FAMILIES) * len(CATEGORIES)

    st.caption(f"Progress: {selected_count} / {total_fields} selections")
    st.progress(selected_count / total_fields)

    for family in FAMILIES:
        with st.expander(
            f"{family} Family — {COUPLES[family]}",
            expanded=(family == "Iskandar")
        ):
            for category, options in CATEGORIES.items():

                current_value = st.session_state.answers[family][category]

                choice_list = ["Not selected"] + options

                # Keep the saved selection available in the dropdown.
                if current_value not in choice_list:
                    choice_list.append(current_value)

                selected_value = st.selectbox(
                    category,
                    options=choice_list,
                    index=choice_list.index(current_value),
                    key=f"{family}_{category}"
                )

                st.session_state.answers[family][category] = selected_value

    st.divider()

    left, right = st.columns(2)

    with left:
        if st.button("Check Answers", type="primary", use_container_width=True):
            st.session_state.checked = True
            go_to("Results")
            st.rerun()

    with right:
        if st.button("Reset Puzzle", use_container_width=True):
            reset_puzzle()
            st.rerun()

    with st.expander("Need a hint?"):
        st.write(
            "Start with the clues that directly connect a family name "
            "to a colour or vehicle. For example, Clue 12 identifies "
            "the Iskandar family, Honda Civic and Violet."
        )


# ============================================================
# 9. RESULTS PAGE
# ============================================================

elif st.session_state.page == "Results":

    st.title("Your Results")

    correct, incorrect, unanswered = check_known_facts()

    total_known = len(KNOWN_FACTS)
    checked_count = len(correct) + len(incorrect)

    if not st.session_state.checked:
        st.info(
            "Your selections have not been checked yet. "
            "Go to Solve and click Check Answers."
        )

        if st.button("Go to Solve", type="primary", use_container_width=True):
            go_to("Solve")
            st.rerun()

    else:
        score = len(correct)

        col1, col2, col3 = st.columns(3)
        col1.metric("Correct", len(correct))
        col2.metric("Incorrect", len(incorrect))
        col3.metric("Not Answered", len(unanswered))

        st.progress(score / total_known)

        if incorrect:
            st.subheader("Review These Answers")
            st.warning("Some selections do not match the supplied clues.")

            incorrect_df = pd.DataFrame(incorrect)
            st.dataframe(incorrect_df, use_container_width=True, hide_index=True)

        if unanswered:
            st.subheader("Fields Still to Check")
            unanswered_df = pd.DataFrame(unanswered)
            st.dataframe(unanswered_df, use_container_width=True, hide_index=True)

        if correct:
            st.subheader("Correct Selections")
            correct_df = pd.DataFrame(correct)
            st.dataframe(correct_df, use_container_width=True, hide_index=True)

        st.divider()
        st.subheader("Who likes Violet?")

        st.success(
            "The Iskandar family — Syafiq and his wife — likes Violet "
            "and drives a Honda Civic. (Clue 12)"
        )

        st.caption(
            "Clue 1 names Nur Aisyah Iskandar as the wife of an Iskandar "
            "Shop Assistant couple. The supplied wording does not explicitly "
            "state that Syafiq is her husband, so confirm this identity link "
            "with the lecturer if required."
        )

        st.subheader("Important Puzzle Note")
        st.info(
            "The question refers to eight different occupations, but only "
            "seven occupation names are supplied in the 23 clues. The app "
            "checks facts that are explicitly stated or directly connected "
            "by the clues. It does not invent the missing occupation or "
            "pretend that every remaining field has been uniquely determined."
        )

        csv_data = pd.DataFrame(correct + incorrect + unanswered).to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "Download Answer Check (CSV)",
            data=csv_data,
            file_name="Puzzle3_Answer_Check.csv",
            mime="text/csv",
            use_container_width=True
        )

        if st.button("Try Again", use_container_width=True):
            go_to("Solve")
            st.rerun()


# ============================================================
# 10. FOOTER
# ============================================================

st.divider()
st.caption("Puzzle 3 | Interactive Logic Puzzle | Discrete Structures")

