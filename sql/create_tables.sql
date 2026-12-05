CREATE TABLE IF NOT EXISTS departures (
    journey_id        TEXT        NOT NULL,
    station_eva       TEXT        NOT NULL,
    train             TEXT,
    category          TEXT,
    train_type        TEXT,
    operator_id       TEXT,
    destination_eva   TEXT,
    planned_time      TIMESTAMPTZ NOT NULL,
    actual_time       TIMESTAMPTZ,
    delay_min         NUMERIC,
    time_type         TEXT,
    planned_platform  TEXT,
    actual_platform   TEXT,
    platform_changed  BOOLEAN,
    fetched_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (journey_id, station_eva)
);