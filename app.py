import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="FodKer", layout="wide")

# Storage
if "foods" not in st.session_state:
    st.session_state.foods = []

# Sidebar navigation
st.sidebar.title("🍽 FodKer; Food Tracker")

st.sidebar.divider()

st.sidebar.write("Navigate through the app:")

page = st.sidebar.radio(
    "",
    ["Dashboard", "Add Food Entry", "Food Log", "Nutrition Progress", "Settings", "About"]
)

st.sidebar.divider()

st.sidebar.caption("Streamlit UI Project")

# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.title("🍎 FodKer: For Daily Food & Nutrition Tracker")

    st.image(
        "https://images.unsplash.com/photo-1498837167922-ddd27525d352",
        use_container_width=True
    )

    st.subheader("Track what you eat every day")

    st.write(
        "This app helps users monitor their daily food intake by logging meals "
        "and tracking calories throughout the day."
    )

    col1, col2 = st.columns(2)

    total_meals = len(st.session_state.foods)
    total_calories = sum([f["Calories"] for f in st.session_state.foods])

    col1.metric("Meals Logged", total_meals)
    col2.metric("Total Calories", total_calories)

    st.divider()

    st.info("Use the sidebar to add a new food entry.")

# ---------------- ADD FOOD ----------------
elif page == "Add Food Entry":

    st.title("🍽 Add Food Entry")

    food_name = st.text_input("Food Name")

    meal_type = st.selectbox(
        "Meal Type",
        ["Breakfast", "Lunch", "Dinner", "Snack"]
    )

    calories = st.number_input("Calories", min_value=0)

    protein = st.slider("Protein (grams)", 0, 100)

    mood = st.radio(
        "How satisfied are you after eating?",
        ["Very Full", "Satisfied", "Still Hungry"]
    )

    ingredients = st.multiselect(
        "Main Ingredients",
        ["Rice", "Chicken", "Beef", "Vegetables", "Egg", "Fish"]
    )

    notes = st.text_area("Notes about this meal")

    st.color_picker("Pick a food label color")

    if st.button("Save Food Entry"):

        food = {
            "Food": food_name,
            "Meal": meal_type,
            "Calories": calories,
            "Protein": protein,
            "Mood": mood,
            "Ingredients": ", ".join(ingredients),
            "Notes": notes,
            "Time": datetime.now()
        }

        st.session_state.foods.append(food)

        st.success("Food entry saved!")
        st.balloons()

# ---------------- FOOD LOG ----------------
elif page == "Food Log":

    st.title("📋 Food Log")

    if len(st.session_state.foods) == 0:

        st.warning("No food entries yet.")

    else:

        df = pd.DataFrame(st.session_state.foods)

        st.dataframe(df)

        meal_filter = st.selectbox(
            "Filter by Meal Type",
            df["Meal"].unique()
        )

        filtered = df[df["Meal"] == meal_filter]

        st.write("Filtered Meals")
        st.table(filtered)

# ---------------- NUTRITION PROGRESS ----------------
elif page == "Nutrition Progress":

    st.title("📊 Nutrition Progress")

    if len(st.session_state.foods) == 0:

        st.warning("No nutrition data available.")

    else:

        df = pd.DataFrame(st.session_state.foods)

        total_calories = df["Calories"].sum()

        goal = st.slider("Daily Calorie Goal", 1000, 4000, 2000)

        progress_value = min(total_calories / goal, 1.0)

        st.progress(progress_value)

        st.metric("Total Calories Consumed", total_calories)

        st.bar_chart(df["Calories"])

        with st.expander("Healthy Eating Tip"):
            st.write(
                "Try to balance your meals with protein, vegetables, and healthy carbohydrates."
            )

# ---------------- SETTINGS ----------------
elif page == "Settings":

    st.title("⚙️ Settings")

    theme = st.selectbox("Theme", ["Light", "Dark"])

    notifications = st.toggle("Enable Meal Reminders")

    reminder_time = st.time_input("Meal Reminder Time")

    st.toast("Settings updated!")

# ---------------- ABOUT ----------------
elif page == "About":

    st.title("ℹ️ About This App")

    st.header("What the App Does")

    st.write(
        "The FodKer is Food & Nutrition Tracker helps users monitor their daily food intake "
        "by logging meals, calories, and nutritional information."
    )

    st.header("Target Users")

    st.write(
        "This app is designed for students and individuals who want to track "
        "their daily eating habits and maintain a balanced diet."
    )

    st.header("Inputs Collected")

    st.write(
        "The app collects food name, meal type, calorie amount, protein intake, "
        "ingredients, and personal notes."
    )

    st.header("Outputs Displayed")

    st.write(
        "The app displays a log of saved meals, calorie summaries, nutrition "
        "progress bars, and charts showing calorie distribution."
    )

    st.info("FodKer App created by Keith using Streamlit.")
