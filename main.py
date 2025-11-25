import os
import cv2
import numpy as np
import matplotlib.pyplot as plt


def ensure_dir(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def save_gray_histogram(gray_img, out_path: str):
    """
    Compute and save grayscale histogram as an image using matplotlib.
    """
    hist = cv2.calcHist([gray_img], [0], None, [256], [0, 256])

    plt.figure(figsize=(6, 4))
    plt.title("Grayscale Histogram")
    plt.xlabel("Pixel value")
    plt.ylabel("Count")
    plt.plot(hist)
    plt.xlim([0, 256])
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def main():
    print("=== OpenCV Image Processing — Advanced ===")

    input_path = os.path.join("samples", "input.jpg")
    output_dir = "outputs"
    ensure_dir(output_dir)

    print(f"Loading image from: {input_path}")
    img = cv2.imread(input_path)

    if img is None:
        print("❌ Failed to load image. Make sure samples/input.jpg exists.")
        return

    h, w = img.shape[:2]
    print(f"✅ Image loaded, width={w}, height={h}")

    # 0. Save original
    cv2.imwrite(os.path.join(output_dir, "0_original.jpg"), img)

    # 1. Color space conversions: BGR → Gray, BGR → HSV
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(os.path.join(output_dir, "1_gray.jpg"), gray)

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    cv2.imwrite(os.path.join(output_dir, "2_hsv.jpg"), hsv)

    # 2. Histogram + Histogram Equalization (grayscale)
    save_gray_histogram(
        gray,
        os.path.join(output_dir, "3_gray_histogram.png")
    )

    gray_eq = cv2.equalizeHist(gray)
    cv2.imwrite(os.path.join(output_dir, "4_gray_equalized.jpg"), gray_eq)
    save_gray_histogram(
        gray_eq,
        os.path.join(output_dir, "5_gray_equalized_histogram.png")
    )

    # 3. Color equalization (YCrCb: equalize only luminance channel)
    ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    y, cr, cb = cv2.split(ycrcb)
    y_eq = cv2.equalizeHist(y)
    ycrcb_eq = cv2.merge([y_eq, cr, cb])
    bgr_eq = cv2.cvtColor(ycrcb_eq, cv2.COLOR_YCrCb2BGR)
    cv2.imwrite(os.path.join(output_dir, "6_color_equalized_y_channel.jpg"), bgr_eq)

    # 4. Smoothing / Denoising
    #    - Gaussian blur
    #    - Median blur
    gauss_blur = cv2.GaussianBlur(img, (5, 5), 0)
    cv2.imwrite(os.path.join(output_dir, "7_gaussian_blur_5x5.jpg"), gauss_blur)

    median_blur = cv2.medianBlur(img, 5)
    cv2.imwrite(os.path.join(output_dir, "8_median_blur_5x5.jpg"), median_blur)

    # 5. Binary mask (for morphology)
    #    Use the equalized grayscale to get a cleaner threshold.
    _, binary = cv2.threshold(gray_eq, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    cv2.imwrite(os.path.join(output_dir, "9_binary_otsu.jpg"), binary)

    # 6. Morphological operations on the binary mask
    kernel = np.ones((5, 5), np.uint8)

    eroded = cv2.erode(binary, kernel, iterations=1)
    cv2.imwrite(os.path.join(output_dir, "10_erode_5x5.jpg"), eroded)

    dilated = cv2.dilate(binary, kernel, iterations=1)
    cv2.imwrite(os.path.join(output_dir, "11_dilate_5x5.jpg"), dilated)

    opened = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
    cv2.imwrite(os.path.join(output_dir, "12_open_5x5.jpg"), opened)

    closed = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
    cv2.imwrite(os.path.join(output_dir, "13_close_5x5.jpg"), closed)

    # 7. Edge detection after preprocessing (optional, more meaningful than raw)
    edges_on_eq = cv2.Canny(gray_eq, 100, 200)
    cv2.imwrite(os.path.join(output_dir, "14_edges_on_equalized.jpg"), edges_on_eq)

    print(f"✅ All processed images + histograms saved in: {output_dir}")


if __name__ == "__main__":
    main()
