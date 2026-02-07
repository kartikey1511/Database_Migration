from typing import List, Dict
from .similarity_engine.semantic import SemanticSimilarity
from .similarity_engine.data_fingerprint import DataSimilarity
from .similarity_engine.structural import StructuralSimilarity
from .schema_graph.graph import SchemaGraph

class AlignmentEngine:
    """Fuses signals and interprets confidence for automated decision control."""
    def __init__(self, w_sem=0.45, w_data=0.35, w_struct=0.20):
        self.w_sem = w_sem
        self.w_data = w_data
        self.w_struct = w_struct
        
        self.sem_engine = SemanticSimilarity()
        self.data_engine = DataSimilarity()
        self.struct_engine = StructuralSimilarity()

    def get_confidence(self, source_id: str, target_id: str, 
                       g_source: SchemaGraph, g_target: SchemaGraph,
                       f_source: Dict, f_target: Dict) -> float:
        """M_ij = w1*S_sem + w2*S_data + w3*S_struct."""
        s_sem = self.sem_engine.compute(source_id, target_id)
        s_data = self.data_engine.compute(f_source, f_target)
        s_struct = self.struct_engine.compute(g_source, g_target, source_id, target_id)
        
        return self.w_sem * s_sem + self.w_data * s_data + self.w_struct * s_struct

    def interpret_confidence(self, confidence: float) -> str:
        """Delta(ci) interpretion."""
        if confidence > 0.9:
            return "Auto-map"
        elif 0.75 <= confidence <= 0.9:
            return "Review"
        else:
            return "Manual"

    def match_schemas(self, g_source: SchemaGraph, g_target: SchemaGraph,
                      fingerprints_source: Dict[str, Dict],
                      fingerprints_target: Dict[str, Dict]) -> List[Dict]:
        results = []
        source_cols = g_source.get_columns()
        target_cols = g_target.get_columns()
        
        for s_col in source_cols:
            best_match = None
            max_conf = -1.0
            
            for t_col in target_cols:
                conf = self.get_confidence(
                    s_col, t_col, g_source, g_target, 
                    fingerprints_source[s_col], fingerprints_target[t_col]
                )
                if conf > max_conf:
                    max_conf = conf
                    best_match = t_col
            
            results.append({
                "source": s_col,
                "target": best_match,
                "confidence": max_conf,
                "action": self.interpret_confidence(max_conf)
            })
        return results
