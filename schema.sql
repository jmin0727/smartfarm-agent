CREATE TABLE sensor_data (          -- 센서 값
    crop         TEXT,              -- strawberry / tomato
    farm_id      TEXT,
    measured_at  TIMESTAMP,
    temp_in      REAL,              -- 내부 온도
    temp_out     REAL,              -- 외부 온도
    humidity     REAL,              -- 내부 습도
    solar        REAL,              -- 일사량
    fan          REAL,              -- 환기팬 작동 값
    source       TEXT DEFAULT 'replay',   -- replay: 실제 과거 데이터, sim: 화면에서 만든 값
    PRIMARY KEY (farm_id, measured_at, source)
);
CREATE TABLE alerts (               -- 이상 알림
    id             SERIAL PRIMARY KEY,
    crop           TEXT,
    farm_id        TEXT,
    detected_at    TIMESTAMP,
    kind           TEXT,            -- temp / humidity / image
    value          REAL,            -- 실제 값
    expected       REAL,            -- 모델이 예측한 값
    model_version  TEXT,
    source         TEXT DEFAULT 'replay'
);
CREATE TABLE proposals (            -- Agent 제안
    id          SERIAL PRIMARY KEY,
    alert_id    INTEGER REFERENCES alerts(id),
    cause       TEXT,
    action      TEXT,
    evidence    TEXT,
    status      TEXT DEFAULT 'pending',   -- pending / approved / rejected
    decided_at  TIMESTAMP
);
CREATE TABLE journal (              -- 영농일지
    id           SERIAL PRIMARY KEY,
    proposal_id  INTEGER REFERENCES proposals(id),
    content      TEXT,
    created_at   TIMESTAMP DEFAULT now()
);
