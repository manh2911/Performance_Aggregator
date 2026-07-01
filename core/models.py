from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CampaignStats:
    campaign_id: str
    total_impressions: int = 0
    total_clicks: int = 0
    total_spend_cents: int = 0
    total_conversions: int = 0

    def add_row(self, impressions: int, clicks: int, spend_cents: int, conversions: int) -> None:
        self.total_impressions += impressions
        self.total_clicks += clicks
        self.total_spend_cents += spend_cents
        self.total_conversions += conversions

    @property
    def total_spend(self) -> float:
        # Accumulated in cents (int) at parse time to avoid float summation
        # drift over millions of rows; only converted to USD for display.
        return self.total_spend_cents / 100

    @property
    def ctr(self) -> float | None:
        if self.total_impressions == 0:
            return None
        return self.total_clicks / self.total_impressions

    @property
    def cpa(self) -> float | None:
        if self.total_conversions == 0:
            return None
        return self.total_spend / self.total_conversions
