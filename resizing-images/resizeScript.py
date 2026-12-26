# Python script to resize an image
#
# python resizeScript.py                          (halves potrait.jpg)
# python resizeScript.py temple.jpg small.jpg --scale 0.25

import argparse
from pathlib import Path

import cv2

HERE = Path(__file__).parent


def resize_image(img, scale):
    """Resize an image, keeping its proportions."""
    # OpenCV stores an image as a NumPy array with shape (height, width, colors)
    height, width = img.shape[:2]
    new_size = (max(1, round(width * scale)), max(1, round(height * scale)))

    # INTER_AREA looks best when shrinking, INTER_CUBIC when enlarging
    interpolation = cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC
    return cv2.resize(img, new_size, interpolation=interpolation)


def main():
    parser = argparse.ArgumentParser(description="Resize an image.")
    parser.add_argument("input", nargs="?", default=HERE / "potrait.jpg", help="image to resize (default: potrait.jpg)")
    parser.add_argument("output", nargs="?", default="NewPotrait.jpg", help="where to save it (default: NewPotrait.jpg)")
    parser.add_argument("--scale", type=float, default=0.5, help="0.5 is half the size (default: 0.5)")
    args = parser.parse_args()

    if args.scale <= 0:
        parser.error("--scale must be greater than 0")

    # imread returns None instead of raising an error when it can't read a file
    img = cv2.imread(str(args.input))
    if img is None:
        parser.exit(1, f"Could not read image: {args.input}\n")

    resized = resize_image(img, args.scale)
    cv2.imwrite(args.output, resized)
    print(f"Saved {args.output} ({resized.shape[1]}x{resized.shape[0]})")


if __name__ == "__main__":
    main()
