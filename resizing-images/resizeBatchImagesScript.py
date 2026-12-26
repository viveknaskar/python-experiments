# Python script to resize multiple images in batch
#
# python resizeBatchImagesScript.py               (resizes the images next to this script)
# python resizeBatchImagesScript.py my-photos --width 800 --height 600

import argparse
from pathlib import Path

import cv2

from resizeScript import resize_image

HERE = Path(__file__).parent
PREFIX = "batch_resized_"


def resize_folder(folder, max_width, max_height):
    """Shrink every .jpg in a folder to fit the given size. Returns the new files."""
    saved = []
    for path in sorted(Path(folder).glob("*.jpg")):
        if path.name.startswith(PREFIX):
            continue  # made by an earlier run

        img = cv2.imread(str(path))
        if img is None:
            print(f"Skipped {path.name}: could not read it")
            continue

        # use the smaller scale so both sides fit, and never enlarge
        height, width = img.shape[:2]
        scale = min(max_width / width, max_height / height, 1)

        output = path.with_name(PREFIX + path.name)
        cv2.imwrite(str(output), resize_image(img, scale))
        saved.append(output)
    return saved


def main():
    parser = argparse.ArgumentParser(description="Resize every .jpg in a folder.")
    parser.add_argument("folder", nargs="?", default=HERE, help="folder of images (default: this script's folder)")
    parser.add_argument("--width", type=int, default=350, help="maximum width (default: 350)")
    parser.add_argument("--height", type=int, default=250, help="maximum height (default: 250)")
    args = parser.parse_args()

    if args.width <= 0 or args.height <= 0:
        parser.error("--width and --height must be greater than 0")
    if not Path(args.folder).is_dir():
        parser.error(f"not a folder: {args.folder}")

    for output in resize_folder(args.folder, args.width, args.height):
        print(f"Saved {output}")


if __name__ == "__main__":
    main()
