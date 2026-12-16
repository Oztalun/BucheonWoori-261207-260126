# OCR 실습

Tesseract로 이미지 속 글자를 읽어 텍스트로 출력합니다.

| 코드 | 입력 이미지 | 인식 언어 |
| --- | --- | --- |
| [v10_02_ocr_img.py](v10_02_ocr_img.py) | `image.png` | 영어 (`eng`) |
| [v10_03_ocr_kor.py](v10_03_ocr_kor.py) | `image2.png` | 영어 + 한국어 (`eng+kor`) |

## 실행 방법

```bash
pip install pytesseract pillow
python v10_02_ocr_img.py
python v10_03_ocr_kor.py
```

- [Tesseract](https://github.com/UB-Mannheim/tesseract/wiki) 프로그램을 따로 설치해야 하며, `v10_03`에는 한국어(`kor`) 데이터도 필요합니다.
- 이미지를 상대 경로로 읽으므로 이 폴더에서 실행합니다.

## 코드 흐름

두 파일은 입력 이미지와 인식 언어만 다르고 흐름은 같습니다.

```python
# 1. Tesseract 실행 파일 경로 지정
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# 2. 이미지 불러오기
image = Image.open("image2.png")

# 3. OCR 수행 (여러 언어는 +로 연결)
results = pytesseract.image_to_string(image, lang='eng+kor')

# 4. 결과 출력 (strip()으로 앞뒤 공백 제거)
print(results.strip())
```

## 실행 결과

### 영어: `v10_02_ocr_img.py`

<img src="image.png" width="400" alt="영어 문장이 적힌 입력 이미지">

```text
This is a lot of 12 point text to test the
ocr code and see if it works on all types
of file format.

The quick brown dog jumped over the
lazy fox. The quick brown dog jumped
over the lazy fox. The quick brown dog
jumped over the lazy fox. The quick
brown dog jumped over the lazy fox.
```

### 영어 + 한국어: `v10_03_ocr_kor.py`

<img src="image2.png" alt="한국어와 영어 문장이 적힌 입력 이미지">

```text
어디 이것도 인 식 해 보 시 지
translate english and korean
```

글자는 모두 맞게 읽었지만, 한국어 `인식해보시지`가 `인 식 해 보 시 지`로 띄어져 나옵니다.
