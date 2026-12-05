"""Phase 51 - batch 3: FINAL_, README.md, EXECUTION_STATUS_VI.md."""
from __future__ import annotations

import io
import os

BASE = r"D:\NCKH\AI_SECURITY_RESEARCH_2027\15_Q1_RESEARCH_BLUEPRINT_VI"

# ------------------------------------------------------------------ FINAL_
FFIN = "FINAL_Q1_RESEARCH_BLUEPRINT_VI.md"
RFIN = [
    (
        r"""> **Mâu thuẫn C-1 đã được giải quyết:** hai mô hình **không** tương đương. Model B yêu cầu theo dõi
> *tập* nhãn đã đi qua — khó hơn nhiều. Xem `02_...` và `03_...`.""",
        r"""> **Mâu thuẫn C-1 đã được giải quyết:** hai mô hình **không** tương đương — kiểm chứng trên
> 20 000 bộ ngẫu nhiên cho thấy chúng trả lời **khác nhau** ở 12 438 trường hợp. Model B yêu cầu
> theo dõi *tập* nhãn đã đi qua — khó hơn nhiều. Xem `02_...`, `03_...` và
> `SEMANTIC_CONSISTENCY_AUDIT.md`.

> **⚠ Đính chính Phase 51 — lý do chọn Mô hình A đã được xác lập lại, và kèm theo một điều kiện.**
>
> **(i) Lý do cũ đã bị gỡ.** Bản nháp trước đây nêu: *"Mô hình A là mô hình **duy nhất** mà cơ
> chế antichain hoạt động"*. Điều này **sai**: Mô hình B **cũng** biểu diễn được bằng antichain,
> theo chiều **tối thiểu** (kiểm chứng: 0/5000 sai cho cả dương tính lẫn âm tính). Tuyên bố
> *"Model B không dùng được antichain"* là **REFUTED CLAIM**.
>
> **(ii) Lý do mới — có bằng chứng.** Mô hình A được giữ vì:
>
> | # | Lý do | Loại | Bằng chứng |
> |---|---|---|---|
> | 1 | Mô hình B (không rút gọn) là **NP-complete** trên DAG; bản rút gọn thì **trùng** Mô hình A | Cấu trúc | Giảm từ bài toán "path contains" (NP-complete) |
> | 2 | Mô hình A giữ được **tính độc lập chính sách (P10)**; Mô hình B buộc lưu tập nhãn **đã qua** nên phụ thuộc \(\mathcal{P}\) | Cấu trúc | Phá vỡ P10 → mất câu trả lời "policy drift" |
> | 3 | Có tiền lệ mạnh (DLCR, Chen & Singh, Landmark) | Thực tiễn | `10_KIEM_TOAN_TINH_MOI.md` §3 |
>
> **(iii) Điều kiện kèm theo (quan trọng).** Mô hình A chỉ được giữ **với điều kiện** âm tính sound
> được chứng minh trên **biến tóm tắt tối thiểu** \(S^{-}[v] = \operatorname{amin}(\mathcal{F}[v])\),
> **không** phải trên tóm tắt siêu xấp xỉ \(S^{+}[v] = \operatorname{amax}(\mathcal{F}[v])\).
>
> Lý do: tóm tắt tối đa **không** suy ra được âm tính sound — kiểm chứng trên 10 000 mẫu cho thấy
> vi phạm **3 281** trường hợp; tóm tắt tối thiểu vi phạm **0**. Toàn bộ T1–T4, P1–P17, E-1..E-11
> và CE-1..CE-9 trong `07_...` đã được tách theo chiều \(+\) / \(-\) cho điều này.
>
> **Trạng thái quyết định:** **CONDITIONAL GO** — lý do chọn Mô hình A đã vững, nhưng tính khả thi
> của T1 **phụ thuộc** vào việc chứng minh được chuỗi P2⁻/P4⁻ trên \(S^{-}\).
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6–§7.""",
    ),
    (
        r"""| — | [`EXECUTION_STATUS_VI.md`](EXECUTION_STATUS_VI.md) | 48 | Tracker checkpoint |
| — | `README.md` | 48 | Tài liệu này |""",
        r"""| — | [`EXECUTION_STATUS_VI.md`](EXECUTION_STATUS_VI.md) | 51 | Tracker checkpoint |
| — | [`SEMANTIC_CONSISTENCY_AUDIT.md`](SEMANTIC_CONSISTENCY_AUDIT.md) | **51** | **Kiểm toán mâu thuẫn Model A/B; bảng so sánh 12 tiêu chí; phân tích antichain; quyết định + điều kiện** |
| — | `README.md` | 51 | Tài liệu này |""",
    ),
]

# ------------------------------------------------------------------ README
FRD = "README.md"
RRD = [
    (
        r"""> **Ngày:** 05/12/2026 · **Ngôn ngữ:** tiếng Việt
> **Trạng thái:** **CONDITIONAL GO** — xem `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` §12.""",
        r"""> **Ngày:** 05/12/2026 · **Ngôn ngữ:** tiếng Việt
> **Trạng thái:** **CONDITIONAL GO** — xem `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` §12.
>
> **⚠ Đã qua kiểm toán ngữ nghĩa (Phase 51).** Trước khi đọc bất kỳ tài liệu nào, hãy đọc
> [`SEMANTIC_CONSISTENCY_AUDIT.md`](SEMANTIC_CONSISTENCY_AUDIT.md). Kiểm toán này phát hiện và sửa
> một mâu thuẫn toán học **mức định nghĩa**: bản nháp trước đây dùng công thức của **Mô hình B**
> (\(P\subseteq\Lambda(\pi)\)) trong khi tuyên bố **Mô hình A** (\(\Lambda(\pi)\subseteq P\)), và lấy
> tóm tắt **siêu xấp xỉ** (phần tử tối đa) làm cơ sở của âm tính sound — điều **sai chiều**.
> Mọi tài liệu trong thư mục này đã được đồng bộ theo kết quả kiểm toán.""",
    ),
    (
        r"""### 2.3. Nếu bạn là người đọc kỹ thuật — muốn kiểm tra tính nghiêm ngặt

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | [`03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md`](03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md) | Định nghĩa chuẩn xác |""",
        r"""### 2.3. Nếu bạn là người đọc kỹ thuật — muốn kiểm tra tính nghiêm ngặt

| # | Tài liệu | Nội dung |
|---|---|---|
| 0 | [`SEMANTIC_CONSISTENCY_AUDIT.md`](SEMANTIC_CONSISTENCY_AUDIT.md) | **Bắt đầu ở đây** — kiểm toán mâu thuẫn Model A/B và quyết định liên kết |
| 1 | [`03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md`](03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md) | Định nghĩa chuẩn xác |""",
    ),
    (
        r"""| — | [`EXECUTION_STATUS_VI.md`](EXECUTION_STATUS_VI.md) | 48 | Tracker checkpoint |
| — | `README.md` | 48 | Tài liệu này |""",
        r"""| — | [`EXECUTION_STATUS_VI.md`](EXECUTION_STATUS_VI.md) | 51 | Tracker checkpoint |
| — | [`SEMANTIC_CONSISTENCY_AUDIT.md`](SEMANTIC_CONSISTENCY_AUDIT.md) | **51** | **Kiểm toán mâu thuẫn Model A/B; bảng so sánh; phân tích antichain; quyết định** |
| — | `README.md` | 51 | Tài liệu này |""",
    ),
    (
        r"""| 2 | **Mô hình A chính thức; Model B ngoài phạm vi** | Hai mô hình **không** tương đương (mâu thuẫn C-1) |""",
        r"""| 2 | **Mô hình A chính thức; Model B ngoài phạm vi** | Hai mô hình **không** tương đương (mâu thuẫn C-1) — đã kiểm chứng bằng máy, 12 438/20 000 mẫu trả lời khác nhau |
| 2b | **Âm tính sound cần biến tóm tắt TỐI THIỂU** | Tóm tắt tối đa (siêu xấp xỉ) **không** suy ra được âm tính sound — vi phạm 3 281/10 000 mẫu. Tóm tắt tối thiểu: 0/10 000. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 |""",
    ),
]

# ------------------------------------------------------------------ EXEC
FEX = "EXECUTION_STATUS_VI.md"
REX = [
    (
        r"""# EXECUTION STATUS — BỘ KHUNG Q1 (Phase 33–50)""",
        r"""# EXECUTION STATUS — BỘ KHUNG Q1 (Phase 33–51)""",
    ),
    (
        r"""| — | `EXECUTION_STATUS_VI.md` | **HOÀN THÀNH** | — | Tài liệu này |

**Tổng: 25/25 file — 6.582 dòng, ≈601 KB.**""",
        r"""| — | `EXECUTION_STATUS_VI.md` | **HOÀN THÀNH** | — | Tài liệu này |
| — | `SEMANTIC_CONSISTENCY_AUDIT.md` | **HOÀN THÀNH** | 611 | **Phase 51** — kiểm toán mâu thuẫn Model A/B; bảng so sánh 12 tiêu chí; phân tích antichain; quyết định + điều kiện |

**Tổng: 26 file — ≈6.9k dòng.** (Con số dòng của 25 file gốc giữ nguyên ở bảng trên.)""",
    ),
    (
        r"""| **48** | Tạo bộ khung chính thức | **HOÀN THÀNH** — 25/25 file |
| **49** | Giới hạn vai trò của AI | **ÁP DỤNG xuyên suốt** — nhãn trạng thái 7 loại trong `20_...` §0; ranh giới trong `19_...` |
| **50** | Kiểm tra, bàn giao, đồng bộ GitHub | **HOÀN THÀNH** — xem §6 |""",
        r"""| **48** | Tạo bộ khung chính thức | **HOÀN THÀNH** — 25/25 file |
| **49** | Giới hạn vai trò của AI | **ÁP DỤNG xuyên suốt** — nhãn trạng thái 7 loại trong `20_...` §0; ranh giới trong `19_...` |
| **50** | Kiểm tra, bàn giao, đồng bộ GitHub | **HOÀN THÀNH** — xem §6 |
| **51** | **Kiểm toán & sửa mâu thuẫn ngữ nghĩa Model A / Model B** | **HOÀN THÀNH** — `SEMANTIC_CONSISTENCY_AUDIT.md`; đồng bộ `01_`, `02_`, `03_`, `05_`, `07_`, `09_`, `12_`, `FINAL_`, `README_`, file này. Xem §3.1 và §7 |""",
    ),
    (
        r"""| Q-1 | Ngữ nghĩa ràng buộc nhãn | **Mô hình A** (`Λ(π) ⊆ S`) | Cơ chế antichain chỉ hoạt động với mô hình A. Có tiền lệ mạnh |""",
        r"""| Q-1 | Ngữ nghĩa ràng buộc nhãn | **Mô hình A** (`Λ(π) ⊆ S`) | **Sửa theo Phase 51:** lý do cũ ("chỉ Mô hình A dùng được antichain") là **sai** — Mô hình B cũng dùng được antichain theo chiều tối thiểu (0/5000 sai). Lý do đúng: **NP-completeness** của Mô hình B + **tính độc lập chính sách (P10)** + tiền lệ mạnh. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.2 |""",
    ),
    (
        r"""| Q-11 | Trạng thái tổng thể | **CONDITIONAL GO** | Phụ thuộc G2 — đọc 4 bài quyết định trước 23/01/2027 |""",
        r"""| Q-11 | Trạng thái tổng thể | **CONDITIONAL GO** | Phụ thuộc G2 — đọc 4 bài quyết định trước 23/01/2027 |
| **Q-12** | **Biến tóm tắt cho âm tính sound** | **Hai biến**: \(S^{+}[v]=\operatorname{amax}(\mathcal{F}[v])\) (dương) và \(S^{-}[v]=\operatorname{amin}(\mathcal{F}[v])\) (âm) | **Phase 51.** Tóm tắt siêu xấp xỉ (tối đa) **không** suy ra được âm tính sound — vi phạm 3 281/10 000 mẫu; tối thiểu: 0/10 000. Toàn bộ P1–P8, T1, E-1..E-11 đã tách theo chiều \(+\)/\(-\) |
| **Q-13** | **Chứng nhận âm tính dựa trên biến nào** | **Biến âm tính \(S^{-}\)** | **Phase 51.** T1 (và P2⁻, P4⁻) dựa trên \(S^{-}\), **không** phải \(S^{+}\). Nhánh dự phòng: biến **upward-closed** đơn nhất \(S^{\uparrow}\) (đánh đổi bộ nhớ cấp số mờ) |
| **Q-14** | **Tuyên bố "Model B không dùng được antichain"** | **REFUTED CLAIM** | **Phase 51.** Bị bác bỏ bằng kiểm chứng trực tiếp (0/5000 sai). Không được lặp lại trong bài báo |""",
    ),
    (
        r"""| **P2** | Join không bảo toàn siêu xấp xỉ → T1 không chứng minh được | Trung bình | `07_...` §2 (P2) |""",
        r"""| **P2** | Join không bảo toàn siêu xấp xỉ → T1 không chứng minh được | Trung bình | `07_...` §2 (P2) |
| **P2-51** | **Join trên tóm tắt tối thiểu không bảo toàn bao hàm** (522/20 000 vi phạm) nhưng **vẫn** bảo toàn âm tính sound (0/20 000 sai) | Trung bình | `07_...` §2 (P2⁻); `SEMANTIC_CONSISTENCY_AUDIT.md` §2.4 |
| **F-04** | **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên \(S^{+}\) | **Cao** (đã xảy ra trong bản nháp) | `07_...` §1 (D-4a/b), §2; `03_...` §1.5; `05_...` H1-a |
| **NP-51** | Mô hình B (không rút gọn) là **NP-complete** trên DAG → củng cố lựa chọn Mô hình A | — | `SEMANTIC_CONSISTENCY_AUDIT.md` §6.2 |""",
    ),
    (
        r"""| 1 | Tính nhất quán toán học | Đối chiếu Model A/B, U1/U2 giữa `02_`, `03_`, `07_`, `12_`, `13_` | ✅ |""",
        r"""| 1 | Tính nhất quán toán học | Đối chiếu Model A/B, U1/U2 giữa `02_`, `03_`, `07_`, `12_`, `13_` | ✅ — **Phase 51 đã kiểm toán lại và sửa 4 lỗi** (xem §3.1) |""",
    ),
    (
        r"""| 05/12/2026 | **Lần 2.** Hoàn thành Phase 38–50. **25/25 file** (6.582 dòng, ≈601 KB). 11 quyết định đã chốt (thêm Q-7..Q-11). 10 rủi ro lớn. 9 tiêu chí giết K1–K9 + 8 cổng G1–G8. 24 điều kiện khắc phục từ phản biện 3 reviewer. Trạng thái: **CONDITIONAL GO**. |""",
        r"""| 05/12/2026 | **Lần 2.** Hoàn thành Phase 38–50. **25/25 file** (6.582 dòng, ≈601 KB). 11 quyết định đã chốt (thêm Q-7..Q-11). 10 rủi ro lớn. 9 tiêu chí giết K1–K9 + 8 cổng G1–G8. 24 điều kiện khắc phục từ phản biện 3 reviewer. Trạng thái: **CONDITIONAL GO**. |
| 05/12/2026 | **Lần 3 — Phase 51: Kiểm toán & sửa mâu thuẫn ngữ nghĩa Model A / Model B.** Tạo `SEMANTIC_CONSISTENCY_AUDIT.md`. Phát hiện **4 lỗi** ngữ nghĩa mức định nghĩa (xem §3.1) và sửa tại `01_`, `02_`, `03_`, `05_`, `07_`, `09_`, `12_`, `FINAL_`, `README_`. Thêm **Q-12..Q-14**. Tách toàn bộ chuỗi bổ đề theo chiều \(+\)/\(-\). Bác bỏ tuyên bố *"Model B không dùng được antichain"*. Trạng thái vẫn: **CONDITIONAL GO**. |

---

## 3.1. Bốn lỗi ngữ nghĩa tìm được trong Phase 51

| # | Lỗi | Nơi | Sửa bằng |
|---|---|---|---|
| **E-1** | §1.4 dùng công thức **Mô hình B** (\(P\subseteq\Lambda(\pi)\)) nhưng gọi là "Mô hình A" | `03_...` §1.4 | Viết lại theo \(\Lambda(\pi)\subseteq P\); thêm §1.5 |
| **E-2** | Bảng Singleton / Conjunctive mô tả nhãn **bắt buộc** phải xuất hiện | `03_...` §1.4, `02_...` §2 | Sửa thành "tập nhãn **được phép**" |
| **E-3** | D-3 (và P1–P8, T1, E-1..E-11) dùng ngữ nghĩa **Mô hình B**; tóm tắt **siêu xấp xỉ** bị lấy làm cơ sở của âm tính sound | `07_...` | Tách D-4a/D-4b/D-4c; tách P1⁺/P1⁻ … P8⁺/P8⁻; T1 dựa trên \(S^{-}\) |
| **E-4** | Tuyên bố *"Mô hình B không biểu diễn được bằng antichain"* | `01_...`, `02_...`, `03_...` | **REFUTED CLAIM** — bằng chứng trực tiếp (0/5000 sai) |""",
    ),
]


def apply(fname: str, pairs) -> tuple[int, list[str]]:
    path = os.path.join(BASE, fname)
    with io.open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    ok, miss = 0, []
    for old, new in pairs:
        if old in text:
            text = text.replace(old, new, 1)
            ok += 1
        else:
            miss.append(old.split("\n")[0][:90])
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return ok, miss


def main() -> None:
    for fname, pairs in [(FFIN, RFIN), (FRD, RRD), (FEX, REX)]:
        ok, miss = apply(fname, pairs)
        print(f"{fname}: {ok}/{len(pairs)} thanh cong")
        for m in miss:
            print(f"   KHONG KHOP: {m}")


if __name__ == "__main__":
    main()
