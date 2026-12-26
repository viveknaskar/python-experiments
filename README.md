# Python Experiments

Small Python scripts for learning and trying things out.

| Script | What it does |
| --- | --- |
| [convert_json_to_csv.py](convert_json_to_csv.py) | Flattens nested JSON and saves it as a CSV file |
| [url_shortener.py](url_shortener.py) | Functions to shorten and expand URLs, stored in a JSON file |
| [face-detector](face-detector) | Finds faces in a photo with OpenCV |
| [resizing-images](resizing-images) | Resizes one image, or every image in a folder, with OpenCV |
| [mapping](mapping) | Draws a world map of US volcanoes, population and Indian cities with folium |

## Setup

```bash
pip install -r requirements.txt
```

Run the scripts in `face-detector`, `resizing-images` and `mapping` from inside their own folders, because they load their files from there:

```bash
cd face-detector
python facedetector.py
```

`url_shortener.py` needs a `url_mapping.json` file. Create one that contains `{}` before you use it.
