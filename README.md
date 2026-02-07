# AI-Assisted Intelligent Data Migration Framework

An implementation of the flow-oriented optimization and knowledge graph framework for enterprise data migration, based on the **DAC_202** research report.

## 🚀 Overview

This framework formulates database migration as a **similarity-based global optimization problem**. It moves away from static mapping rules toward an intelligent, signal-fused system that handles schema heterogeneity, structural differences, and relational constraints automatically.

## 🏗️ Architecture

The system is built on two primary pillars:

### 1. Flow-Oriented Processing
Data moves through a directed graph $G = (V, E)$ of processing operators.
- **Representation**: Each unit is $F = (C, A)$ where $C$ is content and $A$ contains metadata.
- **Stability**: Implements a backpressure mechanism to regulate flow when queue growth $|Q|$ exceeds a stability threshold $\theta$.

### 2. Multi-Signal Similarity Framework
Schema alignment is achieved by fusing three independent evidence sources:
- **Semantic Similarity ($S^{sem}$)**: Cosine similarity of column identifier embeddings.
- **Data Similarity ($S^{data}$)**: Statistical fingerprinting ($F = [R, L, U, H, P]$) evaluating patterns, length, uniqueness, and entropy.
- **Structural Similarity ($S^{struct}$)**: Preservation of relational graph context (PK/FK consistency and data type compatibility).

## 📂 Directory Structure

```text
migration_framework/
├── flow_engine/        # Core execution and operator logic
│   ├── engine.py       # FlowEngine and FlowQueue (G = (V, E))
│   └── operators.py    # BaseOperator and FlowUnit (F = (C, A))
├── schema_graph/       # Knowledge Graph representation
│   └── graph.py        # SchemaGraph (Gs = (N, R)) using NetworkX
├── similarity_engine/  # Signal computation modules
│   ├── semantic.py     # Embedding-based similarity
│   ├── data_fingerprint.py # Fingerprinting and statistical comparison
│   └── structural.py   # Relational and constraint matching
└── alignment_engine/   # Decision and fusion logic
    └── fusion.py       # M_ij Fusion and confidence interpretation
```

## 🧮 Decision Logic

The final mapping confidence $M_{ij}$ is calculated via weighted linear fusion:
$$M_{ij} = 0.45 S^{sem}_{ij} + 0.35 S^{data}_{ij} + 0.20 S^{struct}_{ij}$$

Based on the confidence score $c_i$, the system suggests actions:
| Confidence ($c_i$) | Action | Description |
| :--- | :--- | :--- |
| $> 0.9$ | **Auto-map** | Reliable match, processed automatically. |
| $0.75 - 0.9$ | **Review** | Likely match, requires human-in-the-loop review. |
| $< 0.75$ | **Manual** | Low confidence, requires manual intervention. |

## 💻 Get Started

Run the demo script to see the framework in action:

```bash
python3 demo.py
```

This demo showcases:
1. Knowledge Graph construction for source and target schemas.
2. Signal fusion and automated schema alignment results.
3. Flow-based data transformation (renaming fields during migration).

## 🛠️ Requirements
- Python 3.8+
- NetworkX (for SchemaGraph)

> [!NOTE]
> This version uses mock semantic embeddings and basic statistical calculations. For production use, integrate a pre-trained transformer model (e.g., BERT/RoBERTa) for embeddings and link to actual JDBC/SQL data sources for fingerprinting.
