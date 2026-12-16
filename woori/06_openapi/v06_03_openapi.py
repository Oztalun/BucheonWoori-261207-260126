import urllib.request       # 인터넷 주소로 자료 요청 
import json                 # 글자로 된 자료를 dict 모양으로 변경
import pandas as pd         # 자료를 엑셀 같은 표로 다루는 도구. // pip install pandas
import os
from dotenv import load_dotenv

load_dotenv()

# its_cctv 함수로 만들어주세요
    # 매개변수는 cctv_index 하나
    # 반환값은 cctv_url
    # 13:10분까지
        
def its_cctv (cctv_index: int = 77):
    # 1. 키 인증
    key = os.getenv("ITS_API_KEY")

    # 2. 도로 유형(its = 일반도로, ex = 고속도로)
    road_type = "its"

    # 3. 관심 영역(경도 위도)
    minX, maxX = 120.95, 127.02
    minY, maxY = 30.55, 37.65
    getType = "json"        # 응답 형식

    # 4. API 파라미터 조립
    url_cctv = (
        f"https://openapi.its.go.kr:9443/cctvInfo"
        f"?apiKey={key}&type={road_type}&cctvType=1"
        f"&minX={minX}&maxX={maxX}"
        f"&minY={minY}&maxY={maxY}"
        f"&getType={getType}"
    )
    
    # 5. 요청
    response = urllib.request.urlopen(url_cctv)

    # 6. bytes => str
    str_req = response.read().decode("utf-8")

    # 7. str => dict
    dict_req = json.loads(str_req)

    # 8. dict => 데이터프레임
    cctv_play = pd.json_normalize(
        dict_req["response"]["data"]
    )

    # 9. CCTV 영상 출력
    return cctv_play["cctvurl"][cctv_index]
  
# index_in = int(input("인덱스를 입력하세요"))
# print(its_cctv(index_in))