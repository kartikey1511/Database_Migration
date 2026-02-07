from typing import List, Dict, Set, Any
import networkx as nx

class SchemaGraph:
    """Represents a database schema as a Knowledge Graph Gs = (N, R)."""
    def __init__(self):
        self.graph = nx.MultiDiGraph()

    def add_table(self, table_name: str, metadata: Dict[str, Any] = None):
        self.graph.add_node(table_name, type='table', **(metadata or {}))

    def add_column(self, table_name: str, column_name: str, metadata: Dict[str, Any] = None):
        node_id = f"{table_name}.{column_name}"
        self.graph.add_node(node_id, type='column', name=column_name, **(metadata or {}))
        # Relationship: table-column containment
        self.graph.add_edge(table_name, node_id, relation='contains')

    def add_foreign_key(self, source_col: str, target_col: str):
        """Relationship: primary and foreign key dependencies."""
        self.graph.add_edge(source_col, target_col, relation='references')

    def get_columns(self) -> List[str]:
        return [n for n, d in self.graph.nodes(data=True) if d.get('type') == 'column']

    def get_column_metadata(self, column_id: str) -> Dict[str, Any]:
        return self.graph.nodes[column_id]
