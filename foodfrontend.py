import streamlit as st
import pandas as pd
import pickle
import os

# --- Set project folder explicitly ---
BASE_DIR = r"C:\Users\gowda\PycharmProjects\Food"

MODEL_PATH = os.path.join(BASE_DIR, "models", "model.pkl")
COLUMNS_PATH = os.path.join(BASE_DIR, "models", "model_columns.pkl")

# --- Page setup ---
st.set_page_config(page_title="Food Waste Prediction", layout="centered")
st.title("Food Waste Prediction")

# --- Check model existence ---
if not os.path.exists(MODEL_PATH) or not os.path.exists(COLUMNS_PATH):
    st.error("Model not found. Please run 'train_classifier.py' first.")
    st.stop()

# --- Load model ---
model = pickle.load(open(MODEL_PATH, "rb"))
model_columns = pickle.load(open(COLUMNS_PATH, "rb"))

# --- Load data ---
@st.cache_data
def load_data():
    fulfilment = pd.read_csv(os.path.join(BASE_DIR, "fulfilment_center_info.csv"))
    meal = pd.read_csv(os.path.join(BASE_DIR, "meal_info.csv"))
    train = pd.read_csv(os.path.join(BASE_DIR, "train.csv"))
    data = train.merge(fulfilment, on="center_id", how="left")
    data = data.merge(meal, on="meal_id", how="left")
    return data

data = load_data()
all_ids = data["id"].tolist()

# --- Dropdown first ---
selected_id = st.selectbox("Select Order ID from dropdown:", all_ids)

# --- Manual input second ---
manual_id = st.text_input("Or type an Order ID manually:", "")
if manual_id:
    try:
        manual_id = int(manual_id)
        if manual_id in all_ids:
            selected_id = manual_id  # manual ID overrides dropdown
        else:
            st.warning("Order ID not found in dataset.")
    except ValueError:
        st.warning("Please enter a valid numeric Order ID.")

# --- Extract record ---
record = data[data["id"] == selected_id].iloc[0]

# --- Display selected record details ---
st.write("### Selected Record Details:")
st.dataframe(pd.DataFrame(record).T)

# --- Display type of food ---
st.write("### Food Type for this Order:")
st.write(f"Category: {record['category']}")
st.write(f"Cuisine: {record['cuisine']}")

# --- Preprocess record ---
def preprocess(record):
    record_df = pd.DataFrame([record])
    record_df.drop(["id", "num_orders"], axis=1, inplace=True, errors="ignore")
    record_df = pd.get_dummies(record_df, columns=["category", "cuisine", "center_type"], drop_first=True)
    for col in model_columns:
        if col not in record_df.columns:
            record_df[col] = 0
    record_df = record_df[model_columns]
    return record_df

X_input = preprocess(record)

# --- Prediction ---
if st.button("Predict"):
    prediction = model.predict(X_input)[0]

    if prediction == 1:
        st.error("Food waste likely")
    else:
        st.success("No food waste expected")




















