import streamlit as st
from PIL import Image
from api_client import predict_image

# Page settings
st.set_page_config(
    page_title="Fish Species Identifier",
    page_icon="🐟",
    layout="centered"
)

st.title("🐟 Fish Species Identification")
st.write("Upload a fish image to predict the species.")

# Upload image
uploaded_file = st.file_uploader(
    "Choose a fish image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Show preview
    image = Image.open(uploaded_file)
    st.image(image, width="stretch")


    # Predict button
    if st.button("Predict Species"):

        with st.spinner("Predicting..."):

            result = predict_image(uploaded_file)

            if "error" in result:
                st.error(result["error"])
            else:
                st.success("Prediction Complete ✅")

                st.subheader("Result:")
                st.write(f"**Species:** {result['species']}")
                st.write(f"**Confidence:** {result['confidence']*100:.2f}%")
