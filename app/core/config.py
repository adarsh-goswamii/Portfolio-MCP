from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://portfolio:portfolio@localhost:5433/portfolio"
    APP_ENV: str = "development"
    S3_BUCKET: str = "portfolio-resumes"
    AWS_REGION: str = "ap-south-1"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
