# Day 2 — Face Detection Baseline and Model Comparison

## 1. Objective
Establish a baseline face detection pipeline using MediaPipe Face Detector and compare BlazeFace Short-Range and Full-Range models on a common image sample.

## 2. Environment
- Python: 3.12.10
- MediaPipe: 1.2.3
- OpenCV: 5.1.0
- NumPy: 2.5.5
- Execution: CPU using XNNPACK acceleration

## 3. Dataset
- Source: WIDER FACE validation dataset
- Extracted images available: 3,226
- Test sample processed: 20 images
- Sample category: Parade / public gathering scenes

## 4. Model Comparison

| Metric | BlazeFace Short-Range | BlazeFace Full-Range |
|---|---:|---:|
| Images processed | 20 | 20 |
| Faces detected | 1 | 19 |
| Average processing time | 8.58 ms | 10.09 ms |
| Overall CPU FPS | 116.53 | 99.15 |

## 5. Observations
- Both models successfully processed all 20 test images.
- Full-Range detected more faces in this sample.
- Short-Range achieved higher processing speed.
- Full-Range appears more suitable for further testing on public gathering and crowd scenes.

## 6. Limitations
- This is a preliminary test using only 20 images.
- No ground-truth face annotations were used to calculate precision or recall.
- Detection counts alone do not establish model accuracy.
- Some faces may still be missed by either model.

## 7. Day 2 Outcome
Implemented and tested a MediaPipe face detection baseline, generated annotated detection outputs, recorded processing performance, and compared BlazeFace Short-Range and Full-Range models.

**Next consideration:** Evaluate detection quality on a more diverse sample before finalizing the model for the privacy-first face blur pipeline.

