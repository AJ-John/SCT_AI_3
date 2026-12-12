
import base64
import json
import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from pydantic import ValidationError

from schemas import DocumentData

load_dotenv()

st.set_page_config(
    page_title="DocMind AI",
    page_icon="📄",
    layout="centered"
)

st.title("DocMind AI")
st.caption("AI-powered document extraction and validation")

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_VISION_MODEL", "").strip()

uploaded = st.file_uploader(
    "Upload invoice, receipt, handwritten note or diagram",
    type=["png", "jpg", "jpeg", "webp"]
)

PROMPT = """
Analyze the uploaded document and return ONLY valid JSON.

Use exactly these field names:

{
  "document_type": "invoice",
  "document_date": null,
  "currency": null,
  "vendor_or_source": null,
  "document_number": null,
  "line_items": [
    {
      "description": "item name",
      "quantity": null,
      "unit_price": null,
      "total": null
    }
  ],
  "total": null,
  "notes": [],
  "confidence": 0.0,
  "needs_review": false,
  "review_reason": null
}

Rules:
1. Extract only visible information. Never guess.
2. For invoices and receipts, use line_items.
3. Every line item MUST use description, quantity,
   unit_price and total. Never use item_name or total_price.
4. For handwritten notes, put handwritten text only in notes.
   Keep line_items empty.
5. For diagrams, describe labels and relationships in notes.
6. Use YYYY-MM-DD for dates.
7. Use three-letter ISO currency codes.
8. Confidence must be between 0 and 1.
9. If content is unclear or unreadable, set needs_review
   to true and explain why.
10. Return all fields, using null or empty lists when absent.
"""

if uploaded and st.button("Extract Information", type="primary"):

    if not api_key or not model:
        st.error("Add GROQ_API_KEY and GROQ_VISION_MODEL to your .env file.")
        st.stop()

    try:
        client = Groq(api_key=api_key)

        encoded = base64.b64encode(
            uploaded.getvalue()
        ).decode("utf-8")

        mime = uploaded.type or "image/jpeg"

        with st.spinner("Analyzing document..."):

            response = client.chat.completions.create(
                model=model,
                temperature=0,
                response_format={"type": "json_object"},
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": PROMPT},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:{mime};base64,{encoded}"
                                }
                            }
                        ]
                    }
                ]
            )

        raw = response.choices[0].message.content
        parsed = json.loads(raw)

        # Normalize alternative AI field names
        for item in parsed.get("line_items", []):
            if "item_name" in item:
                item["description"] = item.pop("item_name")

            if "total_price" in item:
                item["total"] = item.pop("total_price")

        # Check required line-item fields
        for item in parsed.get("line_items", []):
            if "description" not in item:
                item["description"] = "Unknown item"

        # Check invoice and receipt totals
        if parsed.get("document_type") in ["invoice", "receipt"]:

            items = parsed.get("line_items", [])
            document_total = parsed.get("total")

            if items and document_total is not None:

                calculated_total = sum(
                    float(item.get("total") or 0)
                    for item in items
                )

                if abs(calculated_total - float(document_total)) > 0.01:

                    parsed["needs_review"] = True

                    parsed["review_reason"] = (
                        f"Line items total {calculated_total:.2f} "
                        f"does not match document total "
                        f"{float(document_total):.2f}."
                    )

        # Check low confidence
        if float(parsed.get("confidence", 0)) < 0.70:

            parsed["needs_review"] = True

            if not parsed.get("review_reason"):
                parsed["review_reason"] = (
                    "Low confidence. Please verify the extracted information."
                )

        # Validate using Pydantic
        validated = DocumentData.model_validate(parsed)

        st.success("Document extraction completed.")

        if validated.needs_review:
            st.warning("Manual review required.")
            st.write(validated.review_reason)
        else:
            st.success("No validation issues detected.")

        st.subheader("Extracted Information")

        st.json(validated.model_dump(mode="json"))

        output = validated.model_dump_json(indent=2)

        st.download_button(
            "Download JSON",
            data=output,
            file_name="docmind_extraction.json",
            mime="application/json"
        )

    except (json.JSONDecodeError, ValidationError) as exc:
        st.error("Extraction or schema validation failed.")
        st.code(str(exc))

    except Exception as exc:
        st.error(f"Extraction failed: {exc}")

st.divider()
st.caption("DocMind AI | SkillCraft AI Engineering | Task 03")
