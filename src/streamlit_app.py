import streamlit as st
from PIL import Image
from infer import infer_image   # our custom inference function

def main():
    st.set_page_config(page_title="♻️ AI Waste Segregation", page_icon="♻️")
    st.title("♻️ AI Waste Segregation Bin")
    st.write("Upload or capture a waste image to classify it as **Plastic**, **Paper**, or **Organic**.")

    # File uploader
    uploaded_file = st.file_uploader("📂 Upload an image", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
            label = infer_image(image)
            st.success(f"✅ Detected Waste Type: **{label}**")
        except Exception as e:
            st.error(f"Error while processing uploaded image: {e}")

    st.markdown("---")
    st.subheader("📷 Capture from Camera")

    try:
        img_file = st.camera_input("Take a picture")
        if img_file:
            image = Image.open(img_file)
            st.image(image, caption="Captured Image", use_column_width=True)
            label = infer_image(image)
            st.success(f"✅ Detected Waste Type: **{label}**")
    except Exception as e:
        st.error(f"Error while capturing image: {e}")

if __name__ == "__main__":
    main()
