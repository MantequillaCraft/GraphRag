class ChunkService:
    def __init__(self, chunk_size: int = 1500, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_text(self, cleaned_text: str) -> list[str]:
        if not cleaned_text:
            return []

        step = self.chunk_size - self.chunk_overlap
        return [
            cleaned_text[i : i + self.chunk_size]
            for i in range(0, len(cleaned_text), step)
        ]


service = ChunkService()
