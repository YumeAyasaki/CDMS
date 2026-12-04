import os

from dotenv import load_dotenv
from pydantic import BaseModel
from sqlalchemy.engine import URL

class Settings(BaseModel):
    database_url: str

    @classmethod
    def from_environment(cls) -> Settings:
        load_dotenv()
        database_url: str | None = os.getenv("DATABASE_URL")
        if database_url is None:
            # Default value
            database_url = URL.create(
                drivername="postgresql+psycopg",
                username=os.getenv("POSTGRES_USER", "ksynerx"),
                password=os.getenv("POSTGRES_PASSWORD", "ksynerx"),
                host=os.getenv("POSTGRES_HOST", "localhost"),
                port=int(os.getenv("POSTGRES_PORT", "5432")),
                database=os.getenv("POSTGRES_DB", "ksynerx"),
            ).render_as_string(hide_password=False)
        return cls(database_url=database_url)