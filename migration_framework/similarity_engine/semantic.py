import math
from typing import Dict, List

class SemanticSimilarity:
    """Implements S_sem using cosine similarity on embeddings."""
    def __init__(self):
        # In a real system, this would use a pre-trained model
        self.cache: Dict[str, List[float]] = {}

    def _get_mock_embedding(self, text: str) -> List[float]:
        """Simple mock embedding based on character counts for demonstration."""
        chars = sorted(list(set("abcdefghijklmnopqrstuvwxyz")))
        vec = [text.lower().count(c) for c in chars]
        norm = math.sqrt(sum(x*x for x in vec))
        return [x/norm if norm > 0 else 0 for x in vec]

    def compute(self, source_id: str, target_id: str) -> float:
        v1 = self._get_mock_embedding(source_id.split('.')[-1])
        v2 = self._get_mock_embedding(target_id.split('.')[-1])
        
        dot_product = sum(a*b for a, b in zip(v1, v2))
        # Since v1, v2 are normalized, cosine similarity is just the dot product
        return max(0.0, min(1.0, dot_product))
