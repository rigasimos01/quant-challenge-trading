"""
Quant Challenge 2025

Conservative algorithmic trading strategy for basketball win probability
"""

from enum import Enum
from typing import Optional, Dict, List, Tuple
import math

class Side(Enum):
    BUY = 0
    SELL = 1

class Ticker(Enum):
    TEAM_A = 0

def place_market_order(side: Side, ticker: Ticker, quantity: float) -> None:
    """Place a market order."""
    return

def place_limit_order(side: Side, ticker: Ticker, quantity: float, price: float, ioc: bool = False) -> int:
    """Place a limit order."""
    return 0

def cancel_order(ticker: Ticker, order_id: int) -> bool:
    """Cancel an order."""
    return 0

class Strategy:
    """Conservative basketball trading strategy with comprehensive risk management."""

    def reset_state(self) -> None:
        """Reset strategy state."""
        # Market state
        self.market_price = 50.0
        self.bid_price = 49.0
        self.ask_price = 51.0
        self.spread = 2.0
        
        # Capital management
        self.capital = 100000.0
        self.position = 0.0
        self.unrealized_pnl = 0.0
        self.max_position_value = 30000.0  # Conservative 30% exposure
        
        # Game state
        self.home_score = 0
        self.away_score = 0
        self.time_remaining = 2880.0
        self.period = 1
        self.game_active = False
        self.game_ended = False
        
        # Advanced analytics
        self.possession_count = 0
        self.home_possessions = 0
        self.away_possessions = 0
        self.home_field_goals_made = 0
        self.away_field_goals_made = 0
        self.home_field_goals_attempted = 0
        self.away_field_goals_attempted = 0
        self.home_three_pointers_made = 0
        self.away_three_pointers_made = 0
        self.home_free_throws_made = 0
        self.away_free_throws_made = 0
        self.home_turnovers = 0
        self.away_turnovers = 0
        self.home_fouls = 0
        self.away_fouls = 0
        
        # Momentum and situational factors
        self.recent_events = []  # Last 20 events
        self.scoring_runs = {'home': 0, 'away': 0}  # Current scoring runs
        self.timeout_usage = {'home': 0, 'away': 0}
        self.foul_trouble = {'home': 0, 'away': 0}
        
        # Trading controls - Balanced approach
        self.min_edge = 1.2  # Moderate threshold for reasonable trade frequency
        self.max_single_trade = 600.0
        self.position_sizing_factor = 0.05  # Conservative Kelly sizing
        self.trade_frequency_boost = 1.0  # Multiplier for mid-game entry
        self.max_total_exposure = 30000.0  # 30% max total exposure
        
        print("Conservative strategy initialized")

    def __init__(self) -> None:
        """Initialize strategy."""
        self.reset_state()

    def initialize_mid_game_state(self) -> None:
        """Adjust strategy for mid-game entry with limited historical data."""
        if self.time_remaining < 2880.0:  # Mid-game entry
            print(f"Mid-game entry detected at {(2880-self.time_remaining)/60:.1f} minutes")
            
            # Boost trading aggressiveness for catch-up - but limited
            self.trade_frequency_boost = 1.2  # Modest boost
            self.min_edge *= 0.8  # Moderate edge reduction
            
            # Estimate missing stats based on current game state
            estimated_possessions = max(1, (2880 - self.time_remaining) / 24)  # ~24 sec per possession
            
            if self.home_score > 0 or self.away_score > 0:
                # Estimate shooting efficiency from current scores
                total_points = self.home_score + self.away_score
                estimated_shots = total_points / 1.1  # Rough NBA average
                
                # Distribute shots proportionally
                if total_points > 0:
                    home_ratio = self.home_score / total_points
                    self.home_field_goals_attempted = int(estimated_shots * home_ratio)
                    self.away_field_goals_attempted = int(estimated_shots * (1 - home_ratio))
                    self.home_field_goals_made = int(self.home_field_goals_attempted * 0.45)  # NBA average
                    self.away_field_goals_made = int(self.away_field_goals_attempted * 0.45)
            
            # Estimate possessions
            self.home_possessions = int(estimated_possessions / 2)
            self.away_possessions = int(estimated_possessions / 2)

    def update_game_stats(self, event_type: str, home_away: str, shot_type: Optional[str] = None) -> None:
        """Update comprehensive game statistics."""
        
        # Track possessions (simplified)
        if event_type in ["SCORE", "MISSED", "TURNOVER"]:
            self.possession_count += 1
            if home_away == "home":
                self.home_possessions += 1
            elif home_away == "away":
                self.away_possessions += 1
        
        # Field goal tracking
        if event_type == "SCORE":
            if home_away == "home":
                self.home_field_goals_made += 1
                self.home_field_goals_attempted += 1
                if shot_type == "THREE_POINT":
                    self.home_three_pointers_made += 1
                elif shot_type == "FREE_THROW":
                    self.home_free_throws_made += 1
            elif home_away == "away":
                self.away_field_goals_made += 1
                self.away_field_goals_attempted += 1
                if shot_type == "THREE_POINT":
                    self.away_three_pointers_made += 1
                elif shot_type == "FREE_THROW":
                    self.away_free_throws_made += 1
        
        elif event_type == "MISSED":
            if home_away == "home":
                self.home_field_goals_attempted += 1
            elif home_away == "away":
                self.away_field_goals_attempted += 1
        
        # Turnovers and fouls
        if event_type == "TURNOVER":
            if home_away == "home":
                self.home_turnovers += 1
            elif home_away == "away":
                self.away_turnovers += 1
        
        if event_type == "FOUL":
            if home_away == "home":
                self.home_fouls += 1
            elif home_away == "away":
                self.away_fouls += 1

    def calculate_efficiency_metrics(self) -> Dict[str, float]:
        """Calculate advanced efficiency metrics."""
        metrics = {}
        
        # Shooting efficiency
        home_fg_pct = self.home_field_goals_made / max(1, self.home_field_goals_attempted)
        away_fg_pct = self.away_field_goals_made / max(1, self.away_field_goals_attempted)
        
        # Effective field goal percentage (weights 3-pointers)
        home_efg = (self.home_field_goals_made + 0.5 * self.home_three_pointers_made) / max(1, self.home_field_goals_attempted)
        away_efg = (self.away_field_goals_made + 0.5 * self.away_three_pointers_made) / max(1, self.away_field_goals_attempted)
        
        # Turnover rate
        home_to_rate = self.home_turnovers / max(1, self.home_possessions)
        away_to_rate = self.away_turnovers / max(1, self.away_possessions)
        
        # Points per possession
        home_ppp = self.home_score / max(1, self.home_possessions)
        away_ppp = self.away_score / max(1, self.away_possessions)
        
        metrics['home_fg_pct'] = home_fg_pct
        metrics['away_fg_pct'] = away_fg_pct
        metrics['home_efg'] = home_efg
        metrics['away_efg'] = away_efg
        metrics['home_to_rate'] = home_to_rate
        metrics['away_to_rate'] = away_to_rate
        metrics['home_ppp'] = home_ppp
        metrics['away_ppp'] = away_ppp
        
        return metrics

    def update_momentum(self, event_type: str, home_away: str, shot_type: Optional[str] = None) -> None:
        """Update momentum tracking with sophisticated scoring runs."""
        
        # Add event to recent history
        self.recent_events.append({
            'event': event_type,
            'team': home_away,
            'shot_type': shot_type,
            'time': self.time_remaining
        })
        
        # Keep only last 20 events
        if len(self.recent_events) > 20:
            self.recent_events = self.recent_events[-20:]
        
        # Update scoring runs
        if event_type == "SCORE":
            if home_away == "home":
                points = 3 if shot_type == "THREE_POINT" else (1 if shot_type == "FREE_THROW" else 2)
                self.scoring_runs['home'] += points
                self.scoring_runs['away'] = 0  # Reset opponent's run
            elif home_away == "away":
                points = 3 if shot_type == "THREE_POINT" else (1 if shot_type == "FREE_THROW" else 2)
                self.scoring_runs['away'] += points
                self.scoring_runs['home'] = 0  # Reset opponent's run

    def calculate_situational_adjustments(self) -> float:
        """Calculate situational adjustments for win probability."""
        adjustment = 0.0
        
        # Time-based urgency
        minutes_remaining = self.time_remaining / 60.0
        if minutes_remaining < 5:  # Crunch time
            score_diff = self.home_score - self.away_score
            # Score matters more in crunch time
            if minutes_remaining < 2:
                adjustment += score_diff * 3.0  # Very high weight
            else:
                adjustment += score_diff * 1.5
        
        # Momentum from recent events (last 10 events)
        recent_home_scores = sum(1 for e in self.recent_events[-10:] 
                               if e['event'] == 'SCORE' and e['team'] == 'home')
        recent_away_scores = sum(1 for e in self.recent_events[-10:] 
                               if e['event'] == 'SCORE' and e['team'] == 'away')
        
        momentum_diff = recent_home_scores - recent_away_scores
        adjustment += momentum_diff * 1.0
        
        # Current scoring runs
        run_diff = self.scoring_runs['home'] - self.scoring_runs['away']
        if abs(run_diff) >= 6:  # Significant run
            adjustment += run_diff * 0.5
        
        # Foul trouble (more fouls = disadvantage)
        foul_diff = self.away_fouls - self.home_fouls
        adjustment += foul_diff * 0.3
        
        return adjustment

    def calculate_win_probability(self) -> float:
        """Calculate sophisticated win probability using multiple factors."""
        if self.game_ended:
            return 100.0 if self.home_score > self.away_score else 0.0
        
        if not self.game_active:
            return 50.0
        
        # Base probability from score differential and time
        score_diff = self.home_score - self.away_score
        time_factor = (2880.0 - self.time_remaining) / 2880.0  # 0 to 1
        
        # Advanced statistical model
        metrics = self.calculate_efficiency_metrics()
        
        # Efficiency differential
        efg_diff = metrics['home_efg'] - metrics['away_efg']
        ppp_diff = metrics['home_ppp'] - metrics['away_ppp']
        to_diff = metrics['away_to_rate'] - metrics['home_to_rate']  # Lower is better
        
        # Combine efficiency metrics
        efficiency_score = (efg_diff * 30 + ppp_diff * 20 + to_diff * 15)
        
        # Time-weighted score impact
        # Early game: efficiency matters more, Late game: score matters more
        early_weight = max(0, 1 - time_factor * 1.5)
        late_weight = min(1, time_factor * 2)
        
        score_impact = score_diff * (5 + late_weight * 15)  # 5-20 point impact
        efficiency_impact = efficiency_score * (1 + early_weight)
        
        # Situational adjustments
        situational_adj = self.calculate_situational_adjustments()
        
        # Combine all factors
        total_impact = score_impact + efficiency_impact + situational_adj
        
        # Convert to probability using logistic function
        win_prob = 50.0 + total_impact
        
        # Apply situational multipliers for more aggressive trading
        if self.time_remaining < 600:  # Last 10 minutes
            situational_multiplier = 2.0
        elif self.time_remaining < 1200:  # Last 20 minutes  
            situational_multiplier = 1.5
        else:
            situational_multiplier = 1.0
        
        # Boost for mid-game entry
        situational_multiplier *= self.trade_frequency_boost
        
        # Apply bounds with situational awareness
        min_prob = 10.0 if self.time_remaining > 300 else 5.0  # Tighter bounds late game
        max_prob = 90.0 if self.time_remaining > 300 else 95.0
        
        final_prob = max(min_prob, min(max_prob, win_prob * situational_multiplier))
        
        return final_prob

    def calculate_edge_and_size(self, computed_prob: float) -> Tuple[float, float]:
        """Calculate trading edge and position size with balanced risk management."""
        edge = computed_prob - self.market_price
        
        # Dynamic edge threshold based on game time - more conservative
        dynamic_min_edge = self.min_edge
        if self.time_remaining < 300:  # Last 5 minutes - moderately aggressive
            dynamic_min_edge *= 0.7
        elif self.time_remaining < 900:  # Last 15 minutes - slightly more aggressive
            dynamic_min_edge *= 0.85
        
        if abs(edge) < dynamic_min_edge:
            return edge, 0.0
        
        # Conservative Kelly sizing with risk controls
        kelly_fraction = (abs(edge) / 60.0) * self.position_sizing_factor
        
        # Moderate boost for strong edges
        if abs(edge) > 4.0:
            kelly_fraction *= 1.3
        elif abs(edge) > 2.5:
            kelly_fraction *= 1.15
        
        # Strict position limits with multiple safeguards
        current_position_value = abs(self.position * self.market_price)
        
        # Multiple risk checks
        remaining_exposure = self.max_total_exposure - current_position_value
        max_single_trade_value = min(
            remaining_exposure,
            self.capital * 0.08,  # Max 8% of capital per trade
            self.max_single_trade * self.market_price,
            self.max_position_value - current_position_value
        )
        
        if max_single_trade_value <= 0:
            return edge, 0.0  # Risk limits exceeded
        
        trade_size = kelly_fraction * max_single_trade_value / max(1, self.market_price)
        trade_size = max(0, min(trade_size, self.max_single_trade))
        
        # Minimum trade size only if we have sufficient edge
        if trade_size > 0 and trade_size < 75:
            if abs(edge) > 2.0:  # Strong edge - allow small trade
                trade_size = 75
            else:
                trade_size = 0  # Skip small trades with weak edge
        
        return edge, trade_size

    def execute_trading_decision(self) -> None:
        """Execute balanced trading decisions with comprehensive risk controls."""
        if not self.game_active or self.game_ended:
            return
        
        # Risk check - skip if spread too wide or capital too low
        if self.spread > 6.0 or self.capital < 50000:
            return
        
        computed_prob = self.calculate_win_probability()
        edge, trade_size = self.calculate_edge_and_size(computed_prob)
        
        if trade_size == 0:
            return
        
        # Additional risk check - don't trade if position too large
        current_exposure = abs(self.position * self.market_price)
        if current_exposure > self.max_total_exposure * 0.9:  # 90% of max exposure
            print(f"Skipping trade - near exposure limit: ${current_exposure:,.0f}")
            return
        
        # Conservative execution strategy
        if abs(edge) > 3.0:  # Very strong edge - use market orders
            if edge > 0:
                print(f"MARKET BUY {trade_size:.0f} (Edge: {edge:.2f}, Prob: {computed_prob:.1f})")
                place_market_order(Side.BUY, Ticker.TEAM_A, trade_size)
            else:
                print(f"MARKET SELL {trade_size:.0f} (Edge: {edge:.2f}, Prob: {computed_prob:.1f})")
                place_market_order(Side.SELL, Ticker.TEAM_A, trade_size)
        else:  # Moderate edge - use limit orders for better fills
            if edge > 0:
                limit_price = self.market_price + 0.2  # Conservative pricing
                print(f"LIMIT BUY {trade_size:.0f} @ {limit_price:.2f}")
                place_limit_order(Side.BUY, Ticker.TEAM_A, trade_size, limit_price, ioc=True)
            else:
                limit_price = self.market_price - 0.2
                print(f"LIMIT SELL {trade_size:.0f} @ {limit_price:.2f}")
                place_limit_order(Side.SELL, Ticker.TEAM_A, trade_size, limit_price, ioc=True)

    def on_trade_update(self, ticker: Ticker, side: Side, quantity: float, price: float) -> None:
        """Process trade updates."""
        pass

    def on_orderbook_update(self, ticker: Ticker, side: Side, quantity: float, price: float) -> None:
        """Update market data and trading opportunities."""
        if ticker != Ticker.TEAM_A:
            return
        
        # Update market prices
        if side == Side.BUY and price > self.bid_price:
            self.bid_price = price
        elif side == Side.SELL and price < self.ask_price:
            self.ask_price = price
        
        # Update market price and spread
        self.market_price = (self.bid_price + self.ask_price) / 2.0
        self.spread = self.ask_price - self.bid_price
        
        # Execute trading decision on significant market moves
        self.execute_trading_decision()

    def on_account_update(self, ticker: Ticker, side: Side, price: float, quantity: float, capital_remaining: float) -> None:
        """Update account state."""
        self.capital = capital_remaining
        
        if side == Side.BUY:
            self.position += quantity
        else:
            self.position -= quantity
        
        self.unrealized_pnl = self.position * (self.market_price - price)
        
        print(f"Fill: {side} {quantity:.0f} @ {price:.2f}")
        print(f"Position: {self.position:.0f}, Capital: ${self.capital:,.0f}")

    def on_game_event_update(self, event_type: str, home_away: str, home_score: int, away_score: int,
                           player_name: Optional[str], substituted_player_name: Optional[str],
                           shot_type: Optional[str], assist_player: Optional[str],
                           rebound_type: Optional[str], coordinate_x: Optional[float],
                           coordinate_y: Optional[float], time_seconds: Optional[float]) -> None:
        """Process game events with advanced analytics."""
        
        # Update game state
        self.home_score = home_score
        self.away_score = away_score
        if time_seconds is not None:
            self.time_remaining = time_seconds
        
        # Game status management
        if event_type == "JUMP_BALL" and not self.game_active:
            self.game_active = True
            print("Game started - strategy active")
        elif not self.game_active and (self.home_score > 0 or self.away_score > 0):
            # Mid-game entry - activate strategy
            self.game_active = True
            self.initialize_mid_game_state()
            print("Mid-game entry - strategy activated")
        
        if event_type == "END_GAME":
            self.game_ended = True
            print(f"Game ended: {home_score}-{away_score}")
            self.reset_state()
            return
        
        # Update comprehensive statistics
        self.update_game_stats(event_type, home_away, shot_type)
        self.update_momentum(event_type, home_away, shot_type)
        
        # Execute trading decision
        if self.game_active:
            self.execute_trading_decision()
            
        # Periodic strategy summary
        if self.possession_count > 0 and self.possession_count % 20 == 0:
            prob = self.calculate_win_probability()
            print(f"Win Prob: {prob:.1f}%, Market: {self.market_price:.1f}%, Edge: {prob-self.market_price:+.1f}")