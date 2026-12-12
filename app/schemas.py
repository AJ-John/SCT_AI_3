from datetime import date
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

class LineItem(BaseModel):
    model_config = ConfigDict(extra="forbid")
    description: str
    quantity: Decimal | None = None
    unit_price: Decimal | None = None
    total: Decimal | None = None

class DocumentData(BaseModel):
    model_config = ConfigDict(extra="forbid")
    document_type: Literal["invoice", "receipt", "handwritten_note", "diagram", "unknown"]
    document_date: date | None = None
    currency: str | None = Field(default=None, pattern=r"^[A-Z]{3}$")
    vendor_or_source: str | None = None
    document_number: str | None = None
    line_items: list[LineItem] = Field(default_factory=list)
    total: Decimal | None = None
    notes: list[str] = Field(default_factory=list)
    confidence: float = Field(ge=0, le=1)
    needs_review: bool = False
    review_reason: str | None = None
