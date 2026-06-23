import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("weather_api.csv")

engine = create_engine(
    "postgresql://saikiran@localhost:5432/saikiran"
)

df.to_sql(
    "weather_api_data",
    engine,
    if_exists="append",
    index=False
)

print("Weather data loaded successfully!")
