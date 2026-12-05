"""Phase 51 - batch 5: cap nhat SEMANTIC_CONSISTENCY_AUDIT.md §0 va §7 cho khop thuc te."""
from __future__ import annotations

import pathlib

BASE = pathlib.Path(
    r"D:\NCKH\AI_SECURITY_RESEARCH_2027\15_Q1_RESEARCH_BLUEPRINT_VI"
)
F = BASE / "SEMANTIC_CONSISTENCY_AUDIT.md"

PAIRS = [
    (
        r"""| **Số định nghĩa bổ đề bị ảnh hưởng** | D-3, D-4, D-5, D-6, D-10, D-11, P1–P11, H1-a, T1, T2 |
| **Số file đã sửa** | **13** file trong `15_Q1_RESEARCH_BLUEPRINT_VI/` |""",
        r"""| **Số định nghĩa bổ đề bị ảnh hưởng** | D-3, D-4, D-5, D-6, D-10, D-11, P1–P11, H1-a, T1, T2 |
| **Số file đã sửa** | **16** file trong `15_Q1_RESEARCH_BLUEPRINT_VI/` + 1 file mới (`SEMANTIC_CONSISTENCY_AUDIT.md`) |""",
    ),
    (
        r"""| # | File | Nội dung sửa |
|---|---|---|
| 1 | `00_DOC_TRUOC_KHI_BAT_DAU.md` | Bổ sung mục "ngữ nghĩa tóm tắt" vào phần định hướng; tham chiếu kiểm toán Phase 51 |
| 2 | `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` | **Gỡ** tuyên bố "Model B không dùng được antichain"; thay bằng phân biệt đúng; cập nhật lý do chọn; F-02 mô tả lại theo biến tối thiểu |
| 3 | `02_PHAM_VI_VA_GIOI_HAN.md` | Bảng §2.1 sửa; §2.2 lý do chọn sửa; §1.2 họ chính sách mô tả lại |
| 4 | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | **§1.4 công thức sửa**; bảng họ chính sách sửa; §8.1–8.4 so sánh sửa; §9 bản tóm tắt sửa; thêm §1.5 về biến tóm tắt |
| 5 | `04_CAU_HOI_NGHIEN_CRU.md` | RQ1: thêm yêu cầu âm tính sound trên biến tối thiểu |
| 6 | `05_GIA_THUYET_KHOA_HOC.md` | H1-a tách thành H1-a⁺ / H1-a⁻; H1-b nêu rõ chiều; cập nhật bảng phụ thuộc |
| 7 | `06_DONG_GOP_KHOA_HOC_COT_LOI.md` | C-1 (âm tính sound) nêu rõ cơ sở; thêm cảnh báo về phạm vi tuyên bố |
| 8 | `07_KHUNG_DINH_LY_VA_BO_DE.md` | **D-3, D-4, D-5, D-6, D-10, D-11 sửa**; **P1–P11 tách theo chiều**; T1 giả định sửa; E-1..E-8 bổ sung trường hợp biên mới; CE-2 sửa; thêm §3.10 về lỗ hổng đã phát hiện |
| 9 | `08_MO_HINH_TOI_UU_HOA.md` | Kế toán bộ nhớ tính **cả hai** biến tóm tắt; \(\kappa\) sửa; \(\mathcal{F}(B)\) nêu rõ cấu trúc |
| 10 | `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` | Thuật toán cập nhật mô tả **hai** biến; hướng nén cập nhật; Decision Matrix sửa |
| 11 | `10_KIEM_TOAN_TINH_MOI.md` | Thêm hàng Phase 51 vào bảng khoảng trống; thu hẹp tuyên bố tính mới |
| 12 | `11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv` | Cột ngữ nghĩa: sửa mô tả Mô hình A; thêm ghi chú về hướng âm tính |
| 13 | `12_PHUONG_PHAP_THUC_NGHIEM.md` | Harness: thêm kiểm thử **âm tính trên biến tối thiểu**; DT mới; ablation AB mới |
| 14 | `13_UNG_DUNG_AI_AGENT_SECURITY.md` | §3.3 nêu rõ hai chiều kiểm tra (dương/âm); chính sách P-1..P-3 mô tả lại |
| 15 | `17_RUI_RO_VA_GO_NO_GO.md` | K3, K4, K6 cập nhật; thêm nhánh pivot RB-1.x |
| 16 | `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | §2.3 bảng Model A/B sửa; phần định nghĩa tóm tắt sửa; §12 giữ `CONDITIONAL GO` |
| 17 | `README.md` | Thêm `SEMANTIC_CONSISTENCY_AUDIT.md` vào danh mục; cập nhật "Năm điều cần biết" |
| 18 | `EXECUTION_STATUS_VI.md` | Thêm checkpoint Phase 51; cập nhật Q-1 với lý do đúng |

**Không sửa:** `04_` chỉ sửa nhẹ (một mục RQ1); `14_`, `15_`, `16_`, `18_`, `19_`, `20_`, `21_`
không chứa công thức phụ thuộc mô hình nên **không cần sửa** — đã kiểm tra.""",
        r"""| # | File | Nội dung sửa |
|---|---|---|
| 1 | `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` | **Gỡ** tuyên bố "Model B không dùng được antichain"; thay bằng phân biệt đúng; cập nhật lý do chọn (NP-complete + P10); thêm điều kiện S⁻ |
| 2 | `02_PHAM_VI_VA_GIOI_HAN.md` | Bảng so sánh §2.1 sửa (đơn điệu có số đo; antichain của Model B **Được**); họ chính sách mô tả lại; lý do chọn sửa + đính chính |
| 3 | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | **§1.4 công thức sửa** thành \(\Lambda(\pi)\subseteq P\); bảng Singleton/Conjunctive sửa; **thêm §1.5** định nghĩa hai biến tóm tắt; §8 và §9 sửa |
| 4 | `04_CAU_HOI_NGHIEN_CUU.md` | §1.4 thêm đính chính: định nghĩa toán học của RQ1 phải nêu **biến âm tính** \(S^{-}\); H1-a trong §1.5 sửa |
| 5 | `05_GIA_THUYET_KHOA_HOC.md` | **H1-a tách thành hai chiều (a) dương tính / (b) âm tính sound**; bảng kiểm chứng và phép thử bác bỏ sửa; ghi chú "prior art" sửa |
| 6 | `06_DONG_GOP_KHOA_HOC_COT_LOI.md` | Thêm **tuyên bố cấm N-17**: không được tuyên bố "dùng antichain tối thiểu là đóng góp mới" |
| 7 | `07_KHUNG_DINH_LY_VA_BO_DE.md` | **D-3, D-4a/b/c, D-5, D-6, D-10 sửa**; **P1–P8 tách theo chiều +/−**; T1 giả định sửa (dựa trên P2⁻/P4⁻); E-1..E-11 cập nhật (thêm E-9, E-10, E-11); CE-2 sửa; T2 sửa (κ bao hàm cả hai biến); P9/P9⁺ bổ sung |
| 8 | `08_MO_HINH_TOI_UU_HOA.md` | D-2 viết lại: cơ chế lỗi là **dùng nhầm biến tóm tắt**, kèm số đo kiểm chứng |
| 9 | `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` | Hướng A và Hướng B mô tả **hai** biến \(S^{+}\)/\(S^{-}\) và hai phép join \(\sqcup^{+}\)/\(\sqcup^{-}\); Decision Matrix sửa; thêm **SD-2′** |
| 10 | `10_KIEM_TOAN_TINH_MOI.md` | Bảng "bốn chân": thêm đính chính cột "Âm tính sound" (chỉ đúng **với điều kiện** \(S^{-}\)); thu hẹp phạm vi tuyên bố tính mới |
| 11 | `12_PHUONG_PHAP_THUC_NGHIEM.md` | §1.2 thêm đính chính: "Oracle A / Oracle B" là **hai hiện thực của Mô hình A**, **không** phải hai mô hình ngữ nghĩa; đề xuất đổi tên cho bản thảo |
| 12 | `13_UNG_DUNG_AI_AGENT_SECURITY.md` | §5 nêu rõ: chứng nhận âm tính dựa trên **biến tối thiểu**; phân biệt bài toán đề tài với taint-tracking |
| 13 | `17_RUI_RO_VA_GO_NO_GO.md` | Thêm **K3b**, **K4b**; thêm rủi ro **R-N-08** (dùng nhầm biến tóm tắt) và **R-N-09** (tuyên bố sai về Model B) |
| 14 | `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | §2.3 thêm **đính chính Phase 51** (lý do mới + điều kiện \(S^{-}\)); danh mục tài liệu thêm file audit |
| 15 | `README.md` | Thêm cảnh báo Phase 51 ở đầu; thêm audit vào lộ trình "người đọc kỹ thuật" và danh mục; thêm mục **2b** vào "Năm điều cần biết" |
| 16 | `EXECUTION_STATUS_VI.md` | Thêm **Phase 51** vào bảng tiến độ; sửa **Q-1**; thêm **Q-12..Q-14**; thêm rủi ro **P2-51**, **F-04**, **NP-51**; thêm §3.1 (bốn lỗi ngữ nghĩa); thêm lần 3 vào lịch sử |
| — | `SEMANTIC_CONSISTENCY_AUDIT.md` | **File mới** — tài liệu này |

**Đã kiểm tra và KHÔNG cần sửa** (không chứa công thức hay tuyên bố phụ thuộc mô hình):
`00_DOC_TRUOC_KHI_BAT_DAU.md`, `11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv`,
`14_SAN_PHAM_DONG_GOP_CONG_DONG.md`, `15_CHIEN_LUOC_CONG_BO_Q1.md`,
`16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md`, `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`,
`19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md`, `20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md`,
`21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md`.

> **Ghi chú về `11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv`:** cột `axis_2_mo_hinh_nhan` ghi `"A (labels(path) subset S)"`
> cho DLCR, Chen & Singh, Landmark, P2H+ — **đã đúng** ngay từ đầu, khớp với Mô hình A. Cột này
> **không cần sửa**. Riêng hàng TTP ghi `"KHONG_AP_DUNG"` cho ngữ nghĩa — đúng, vì TTP dùng ngữ nghĩa
> taint (Mô hình B).""",
    ),
]


def main() -> None:
    text = F.read_text(encoding="utf-8", newline="")
    crlf = "\r\n" in text
    norm = text.replace("\r\n", "\n")
    ok, miss = 0, []
    for old, new in PAIRS:
        o = old.replace("\r\n", "\n")
        n = new.replace("\r\n", "\n")
        if o in norm:
            norm = norm.replace(o, n, 1)
            ok += 1
        else:
            miss.append(o.split("\n")[0][:90])
    out = norm.replace("\n", "\r\n") if crlf else norm
    F.write_text(out, encoding="utf-8", newline="")
    print(f"{F.name}: {ok}/{len(PAIRS)} thanh cong")
    for m in miss:
        print(f"   KHONG KHOP: {m}")


if __name__ == "__main__":
    main()
