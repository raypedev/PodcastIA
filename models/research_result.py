from dataclasses import dataclass
from datetime import datetime


@dataclass
class ResearchResult:

    topic: str

    summary: str

    created_at: datetime