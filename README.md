# 🔬 OpenCV Image Processing — Advanced

This mini-project is part of my daily **computer vision learning practice**.

It extends my first repo (`opencv-image-filters-basics`) and focuses on **core image processing operations** that are used before high-level tasks like object detection, tracking, and recognition.

---

## 🎯 What this repo covers

On a single input image, this pipeline applies:

- Color space conversions:
  - BGR → Grayscale
  - BGR → HSV
- Histogram analysis:
  - Grayscale histogram
  - Histogram equalization (contrast enhancement)
- Smoothing:
  - Gaussian blur
  - Median blur
- Binary mask creation:
  - Otsu threshold on equalized grayscale
- Morphological operations:
  - Erode
  - Dilate
  - Open
  - Close
- Edge detection (after preprocessing)

All intermediate results are saved into the `outputs/` folder.

---

## 📂 Project Structure

```text
opencv-image-processing-advanced/
│
├── main.py           # Full image processing pipeline
├── requirements.txt  # Dependencies (OpenCV, matplotlib, numpy)
├── samples/
│   └── input.jpg     # Input image (provided by me)
└── outputs/          # Generated results (created at runtime)
🚀 How to Run

---

## 🚀 How to Run

1️⃣ Install dependencies  
```bash
pip install -r requirements.txt
```

2️⃣ Place an image at:  
samples/input.jpg


3️⃣ Run the script
```bash
python main.py
```

4️⃣ Check the results in `outputs/`

---

## 🔍 Processing Pipeline — Step-by-Step

| Step | Operation | Output Filename |
|------|-----------|-----------------|
| 0 | Original image | `0_original.jpg` |
| 1 | BGR → Grayscale | `1_gray.jpg` |
| 2 | BGR → HSV | `2_hsv.jpg` |
| 3 | Grayscale histogram | `3_gray_histogram.png` |
| 4 | Histogram equalization (contrast boost) | `4_gray_equalized.jpg` |
| 5 | Histogram after equalization | `5_gray_equalized_histogram.png` |
| 6 | Color equalization (Y channel only) | `6_color_equalized_y_channel.jpg` |
| 7 | Gaussian Blur (5×5) | `7_gaussian_blur_5x5.jpg` |
| 8 | Median Blur (5×5) | `8_median_blur_5x5.jpg` |
| 9 | Binary mask via Otsu threshold | `9_binary_otsu.jpg` |
| 10 | Erosion | `10_erode_5x5.jpg` |
| 11 | Dilation | `11_dilate_5x5.jpg` |
| 12 | Opening (denoise) | `12_open_5x5.jpg` |
| 13 | Closing (fill holes) | `13_close_5x5.jpg` |
| 14 | Canny edge detection | `14_edges_on_equalized.jpg` |

---

## 🖼️ Output Previews (all 14 images)

| Step | Operation | Preview |
|------|----------|---------|
| 0 | Original image | ![0](outputs/0_original.jpg) |
| 1 | BGR → Grayscale | ![1](outputs/1_gray.jpg) |
| 2 | BGR → HSV | ![2](outputs/2_hsv.jpg) |
| 3 | Grayscale histogram | ![3](outputs/3_gray_histogram.png) |
| 4 | Histogram equalization (contrast boost) | ![4](outputs/4_gray_equalized.jpg) |
| 5 | Histogram after equalization | ![5](outputs/5_gray_equalized_histogram.png) |
| 6 | Color equalization (Y channel only) | ![6](outputs/6_color_equalized_y_channel.jpg) |
| 7 | Gaussian Blur (5×5) | ![7](outputs/7_gaussian_blur_5x5.jpg) |
| 8 | Median Blur (5×5) | ![8](outputs/8_median_blur_5x5.jpg) |
| 9 | Binary mask via Otsu threshold | ![9](outputs/9_binary_otsu.jpg) |
| 10 | Erosion | ![10](outputs/10_erode_5x5.jpg) |
| 11 | Dilation | ![11](outputs/11_dilate_5x5.jpg) |
| 12 | Opening (denoise) | ![12](outputs/12_open_5x5.jpg) |
| 13 | Closing (fill holes) | ![13](outputs/13_close_5x5.jpg) |
| 14 | Canny edge detection | ![14](outputs/14_edges_on_equalized.jpg) |


---

## Why this repo matters

This repo builds the base intuition for:
- How raw images are cleaned and prepared before high-level tasks

Why contrast, noise, and morphology matter for:
- SLAM feature extraction
- Object detection
- Face recognition
- Tracking and segmentation

Next CV repos in this series will build on this:
- Face detection & recognition
- YOLOv8 / SSD object detection
- CV pipelines for robotics perception

---

## What you do now

1. Create the repo folder.  
2. Add `main.py`, `requirements.txt`, `samples/input.jpg`, run it.
3. Confirm `outputs/` looks good.
4. `git init`, `git add .`, `git commit`, create GitHub repo:
   `opencv-image-processing-advanced`
5. Set description + topics from above.
6. Push.

---
