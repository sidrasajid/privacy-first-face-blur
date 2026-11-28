
import cv2
import mediapipe as mp
import numpy as np
import time
import csv
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "samples" / "day2"
OUTPUT_DIR = BASE_DIR / "outputs" / "day2" / "short_range" / "detections"
MODEL_PATH = BASE_DIR / "models" / "blaze_face_short_range.tflite"

# Detection configuration
MIN_CONFIDENCE = 0.5

# MediaPipe Tasks API
BaseOptions = mp.tasks.BaseOptions
FaceDetector = mp.tasks.vision.FaceDetector
FaceDetectorOptions = mp.tasks.vision.FaceDetectorOptions
RunningMode = mp.tasks.vision.RunningMode


def process_frame(frame, detector):
    """Detect faces and return annotated frame with detection data."""

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    result = detector.detect(mp_image)

    face_count = len(result.detections)

    for detection in result.detections:
        bbox = detection.bounding_box

        x = bbox.origin_x
        y = bbox.origin_y
        width = bbox.width
        height = bbox.height

        confidence = detection.categories[0].score

        cv2.rectangle(
            frame,
            (x, y),
            (x + width, y + height),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Face: {confidence:.2f}",
            (x, max(y - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )

    return frame, {"face_count": face_count}


def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}"
        )

    image_paths = sorted([
        path for path in INPUT_DIR.iterdir()
        if path.suffix.lower() in
        [".jpg", ".jpeg", ".png", ".bmp"]
    ])

    if not image_paths:
        raise FileNotFoundError(
            f"No images found in {INPUT_DIR}"
        )

    options = FaceDetectorOptions(
        base_options=BaseOptions(
            model_asset_path=str(MODEL_PATH)
        ),
        running_mode=RunningMode.IMAGE,
        min_detection_confidence=MIN_CONFIDENCE
    )

    total_faces = 0
    processed_images = 0
    total_processing_time = 0

    csv_path = BASE_DIR / "outputs" / "day2" / "short_range" / "baseline_results.csv"

    with FaceDetector.create_from_options(options) as detector:

        with open(csv_path, "w", newline="", encoding="utf-8") as csvfile:

            writer = csv.writer(csvfile)

            writer.writerow([
                "Image",
                "Faces Detected",
                "Processing Time (ms)"
            ])

            for image_path in image_paths:

                frame = cv2.imread(str(image_path))

                if frame is None:
                    print(f"Could not read: {image_path.name}")
                    continue

                start_time = time.perf_counter()

                annotated_frame, info = process_frame(
                    frame.copy(), detector
                )

                processing_time = (
                    time.perf_counter() - start_time
                )

                total_processing_time += processing_time
                total_faces += info["face_count"]
                processed_images += 1

                fps = 1 / processing_time if processing_time > 0 else 0

                output_path = OUTPUT_DIR / image_path.name

                cv2.imwrite(
                    str(output_path),
                    annotated_frame
                )

                writer.writerow([
                    image_path.name,
                    info["face_count"],
                    round(processing_time * 1000, 2)
                ])

                print(
                    f"{image_path.name} | "
                    f"Faces: {info['face_count']} | "
                    f"Time: {processing_time * 1000:.2f} ms | "
                    f"FPS: {fps:.2f}"
                )

    overall_fps = (
        processed_images / total_processing_time
        if total_processing_time > 0 else 0
    )

    average_time = (
        total_processing_time / processed_images * 1000
        if processed_images > 0 else 0
    )

    print("\n========== BASELINE RESULTS ==========")
    print(f"Images processed: {processed_images}")
    print(f"Total faces detected: {total_faces}")
    print(f"Average processing time: {average_time:.2f} ms")
    print(f"Overall CPU FPS: {overall_fps:.2f}")
    print(f"Results saved: {csv_path}")
    print(f"Detection images saved: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
