from ultralytics import solutions

# 1. 견색 앱 생성
app = solutions.SearchApp(
    device="cpu",
)

# 2. 앱 서버 실행
app.run(debug=True)
