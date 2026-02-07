import json
from migration_framework.flow_engine.engine import FlowEngine, FlowUnit
from migration_framework.flow_engine.operators import BaseOperator
from migration_framework.schema_graph.graph import SchemaGraph
from migration_framework.similarity_engine.data_fingerprint import DataFingerprint
from migration_framework.alignment_engine.fusion import AlignmentEngine

def run_demo():
    print("--- AI-Assisted Data Migration Demo ---")
    
    # 1. Setup Source and Target Schema Graphs
    source_g = SchemaGraph()
    source_g.add_table("users")
    source_g.add_column("users", "id", {"data_type": "int", "is_pk": True})
    source_g.add_column("users", "user_name", {"data_type": "string", "is_pk": False})
    
    target_g = SchemaGraph()
    target_g.add_table("accounts")
    target_g.add_column("accounts", "acc_id", {"data_type": "int", "is_pk": True})
    target_g.add_column("accounts", "username", {"data_type": "string", "is_pk": False})
    
    # 2. Mock Data Fingerprints
    # (In real use, these would be generated from actual DB data)
    s_f = {
        "users.id": DataFingerprint([1, 2, 3, 4, 5]).fingerprint,
        "users.user_name": DataFingerprint(["alice", "bob", "charlie"]).fingerprint
    }
    t_f = {
        "accounts.acc_id": DataFingerprint([10, 11, 12]).fingerprint,
        "accounts.username": DataFingerprint(["ali", "robert", "chuck"]).fingerprint
    }
    
    # 3. Alignment
    engine = AlignmentEngine()
    mappings = engine.match_schemas(source_g, target_g, s_f, t_f)
    
    print("\n[Schema Alignment Results]")
    for m in mappings:
        print(f"{m['source']} -> {m['target']} | Conf: {m['confidence']:.2f} | Action: {m['action']}")

    # 4. Flow Execution Example
    print("\n[Data Migration Flow Execution]")
    class RenameOp(BaseOperator):
        def process(self, unit: FlowUnit) -> FlowUnit:
            # Example transformation: rename field in content
            content = unit.content
            if 'user_name' in content:
                content['username'] = content.pop('user_name')
            return FlowUnit(content, unit.attributes)

    flow = FlowEngine()
    flow.add_operator(RenameOp("RenameUser"))
    
    input_unit = FlowUnit({"id": 1, "user_name": "Antigravity"})
    output_unit = flow.run_sequential(input_unit)
    
    print(f"Input: {input_unit.content}")
    print(f"Output: {output_unit.content}")

if __name__ == "__main__":
    run_demo()
