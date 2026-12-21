from typing import TypedDict

class MarketingState(TypedDict):
    task: str
    research: str
    draft: str
    review: str
    revision_count: int
    next: str