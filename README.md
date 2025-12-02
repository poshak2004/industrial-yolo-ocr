# Industrial Document Layout Detection using YOLOv8 + OCR

An end-to-end applied computer vision pipeline for **document layout detection on real-world industrial invoices**, built using **YOLOv8** and designed for downstream **OCR and structured data extraction**.

This project converts raw company PDFs into images, trains a custom YOLOv8 model to detect document regions such as **title blocks, tables, and normal text**, and performs inference on unseen invoices.

---

## 🔍 Problem Statement

Industrial documents such as invoices, reports, and forms are unstructured and difficult to parse automatically.  
The goal of this project is to **detect key layout elements** from these documents to enable:

- Accurate OCR
- Structured JSON extraction
- Downstream automation (RAG, reporting, analytics)

---

## ✅ Features

- PDF → Image conversion at scale  
- Custom document layout schema design  
- Manual annotation using Roboflow  
- YOLOv8 model training from scratch  
- Real-time layout detection on unseen invoices  
- Evaluation with real metrics (mAP, Precision, Recall)

---

## 🧠 Classes Used

| Class Name     | Description                         |
|---------------|-------------------------------------|
| `title_block` | Main invoice/document title region |
| `normal_text` | General metadata & customer text   |
| `table`       | Product or summary tables          |

---

## 🗂 Dataset

- Source: Company document dataset (PDFs)
- Total PDFs: **2,676**
- Total Images Generated: **3,354**
- Manually Labeled Images: **15**
- Dataset Tool: **Roboflow**
- Train/Val/Test Split: **70 / 20 / 10**
- Image Size: **640 × 640**

---

## 🏗 Project Pipeline

```text
PDF Files
   ↓
pdf_to_images.py
   ↓
Page Images (JPEG)
   ↓
Manual Annotation (Roboflow)
   ↓
YOLOv8 Training
   ↓
Layout Detection
   ↓
OCR + Structured JSON (Future Extension)

```
## 🧪 Model Training

Model: YOLOv8n

Framework: Ultralytics YOLOv8 (PyTorch)

Device: Apple M2 CPU

Epochs: 40

Image Size: 640 × 640


## 📊 Final Metrics (Validation)

Precision: 0.685

Recall: 0.757

mAP@50: 0.691

mAP@50–95: 0.478

These results were obtained on unseen test invoices.


## 🖼 Sample Predictions

Detected regions include:

Invoice Title

Customer Details

Product Table

Predictions are generated using:
```
yolo detect predict \
  model=runs/detect/train/weights/best.pt \
  source=datasets/docs/test/images \
  save=True
```

## ⚙️ Installation
```
git clone https://github.com/poshak2004/industrial-yolo-ocr.git
cd industrial-yolo-ocr
python -m venv venv
source venv/bin/activate
pip install ultralytics opencv-python pdf2image pytesseract
```

## ▶️ Training Command

```  yolo detect train \
  data=datasets/docs/data.yaml \
  model=yolov8n.pt \
  epochs=40 \
  imgsz=640 \
  batch=8 \
  workers=2
```

## 📁 Repository Structure
industrial-yolo-ocr/
├── pipeline.py
├── pdf_to_images.py
├── company-document-text.csv
├── datasets/          (ignored in Git)
├── runs/              (ignored in Git)
├── venv/              (ignored in Git)
└── README.md


## 🛠 Tools & Tech Stack


Python

PyTorch

Ultralytics YOLOv8

OpenCV

Roboflow

PDF2Image

Pytesseract (OCR Ready)


## 🚀 Future Work

Integrate OCR on detected regions

Convert outputs into structured JSON

Add multi-document support

Extend to diagrams, forms, and handwritten data

Connect with LLMs for RAG-based document QA

## 👤 Author

Poshak
Applied AI / Computer Vision
GitHub: https://github.com/poshak2004

## 📜 License

This project is for educational and research use.


---

### ✅ After pasting into `README.md`, run:

```bash
git add README.md
git commit -m "Add professional project README"
git push
