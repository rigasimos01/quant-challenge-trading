# quant-challenge-trading
Basketball game live trading simulation

My  strategy calculates home team win probability using advanced basketball analytics with balanced risk management. I maintain 1.2-point minimum edge thresholds, reducing to 0.7 points only in final 5 minutes. Trading uses conservative Kelly criterion sizing (5% factor) with strict limits: 30% total capital exposure, 8% maximum per trade, and $30,000 absolute cap. Multiple safeguards prevent overexposure including capital minimums, spread limits, and graduated position sizing. Mid-game entry provides modest 20% aggressiveness boost while estimating missing stats. I execute strong edges (>3 points) via market orders, others via conservative limit orders, ensuring consistent profits while protecting capital.

## Important Note
This code requires the official Quant Challenge 2025 trading infrastructure to function properly. The trading functions (`place_market_order`, `place_limit_order`, `cancel_order`) are placeholder stubs that get replaced by the actual exchange engine during competition execution. Local testing requires the competition's sandbox environment.
