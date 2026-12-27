import os
import cv2
import fitz
import easyocr
import torch

# ------------------------------------
# GPU Information
# ------------------------------------
print("=" * 60)

if torch.cuda.is_available():
    print("✅ CUDA Available")
    print("GPU:", torch.cuda.get_device_name(0))
else:
    print("⚠ CUDA NOT Available - Using CPU")

print("=" * 60)

# ------------------------------------
# Cache OCR Readers
# ------------------------------------
READERS = {}


def get_reader(language):
    """Return EasyOCR reader for selected language."""

    if language not in READERS:
        READERS[language] = easyocr.Reader(
            [language],
            gpu=torch.cuda.is_available(),
            download_enabled=True
        )

    return READERS[language]


def process_results(results):
    """Convert EasyOCR output into rows."""

    rows = []

    for _, text, confidence in results:
        rows.append({
            "text": text,
            "confidence": round(confidence * 100, 2)
        })

    return rows


def create_summary(rows):
    """Generate OCR summary."""

    if not rows:
        return {
            "total_words": 0,
            "average_confidence": 0,
            "highest_confidence": 0,
            "lowest_confidence": 0
        }

    confidences = [row["confidence"] for row in rows]

    return {
        "total_words": len(rows),
        "average_confidence": round(sum(confidences) / len(confidences), 2),
        "highest_confidence": max(confidences),
        "lowest_confidence": min(confidences)
    }


def extract_text(file_path, language="en"):

    reader = get_reader(language)

    rows = []

    if file_path.lower().endswith(".pdf"):

        pdf = fitz.open(file_path)

        for page_num in range(len(pdf)):

            page = pdf.load_page(page_num)

            pix = page.get_pixmap(matrix=fitz.Matrix(4, 4))

            temp_image = os.path.join(
                "Uploads",
                f"temp_page_{page_num}.png"
            )

            pix.save(temp_image)

            results = reader.readtext(temp_image)

            rows.extend(process_results(results))

            if os.path.exists(temp_image):
                os.remove(temp_image)

        pdf.close()

    else:

        results = reader.readtext(file_path)

        rows = process_results(results)

    return rows, create_summary(rows)


def draw_boxes(file_path, language="en"):

    reader = get_reader(language)

    if file_path.lower().endswith(".pdf"):

        pdf = fitz.open(file_path)

        page = pdf.load_page(0)

        pix = page.get_pixmap(matrix=fitz.Matrix(4, 4))

        temp_image = os.path.join(
            "Uploads",
            "temp_box_page.png"
        )

        pix.save(temp_image)

        image = cv2.imread(temp_image)

        results = reader.readtext(temp_image)

    else:

        image = cv2.imread(file_path)

        results = reader.readtext(file_path)

    for box, _, _ in results:

        top_left = tuple(map(int, box[0]))

        bottom_right = tuple(map(int, box[2]))

        cv2.rectangle(
            image,
            top_left,
            bottom_right,
            (0, 255, 0),
            2
        )

    os.makedirs("static", exist_ok=True)

    output_path = os.path.join(
        "static",
        "boxed_image.jpg"
    )

    cv2.imwrite(output_path, image)

    if file_path.lower().endswith(".pdf"):

        pdf.close()

        if os.path.exists(temp_image):
            os.remove(temp_image)

    return output_path