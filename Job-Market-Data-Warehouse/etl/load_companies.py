import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("../companies/companies.csv")

df = df[
    [
        "company_id",
        "name",
        "company_size",
        "state",
        "country",
        "city"
    ]
]

engine = create_engine(
    "postgresql+psycopg2://postgres:kiran%40223905@localhost:5432/job_market_dw"
)

df.to_sql(
    "dim_company",
    engine,
    if_exists="replace",
    index=False
)

print("Companies loaded successfully!")