"""
얼굴 표정 데이터셋 자동 수집기
- Sad / Normal / Happy 각 2,000장 (총 6,000장)
- 각 클래스: 흑백 600장(30%), 컬러 1,400장(70%)
- 각 클래스/색상별 Train:Val:Test = 75:15:10
- 출력: face_dataset/{train,val,test}/{Sad,Normal,Happy}/

수집은 Hugging Face 공개 데이터셋 2개를 사용합니다.
  컬러 후보: Teen-Different/Facial-Expression
  흑백 후보: gabriellidenor/facial_emotion_images

중요:
- 이미지의 픽셀을 검사해 실제 흑백/컬러를 구분합니다. 흑백을 RGB로
  변환한 이미지는 컬러로 계산하지 않습니다.
- 데이터셋 라이선스/사용 조건을 확인하고 사용하세요.
- 필요한 클래스/색상 수량이 부족하면 임의 복제나 색상 합성 없이 중단합니다.
"""

from collections import defaultdict
from pathlib import Path
import hashlib
import random
import shutil
import io

import numpy as np
import pandas as pd
from PIL import Image, ImageOps
from datasets import load_dataset
from tqdm import tqdm

# ---------------- 설정 ----------------
OUTPUT_DIR = Path("face_dataset")
IMAGE_SIZE = (224, 224)
SEED = 42
TARGET_PER_CLASS = 2000

# 서로 다른 색상 원본을 확보하기 위해 소스를 분리
SOURCES = [
    ("Teen-Different/Facial-Expression", "color"),
    ("gabriellidenor/facial_emotion_images", "gray"),
]

CLASS_MAP = {
    "sad": "Sad", "sadness": "Sad",
    "neutral": "Normal", "normal": "Normal",
    "happy": "Happy", "happiness": "Happy",
}

SPLIT_COUNTS = {
    "train": {"gray": 450, "color": 1050},
    "val":   {"gray": 90,  "color": 210},
    "test":  {"gray": 60,  "color": 140},
}
CLASSES = ("Sad", "Normal", "Happy")


def as_pil(value):
    if isinstance(value, Image.Image):
        im = value
    elif isinstance(value, dict):
        if value.get("bytes"):
            im = Image.open(io.BytesIO(value["bytes"]))
        elif value.get("path"):
            im = Image.open(value["path"])
        else:
            return None
    elif isinstance(value, np.ndarray):
        arr = value
        if arr.ndim == 2:
            im = Image.fromarray(arr.astype(np.uint8), "L")
        elif arr.ndim == 3:
            if arr.shape[0] in (1, 3, 4) and arr.shape[-1] not in (1, 3, 4):
                arr = np.transpose(arr, (1, 2, 0))
            im = Image.fromarray(arr.astype(np.uint8))
        else:
            return None
    else:
        return None

    im = ImageOps.exif_transpose(im)
    if im.mode not in ("RGB", "L"):
        im = im.convert("RGB")
    return im


def is_genuinely_color(im):
    """채널 값이 실제로 다른 픽셀이 있는지 검사."""
    rgb = np.asarray(im.convert("RGB"))
    return not (
        np.array_equal(rgb[:, :, 0], rgb[:, :, 1])
        and np.array_equal(rgb[:, :, 1], rgb[:, :, 2])
    )


def label_to_class(label, label_feature):
    if isinstance(label, (int, np.integer)) and label_feature is not None:
        try:
            label = label_feature.int2str(int(label))
        except Exception:
            return None
    if isinstance(label, bytes):
        label = label.decode("utf-8", errors="ignore")
    return CLASS_MAP.get(str(label).strip().lower())


def get_image_label_columns(row):
    image_col = next((k for k in ("image", "img", "pixel_values") if k in row), None)
    label_col = next((k for k in ("label", "emotion", "class", "sentiment") if k in row), None)
    if image_col is None or label_col is None:
        raise RuntimeError(f"이미지/라벨 컬럼을 찾지 못했습니다. 컬럼: {list(row.keys())}")
    return image_col, label_col


def load_one_source(dataset_id, expected_kind):
    print(f"\n데이터셋 다운로드: {dataset_id}")
    ds = load_dataset(dataset_id)
    rows = []

    for split_name in ds.keys():
        split = ds[split_name]
        if len(split) == 0:
            continue
        image_col, label_col = get_image_label_columns(split[0])
        feature = split.features.get(label_col)
        print(f"  {split_name}: {len(split)}개 / 이미지={image_col}, 라벨={label_col}")

        for item in tqdm(split, desc=f"{dataset_id}:{split_name}"):
            cls = label_to_class(item[label_col], feature)
            if cls is None:
                continue
            try:
                im = as_pil(item[image_col])
                if im is None or im.width < 24 or im.height < 24:
                    continue

                actual_kind = "color" if is_genuinely_color(im) else "gray"
                # 각 소스는 지정된 색상 종류만 수집
                if actual_kind != expected_kind:
                    continue

                # 얼굴 표정 데이터셋의 이미지가 이미 얼굴 중심으로 잘려있으므로
                # 임의 얼굴 검출/크롭은 하지 않고 비율을 유지해 정사각형으로 맞춤
                im = ImageOps.fit(
                    im.convert("RGB"), IMAGE_SIZE,
                    method=Image.Resampling.LANCZOS,
                    centering=(0.5, 0.45)
                )
                # 회색은 실제 grayscale로 저장
                if expected_kind == "gray":
                    im = ImageOps.grayscale(im)

                digest = hashlib.sha256(im.tobytes()).hexdigest()
                rows.append((cls, expected_kind, digest, im))
            except Exception:
                continue

    return rows


def main():
    random.seed(SEED)
    print("얼굴 표정 이미지 수집을 시작합니다.")
    all_rows = []
    for dataset_id, kind in SOURCES:
        all_rows.extend(load_one_source(dataset_id, kind))

    # 클래스/색상별 픽셀 중복 제거
    unique = defaultdict(dict)
    for cls, kind, digest, im in all_rows:
        unique[(cls, kind)].setdefault(digest, im)

    print("\n중복 제거 후 확보 수량")
    for cls in CLASSES:
        for kind in ("gray", "color"):
            print(f"  {cls:7s} {kind:5s}: {len(unique[(cls, kind)]):5d}장")

    # 2,000장 정확히 맞출 수 있는지 사전 검증
    for cls in CLASSES:
        for kind in ("gray", "color"):
            required = sum(v[kind] for v in SPLIT_COUNTS.values())
            available = len(unique[(cls, kind)])
            if available < required:
                raise RuntimeError(
                    f"\n{cls} {kind} 이미지 부족: {available}/{required}장 "
                    f"(부족 {required-available}장)\n"
                    "다른 공개 데이터셋을 SOURCES에 추가하거나 데이터셋을 변경하세요. "
                    "코드는 이미지를 복제하거나 흑백을 컬러로 위장하지 않습니다."
                )

    # 기존 출력 결과를 지우고 새로 생성
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)

    report = []
    for cls in CLASSES:
        selected_by_kind = {}
        for kind in ("gray", "color"):
            items = list(unique[(cls, kind)].values())
            random.shuffle(items)
            selected_by_kind[kind] = items

        offsets = {"gray": 0, "color": 0}
        for split_name in ("train", "val", "test"):
            out_dir = OUTPUT_DIR / split_name / cls
            out_dir.mkdir(parents=True, exist_ok=True)

            for kind in ("gray", "color"):
                count = SPLIT_COUNTS[split_name][kind]
                start = offsets[kind]
                chosen = selected_by_kind[kind][start:start + count]
                offsets[kind] += count

                for i, im in enumerate(chosen, start=1):
                    filename = f"{cls.lower()}_{kind}_{i:04d}.jpg"
                    save_path = out_dir / filename
                    if kind == "gray":
                        im = ImageOps.grayscale(im)
                    else:
                        im = im.convert("RGB")
                    im.save(save_path, format="JPEG", quality=95)

                report.append({
                    "split": split_name,
                    "class": cls,
                    "grayscale": count if kind == "gray" else 0,
                    "color": count if kind == "color" else 0,
                    "total": count,
                })

    report_df = pd.DataFrame(report)
    report_df.to_csv(OUTPUT_DIR / "dataset_report.csv", index=False, encoding="utf-8-sig")

    print("\n완료! 최종 데이터셋 수량")
    print(report_df.groupby(["split", "class"])[["grayscale", "color", "total"]].sum().to_string())
    print(f"\n저장 위치: {OUTPUT_DIR.resolve()}")
    print(f"전체 이미지: {sum(report_df['total'])}장")
    print(f"수량 보고서: {(OUTPUT_DIR / 'dataset_report.csv').resolve()}")


if __name__ == "__main__":
    main()
