# peptide-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
"Fast Algebraic Uniform Design and Data-Driven Inverse-Response Double
Sampling for Tetrapeptide and Pentapeptide Property Prediction"
(arXiv:2612.45901, Haojin Zhou, Jiaqi Wang, nộp 29/12/2026). Chỉ đọc
abstract chính thức nên không chạy mô phỏng peptide nào; lab kiểm tra
các tỉ lệ in ra tự hàm ý điều gì và phần nào không có số đi kèm.

## Abstract nói gì

Ba nút thắt của pipeline UD-AI-Peptide một lượt: thiết kế đều trên
không gian đầu vào thiếu đuôi đáp ứng hiếm (AP > 2,3 chỉ 0,45%
pentapeptide); GenUD tốn O(n²s) và sinh chuỗi trùng (tối đa 766 tại
n = 16.000); Transformer tham chiếu lỗi triển khai giới hạn ngoại suy
đuôi. Ba constructor không trùng, dưới 50 ms (Fast-Algebraic-OA,
Fast-GGLP-CF, Fast-O(1)-DD-CE) cho DD thấp hơn GenUD tại s = 4,
n = 16.000, và dựng OA(n, 5, 20, 3) strength-3 chính xác tại s = 5
trong <26 ms. Lấy mẫu kép warped-quantile (tối ưu MSE có trọng số
tiệm cận) khớp GenUD-3000 một lượt trên AP tetrapeptide với ít hơn
33% mô phỏng, cắt RMSE pI-cliff 61–73%, và trên 3,2 triệu
pentapeptide hạ tail RMSE 30,6% (n = 3.200) và 41,4% (n = 4.800).
Đường cong học lũy thừa: 0,99% tetrapeptide (n = 1.590) và 0,094%
pentapeptide (n = 3.021) đủ cho AP MSE ≤ 0,0049 và ≤ 0,0040. Cụm
toàn vũ trụ: UD một lượt khôi phục tỉ lệ cụm (ARI = 0,960–0,972),
lấy mẫu kép làm giàu cụm cực trị 1,4–2,25 lần. Abstract không in giá
trị DD, thời gian của GenUD, n của lần dựng s = 5, RMSE tuyệt đối
pI-cliff/tail, MSE tại điểm khớp GenUD-3000, số cụm, hay phần cứng
đo mili-giây.

## Phát hiện

- **Đuôi hiếm tới mức mẫu đều gần như không thấy**: vũ trụ đúng
  20⁴ = 160.000 và 20⁵ = 3.200.000; đuôi AP > 2,3 là 0,45% =
  14.400 pentapeptide. Mẫu đều n = 3.200 kỳ vọng chứa 14,4 peptide
  đuôi, n = 4.800 chứa 21,6 — đó là lý do lấy mẫu kép theo đáp ứng
  có đất thắng, nhưng cũng nghĩa là tail RMSE đo trên một tập đuôi
  mà abstract không định nghĩa (có phải đúng ngưỡng AP > 2,3 không
  thì không nói).
- **Trùng lặp ăn ~4,79% ngân sách**: 766/16.000 = 383/80 ≈ 4,79%
  chỗ bị trùng ở mức tối đa; nếu 766 là số bản sao thừa thì chỉ còn
  ≥15.234 chuỗi duy nhất. "Up to" là cực trị, không phải trung bình,
  và abstract không in phân bố trùng theo s/n.
- **Ít hơn 33% là 2.010, không phải 2.000**: khớp GenUD-3000 với ít
  hơn 33% mô phỏng hàm ý 2.010 mô phỏng, tiết kiệm 990; nếu ý là
  đúng một phần ba thì còn 2.000. Abstract không in MSE của hai phía
  tại điểm "khớp", nên không biết khớp trong dung sai nào.
- **Cắt RMSE 61–73% là cắt MSE 84,79–92,71%**: phần RMSE còn lại
  39%→27% (đầu trên tốt hơn đầu dưới 39/27 ≈ 1,44 lần), MSE còn
  15,21%→7,29%. Khoảng rộng này chạy trên cái gì (thuộc tính, n,
  seed) abstract không nói, và không RMSE tuyệt đối nào được in nên
  không đặt được vào thang AP/pI.
- **Tail: n lớn hơn 1,5 lần, phần còn lại co thêm ~15,6%**: cắt
  30,6% còn 347/500, cắt 41,4% còn 293/500; tỉ lệ 293/347 ≈ 0,844.
  MSE hàm ý còn 48,16% và 34,34%. Nhưng nền so sánh ở mỗi n không
  in RMSE tuyệt đối, nên không tách được đóng góp của lấy mẫu kép
  khỏi chính việc tăng n từ 3.200 lên 4.800.
- **Phần trăm nhỏ che n tuyệt đối lớn hơn**: 1.590/160.000 =
  0,99375% (in 0,99%) và 3.021/3.200.000 ≈ 0,09441% (in 0,094%).
  Tỉ lệ phần trăm của pentapeptide nhỏ hơn ~10,5 lần nhưng n tuyệt
  đối lớn hơn 3.021/1.590 ≈ 1,90 lần, và ngưỡng MSE cũng khác nhau
  (0,0049 vs 0,0040, tỉ lệ 49/40 = 1,225; RMSE tương ứng 0,07 đúng
  và ≈0,0632) nên hai con số không cùng một đích. Số mũ lũy thừa
  của đường cong học không in.
- **<26 ms cho OA mà không in n**: OA(n, 5, 20, 3) strength-3 buộc
  n là bội của 20³ = 8.000; abstract không nói dựng bao nhiêu hàng,
  constructor nào trong ba cái đạt <26 ms, hay DD thấp hơn GenUD bao
  nhiêu — và không thời gian GenUD nên hệ số tăng tốc không tính
  được. "Dưới 50 ms" cũng không kèm phần cứng.
- **ARI hẹp, làm giàu rộng**: ARI 0,960–0,972 rộng đúng 0,012; làm
  giàu cụm cực trị 1,4–2,25 lần, đầu trên gấp 45/28 ≈ 1,61 lần đầu
  dưới. Số cụm, kích thước cụm cực trị và nền của hệ số làm giàu
  không in, nên không biết 2,25 lần của một cụm nhỏ là bao nhiêu
  peptide. Tối ưu tiệm cận cũng không tự bảo đảm tại n = 3.200.

## Chạy

```bash
python3 benchmark.py
python3 -m unittest -v
```

Thư viện chuẩn thuần, số học Fraction chính xác.

*English summary: exact-arithmetic audit of the fast algebraic uniform
design peptide abstract (arXiv:2612.45901). The AP > 2.3 tail is
0.45% of 3.2M pentapeptides (14,400 sequences; a uniform n = 3,200
sample expects 14.4 of them); GenUD duplicates waste up to
766/16,000 ≈ 4.79% of slots; 33% fewer simulations than GenUD-3000
means 2,010, with no MSE printed at the match point; pI-cliff RMSE
cuts of 61–73% imply MSE cuts of 84.79–92.71% with no absolute RMSE;
tail RMSE remaining falls from 347/500 (n = 3,200) to 293/500
(n = 4,800) without absolute baselines; 0.99%/0.094% hide n = 1,590
vs 3,021 at different MSE targets; the <26 ms OA(n, 5, 20, 3)
construction omits n (a multiple of 8,000), DD values, GenUD timing
and hardware.*
