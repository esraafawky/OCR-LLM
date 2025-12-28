import streamlit as st
from EasyOCR import pdf_to_images, extract_text_from_image
from LLM import summarize_and_extract, save_markdown
import tempfile

st.title("Image-based PDF Summarizer")

# 1️- File uploader
uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    # 2️- Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_pdf:
        temp_pdf.write(uploaded_file.read())
        temp_pdf_path = temp_pdf.name

    # 3️- OCR and organize text
    images = pdf_to_images(temp_pdf_path)
    
    all_text = []

    for page_number, image in enumerate(images, start=1):
        page_lines = extract_text_from_image(image)
        all_text.extend(page_lines)

    final_text = "\n".join(all_text)
    

    # 4️- Send to Gemini LLM for summary + Markdown
    summary_md = summarize_and_extract(final_text)

    # 5️- Markdown Preview in expandable section
    with st.expander("Preview Markdown Summary"):
      st.markdown(summary_md, unsafe_allow_html=True)

    # 6️- Save Markdown file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".md") as temp_md:
        save_markdown(summary_md, output_file=temp_md.name)
        md_file_path = temp_md.name

    st.success("Markdown file is ready!")

    # 7- Provide download button
    with open(md_file_path, "rb") as f:
        st.download_button(
            label="Download Markdown",
            data=f,
            file_name="summary.md",
            mime="text/markdown"
        )
                     