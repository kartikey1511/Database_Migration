import statistics
import re
from typing import List, Any, Dict

class DataFingerprint:
    """Statistical characteristics of column values F = [R, L, U, H, P]."""
    def __init__(self, values: List[Any]):
        self.values = [v for v in values if v is not None]
        self.count = len(self.values)
        if not self.values:
            self.fingerprint = {"R": 0, "L": 0, "U": 0, "H": 0, "P": {}}
            return

        self.fingerprint = {
            "R": self._estimate_pattern_score(),
            "L": self._average_length(),
            "U": self._uniqueness_ratio(),
            "H": self._entropy(),
            "P": self._empirical_distribution()
        }

    def _estimate_pattern_score(self) -> float:
        """R: Pattern structure score (e.g., regex matching)."""
        if all(isinstance(v, (int, float)) for v in self.values): return 0.8
        if all(re.match(r'^\d{4}-\d{2}-\d{2}', str(v)) for v in self.values): return 0.9
        return 0.2

    def _average_length(self) -> float:
        """L: Average length of values."""
        return statistics.mean([len(str(v)) for v in self.values])

    def _uniqueness_ratio(self) -> float:
        """U: Uniqueness ratio."""
        return len(set(self.values)) / self.count

    def _entropy(self) -> float:
        """H: Information entropy (simplified)."""
        import math
        counts = {}
        for v in self.values: counts[v] = counts.get(v, 0) + 1
        probs = [c/self.count for c in counts.values()]
        return -sum(p * math.log2(p) for p in probs)

    def _empirical_distribution(self) -> Dict[str, float]:
        """P: Empirical distribution (simplified as top types)."""
        types = [type(v).__name__ for v in self.values]
        return {t: types.count(t)/self.count for t in set(types)}

class DataSimilarity:
    """Computes S_data based on fingerprint comparison."""
    def compute(self, f1: Dict, f2: Dict) -> float:
        # S_L: Average Length Similarity
        max_l = max(f1['L'], f2['L'])
        s_l = 1 - (abs(f1['L'] - f2['L']) / max_l) if max_l > 0 else 1.0
        
        # S_U: Uniqueness Similarity
        s_u = 1 - abs(f1['U'] - f2['U'])
        
        # Weighted combination capturing structural/probabilistic traits
        return 0.4 * s_l + 0.4 * s_u + 0.2 * (1.0 if f1['R'] == f2['R'] else 0.5)
