"""Pure game rules: no GUI or system dependencies."""
from dataclasses import dataclass
import random

SYMBOLS = ('diamond','star','moon','bolt','heart','leaf','sun','ring','flower','kite','crown','planet')
DIFFICULTIES = {'Easy': (4, 3), 'Medium': (4, 4), 'Hard': (6, 4)}
HINT_COST = 50   # points deducted per hint
MAX_HINTS = 3    # hints allowed per round

@dataclass(frozen=True)
class Move:
    kind: str
    first: int | None = None
    second: int | None = None

class Game:
    def __init__(self, difficulty='Medium', rng=None, players=1):
        if players not in (1, 2):
            raise ValueError('players must be 1 or 2')
        self.difficulty = difficulty
        self.cols, self.rows = DIFFICULTIES[difficulty]
        self.total_pairs = self.cols * self.rows // 2
        self.cards = list(SYMBOLS[:self.total_pairs]) * 2
        (rng or random.Random()).shuffle(self.cards)
        self.matched = set()
        self.open = []
        self.moves = 0
        self.score = 0
        self.streak = 0
        self.locked = False
        # Two-player mode: whose turn it is, and each player's own pairs/score.
        self.players = players
        self.current = 0
        self.player_pairs = [0] * players
        self.player_scores = [0] * players
        self.hints_used = 0

    @property
    def pairs(self): return len(self.matched) // 2
    @property
    def won(self): return self.pairs == self.total_pairs
    @property
    def accuracy(self): return round(100 * self.pairs / self.moves) if self.moves else 0

    @property
    def winner(self):
        """Index of the winning player, or None while playing or on a tie."""
        if not self.won:
            return None
        if self.players == 1:
            return 0
        a, b = self.player_pairs
        if a == b:
            return None
        return 0 if a > b else 1

    def flip(self, index):
        if self.locked or self.won or not 0 <= index < len(self.cards) or index in self.matched or index in self.open:
            return Move('ignored')
        self.open.append(index)
        if len(self.open) == 1: return Move('first', index)
        a, b = self.open
        self.moves += 1
        if self.cards[a] == self.cards[b]:
            self.matched.update((a,b))
            self.open.clear()
            self.streak += 1
            points = 100 + 25 * (self.streak - 1)
            self.score += points
            # The same player keeps the turn after a match.
            self.player_pairs[self.current] += 1
            self.player_scores[self.current] += points
            return Move('win' if self.won else 'match', a, b)
        self.streak = 0
        self.score = max(0, self.score - 10)
        self.player_scores[self.current] = max(0, self.player_scores[self.current] - 10)
        self.locked = True
        return Move('miss', a, b)

    @property
    def hints_left(self): return MAX_HINTS - self.hints_used

    def hint(self):
        """Return the indices of one unmatched pair, or None if no hint is allowed.

        If a card is already open, the hint points to its partner.
        Each hint costs HINT_COST points (never below zero) and breaks the streak.
        """
        if self.locked or self.won or self.hints_left <= 0:
            return None
        if self.open:
            a = self.open[0]
        else:
            a = next(i for i in range(len(self.cards)) if i not in self.matched)
        b = next(i for i, s in enumerate(self.cards) if i != a and s == self.cards[a])
        self.hints_used += 1
        self.streak = 0
        self.score = max(0, self.score - HINT_COST)
        self.player_scores[self.current] = max(0, self.player_scores[self.current] - HINT_COST)
        return a, b

    def conceal(self):
        if self.locked:
            self.open.clear()
            self.locked = False
            # A miss ends the turn: pass it to the other player.
            self.current = (self.current + 1) % self.players
