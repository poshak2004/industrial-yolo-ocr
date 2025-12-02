import cv2
import json
from ultralytics import YOLO
import easyocr

# Load YOLOv8 pre-trained model
model = YOLO("yolov8n.pt")

# Initialize OCR reader
reader = easyocr.Reader(['en'])

# Image path (put a real image here)
image_path = "sample.jpg"

# Read image
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError("Image not found. Make sure sample.jpg exists in this folder.")

# Run YOLO detection
results = model(image)

output = []

# Loop through detected boxes
for box in results[0].boxes:
    x1, y1, x2, y2 = map(int, box.xyxy[0])
    crop = image[y1:y2, x1:x2]

    # Run OCR on cropped region
    ocr_result = reader.readtext(crop)
    text = " ".join([res[1] for res in ocr_result])

    output.append({
        "bbox": [x1, y1, x2, y2],
        "text": text
    })

# Save output as JSON
with open("output.json", "w") as f:
    json.dump(output, f, indent=4)

print("✅ OCR results saved to output.json")


