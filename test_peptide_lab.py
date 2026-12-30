import unittest
from fractions import Fraction as F

import peptide_lab as p


class TestPeptideLab(unittest.TestCase):
    def test_universes(self):
        self.assertEqual(p.TETRA_UNIVERSE, 160_000)
        self.assertEqual(p.PENTA_UNIVERSE, 3_200_000)

    def test_tail_population(self):
        self.assertEqual(p.expected_tail(p.PENTA_UNIVERSE), 14_400)
        self.assertEqual(p.expected_tail(3_200), F(72, 5))
        self.assertEqual(p.expected_tail(4_800), F(108, 5))

    def test_duplicates_share(self):
        self.assertEqual(p.share_pct(766, 16_000), F(383, 80))

    def test_fewer_simulations(self):
        self.assertEqual(p.simulations_after_fewer(), 2_010)
        self.assertEqual(p.GENUD_BASE - p.simulations_after_fewer(), 990)

    def test_pi_cliff_remaining(self):
        self.assertEqual(p.remaining_after_cut(F(61)), F(39, 100))
        self.assertEqual(p.remaining_after_cut(F(73)), F(27, 100))

    def test_pi_cliff_mse(self):
        self.assertEqual(p.mse_remaining_after_rmse_cut(F(61)), F(1521, 10_000))
        self.assertEqual(p.mse_remaining_after_rmse_cut(F(73)), F(729, 10_000))

    def test_tail_remaining(self):
        self.assertEqual(p.remaining_after_cut(p.TAIL_CUT_3200), F(347, 500))
        self.assertEqual(p.remaining_after_cut(p.TAIL_CUT_4800), F(293, 500))

    def test_tail_mse(self):
        self.assertEqual(p.mse_remaining_after_rmse_cut(p.TAIL_CUT_3200),
                         F(120_409, 250_000))
        self.assertEqual(p.mse_remaining_after_rmse_cut(p.TAIL_CUT_4800),
                         F(85_849, 250_000))

    def test_learning_shares(self):
        self.assertEqual(p.share_pct(p.TETRA_N, p.TETRA_UNIVERSE), F(159, 160))
        self.assertEqual(p.share_pct(p.PENTA_N, p.PENTA_UNIVERSE), F(3021, 32_000))

    def test_mse_ratio_and_rmse(self):
        self.assertEqual(p.TETRA_MSE / p.PENTA_MSE, F(49, 40))
        self.assertEqual(F(7, 100) ** 2, p.TETRA_MSE)

    def test_oa_min_runs(self):
        self.assertEqual(p.oa_min_runs(), 8_000)

    def test_cluster_ranges(self):
        self.assertEqual(p.ARI[1] - p.ARI[0], F(3, 250))
        self.assertEqual(p.ENRICH[1] / p.ENRICH[0], F(45, 28))


if __name__ == "__main__":
    unittest.main()
