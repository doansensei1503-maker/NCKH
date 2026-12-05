"""Phase 51 - batch 4: 04_, 06_, 08_, 10_, 13_, 17_, va cap nhat audit §7.

Giu nguyen CRLF khi ghi (dung pathlib.read_text/newline='').
"""
from __future__ import annotations

import pathlib

BASE = pathlib.Path(
    r"D:\NCKH\AI_SECURITY_RESEARCH_2027\15_Q1_RESEARCH_BLUEPRINT_VI"
)


def apply(fname: str, pairs) -> tuple[int, list[str]]:
    path = BASE / fname
    text = path.read_text(encoding="utf-8", newline="")
    crlf = "\r\n" in text
    norm = text.replace("\r\n", "\n")
    ok, miss = 0, []
    for old, new in pairs:
        old_n = old.replace("\r\n", "\n")
        new_n = new.replace("\r\n", "\n")
        if old_n in norm:
            norm = norm.replace(old_n, new_n, 1)
            ok += 1
        else:
            miss.append(old.split("\n")[0][:90])
    out = norm.replace("\n", "\r\n") if crlf else norm
    path.write_text(out, encoding="utf-8", newline="")
    return ok, miss


# ------------------------------------------------------------------ 04_
R04 = [
    (
        r"""| **H1-a** | Tồn tại một cấu trúc tóm tắt một phần, đóng dưới phép join trên antichain, **bảo toàn tính siêu xấp xỉ** khi áp dụng mô hình U1 | **RESEARCH HYPOTHESIS** | Chứng minh bổ đề (bổ đề siêu xấp xỉ); **và** differential test với oracle |""",
        r"""| **H1-a** | Tồn tại một cấu trúc tóm tắt một phần, đóng dưới phép join trên antichain, với **hai biến tóm tắt** \(S^{+}\) (phần tử tối đa — dương tính) và \(S^{-}\) (phần tử tối thiểu — âm tính), **bảo toàn âm tính sound** khi áp dụng mô hình U1 | **RESEARCH HYPOTHESIS** | Chứng minh bổ đề (P2⁻ + P4⁻); **và** differential test với oracle |""",
    ),
    (
        r"""> **Ba cơ chế đã được đề xuất trong khung cũ** — và đánh giá của chúng **thay đổi** dưới phạm vi
> mới:
>""",
        r"""> **Đính chính Phase 51 — định nghĩa toán học của RQ1 phải nêu đúng biến tóm tắt.**
> Vì truy vấn âm tính sound là **chiều ngược** của chiều bảo hàm, tóm tắt **siêu xấp xỉ** (tối đa)
> **không** suy ra được nhánh \(\mathsf{FALSE}\). Kiểm chứng trực tiếp trên 10 000 mẫu: tóm tắt tối đa
> vi phạm âm tính sound **3 281** lần; tóm tắt **tối thiểu** \(S^{-}[v]=\operatorname{amin}(\mathcal{F}[v])\)
> vi phạm **0** lần.
>
> Vì vậy định nghĩa đúng của RQ1 phải yêu cầu chỉ mục có **biến âm tính** \(S^{-}\), cụ thể:
>
> \[
> I(Q)=\mathsf{FALSE} \;\Longrightarrow\;
> \Bigl[\nexists\,\pi : s\leadsto t \text{ thỏa } \mathcal{P}\Bigr]
> \;\wedge\;
> \Bigl[\nexists\, x\in S^{-}[s] \text{ với } x\subseteq P \text{ cho } P\in\mathcal{P}\Bigr]
> \]
>
> Biến \(S^{+}\) vẫn cần cho **dương tính** (tìm đường đi thỏa), nhưng **không** được dùng để suy ra
> \(\mathsf{FALSE}\). Xem `07_KHUNG_DINH_LY_VA_BO_DE.md` D-4a/D-4b và
> `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3.

> **Ba cơ chế đã được đề xuất trong khung cũ** — và đánh giá của chúng **thay đổi** dưới phạm vi
> mới:
>""",
    ),
]

# ------------------------------------------------------------------ 06_
R06 = [
    (
        r"""Danh sách này là **ràng buộc bắt buộc**, không phải gợi ý. Bản gốc ở
`NOVELTY_VERIFICATION_REPORT.md` §7 đã cấm một số mục; bộ khung mới cấm thêm.""",
        r"""Danh sách này là **ràng buộc bắt buộc**, không phải gợi ý. Bản gốc ở
`NOVELTY_VERIFICATION_REPORT.md` §7 đã cấm một số mục; bộ khung mới cấm thêm.

> **⚠ Đính chính Phase 51 — bổ sung một tuyên bố cấm.**
>
> | # | Tuyên bố bị cấm | Vì sao |
> |---|---|---|
> | **N-17** | *"Việc dùng antichain tối thiểu (\(\operatorname{amin}\)) để chứng nhận âm tính sound là đóng góp mới"* | Đây là **kỹ thuật chuẩn hoá** đã biết (đảo chiều của antichain tối đa), không phải phát minh. Bài báo **phải** nói rõ đây là **chuẩn hoá kỹ thuật**, và tính mới phải nằm ở **tổ hợp** (một phần + âm tính sound + động U1 + ngân sách bộ nhớ), **không** nằm ở cơ chế antichain |
>
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3.""",
    ),
]

# ------------------------------------------------------------------ 08_
R08 = [
    (
        r"""| **D-2** | Chỉ mục trả `FALSE` sai | Không kiểm tra siêu xấp xỉ | Vi phạm soundness | **Differential test**; \(\mathrm{FNR}\) phải = 0 |""",
        r"""| **D-2** | Chỉ mục trả `FALSE` sai | Dùng **nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt **tối đa** (siêu xấp xỉ) thay vì **tối thiểu** | Vi phạm soundness | **Differential test**; \(\mathrm{FNR}\) phải = 0. Kiểm chứng Phase 51: tóm tắt tối đa vi phạm âm tính sound ở **3 281/10 000** mẫu, tóm tắt tối thiểu ở **0/10 000** |""",
    ),
]

# ------------------------------------------------------------------ 10_
R10 = [
    (
        r"""| **ĐỀ TÀI NÀY** | **Có (tập)** | **Có** | **U1 append-only** | **Có** | **Có** | **U1** |""",
        r"""| **ĐỀ TÀI NÀY** | **Có (tập)** | **Có** | **U1 append-only** | **Có** | **Có** | **U1** |

> **Đính chính Phase 51 — cột "Âm tính sound" phải được hiểu là "trên biến tóm tắt TỐI THIỂU".**
> Với Mô hình A, âm tính sound **không** suy ra được từ tóm tắt siêu xấp xỉ (tối đa): kiểm chứng trên
> 10 000 mẫu cho thấy tóm tắt tối đa vi phạm âm tính sound **3 281** lần, còn tóm tắt tối thiểu
> \(\operatorname{amin}\) vi phạm **0**. Vì vậy hàng cuối chỉ đúng **với điều kiện** mà tác giả phải
> chứng minh (P2⁻/P4⁻) — trạng thái vẫn là `PROPOSED`, chưa chứng minh.
>
> Đồng thời, Phase 51 **thu hẹp** phạm vi tuyên bố tính mới: đóng góp **không** nằm ở cơ chế
> antichain (đã là prior art) mà nằm ở **tổ hợp** một phần + âm tính sound + động U1 + ngân sách
> bộ nhớ. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3.""",
    ),
]

# ------------------------------------------------------------------ 13_
R13 = [
    (
        r"""> - **Mô hình A** (đề tài này): *"luồng này có mang nhãn `credential` **không**?"* → trả lời: có đường đi
>   mà **mọi** nhãn đều thuộc tập được phép.
> - **Mô hình B / taint** (TTP): *"luồng này có mang nhãn `tainted` **không**?"* → trả lời: có đường đi
>   **chứa** nhãn `tainted`.
>
> **Hai câu hỏi này khác nhau**, và chỉ câu thứ nhất nằm trong phạm vi đề tài.""",
        r"""> - **Mô hình A** (đề tài này): *"luồng này có mang nhãn `credential` **không**?"* → trả lời: có đường đi
>   mà **mọi** nhãn đều thuộc tập được phép.
> - **Mô hình B / taint** (TTP): *"luồng này có mang nhãn `tainted` **không**?"* → trả lời: có đường đi
>   **chứa** nhãn `tainted`.
>
> **Hai câu hỏi này khác nhau**, và chỉ câu thứ nhất nằm trong phạm vi đề tài.
>
> **Đính chính Phase 51.** Vì Mô hình A là ngữ nghĩa **bao hàm**, câu hỏi thực tế của đề tài là
> *"có đường đi nào mà **mọi** nhãn đều được phép không?"*. Khi **không** có đường đi như vậy,
> đề tài **chứng nhận** (suy ra âm tính) — và việc chứng nhận đó dựa trên **biến tóm tắt tối thiểu**
> \(S^{-}\), không phải tóm tắt siêu xấp xỉ. Với Mô hình B/taint, ngược lại, chỉ cần **một** nhãn
> `tainted` xuất hiện là đủ — đó là câu hỏi dễ hơn nhiều, và **không** phải bài toán của đề tài.
>
> Vì vậy bài báo **phải** phân biệt hai câu hỏi trên, và **không** được dùng kết quả của TTP
> (dương tính giả, không chứng nhận) để nói rằng đề tài này "đã giải quyết" taint-tracking.""",
    ),
]

# ------------------------------------------------------------------ 17_
R17 = [
    (
        r"""| **K3** | Theoretical infeasibility | Không chứng minh được soundness | **Rút gọn**: nay chỉ cần T1 cho **Mô hình A + U1**; không cần họ nhãn mạnh nhất | Tuần 17 (02/04/2027) |
| **K4** | Label-product emptiness | Antichain siêu bậc hai | **Rút gọn**: nay chỉ cần đo trên **Mô hình A**, họ chính sách Conjunctive | Tuần 17 (02/04/2027) |""",
        r"""| **K3** | Theoretical infeasibility | Không chứng minh được soundness | **Rút gọn**: nay chỉ cần T1 cho **Mô hình A + U1**; không cần họ nhãn mạnh nhất | Tuần 17 (02/04/2027) |
| **K4** | Label-product emptiness | Antichain siêu bậc hai | **Rút gọn**: nay chỉ cần đo trên **Mô hình A**, họ chính sách Conjunctive | Tuần 17 (02/04/2027) |
| **K3b** | *(mới, Phase 51)* | **Không chứng minh được âm tính sound trên biến tóm tắt TỐI THIỂU** trong 12 tuần | Nhánh **D-C** (chỉ giữ đóng góp về đặc tả `FRESH` + đặc trưng \(\mathcal{F}(B)\)) | Tuần 17 (02/04/2027) |
| **K4b** | *(mới, Phase 51)* | Kích thước **cả hai** biến tóm tắt \(S^{+}\), \(S^{-}\) đều siêu bậc hai nhất quán — **hoặc** biến upward-closed vượt ngân sách | Nhánh **D-C**; hoặc chuyển sang thiết kế **một biến upward-closed** | Tuần 17 (02/04/2027) |""",
    ),
    (
        r"""| **R-N-03** | **Sai lầm phạm vi Mô hình A vs B** — người đọc tưởng đề tài giải quyết cả Model B | Trung bình | Cao — bị hiểu nhầm nghiêm trọng | (a) Abstract nêu rõ **Mô hình A**; (b) mục "Giới hạn đã biết" nêu rõ Model B **không** được giải quyết; (c) thuật ngữ "ràng buộc nhãn theo tập" chỉ dùng cho Model B | Reviewer hỏi "Model B đâu?" trong vòng phản hồi đầu tiên | Tác giả |""",
        r"""| **R-N-03** | **Sai lầm phạm vi Mô hình A vs B** — người đọc tưởng đề tài giải quyết cả Model B | Trung bình | Cao — bị hiểu nhầm nghiêm trọng | (a) Abstract nêu rõ **Mô hình A**; (b) mục "Giới hạn đã biết" nêu rõ Model B **không** được giải quyết; (c) thuật ngữ "ràng buộc nhãn theo tập" chỉ dùng cho Model B | Reviewer hỏi "Model B đâu?" trong vòng phản hồi đầu tiên | Tác giả |
| **R-N-08** | *(mới, Phase 51)* **Dùng nhầm biến tóm tắt** — lập luận âm tính sound trên tóm tắt siêu xấp xỉ (tối đa) thay vì tóm tắt tối thiểu | **Cao** — đã xảy ra trong bản nháp, có thể tái diễn khi tác giả viết chứng minh | (a) Mọi định nghĩa trong `07_` ghi rõ **chiều** (+/−); (b) Bổ đề được tách thành P2⁺/P2⁻, P4⁺/P4⁻; (c) **Differential test bắt buộc** kiểm tra âm tính trên \(S^{-}\) | Harness báo FNR > 0 trên ≥1% truy vấn âm | Tác giả |
| **R-N-09** | *(mới, Phase 51)* **Tuyên bố sai** rằng Mô hình B không dùng được antichain | Trung bình | Cao — reviewer đối thủ có thể bác bỏ | (a) **Không** được viết tuyên bố đó trong bài báo; (b) nếu có, phải kèm bằng chứng kiểm chứng (0/5000 sai) | Bản thảo chứa "Model B cannot use antichain" | Tác giả |""",
    ),
]


def main() -> None:
    for fname, pairs in [
        ("04_CAU_HOI_NGHIEN_CUU.md", R04),
        ("06_DONG_GOP_KHOA_HOC_COT_LOI.md", R06),
        ("08_MO_HINH_TOI_UU_HOA.md", R08),
        ("10_KIEM_TOAN_TINH_MOI.md", R10),
        ("13_UNG_DUNG_AI_AGENT_SECURITY.md", R13),
        ("17_RUI_RO_VA_GO_NO_GO.md", R17),
    ]:
        ok, miss = apply(fname, pairs)
        print(f"{fname}: {ok}/{len(pairs)} thanh cong")
        for m in miss:
            print(f"   KHONG KHOP: {m}")


if __name__ == "__main__":
    main()
