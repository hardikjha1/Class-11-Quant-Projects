# AI Coding Agent Instructions

## Project Overview

Institutional quantitative trading development workspace focused on **risk management** and **backtesting tools** in Python.

## Development Standards

| Principle | Requirement |
|-----------|-------------|
| **Risk Management** | Prioritize strict risk management and fail-safes |
| **Code Quality** | Clean, PEP-8 standard Python formatting |
| **Documentation** | Always explain the mathematical logic |
| **Vocabulary** | Use professional finance terminology — never retail trading terms |

## Terminology Guidelines

Use institutional terminology:
- **Position sizing** → not "position size" or "lot size"
- **Risk per unit** → not "risk per share" or "risk per trade"
- **Drawdown** → not "loss" or "downside"
- **Execution parameters** → not "trade settings"
- **Take profit** → "target price" or "profit target"
- **Stop loss** → "loss limit" or "stop price"

## Project Structure

```
Risk_Calculators/
└── platt_risk_manager.py    # Position sizing calculator
```

## Key Files

- [platt_risk_manager.py](platt_risk_manager.py) — Core risk calculation engine

## Build & Test Commands

```bash
# Run the risk manager
python platt_risk_manager.py
```

## Mathematical Conventions

- Risk expressed as decimal of total capital (e.g., `0.0025` = 0.25%)
- Position size = `max_loss_usd / risk_per_unit`
- Risk-reward ratios expressed as `1:R` (e.g., 1:2 = 2:1 reward)

## Related Documentation

- Link any existing docs here once created (e.g., `docs/risk-methodology.md`)