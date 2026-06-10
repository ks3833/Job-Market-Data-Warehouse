import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("../data/postings.csv")

df = df[
    [
        "job_id",
        "company_id",
        "title",
        "location",
        "max_salary",
        "med_salary",
        "min_salary",
        "views",
        "applies",
        "remote_allowed",
        "formatted_work_type",
        "formatted_experience_level",
        "listed_time"
    ]
]

engine = create_engine(
    "postgresql+psycopg2://postgres:kiran%40223905@localhost:5432/job_market_dw"
)

df.to_sql(
    "fact_job_postings",
    engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully!")