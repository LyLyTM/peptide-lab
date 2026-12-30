"""In các bảng kiểm chứng từ số liệu abstract arXiv:2612.45901."""
from fractions import Fraction as F

import peptide_lab as p


def show(title, rows):
    print(f"\n== {title} ==")
    for name, value in rows:
        approx = f" ≈ {float(value):.4f}" if isinstance(value, F) else ""
        print(f"{name}: {value}{approx}")


show("Vũ trụ chuỗi", [
    ("tetrapeptide 20^4", p.TETRA_UNIVERSE),
    ("pentapeptide 20^5", p.PENTA_UNIVERSE),
    ("đuôi AP>2,3 (0,45% pentapeptide)", p.expected_tail(p.PENTA_UNIVERSE)),
    ("đuôi kỳ vọng trong mẫu đều n=3.200", p.expected_tail(3_200)),
    ("đuôi kỳ vọng trong mẫu đều n=4.800", p.expected_tail(4_800)),
])

show("Trùng lặp GenUD tại n=16.000", [
    ("tối đa 766 trùng = phần trăm chỗ", p.share_pct(p.DUPLICATES_MAX, p.DUP_N)),
    ("chuỗi duy nhất tối thiểu nếu 766 là bản sao thừa", p.DUP_N - p.DUPLICATES_MAX),
])

show("Ít mô phỏng hơn 33% so GenUD-3000", [
    ("số mô phỏng còn lại", p.simulations_after_fewer()),
    ("số mô phỏng tiết kiệm", p.GENUD_BASE - p.simulations_after_fewer()),
    ("nếu đúng một phần ba thì còn", F(p.GENUD_BASE * 2, 3)),
])

show("Cắt RMSE: phần còn lại và MSE hàm ý", [
    ("pI-cliff cắt 61%: RMSE còn", p.remaining_after_cut(p.PI_CLIFF_CUT[0])),
    ("pI-cliff cắt 73%: RMSE còn", p.remaining_after_cut(p.PI_CLIFF_CUT[1])),
    ("pI-cliff: MSE còn (61%)", p.mse_remaining_after_rmse_cut(p.PI_CLIFF_CUT[0])),
    ("pI-cliff: MSE còn (73%)", p.mse_remaining_after_rmse_cut(p.PI_CLIFF_CUT[1])),
    ("tail n=3.200 cắt 30,6%: RMSE còn", p.remaining_after_cut(p.TAIL_CUT_3200)),
    ("tail n=4.800 cắt 41,4%: RMSE còn", p.remaining_after_cut(p.TAIL_CUT_4800)),
    ("tail: MSE còn n=3.200", p.mse_remaining_after_rmse_cut(p.TAIL_CUT_3200)),
    ("tail: MSE còn n=4.800", p.mse_remaining_after_rmse_cut(p.TAIL_CUT_4800)),
    ("tỉ lệ RMSE còn lại 4.800/3.200",
     p.remaining_after_cut(p.TAIL_CUT_4800) / p.remaining_after_cut(p.TAIL_CUT_3200)),
])

show("Đường cong học: n đủ dùng", [
    ("1.590/160.000 (%)", p.share_pct(p.TETRA_N, p.TETRA_UNIVERSE)),
    ("3.021/3.200.000 (%)", p.share_pct(p.PENTA_N, p.PENTA_UNIVERSE)),
    ("tỉ lệ phần trăm tetra/penta",
     p.share_pct(p.TETRA_N, p.TETRA_UNIVERSE) / p.share_pct(p.PENTA_N, p.PENTA_UNIVERSE)),
    ("tỉ lệ n tuyệt đối penta/tetra", F(p.PENTA_N, p.TETRA_N)),
    ("MSE tetra/penta", p.TETRA_MSE / p.PENTA_MSE),
    ("RMSE tetra (căn 0,0049)", F(7, 100)),
])

show("OA và cụm", [
    ("n tối thiểu OA(n,5,20,3) (bội của)", p.oa_min_runs()),
    ("độ rộng ARI", p.ARI[1] - p.ARI[0]),
    ("làm giàu đầu trên/đầu dưới", p.ENRICH[1] / p.ENRICH[0]),
])
