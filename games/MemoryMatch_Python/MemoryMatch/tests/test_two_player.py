import unittest

from memory_match.engine import Game


def make_game(players=2):
    """Easy game (12 cards) with a known layout: pairs sit next to each other."""
    game = Game('Easy', players=players)
    game.cards = ['a', 'a', 'b', 'b', 'c', 'c', 'd', 'd', 'e', 'e', 'f', 'f']
    return game


class TwoPlayerTests(unittest.TestCase):
    def test_single_player_is_default(self):
        game = Game('Easy')
        self.assertEqual(game.players, 1)
        self.assertEqual(game.current, 0)

    def test_invalid_player_count_rejected(self):
        with self.assertRaises(ValueError):
            Game('Easy', players=3)

    def test_match_keeps_turn_and_credits_player(self):
        game = make_game()
        game.flip(0)
        game.flip(1)
        self.assertEqual(game.current, 0)
        self.assertEqual(game.player_pairs, [1, 0])
        self.assertEqual(game.player_scores, [100, 0])

    def test_miss_passes_turn_after_conceal(self):
        game = make_game()
        game.flip(0)
        game.flip(2)
        self.assertEqual(game.current, 0)  # cards still visible
        game.conceal()
        self.assertEqual(game.current, 1)

    def test_second_player_scores_for_themselves(self):
        game = make_game()
        game.flip(0); game.flip(2); game.conceal()   # player 1 misses
        game.flip(0); game.flip(1)                   # player 2 matches
        self.assertEqual(game.player_pairs, [0, 1])
        self.assertEqual(game.player_scores, [0, 100])

    def test_penalty_never_goes_below_zero(self):
        game = make_game()
        game.flip(0); game.flip(2)
        self.assertEqual(game.player_scores[0], 0)

    def test_winner_and_tie(self):
        game = make_game()
        for i in range(0, 12, 2):
            game.flip(i); game.flip(i + 1)
        self.assertTrue(game.won)
        self.assertEqual(game.winner, 0)

        tie = make_game()
        for turn, i in enumerate(range(0, 12, 2)):
            if turn == 3:
                tie.flip(6); tie.flip(8); tie.conceal()  # player 1 misses mid-game
            tie.flip(i); tie.flip(i + 1)
        self.assertEqual(tie.player_pairs, [3, 3])
        self.assertIsNone(tie.winner)

    def test_winner_is_none_while_playing(self):
        game = make_game()
        game.flip(0); game.flip(1)
        self.assertIsNone(game.winner)


if __name__ == '__main__':
    unittest.main()
