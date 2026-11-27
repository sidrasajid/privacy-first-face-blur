# Privacy-First Face Blur Pipeline

A computer vision project focused on detecting human faces and anonymizing them using OpenCV and MediaPipe.

## Project Objective

The objective is to develop a privacy-first face anonymization pipeline that detects faces in images or video frames and applies visual anonymization to protect individual identities.

## Technology Stack

- Python 3.12
- MediaPipe – Face Detection
- OpenCV – Image and video processing
- NumPy – Numerical operations

## Project Structure

```text
privacy-first-face-blur/
│
├── dataset/
│   ├── images/          # Local development images (not uploaded)
│   ├── downloads/       # Dataset archives (not uploaded)
│   ├── extracted/       # Extracted dataset (not uploaded)
│   └── annotations/
│
├── samples/
│   ├── README.md
│   └── sample_manifest.csv
│
├── .gitignore
├── requirements.txt
├── select_images.py
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/sidrasajid/privacy-first-face-blur.git
cd privacy-first-face-blur
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## Dataset

The project uses the WIDER FACE dataset for local development and testing.

A subset of 100 images has been selected for initial development.

The local dataset is excluded from GitHub. Refer to `samples/README.md` for dataset information and `samples/sample_manifest.csv` for the 10 proposed test cases.

Obtain the dataset from its official source and review its usage and redistribution terms.

## Current Development Status

### Day 1 – Project Setup

- [x] Git repository initialized
- [x] Python virtual environment created
- [x] MediaPipe installed
- [x] OpenCV installed
- [x] NumPy installed
- [x] Dependency imports verified
- [x] WIDER FACE dataset extracted
- [x] 100 development images selected
- [x] Sample documentation created
- [ ] Publicly distributable sample images/videos added
- [ ] GitHub initial commit and push

## Planned Development

- Day 2: Baseline face detection and CPU FPS measurement.
- Day 3: Face-region Gaussian blur and pixelation.
- Day 4: Reusable privacy filtering module.
- Day 5: Face tracking fallback.
- Day 6: Streamlit demonstration interface.
- Day 7: Performance benchmarking and optimization.
- Day 8: Final documentation and demonstration.

## Integration Contract

The final privacy middleware will expose:

```python
process_frame(frame) -> tuple[np.ndarray, dict]
```

This allows other computer vision modules to integrate face anonymization into their processing pipelines.

## License and Dataset Notice

Dataset images are not included in this repository. Dataset users are responsible for complying with the dataset's applicable terms and conditions.