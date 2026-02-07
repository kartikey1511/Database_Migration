from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Callable

@dataclass
class FlowUnit:
    """Represents F = (C, A) where C is content and A is attributes."""
    content: Any  # Records or binary payload
    attributes: Dict[str, Any] = field(default_factory=dict)  # Metadata for routing/auditing

class BaseOperator:
    """Base class for transformation operators Tv: F -> F."""
    def __init__(self, name: str):
        self.name = name

    def process(self, flow_unit: FlowUnit) -> FlowUnit:
        raise NotImplementedError("Subclasses must implement process")

    def __call__(self, flow_unit: FlowUnit) -> FlowUnit:
        return self.process(flow_unit)
