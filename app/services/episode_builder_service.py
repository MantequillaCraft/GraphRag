from app.models import EpisodeDraft


class EpisodeBuilderService:
    async def build_episode(
        self,
        kb_id: str,
        document_id: str,
        filename: str,
        content_type: str,
        chunks: list[str],
    ) -> list[EpisodeDraft]:
        episodes = []

        metadata = {
            "kb_id": kb_id,
            "document_id": document_id,
            "filename": filename,
            "content_type": content_type,
        }
        for chunk in chunks:
            episodes.append(
                EpisodeDraft(
                    name=f"document:{document_id}:{filename}",
                    episode_body=chunk,
                    metadata=metadata,
                )
            )

        return episodes


service = EpisodeBuilderService()
