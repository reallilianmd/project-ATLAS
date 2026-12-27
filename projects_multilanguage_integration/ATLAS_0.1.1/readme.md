# ATLAS YOLO Tracking - Linux Requirements

## 1. System Dependencies

- Python 3.11 or 3.12
- Python pip
- Python venv
- Git
- Git LFS
- OpenCV system libraries

### Ubuntu / Debian installation

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git git-lfs
git lfs install
```

## 2. Python Dependencies

- ultralytics
- fastapi
- uvicorn
- opencv-python
- python-multipart
- numpy
- torch
- torchvision

### Installation

```bash
python3 -m venv atlas-env
source atlas-env/bin/activate

python -m pip install --upgrade pip
python -m pip install ultralytics fastapi uvicorn opencv-python python-multipart numpy
```

## 3. YOLO Model

Required:
- `best.pt` or the model currently used by ATLAS.

Ensure the model file is accessible to the Python server.

## 4. GPU Acceleration (Optional)

For NVIDIA GPUs:
- NVIDIA GPU drivers
- CUDA-compatible PyTorch installation

CPU inference is supported without NVIDIA hardware.

## 5. Unity Requirements

- ATLAS Unity game build.
- Access to the local Python server.
- Correct API endpoint configuration.

Default endpoint:

```text
http://127.0.0.1:8000/detect
```

## 6. Server Startup

From the directory containing `yolo_server.py`:

```bash
python -m uvicorn yolo_server:app --host 127.0.0.1 --port 8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## 7. Important Notes

- Unity and Python must run on the same machine when using `127.0.0.1`.
- The Python server must remain running while using tracking.
- The YOLO model must be present.
- Python dependencies must be installed inside the active virtual environment.