from EasyOCR import pdf_to_images, extract_text_from_image
from LLM import summarize_and_extract, save_markdown

pdf_path = "image-based-pdf-sample.pdf"
images = pdf_to_images(pdf_path)

all_text = []


for page_number, image in enumerate(images, start=1):
    page_lines = extract_text_from_image(image)
    all_text.extend(page_lines)

final_text = "\n".join(all_text)

summary_md = summarize_and_extract(final_text)
save_markdown(summary_md, output_file="summary.md")
