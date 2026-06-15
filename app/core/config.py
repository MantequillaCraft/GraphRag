import os

from dotenv import load_dotenv
from typing import Literal
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    app_name: str
    environment: Literal["development", "testing", "production"]
    debug: bool
    api_version: str

    # Neo4j
    neo4j_user: str
    neo4j_password: str
    neo4j_uri: str

    # LLM
    llm_provider: str
    llm_model: str
    llm_base_url: str

    # Embeddings
    embedding_provider: str
    embedding_model: str
    embedding_dim: int
    embedding_base_url: str


settings = Settings(
    app_name=os.getenv("APP_NAME"),
    environment=os.getenv("ENVIRONMENT"),
    debug=os.getenv("DEBUG"),
    api_version=os.getenv("API_VERSION"),
    neo4j_uri=os.getenv("NEO4J_URI"),
    neo4j_user=os.getenv("NEO4J_USER"),
    neo4j_password=os.getenv("NEO4J_PASSWORD"),
    llm_provider=os.getenv("LLM_PROVIDER"),
    llm_model=os.getenv("LLM_MODEL"),
    llm_base_url=os.getenv("LLM_BASE_URL"),
    embedding_provider=os.getenv("EMBEDDING_PROVIDER"),
    embedding_model=os.getenv("EMBEDDING_MODEL"),
    embedding_dim=int(os.getenv("EMBEDDING_DIM")),
    embedding_base_url=os.getenv("EMBEDDING_BASE_URL"),
)
