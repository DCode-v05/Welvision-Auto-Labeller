# Auto-Labeller

A Tkinter desktop app that pre-labels object-detection images with a YOLOv8 model, lets you correct the boxes by hand, and saves the result as a YOLO dataset or uploads it to Roboflow.

I wrote it at iQube as the data-preparation side of the WelVision roller-inspection project. Raw inspection images get labelled here, exported as a dataset, and used to retrain the YOLO models that run on the inspection station.

## How it works

The app is a single window (`YOLOLabelerApp` in `yolo_labeler_app.py`) with two tabs: Image Labeling and Dataset Preview. A Roboflow tab is built in the code but is not added to the notebook by default.

- **Inference.** `YOLOModelManager` loads an Ultralytics `.pt` file and picks CUDA, then Apple MPS, then CPU. Detection runs on a background thread with the thresholds from `config.py` (confidence 0.25, IoU 0.45, max 1000 detections). On a CUDA out-of-memory error it moves the model to CPU and retries that image.
- **Review.** Detections are drawn on an `ImageCanvas` with zoom. You can add or adjust boxes, and switch between split, raw-only and labelled-only views.
- **Export.** `DatasetManager` writes the YOLOv8 layout (`images/`, `labels/`, `data.yaml`, `classes.json`) with normalised coordinates, either as a new dataset or added to an existing one. It can also convert the YOLO labels to a COCO `annotations.json`.
- **Registry.** `DatabaseManager` keeps two MySQL tables, `ai_models` and `datasets`, in a `welvision_db` database. It creates the database and tables on first run. Deletes are soft (`is_active` flag), and models whose weight file no longer exists are not listed.
- **Roboflow.** `RoboflowManager` can list and create projects, upload a dataset image by image with a progress callback, or upload it as one COCO batch, and download a dataset in `yolov8` format.

## Stack

Python, Tkinter, Ultralytics YOLOv8, PyTorch, OpenCV, Pillow, PyYAML, Roboflow SDK, MySQL (`mysql-connector-python`), `psutil`.

## Setup

You need Python 3.8+ and a running MySQL server. A GPU is optional. A Roboflow API key is only needed for the upload features.

```bash
git clone https://github.com/DCode-v05/Auto-Labeller.git
cd Auto-Labeller
pip install ultralytics roboflow mysql-connector-python opencv-python pillow pyyaml torch psutil
```

Set the MySQL credentials in `DATABASE_CONFIG` in `config.py` (the committed defaults are host `localhost`, user `root`, password `root`). The database and tables are created on first launch, or you can run `create_database.sql` yourself.

```bash
python main.py
```

On Windows, `run_labeler.bat` checks Python, the key packages and the DB password, then starts the app. It tries `pip install -r requirements.txt` when packages are missing, but the repo has no `requirements.txt`, so install the packages above first.

## Usage

1. In Image Labeling, browse to a YOLOv8 `.pt` file and load it.
2. Add images or a whole folder.
3. Start labelling. The model draws the first-pass boxes.
4. Fix or add boxes, then save into a new or existing dataset.
5. Use Dataset Preview to re-check saved datasets.

Thresholds and the default dataset folder (`Desktop\Datasets` for the current Windows user) are set in `config.py`.

## Files

```
main.py                 entry point
yolo_labeler_app.py     GUI and the labelling, preview and upload flows
yolo_model_manager.py   model loading, device selection, inference with CPU fallback
dataset_manager.py      YOLO dataset writing, YOLO to COCO conversion, validation
database_manager.py     MySQL access for models and datasets
roboflow_manager.py     Roboflow SDK wrapper
gui_components.py       shared widgets
image_utils.py          image helpers and box maths (YOLO, COCO, IoU)
config.py               DB, app, file and YOLO settings
create_database.sql     schema
create_db_train.py      table-creation helper
test.py                 scratch script that dumps a video to frames
```

## Contact

[Portfolio](https://www.denistan.me) · [LinkedIn](https://www.linkedin.com/in/denistanb) · [GitHub](https://github.com/DCode-v05) · denistanb05@gmail.com
