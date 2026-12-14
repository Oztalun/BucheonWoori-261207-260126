import matplotlib.pyplot as plt                 # matplotlib — 그래프·이미지를 화면에 그려 보여주는 시각화 라이브러리
from PIL import Image, ImageEnhance, ImageOps   # Pillow — 이미지 열기·변환·저장 라이브러리

# [1단계] 이미지 불러오기  —    PNG·JPG 모두 가능
img = Image.open("./04_python/captured_images/IMG_9989.jpeg")
img = img.convert("RGB")   # PNG 투명 채널(RGBA) 제거 — 안 하면 .jpg 저장에서 오류


# [2단계] 이미지 증강 - 회전  90도 반시계 방향
img_rotated = img.rotate(90)


# # [3단계] 이미지 증강 - 밝기 조절 — 0.5 = 원본의 50%
enhancer = ImageEnhance.Brightness(img)
img_brightness = enhancer.enhance(0.5)


# # [4단계] 이미지 증강 - 좌우 반전 — 거울처럼 뒤집기
img_flip = ImageOps.mirror(img)


# # [5단계] 이미지 증강 - 시각화 — 원본·변환 결과를 한 화면에 비교
fig, ax = plt.subplots(2, 3, figsize=(15, 10))

gray_img = ImageOps.grayscale(img)

contrast = ImageEnhance.Contrast(img)
img_contrast = contrast.enhance(4)


# 원본
ax[0,0].imshow(img)
ax[0,0].axis('off')
ax[0,0].set_title("Original")

# 회전
ax[0,1].imshow(img_rotated)
ax[0,1].axis('off')
ax[0,1].set_title("Rotated 90")

# 밝기
ax[0,2].imshow(img_brightness)
ax[0,2].axis('off')
ax[0,2].set_title("Brightness")

# 좌우 반전
ax[1,0].imshow(img_flip)
ax[1,0].axis('off')
ax[1,0].set_title("Flip")

# 흑백
ax[1,1].imshow(gray_img)
ax[1,1].axis('off')
ax[1,1].set_title("black")

# 좌우 반전
ax[1,2].imshow(img_contrast)
ax[1,2].axis('off')
ax[1,2].set_title("Contrast")

plt.show()


# # [6단계] 이미지 증강 - 이미지 저장 — 원본·변환 결과를 한 화면에 비교
img_rotated.save("./04_python/captured_images/img_rotated.jpg")
img_brightness.save("./04_python/captured_images/img_brightness.jpg")
img_flip.save("./04_python/captured_images/img_flip.jpg")
gray_img.save("./04_python/captured_images/img_blackout.jpg")
img_contrast.save("./04_python/captured_images/img_contrast.jpg")
print("이미지 저장 잘 되었습니다.\n\n\n")