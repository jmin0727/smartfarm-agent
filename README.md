# 스마트팜 온실 운영 Agent

온실 센서와 작물 이미지로 이상을 찾고, Agent가 조치를 제안하면 사람이 승인해 기록하는 웹 서비스입니다. 주 작물은 딸기, 두 번째 모드는 토마토입니다.

팀 공통 기준은 [AGENTS.md](AGENTS.md), 결정한 이유는 [docs/DECISIONS.md](docs/DECISIONS.md)에 있습니다.

## 실행 준비 (Windows, PyCharm)

가상환경은 새로 만들지 않고 `C:\IT\python_workspace\.venv`를 그대로 씁니다. PyCharm으로 `python_workspace`를 연 뒤, 아래쪽 Terminal에서 실행합니다.

```bat
git clone https://github.com/jmin0727/smartfarm-agent.git
cd smartfarm-agent
copy .env.example .env
```

`.env`를 열어 `DB_PASSWORD`에 비밀번호를 적고 저장합니다. Docker Desktop을 켠 뒤 이어서 실행합니다.

```bat
docker compose up -d
python check_env.py
```

`DB`, `Tables`, `Kafka`가 모두 `True`면 준비가 끝난 것입니다.

PyCharm에서 `smartfarm-agent` 폴더를 오른쪽 클릭 → Mark Directory as → Sources Root를 한 번 눌러 둡니다. 그래야 하위 폴더의 코드도 `config.py`를 불러올 수 있습니다.

- `No module named ...` 오류가 나면 그 라이브러리만 설치합니다. 기존 환경에서 `pip install -r requirements.txt`는 실행하지 않습니다. 다른 수업 코드가 쓰는 버전까지 바뀔 수 있습니다.
- MLflow를 쓰는 사람만 설치합니다: `pip install mlflow==3.19.0`

<details><summary>수업 환경이 없는 새 PC에서 실행할 때</summary>

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

</details>

## 폴더와 담당

| 폴더 | 내용 | 담당 |
|---|---|---|
| preprocess | 전처리 | 홍안, 태임 |
| ml | 온도 예측, 이상 감지, 이미지 | 새온 |
| agent | Agent와 도구 함수 | 홍안, 정민 |
| web | 화면과 조회 API, 상황 버튼 | 태임 |
| pipeline | 센서 재생, 상황 만들기, 드리프트, 재학습 | 정민 |
| notebooks | 실험용 노트북 | 각자 |
| docs | 결정과 문제 해결 기록 | 함께 |

`data/`, `models/`, `.env`는 GitHub에 올리지 않습니다.
