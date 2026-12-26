# A simple script for detecting faces from photos
#
# python facedetector.py              (uses group.jpg)
# python facedetector.py photo.jpg
# python facedetector.py photo.jpg --output faces.jpg

import argparse
from pathlib import Path

import cv2

HERE = Path(__file__).parent


def detect_faces(img):
    """Return an (x, y, width, height) box for each face found."""
    face_cascade = cv2.CascadeClassifier(str(HERE / "haarcascade_frontalface_default.xml"))

    # converting the image to the grayscale band
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    return face_cascade.detectMultiScale(
        gray_img,
        scaleFactor=1.1,  # change the scale factor based on the image
        minNeighbors=5,
    )


def main():
    parser = argparse.ArgumentParser(description="Find faces in a photo.")
    parser.add_argument("image", nargs="?", default=HERE / "group.jpg", help="photo to search (default: group.jpg)")
    parser.add_argument("--output", help="save the marked photo here instead of opening a window")
    args = parser.parse_args()

    # imread returns None instead of raising an error when it can't read a file
    img = cv2.imread(str(args.image))
    if img is None:
        parser.exit(1, f"Could not read image: {args.image}\n")

    faces = detect_faces(img)
    print(f"Found {len(faces)} face(s)")

    for x, y, w, h in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)

    if args.output:
        cv2.imwrite(args.output, img)
        print(f"Saved {args.output}")
    else:
        cv2.imshow("Image", img)
        cv2.waitKey(0)  # press any key to close
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
