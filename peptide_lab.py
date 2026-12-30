"""Kiểm chứng số học chính xác abstract thiết kế đều đại số nhanh cho peptide
(arXiv:2612.45901).

Chỉ dùng số in trong abstract chính thức; không chạy mô phỏng hay mô hình nào.
Mọi tỉ lệ được giữ dạng Fraction đúng như abstract in ra.
"""
from fractions import Fraction as F

ALPHABET = 20                      # 20 amino acid chuẩn (OA có 20 mức)
TETRA_UNIVERSE = ALPHABET ** 4     # 160.000 tetrapeptide
PENTA_UNIVERSE = ALPHABET ** 5     # 3.200.000 pentapeptide ("3.2 million")

TAIL_SHARE_PCT = F(45, 100)        # AP > 2,3 chiếm 0,45% pentapeptide
DUPLICATES_MAX = 766               # GenUD trùng tối đa tại n = 16.000
DUP_N = 16_000
GENUD_BASE = 3_000                 # GenUD-3000 một lượt
FEWER_PCT = F(33)                  # ít hơn 33% mô phỏng để khớp AP tetrapeptide
PI_CLIFF_CUT = (F(61), F(73))      # cắt RMSE pI-cliff 61-73%
TAIL_CUT_3200 = F(306, 10)         # cắt tail RMSE 30,6% tại n = 3.200
TAIL_CUT_4800 = F(414, 10)         # cắt tail RMSE 41,4% tại n = 4.800
TETRA_N = 1_590                    # 0,99% tetrapeptide đủ cho MSE <= 0,0049
PENTA_N = 3_021                    # 0,094% pentapeptide đủ cho MSE <= 0,0040
TETRA_MSE = F(49, 10_000)
PENTA_MSE = F(40, 10_000)
ARI = (F(960, 1000), F(972, 1000))         # ARI cụm 0,960-0,972
ENRICH = (F(14, 10), F(225, 100))          # làm giàu cụm cực trị 1,4-2,25


def share_pct(n: int, universe: int) -> F:
    """Tỉ lệ phần trăm chính xác của n trong universe."""
    return F(n * 100, universe)


def remaining_after_cut(cut_pct: F) -> F:
    """Phần còn lại (dạng phân số) sau khi cắt cut_pct phần trăm."""
    return 1 - cut_pct / 100


def mse_remaining_after_rmse_cut(cut_pct: F) -> F:
    """Phần MSE còn lại khi RMSE bị cắt cut_pct phần trăm."""
    return remaining_after_cut(cut_pct) ** 2


def simulations_after_fewer(base: int = GENUD_BASE, fewer_pct: F = FEWER_PCT) -> F:
    return base * remaining_after_cut(fewer_pct)


def expected_tail(n: int) -> F:
    """Số peptide đuôi kỳ vọng trong mẫu đều n nếu đuôi là AP > 2,3 (0,45%)."""
    return n * TAIL_SHARE_PCT / 100


def oa_min_runs(levels: int = ALPHABET, strength: int = 3) -> int:
    """Số hàng tối thiểu của OA strength t: bội của levels**t.

    OA(n, 5, 20, 3) cần mọi bộ ba cột chứa mỗi bộ ba mức đúng n/20^3 lần,
    nên n là bội của 8.000. Abstract không in n của lần dựng s = 5.
    """
    return levels ** strength
