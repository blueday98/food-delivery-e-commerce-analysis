"""
04. 카탈로그 품질 점검 자동화

03에서 사람이 순서대로 실행했던 핵심 검사를
SQL과 Python으로 한 번에 실행하고 점검 목록을 저장한다.
"""

from pathlib import Path
import sqlite3

import pandas as pd

BASE_DIR= Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data/raw/dirty_100k"
SQL_PATH = BASE_DIR / "sql/catalog_quality_checks.sql"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# 개발 중 경로 확인용
# print(DATA_DIR.exists(), SQL_PATH.exists(), OUTPUT_DIR.exists())

TABLE_NAMES = [
    "menu_items",
    "order_items",
    "modifier_groups",
    "modifier_options",
    "order_item_modifiers",
]

conn = sqlite3.connect(":memory:")

for table_name in TABLE_NAMES:
    df = pd.read_csv(DATA_DIR / f"{table_name}.csv")
    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

# 개발 중 SQLite 테이블 생성 확인용
# tables = pd.read_sql_query(
#     "SELECT name FROM sqlite_master WHERE type = 'table';",
#     conn
# )

# print(tables)

sql_query = SQL_PATH.read_text(encoding="utf-8")

issues = pd.read_sql_query(
    sql_query,
    conn
)

summary = (
    issues.groupby(["priority", "issue"])
    .size()
    .reset_index(name="count")
)

print(summary)
print("전체 점검 대상:", len(issues))

issues.to_csv(
    OUTPUT_DIR / "catalog_quality_issues.csv",
    index=False,
    encoding="utf-8-sig"
)

summary.to_csv(
    OUTPUT_DIR / "catalog_quality_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

conn.close()

print("점검 결과 저장 완료")