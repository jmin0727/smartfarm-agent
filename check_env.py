# 환경 세팅이 끝났는지 확인합니다.  실행: python check_env.py
from sqlalchemy import create_engine, inspect
from kafka import KafkaProducer

from config import DB_URL, KAFKA_SERVER

# 1) DB에 접속해서 테이블 목록 가져오기
tables = inspect(create_engine(DB_URL)).get_table_names()
print("DB     : True")
print("Tables :", {"sensor_data", "alerts", "proposals", "journal"} <= set(tables))

# 2) Kafka에 메시지 하나 보내기
producer = KafkaProducer(bootstrap_servers=KAFKA_SERVER)
producer.send("env-check", b"hello").get(timeout=10)
print("Kafka  : True")
