# 프로젝트 전체에서 함께 쓰는 설정입니다.
# 주소나 작물 이름을 바꿀 때는 이 파일만 고칩니다.
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()                                   # .env 읽기

# ---- 폴더 ----
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"

# ---- DB, Kafka ----
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_URL = f"postgresql+psycopg2://farm:{DB_PASSWORD}@localhost:5432/smartfarm"
KAFKA_SERVER = "localhost:9092"
KAFKA_TOPIC = "sensor-events"

# ---- 작물 모드 (작물이 늘면 여기에 한 줄 추가) ----
CROPS = {
    "strawberry": {"name": "딸기",   "temp_model": MODEL_DIR / "strawberry_temp.joblib"},
    "tomato":     {"name": "토마토", "temp_model": MODEL_DIR / "tomato_temp.joblib"},
}
