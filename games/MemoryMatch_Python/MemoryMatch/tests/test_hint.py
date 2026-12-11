import unittest

from memory_match.engine import Game, HINT_COST, MAX_HINTS


def make_game(players=1):
    """Easy game (12 cards) with a known layout: pairs sit next to each other."""
    game = Game('Easy', players=players)
    game.cards = ['a', 'a', 'b', 'b', 'c', 'c', 'd', 'd', 'e', 'e', 'f', 'f']
    return game


class HintTests(unittest.TestCase):
    def test_hint_returns_a_real_pair(self):
        game = make_game()
        a, b = game.hint()
        self.assertNotEqual(a, b)
        self.assertEqual(game.cards[a], game.cards[b])

    def test_hint_skips_matched_cards(self):
        game = make_game()
        game.flip(0); game.flip(1)
        a, b = game.hint()
        self.assertNotIn(a, game.matched)
        self.assertNotIn(b, game.matched)

    def test_hint_points_to_partner_of_open_card(self):
        game = make_game()
        game.flip(5)
        self.assertEqual(game.hint(), (5, 4))

    def test_hint_costs_points_and_breaks_streak(self):
        game = make_game()
        game.flip(0); game.flip(1)          # +100, streak 1
        game.hint()
        self.assertEqual(game.score, 100 - HINT_COST)
        self.assertEqual(game.streak, 0)

    def test_score_never_goes_below_zero(self):
        game = make_game()
        game.hint()
        self.assertEqual(game.score, 0)

    def test_hint_limit(self):
        game = make_game()
        for _ in range(MAX_HINTS):
            self.assertIsNotNone(game.hint())
        self.assertEqual(game.hints_left, 0)
        self.assertIsNone(game.hint())

    def test_no_hint_while_locked_or_won(self):
        game = make_game()
        game.flip(0); game.flip(2)          # miss -> locked
        self.assertIsNone(game.hint())
        game.conceal()
        for i in range(0, 12, 2):
            game.flip(i); game.flip(i + 1)
        self.assertTrue(game.won)
        self.assertIsNone(game.hint())
        self.assertEqual(game.hints_used, 0)

    def test_two_player_hint_charges_current_player(self):
        game = make_game(players=2)
        game.flip(0); game.flip(1)          # P1 +100
        game.hint()
        self.assertEqual(game.player_scores, [100 - HINT_COST, 0])


if __name__ == '__main__':
    unittest.main()
