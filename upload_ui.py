import streamlit as st
from PIL import Image
import pandas as pd

from utils.validators import validate_uploaded_file
from ocr.image_preprocessing import preprocess_image
from ocr.pdf_processor import pdf_bytes_to_images
from ocr.ocr_engine import extract_text
from ocr.text_parser import extract_items
from database.queries import insert_receipt, insert_items

# AI FIELD EXTRACTION
from ai.field_extractor import extract_receipt_fields_ai


def render_upload_ui():

    # ---------------- SESSION STATE ----------------
    if "ocr_done" not in st.session_state:
        st.session_state.ocr_done = False

    if "items" not in st.session_state:
        st.session_state.items = []

    # ---------------- HEADER ----------------
    st.header("📤 Upload & Digitize Receipt")
    st.caption("Extract structured data from receipts using OCR + AI")

    # ---------------- FILE UPLOAD ----------------
    uploaded_file = st.file_uploader(
        "Upload Receipt (PNG / JPG / PDF)",
        type=["png", "jpg", "jpeg", "pdf"]
    )

    if uploaded_file is None:
        return

    validate_uploaded_file(uploaded_file)

    file_bytes = uploaded_file.getvalue()
    ext = uploaded_file.name.split(".")[-1].lower()

    # ---------------- IMAGE PREVIEW ----------------
    if ext == "pdf":
        images = pdf_bytes_to_images(file_bytes)
        original_image = images[0]
    else:
        original_image = Image.open(uploaded_file)

    processed_image = preprocess_image(original_image)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Original")
        st.image(original_image, use_container_width=True)
    with col2:
        st.subheader("Processed")
        st.image(processed_image, use_container_width=True)

    receipt_date = st.date_input("Receipt Date")

    # ---------------- PROCESS BUTTON ----------------
    if st.button("🚀 Process & Save"):
        with st.spinner("Running OCR and AI extraction..."):

            # OCR
            text = extract_text(uploaded_file)

            # -------- AI FIELD EXTRACTION --------
            try:
                ai_fields = extract_receipt_fields_ai(text)
                merchant = ai_fields.get("merchant")
                total = ai_fields.get("total_amount")
            except Exception:
                merchant = None
                total = None
                st.warning("AI extraction unavailable. Please enter Gemini API key.")

            # -------- ITEM EXTRACTION --------
            raw_items = extract_items(text)

            # -------- NORMALIZE ITEMS (CRITICAL FIX) --------
            items = []

            if isinstance(raw_items, list):
                items = [i for i in raw_items if isinstance(i, dict)]

            elif isinstance(raw_items, dict):
                items = [raw_items]

            # Save to session
            st.session_state.items = items

            # -------- SAVE TO DATABASE --------
            receipt_id = insert_receipt(
                merchant=merchant or "Unknown",
                date=str(receipt_date),
                total=float(total) if total else 0.0
            )

            if items:
                insert_items(receipt_id, items)

            # -------- SESSION STATE --------
            st.session_state.ocr_text = text
            st.session_state.merchant = merchant
            st.session_state.total = total
            st.session_state.receipt_date = receipt_date
            st.session_state.ocr_done = True

    # ---------------- OUTPUT (SAFE) ----------------
    if st.session_state.ocr_done:

        st.subheader("📜 Extracted OCR Text")
        st.text_area(
            "OCR Output",
            st.session_state.ocr_text,
            height=200
        )

        st.subheader("📋 Receipt Summary")
        summary_df = pd.DataFrame([{
            "Merchant": st.session_state.merchant,
            "Date": st.session_state.receipt_date,
            "Total Amount": st.session_state.total
        }])
        st.table(summary_df)

        st.subheader("🧾 Item-wise Breakdown")

        if (
            isinstance(st.session_state.items, list)
            and len(st.session_state.items) > 0
            and isinstance(st.session_state.items[0], dict)
        ):
            items_df = pd.DataFrame(st.session_state.items)
            st.dataframe(items_df, use_container_width=True)
        else:
            st.info("No valid item-level data detected in this receipt.")
