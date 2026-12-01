from __future__ import annotations
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_EVEN, getcontext

getcontext().prec = 28
Q8 = Decimal("0.00000001")

def D(x) -> Decimal:
    return x if isinstance(x, Decimal) else Decimal(str(x))

@dataclass
class FundLedger:
    """Contabilidade por cotas (NAV). Aporte/resgate NUNCA altera a rentabilidade (TWR)."""
    cash: Decimal
    shares: Decimal
    positions: dict[str, Decimal] = field(default_factory=dict)

    @classmethod
    def start(cls, capital) -> "FundLedger":
        c = D(capital)
        return cls(cash=c, shares=c)

    def nav(self, prices: dict[str, Decimal]) -> Decimal:
        mtm = sum((q * D(prices[t]) for t, q in self.positions.items()), Decimal(0))
        return self.cash + mtm

    def share_value(self, prices) -> Decimal:
        return (self.nav(prices) / self.shares).quantize(Q8, ROUND_HALF_EVEN)

    def deposit(self, amount, prices) -> Decimal:
        px, a = self.share_value(prices), D(amount)
        new = (a / px).quantize(Q8, ROUND_HALF_EVEN)
        self.cash += a
        self.shares += new
        return new

    def buy(self, ticker, qty, price, cost=0) -> None:
        total = D(qty) * D(price) + D(cost)
        if total > self.cash:
            raise ValueError("caixa insuficiente")
        self.cash -= total
        self.positions[ticker] = self.positions.get(ticker, Decimal(0)) + D(qty)
