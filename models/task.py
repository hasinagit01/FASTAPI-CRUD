from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Task:
    id: Optional[int]  # None pour les tâches non encore persistées
    title: str
    description: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None