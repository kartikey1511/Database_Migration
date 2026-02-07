from ..schema_graph.graph import SchemaGraph

class StructuralSimilarity:
    """S_struct = 0.4*K_ij + 0.3*R_ij + 0.3*D_ij."""
    def compute(self, g_source: SchemaGraph, g_target: SchemaGraph, source_id: str, target_id: str) -> float:
        meta1 = g_source.get_column_metadata(source_id)
        meta2 = g_target.get_column_metadata(target_id)
        
        # D_ij: Data type compatibility
        s_d = 1.0 if meta1.get('data_type') == meta2.get('data_type') else 0.5
        
        # K_ij: Key compatibility (PK/FK status)
        s_k = 1.0 if meta1.get('is_pk') == meta2.get('is_pk') else 0.0
        
        # R_ij: Relationship preservation (simplified)
        # Check if neighbors in source have potential matches in target neighbors
        s_r = 0.5 # Default for this mock
        
        return 0.4 * s_k + 0.3 * s_r + 0.3 * s_d
