# Python Experiments

Small Python scripts for learning and trying things out.

| Script | What it does |
| --- | --- |
| [convert_json_to_csv.py](convert_json_to_csv.py) | Flattens nested JSON and saves it as a CSV file |
| [url_shortener.py](url_shortener.py) | Shortens and expands URLs, stored in a JSON file |
| [face-detector](face-detector) | Finds faces in a photo with OpenCV |
| [resizing-images](resizing-images) | Resizes one image, or every image in a folder, with OpenCV |
| [mapping](mapping) | Draws a world map of US volcanoes, population and Indian cities with folium |

## Install Python

You need Python 3.9 or newer. Check whether you already have it:

```bash
python3 --version
```

On Windows, use `py --version`. If the command isn't found or the version is older, install Python:

- **macOS:** run `brew install python` if you use [Homebrew](https://brew.sh), or download the installer from [python.org](https://www.python.org/downloads/).
- **Windows:** download the installer from [python.org](https://www.python.org/downloads/). If it offers to add Python to PATH, say yes.
- **Ubuntu or Debian:** run `sudo apt update && sudo apt install python3 python3-venv python3-pip`.

Then open a new terminal and check the version again.

## Setup

Run these from the project folder. They create a virtual environment, which keeps this project's packages separate from the rest of your computer.

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks the activate script, run `Set-ExecutionPolicy -Scope Process RemoteSigned` and try again.

Activate the environment again each time you open a new terminal.

## Run the scripts

Except for the URL shortener, every script runs without arguments on the sample files in this repo:

```bash
python convert_json_to_csv.py
python face-detector/facedetector.py
python resizing-images/resizeScript.py
python resizing-images/resizeBatchImagesScript.py
python mapping/world-map.py
```

To use your own files:

```bash
python convert_json_to_csv.py input.json output.csv
python face-detector/facedetector.py photo.jpg --output faces.jpg
python resizing-images/resizeScript.py photo.jpg small.jpg --scale 0.25
python resizing-images/resizeBatchImagesScript.py my-photos --width 800 --height 600
```

The URL shortener gives you a code, and turns that code back into the URL:

```bash
python url_shortener.py shorten https://example.com
python url_shortener.py expand <code>
```

It only stores the codes in `url_mapping.json`. They don't work as links in a browser.

Add `--help` to any script except `world-map.py` to see its options.

## Run the tests

```bash
pip install pytest
pytest
```
