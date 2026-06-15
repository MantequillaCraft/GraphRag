from datetime import datetime, timezone
from graphiti_core import Graphiti
from graphiti_core.llm_client.config import LLMConfig
from graphiti_core.llm_client.openai_generic_client import OpenAIGenericClient
from graphiti_core.embedder.openai import OpenAIEmbedder, OpenAIEmbedderConfig
from graphiti_core.cross_encoder.openai_reranker_client import OpenAIRerankerClient
from graphiti_core.nodes import EpisodeType
from graphiti_core.utils.bulk_utils import RawEpisode

from app.core import settings


class GraphitiService:
    graphiti: Graphiti

    def check_settings(self):
        return all(
            [
                settings.neo4j_uri,
                settings.neo4j_user,
                settings.neo4j_password,
                settings.llm_provider,
                settings.llm_model,
                settings.llm_base_url,
                settings.embedding_provider,
                settings.embedding_model,
                settings.embedding_dim,
                settings.embedding_base_url,
            ]
        )

    def initialize_client(self):
        llm_config = LLMConfig(
            api_key="ollama",
            model=settings.llm_model,
            small_model=settings.llm_model,
            base_url=settings.llm_base_url,
        )

        llm_client = OpenAIGenericClient(config=llm_config)

        self.graphiti = Graphiti(
            uri=settings.neo4j_uri,
            user=settings.neo4j_user,
            password=settings.neo4j_password,
            llm_client=llm_client,
            embedder=OpenAIEmbedder(
                config=OpenAIEmbedderConfig(
                    api_key="ollama",
                    embedding_model=settings.embedding_model,
                    embedding_dim=settings.embedding_dim,
                    base_url=settings.embedding_base_url,
                )
            ),
            cross_encoder=OpenAIRerankerClient(
                client=llm_client,
                config=llm_config,
            ),
        )

    async def build_indices(self):
        await self.graphiti.build_indices_and_constraints()

    async def add_espisode(
        self,
        kb_id: str,
        document_id: str,
        filename: str,
        content_type: str,
        chunks: list[str],
    ) -> bool:
        try:
            episodes = [
                RawEpisode(
                    name=filename,
                    content=chunk,
                    source_description=content_type,
                    source=EpisodeType.text,
                    reference_time=datetime.now(timezone.utc),
                )
                for chunk in chunks
            ]

            await self.graphiti.add_episode_bulk(episodes, group_id=kb_id)
            return True
        except Exception:
            return False


service = GraphitiService()
