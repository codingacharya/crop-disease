import streamlit as st
import pandas as pd
from PIL import Image
import os

# -------------------------
# Page Config (must be first Streamlit command)
# -------------------------
st.set_page_config(page_title="Crop Disease & Pesticide Suggestion", layout="wide")

# -------------------------
# Load Sample Data
# -------------------------
def load_sample_data():
    data = {
        "image_path": [
            "images/tomato_early_blight_01.jpg",
            "images/tomato_late_blight_02.jpg",
            "images/potato_early_blight_03.jpg",
            "images/apple_scab_04.jpg",
            "images/grapes_powdery_mildew_05.jpg",
        ],
        "crop": ["Tomato", "Tomato", "Potato", "Apple", "Grapes"],
        "disease": ["Early Blight", "Late Blight", "Early Blight", "Apple Scab", "Powdery Mildew"],
        "suggested_pesticide": [
            "Chlorothalonil | Mancozeb",
            "Metalaxyl | Copper Oxychloride",
            "Azoxystrobin | Difenoconazole",
            "Captan | Mancozeb",
            "Sulfur | Myclobutanil",
        ],
    }
    return pd.DataFrame(data)

# -------------------------
# Sidebar: File Uploader
# -------------------------
st.sidebar.header("📂 Upload Dataset")
uploaded_file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("✅ Custom dataset loaded!")
else:
    df = load_sample_data()
    st.sidebar.info("ℹ️ Using sample dataset")

# -------------------------
# App Title
# -------------------------
st.title("🌱 Crop Disease Detection & Suggested Pesticides")

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.header("🔍 Filter Options")
crop_filter = st.sidebar.selectbox("Select Crop", options=["All"] + sorted(df["crop"].unique().tolist()))
disease_filter = st.sidebar.selectbox("Select Disease", options=["All"] + sorted(df["disease"].unique().tolist()))

# Apply Filters
filtered_df = df.copy()
if crop_filter != "All":
    filtered_df = filtered_df[filtered_df["crop"] == crop_filter]
if disease_filter != "All":
    filtered_df = filtered_df[filtered_df["disease"] == disease_filter]

# -------------------------
# Display Data
# -------------------------
st.subheader("📊 Disease & Pesticide Dataset")
st.dataframe(filtered_df[["crop", "disease", "suggested_pesticide"]], use_container_width=True)

# -------------------------
# Show Images with Info
# -------------------------
st.subheader("🖼️ Images with Disease & Treatment Suggestions")

for idx, row in filtered_df.iterrows():
    col1, col2 = st.columns([1, 2])
    with col1:
        if os.path.exists(row["image_path"]):
            img = Image.open(row["image_path"])
            st.image(img, caption=f"{row['crop']} - {row['disease']}", use_container_width=True)
        else:
            st.warning(f"Image not found: {row['image_path']}")
    with col2:
        st.markdown(f"**🌿 Crop:** {row['crop']}")
        st.markdown(f"**🦠 Disease:** {row['disease']}")
        st.markdown(f"**💊 Suggested Pesticides:** {row['suggested_pesticide']}")
    st.markdown("---")
