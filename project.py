import pandas as pd
import streamlit as st
from pathlib import Path
from PIL import Image, ImageOps

st.set_page_config(page_title="My Data Quest", layout="wide")

# 1. THE QUESTION
st.markdown(
    "<h1 style='text-align:center; color:#1F6F78;'>"
    "Do the 'cuter' animals get adopted first?</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align:center; color:#667788; font-size:20px;'>"
    "By <span style='font-size:22px; font-weight:600;'>Fatma Almulla</span> "
    "12A · Dataset: Pet Shelter</p>",
    unsafe_allow_html=True,
)

image_folder = Path(__file__).resolve().parent
with Image.open(image_folder / "cutecat.jpeg") as image:
    cat_image = ImageOps.fit(image.convert("RGB"), (220, 220))
with Image.open(image_folder / "cutedog.jpeg") as image:
    dog_image = ImageOps.fit(image.convert("RGB"), (220, 220))
with Image.open(image_folder / "cuterabbit.jpeg") as image:
    rabbit_image = ImageOps.fit(image.convert("RGB"), (220, 220))

st.write("")

st.markdown(
    """
    <style>
    [data-testid="stImage"] {
        display: flex !important;
        justify-content: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

cat_col, dog_col, rabbit_col = st.columns(3, gap="medium")

with cat_col:
    st.image(cat_image, caption="Cute cat", width=220)

with dog_col:
    st.image(dog_image, caption="Cute dog", width=220)

with rabbit_col:
    st.image(rabbit_image, caption="Cute rabbit", width=220)

st.write("")
st.write("")

# 2. LOAD THE DATA
@st.cache_data
def load_data():
    return pd.read_csv("pet_shelter.csv")

df = load_data()
with st.expander("Peek at the raw data"):
    st.dataframe(df.head(20))
    st.write("Missing values:", df.isna().sum())

# 3. CLEAN IT
clean = df.copy()
clean['age_years']
clean["age_years"] = clean["age_years"].fillna(clean["age_years"].median())
for col in clean.select_dtypes(include="object").columns:
    clean[col] = clean[col].str.strip()
for col in clean.columns:
    if "date" in col.lower():
        clean[col] = pd.to_datetime(clean[col], errors="coerce")
clean = clean.drop_duplicates()

with st.expander("Peek at the cleaned data"):
    st.subheader("Cleaned data")
    st.dataframe(clean, use_container_width=True)

st.write("")
st.write("")

st.markdown(
    "<h2 style='text-align:center; color:#1F6F78; font-size:32px;'>"
    "What I cleaned</h2>",
    unsafe_allow_html=True,
)

st.write("")

st.markdown(
    """
    <ul style="
        color:#425466;
        font-size:22px;
        line-height:1.8;
        text-align:center;
        list-style-position:inside;
        padding-left:0;
    ">
        <li>Used fillna() to fill the missing age_years value for dog number 16 with the median.</li>
        <li>Used str.strip() to remove extra spaces from text.</li>
        <li>Used to_datetime() to convert date columns into the correct format.</li>
        <li>Used drop_duplicates() to remove duplicate records.</li>
    </ul>
    """,
    unsafe_allow_html=True,
)

st.write("")
st.write("")

# 4. CHARTS
st.markdown(
    "<h2 style='text-align:center; color:#1F6F78;'>"
    "What the data shows (The cuteness level of the animals)</h2>",
    unsafe_allow_html=True,
)
col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.subheader("Bar chart: adoption by species")
    adopted_by_species = (
        clean.loc[clean["outcome"] == "Adopted"]
        .groupby("species")
        .size()
        .sort_values(ascending=False)
    )
    st.bar_chart(adopted_by_species)
    st.write(
        "Dogs are adopted the most, followed by cats, showing that the 'cuter' animals are adopted first."
    )

with col2:
    st.subheader("Scatter chart: adoption by age")

    adopted_by_age = clean.loc[clean["outcome"] == "Adopted"].copy()
    adopted_by_age["age_group"] = adopted_by_age["age_years"].round().astype(int)

    adopted_by_age = (
        adopted_by_age.groupby("age_group")
        .size()
        .reset_index(name="adoptions")
    )

    st.scatter_chart(adopted_by_age, x="age_group", y="adoptions")
    st.caption("Most people view young pets as cuter, so they are adopted first. The scatter chart shows that pets aged 0-2 years are adopted the most.")



with col3:
    st.subheader("Area chart: adoption by color")

    adopted_by_color = (
        clean.loc[clean["outcome"] == "Adopted"]
        .assign(color=lambda pets: pets["color"].str.title())
        .groupby("color")
        .size()
        .reset_index(name="adoptions")
    )

    st.area_chart(adopted_by_color, x="color", y="adoptions")
    st.write("Most people view black pets as cuter, so they are adopted the most.")

st.write("")
st.write("")

st.subheader("Map: pet shelter location")
shelter_location = pd.DataFrame(
    {"lat": [29.310624955068903], "lon": [47.94253659718888]}
)
st.map(shelter_location, zoom=12)
st.write("Go to this pet shelter to adopt a cute AND a not conventionally attractive pet!")

st.write("")
st.write("")

# 5. THE ANSWER
st.markdown(
    "<h2 style='text-align:center; color:#1F6F78; font-size:34px;'>"
    "The Answer</h2>",
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style="
        text-align:center;
        color:#245C45;
        background:#EAF5EF;
        padding:18px;
        border-radius:10px;
        font-size:22px;
        line-height:1.6;
    ">
        Unfortunately, the 'cuter' animals do get adopted first. The charts suggest
        that among 701 total adoptions, dogs and younger pets (ages 0–2) were
        adopted most often.
    </div>
    """,
    unsafe_allow_html=True,
)