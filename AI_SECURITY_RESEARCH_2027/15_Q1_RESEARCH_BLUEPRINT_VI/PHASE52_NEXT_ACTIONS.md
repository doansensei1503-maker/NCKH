# NEXT ACTIONS — Phase 52

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Phạm vi:** `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/` — bộ khung SARC/APEX.
> **Ngày bắt đầu kế hoạch:** 07/12/2026 · **Ngân sách:** 1.950 giờ · 30 giờ/tuần · 65 tuần.
>
> **Trạng thái tài liệu này:** **BẢN ĐỒ HÀNH ĐỘNG — mọi hạng mục đều là hành động của TÁC GIẢ. Phase 52 không tự thực hiện hạng mục nào.**

---

## 0. Trạng thái khi kết thúc Phase 52

| Hạng mục | Số lượng | Ghi chú |
|---|---|---|
| Quyết định tác giả cần đóng | **8** (Q1–Q8) | Tất cả `PENDING` — **đúng quy trình** |
| Định nghĩa đã khóa | **16** (D52-0..D52-16) | Đã qua 2 vòng quét sạch |
| Nghĩa vụ chứng minh đã phân rã | **21** (P1–P17, T1–T4) | **`PROVED = 0`** |
| Phát biểu kiểm chứng bằng máy | **23** | 23/23 PASS |
| Phản ví dụ đã dựng | **16** (CE-1..CE-4, CEA-1..CEA-6, CT-1..CT-6) | |
| Phản ví dụ **còn phải dựng** | **5** (CE-5..CE-9) | Ràng buộc cho T2/T3/T4 |
| Lỗi nhất quán đã sửa | **7** (ERR-52-01..07) | 2 lỗi thật, 5 sửa diễn đạt |
| Quét tự động | **2 scanner, 31 file, 13 820 dòng, 686 bảng** | 0 lỗi, 0 cảnh báo |

> **Tóm tắt một câu:** khung đã **sẵn sàng để chứng minh** nhưng **chưa được chứng minh**;
> và **sẵn sàng để quyết định** nhưng **chưa có quyết định nào được chốt**.

---

## 1. Bản đồ hành động — tổng quan

```
   ┌──────────────────────────────────────────────────────────────┐
   │  GIAI ĐOẠN 0 — CHỐT QUYẾT ĐỊNH (tuần 1–2, ~12 giờ)         │
   │  NA-1..NA-3: Q1–Q8 → ACCEPTED/REJECTED                       │
   │  Cổng: G0 — khung đã khóa, định nghĩa đã chốt               │
   └───────────────────────────┬──────────────────────────────────┘
                               ▼
   ┌──────────────────────────────────────────────────────────────┐
   │  GIAI ĐOẠN 1 — CHIẾN LƯỢC CHỨNG MINH (tuần 2–6, ~40 giờ)    │
   │  NA-4: đóng các trường hợp biên còn hở                       │
   │  NA-2: KC-1 đối chiếu BFL  ← RỦI RO LỚN NHẤT               │
   │  NA-5: đọc SEA 2025                                          │
   │  NA-6: PO52-P5/P6/P7 — FRESH (rủi ro cao nhất về lý thuyết)  │
   └───────────────────────────┬──────────────────────────────────┘
                               ▼
   ┌──────────────────────────────────────────────────────────────┐
   │  GIAI ĐOẠN 2 — VIẾT LẬP LUẬN (tuần 6–14, ~110 giờ)         │
   │  NA-7: PO52-EQ1 → PROVED (nền tảng)                          │
   │  NA-8: sửa phát biểu T3 trong 07_                            │
   │  NA-9: PO52-P2, P3, P4                                       │
   │  NA-10: PO52-T1 (soundness)                                  │
   │  NA-11: PO52-T2, T3, T4                                       │
   └───────────────────────────┬──────────────────────────────────┘
                               ▼
   ┌──────────────────────────────────────────────────────────────┐
   │  GIAI ĐOẠN 3 — PHẢN VÍ DỤ CÒN THIẾU (chạy song song 2)    │
   │  NA-12: CE-5..CE-9                                            │
   │  NA-13: đo CR+ thực tế (khoảng trống đã biết từ Phase 51)   │
   └───────────────────────────┬──────────────────────────────────┘
                               ▼
   ┌──────────────────────────────────────────────────────────────┐
   │  GIAI ĐOẠN 4 — ĐỒNG BỘ HỆ THỐNG (liên tục)                 │
   │  NA-14: NA-15: NA-16: NA-17                                   │
   └──────────────────────────────────────────────────────────────┘
```

---

## 2. Giai đoạn 0 — Chốt quyết định (tuần 1–2, ≈ 12 giờ)

> **Cổng G0:** trước khi viết bất kỳ lập luận toán học nào, tác giả **phải** chốt Q1–Q8.
> Lý do: Q1 (biến tóm tắt) quyết định **toàn bộ** phát biểu của P1–P17 và T1–T4.
> Viết lập luận trước khi chốt Q1 là viết lại.

### NA-1 — Chốt Q1 (biến tóm tắt) — **ưu tiên tuyệt đối**

| Mục | Nội dung |
|---|---|
| **Nguồn** | `PHASE52_AUTHOR_DECISION_REGISTER.md` Q1 |
| **Câu hỏi** | Dùng **một** biến tóm tắt tối thiểu \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) cho cả hai chiều, hay giữ hai biến? |
| **Khuyến nghị kỹ thuật** | **(a) — một biến tối thiểu** |
| **Bằng chứng ủng hộ** | EQ52-1 (0/40 856 sai) cho phép dùng `amin` cho **cả hai** chiều; `amax` hỏng **cả hai** chiều (15 407/30 994); một biến ⇒ chi phí bộ nhớ **không nhân đôi** |
| **Bằng chứng phản đối** | Tóm tắt tối thiểu có thể **bùng nổ** theo \(\sigma\) (giới hạn Sperner) — đây là điều kiện của nhánh pivot RB-1.1 |
| **Hệ quả toán học** | P2/P3 phải chứng minh cho **chiều tối thiểu**; T2 có thêm hằng số \(\kappa(\sigma,\mathscr{P})\) |
| **Hệ quả thuật toán** | `contribute` + join \(\sqcup\) trên antichain tối thiểu; `project` là bao hàm ngược |
| **Hệ quả thực nghiệm** | \(\mathrm{CR}^{+}\) phải đo với **một** biến; workload generator phải sinh nhãn theo kiểu **tập con**, không phải tập bắt buộc |
| **Trạng thái hiện tại** | `PENDING` |
| **Cổng** | Không sang Giai đoạn 1 khi chưa chốt |

> **Lưu ý về RB-1.1:** nếu sau NA-13 đo thấy \(\mathrm{CR}^{+}\) không đạt chấp nhận được với biến tối
> thiểu, **đây** là lúc áp dụng nhánh pivot — chuyển sang biến upward-closed đơn nhất (đánh đổi bộ nhớ).
> Xem `17_...` §3.

### NA-2 — Chốt Q2–Q8 — **ưu tiên cao** (≈ 8 giờ)

| Mã | Câu hỏi | Khuyến nghị kỹ thuật | Trạng thái |
|---|---|---|---|
| **NA-2a** | **Q2** — phạm vi T1: chính sách cố định hay động? | (a) chính sách cố định cho T1; nêu phiên bản yếu hơn nếu còn thời gian | `PENDING` |
| **NA-2b** | **Q3** — có giữ U1 hay mở rộng sang U2? | (a) giữ U1; U2 để "Limitations" | `PENDING` |
| **NA-2c** | **Q4** — phạm vi âm tính: chỉ Model A hay cả Model B? | (a) Model A | `PENDING` |
| **NA-2d** | **Q5** — `FRESH` kiểm tra theo chiều nào? | (a) **cả hai chiều** — bắt buộc cho F-01/F-03 | `PENDING` |
| **NA-2e** | **Q6** — ngân sách giờ cho việc sửa khung | (a) không tính vào 1.950 giờ, nhưng **phải nêu** trong bài báo | `PENDING` |
| **NA-2f** | **Q7** — thực hiện KC-1 (đối chiếu BFL) sớm? | (a) **có**, tháng 1 | `PENDING` |
| **NA-2g** | **Q8** — quy ước đường đi không rỗng | (a) **đã chốt** — ≥ 1 cạnh; \(s=t\) xử lý như truy vấn riêng | `PENDING` (kỹ thuật đã nghiêng hẳn về (a)) |

> **Ghi chú:** Q8 thực ra **đã** được khóa về mặt kỹ thuật ở Phase 51 (D52-2), nhưng vẫn giữ
> `PENDING` vì đề bài yêu cầu **tác giả** duyệt. Đây là hạng mục dễ nhất để đóng — nên đóng **sớm**
> để mở khóa Giai đoạn 1.

### NA-3 — Ghi nhận trạng thái quyết định vào sổ đăng ký — (≈ 2 giờ)

| Mục | Nội dung |
|---|---|
| **Việc** | Cập nhật cột "Trạng thái" trong `PHASE52_AUTHOR_DECISION_REGISTER.md` từ `PENDING` → `ACCEPTED`/`REJECTED`, kèm **ngày** và **lý do** |
| **Nguyên tắc** | Phase 52 **không** tự ý ghi `ACCEPTED` — đây là hành động của tác giả |
| **Truy vết** | Mọi thay đổi trạng thái phải có ngày + lý do, theo R-52.6 |

---

## 3. Giai đoạn 1 — Chiến lược chứng minh (tuần 2–6, ≈ 40 giờ)

### NA-4 — Đóng các trường hợp biên còn hở — **ưu tiên cao** (≈ 6 giờ)

`PHASE52_PROOF_OBLIGATIONS.md` §2.5 liệt kê 6 trường hợp biên B1–B6 của PO52-EQ1 mà **chưa** được
kiểm chứng máy.

| Mã | Trường hợp biên | Việc cần làm |
|---|---|---|
| **NA-4a** | B1: \(\mathcal{F}=\emptyset\) | Thêm vào `phase52_verify.py`, kỳ vọng 0 sai |
| **NA-4b** | B2: \(\mathcal{F}=\{\emptyset\}\) | Thêm vào script, kỳ vọng 0 sai |
| **NA-4c** | B3: \(S=\emptyset\) | Thêm vào script, kỳ vọng 0 sai |
| **NA-4d** | B4: \(\sigma=0\) | Thêm vào script **hoặc** ghi rõ nằm ngoài phạm vi (E-8 giả thiết \(\sigma\ge1\)) |
| **NA-4e** | B5: \(\mathcal{F}\) là antichain sẵn | Thêm vào script, kỳ vọng 0 sai |
| **NA-4f** | B6: \(\sigma=1\) | Thêm vào script, kỳ vọng 0 sai |

> **Đây là hạng mục rẻ nhất với giá trị cao nhất:** ≈ 6 giờ làm cho PO52-EQ1 — nghĩa vụ
> **nền tảng** — có **đầy đủ** trường hợp biên. Sau đó có thể nâng trạng thái từ
> `MACHINE-CHECKED` lên `SKELETON` (có lập luận) mà không còn lỗ hổng biên.

### NA-5 — KC-1: Đối chiếu với họ BFL — **RỦI RO LỚN NHẤT** (≈ 8 giờ)

| Mục | Nội dung |
|---|---|
| **Nguồn** | `PHASE52_PROOF_OBLIGATIONS.md` §7.6 (KC-1); `07_...` §3.5 |
| **Vấn đề** | Nếu điều kiện soundness của T1 chỉ là BFL viết lại → **đóng góp yếu**, reviewer sẽ chặn |
| **Việc** | (1) Đọc điều kiện soundness của họ **BFL**; (2) viết bảng so sánh 5 dòng × 6 cột: điều kiện / giả thiết / kết luận / phạm vi / khác biệt / hệ quả; (3) kết luận rõ T1 **khác** BFL ở đâu, hoặc **thừa nhận** là tương đương và đổi framing |
| **Ưu tiên** | **Cao nhất trong Giai đoạn 1** — không nên làm sau NA-6 vì NA-6 có thể **làm thay đổi** phát biểu T1 |
| **Ước lượng** | 4–6 giờ (đọc BFL + đọc lại điều kiện soundness) |

> **Đây là hạng mục có giá trị cao nhất theo giờ** trong toàn bộ Phase 52. Nó không tạo ra lập luận
> toán học mới, nhưng nó quyết định **đóng góp có đáng publish hay không**.

### NA-6 — PO52-P5/P6/P7: Vị từ `FRESH` — **rủi ro cao nhất về lý thuyết** (≈ 16 giờ)

| Mã | Nghĩa vụ | Nội dung | Trạng thái hiện tại |
|---|---|---|---|
| **NA-6a** | **PO52-P6** | "Đường đi mới chỉ qua đuôi" — nếu một đường đi thỏa **mới** xuất hiện sau \(\tau(s)\), thì nó đi qua ít nhất một đỉnh trong \(\mathrm{tail}(s,t)\) | `NOT STARTED` — **tác giả phải phát biện** |
| **NA-6b** | **PO52-P7** | "Kiểm tra đuôi đủ" — nếu `FRESH` xác nhận không có đường đi thỏa nào qua đuôi thì không có đường đi thỏa mới | `NOT STARTED` |
| **NA-6c** | **PO52-P5** | Tồn tại vị từ `FRESH` thỏa cả 3 yêu cầu: (1) **Sound**, (2) **Checkable** trong \(O(\lvert\mathrm{tail}(s,t)\rvert\cdot\mathrm{polylog}\,n)\) hoặc \(O(1)\), (3) **Policy-relative** | `UNVERIFIED` |

#### 3.0.1. Hướng tiếp cận đề xuất

| Bước | Nội dung | Ghi chú |
|---|---|---|
| 1 | Đọc lại định nghĩa D52-14 trong `PHASE52_FORMAL_DEFINITIONS_VI.md` | Ba yêu cầu đã khóa |
| 2 | Phát biện **PO52-P6** trên giấy — đây là **bổ đề then chốt** | Nếu P6 **sai**, cả T1 sập |
| 3 | Dựng **phản ví dụ CE-1** bằng tay (tối thiểu) — dùng mẫu ở `PHASE52_COUNTEREXAMPLES.md` §2.1.2 | Machine-check đã có 101 404/492 552; cần **bản tay** để đưa vào bài báo |
| 4 | Phát biểu **PO52-P5** với cả 3 yêu cầu | Yêu cầu (1) là soundness thật; (2)(3) là **tiện dụng** |
| 5 | Kiểm tra **chi phí** của `FRESH` trên workload thực tế | Nếu \(\ge\) chi phí fallback thì `CR⁺` mất ý nghĩa |

> **Cảnh báo tự đánh giá quá cao:** nếu chỉ chứng minh được yêu cầu (1) mà **không** được (2)(3),
> thì RQ1 chỉ đạt **một phần** — và bài báo **phải** nói rõ điều đó. Đừng viết "chúng tôi đạt
> được `FRESH` rẻ" nếu chưa có phép thử chi phí.

### NA-7 — Đọc SEA 2025 để đối chiếu T3 — **ưu tiên cao** (≈ 4 giờ)

| Mục | Nội dung |
|---|---|
| **Nguồn** | `PHASE52_PROOF_OBLIGATIONS.md` §9.5 (CET3-3); `07_...` §5.7 |
| **Rủi ro** | Nếu kỹ thuật phân tích của SEA 2025 chuyển được nguyên vẹn sang trường hợp có nhãn → **T3 là kết quả đã biết** → đóng góp không có |
| **Việc** | Đọc SEA 2025; viết bảng "kỹ thuật SEA 2025 → trường hợp có nhãn": kỹ thuật / giả thiết / có chuyển được không / lý do |
| **Ưuớc lượng** | 3–4 giờ |

### NA-8 — Sửa phát biểu T3 trong `07_` — **ưu tiên trung bình** (≈ 1 giờ)

| Mục | Nội dung |
|---|---|
| **Vấn đề** | `07_` §5.1 phát biểu T3 với điều kiện "(ii) tính **siêu xấp xỉ** sau mỗi lần chèn" — đây là **chiều bảo hàm**, **ngược** với điều kiện cần cho T1 |
| **Tại sao phải sửa** | `SEMANTIC_CONSISTENCY_AUDIT.md` §5.3: join trên tối thiểu **không** bảo hàm theo \(\sqsubseteq\) → phát biểu theo chiều bảo hàm là **không thể** chứng minh từ PO52-P2 |
| **Sửa thành** | "(ii) tính **âm tính sound** (PO52-P2) và **đúng đắn hai chiều** sau mỗi lần chèn" |
| **Vị trí sửa** | `07_KHUNG_DINH_LY_VA_BO_DE.md` §5.1 — **tác giả sửa**, Phase 52 không ghi đè tài liệu Phase 51 (R-52.5) |
| **Đã ghi nhận tại** | `PHASE52_PROOF_OBLIGATIONS.md` §9 (mục "Sửa chữa Phase 52") và `PHASE52_CONSISTENCY_REPORT.md` ERR-52-07 |

---

## 4. Giai đoạn 2 — Viết lập luận (tuần 6–14, ≈ 110 giờ)

> **Nguyên tắc:** mỗi nghĩa vụ chuyển từ `MACHINE-CHECKED` → `SKELETON` → `PROVED` phải đi qua
> **ba bước**: (i) viết lập luận; (ii) đối chiếu trường hợp biên; (iii) thủ bản.
> **Không** chuyển thẳng từ `MACHINE-CHECKED` → `PROVED`.

### NA-9 — PO52-EQ1 → `PROVED` (nền tảng) — **ưu tiên tuyệt đối** (≈ 12 giờ)

| Mục | Nội dung |
|---|---|
| **Hiện trạng** | `MACHINE-CHECKED` (0/40 856) + lập luận sơ bộ ở `PHASE52_PROOF_OBLIGATIONS.md` §2.4 |
| **Việc** | (1) Viết lại lập luận theo dạng bài báo với trích dẫn định nghĩa; (2) xử lý B1–B6 (sau NA-4); (3) tách rõ **A1–A3** (cần cho EQ52-1) khỏi **A4–A5** (chỉ cần cho âm tính sound); (4) thủ bản |
| **Đầu ra** | Bổ đề "Equivalence of path-set summary and minimal-antichain summary" |
| **Ghi chú** | Đây là định lý **đơn giản nhất** — chứng minh được sẽ tạo **nền** cho mọi định lý khác |

### NA-10 — PO52-P2, P3, P4 → `PROVED` (≈ 30 giờ)

| Mã | Nghĩa vụ | Ưu tiên | Ước lượng |
|---|---|---|---|
| **NA-10a** | **PO52-P2** — âm tính sound của join (0/160 000) | **Rất cao** — quyết định T1 | ≈ 12 giờ |
| **NA-10b** | **PO52-P3** — join kết hợp–giao hoán (0/20 000 × 2) | Cao — phải chứng minh **riêng** cho chiều tối thiểu | ≈ 8 giờ |
| **NA-10c** | **PO52-P4** — bất biến U1 (0/492 552) | **Rất cao** — mắt xích tới T1 | ≈ 10 giờ |

> **Cảnh báo P2:** P2 **phải** phát biểu theo **chiều âm sound + đúng đắn hai chiều**,
> **KHÔNG** theo chiều bảo hàm — vì join trên `amin` **vi phạm** bảo hàm (14 644/20 000).
> Đây là **điểm dễ sai nhất** trong toàn bộ khung.

### NA-11 — PO52-T1 (Soundness) — **ưu tiên tuyệt đối** (≈ 20 giờ)

| Mục | Nội dung |
|---|---|
| **Phụ thuộc** | NA-9, NA-10a, NA-10c, **NA-6a–6c**, NA-8 |
| **Chuỗi lập luận** | L1 (`FALSE` ⇒ đã kiểm tra đuôi) → L2 (`FRESH` sound ⇒ không đường đi **mới**) → L3 (tóm tắt âm sound tại \(\tau(s)\) ⇒ loại đường đi **cũ**) → L4 (ghép: loại trừ hai tập rời nhau) |
| **Điều kiện ý nghĩa khoa học** | KC-1 (NA-5) — **bắt buộc**; KC-2 (T1 có chỉ là mệnh đề định nghĩa không?); KC-3 (T1 có là hệ quả của DLCR không?) |
| **Ước lượng** | ≈ 20 giờ |

### NA-12 — PO52-T2, T3, T4 (≈ 48 giờ)

| Mã | Nghĩa vụ | Ưu tiên | Ước lượng | Ghi chú |
|---|---|---|---|---|
| **NA-12a** | **PO52-T2** — ràng buộc bộ nhớ | Cao | ≈ 16 giờ | Cần PO52-P9 (Sperner, ~1 giờ), PO52-P10 (**đã** machine-check), PO52-P11 |
| **NA-12b** | **PO52-T3** — bảo trì tăng dần | Cao | ≈ 18 giờ | Cần NA-8 trước; cần PO52-P12..P15; rủi ro CET3-3 (NA-7) |
| **NA-12c** | **PO52-T4** — trade-off bộ nhớ–chứng nhận | Trung bình | ≈ 14 giờ | **Chỉ làm T4 định tính** (hằng số \(\alpha>0\)) — theo `07_` §6.9, T4 định lượng vượt khả năng |

> **Ghi chú về T4:** theo đánh giá khả thi tự thực tế ở `07_` §6.9, **T4 định tính** khả thi,
> **T4 định lượng** trung bình, **T4 đầy đủ** thấp. Phase 52 khuyến nghị **chỉ cam kết T4 định tính**.

---

## 5. Giai đoạn 3 — Phản ví dụ còn thiếu (chạy song song Giai đoạn 2, ≈ 30 giờ)

### NA-13 — Dựng CE-5..CE-9 — **ưu tiên trung bình** (≈ 20 giờ)

| Mã | Phản ví dụ | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|
| **NA-13a** | **CE-7** — hàm tiềm năng \(\Phi\) sai | **Cao** | ≈ 5 giờ | — (phải làm **trước** CE-6) |
| **NA-13b** | **CE-6** — tổng chi phí \(\Omega(n^2)\) | Cao | ≈ 6 giờ | NA-13a |
| **NA-13c** | **CE-5** — phủ định T2 (bộ nhớ \(\Omega(\lvert V\rvert^2)\)) | Trung bình | ≈ 5 giờ | NA-12a |
| **NA-13d** | **CE-8** — \(\mathrm{CR}^{+}\to0\) khi \(B=O(n)\) | Thấp | ≈ 2 giờ | NA-14 |
| **NA-13e** | **CE-9** — \(\alpha\) là giới hạn | Thấp | ≈ 2 giờ | NA-14 |

> **Thứ tự bắt buộc:** CE-7 → CE-6. Dựng CE-6 trước khi chốt hàm tiềm năng thì **vô nghĩa**.
> (Đã ghi trong `PHASE52_COUNTEREXAMPLES.md` §5.3.)

### NA-14 — Đo \(\mathrm{CR}^{+}\) thực tế — **khoảng trống đã biết từ Phase 51** (≈ 10 giờ)

| Mục | Nội dung |
|---|---|
| **Khoảng trống** | Phase 51 đã ghi nhận: **độ lớn thực tế của \(\mathrm{CR}^{+}\)** với biến tối thiểu **chưa đo**; **bộ nhớ thực tế** của thiết kế một biến tối thiểu **chưa đo** |
| **Việc** | (1) Sinh workload (graph generator + policy generator); (2) quét ngân sách \(B\); (3) dựng \(\mathcal{F}(B)\) — đường cong \(\mathrm{CR}^{+}\) vs \(B\); (4) báo cáo cả **số mẫu** lẫn **kích thước** |
| **Rủi ro** | Nếu \(\mathrm{CR}^{+}\) thấp hơn kỳ vọng → áp dụng nhánh pivot RB-1.1 (biến upward-closed) |
| **Quan trọng** | Đây là nơi T4 và RQ2 gặp nhau. Không có NA-14 thì **không** có \(\mathcal{F}(B)\), và `17_...` K4b yêu cầu kích thước biến tối thiểu phải **siêu bậc hai nhất quán** |

> **Lưu ý:** \(\mathcal{F}(B)\) phải được **đo**, **không** được **giả định** — đây là A3 đã được
> chuyển từ giả thiết thành **đối tượng đo** (RQ2). Xem `01_...` §6.

---

## 6. Giai đoạn 4 — Đồng bộ hệ thống (liên tục)

### NA-15 — Giữ hai scanner chạy mỗi lần sửa tài liệu

```powershell
cd AI_SECURITY_RESEARCH_2027\_tools\audit
py.exe phase51_final_scan.py      # 9 quy tắc kỹ thuật của Phase 51
py.exe phase52_consistency_scan.py # 6 lớp C1–C6 + 7 mức độ kiện X1–X7 của Phase 52
py.exe phase52_verify.py           # 23 phát biểu toán học
```

| Mục | Nội dung |
|---|---|
| **Khi nào chạy** | Mỗi lần sửa bất kỳ tệp `.md` nào trong `15_...` |
| **Điều kiện đạt** | Cả **3** script trả exit code 0 |
| **Lưu ý** | Scanner có **tỉ lệ báo động giả** khá cao (xem `PHASE52_CONSISTENCY_REPORT.md` §2.5) — mỗi cảnh báo phải được **xem xét thủ công**, không được xoá đi mù |
| **Mở rộng (tùy chọn)** | Thêm `15_` vào `phase51_final_scan.py` hiện đang quét 31 file — nếu thêm file mới |

### NA-16 — Bổ sung `phase52_verify.py` theo NA-4

| Mục | Nội dung |
|---|---|
| **Việc** | Thêm 6 phép thử trường hợp biên B1–B6 (NA-4) vào `phase52_verify.py` |
| **Mục tiêu** | Nâng tổng số phát biểu từ **23** lên **29** |
| **Cập nhật** | Số liệu mới phải được phản ánh trong `PHASE52_PROOF_OBLIGATIONS.md` và `PHASE52_COUNTEREXAMPLES.md` |

### NA-17 — Đồng bộ `README.md` + `EXECUTION_STATUS_VI.md` (liên tục)

| Mục | Nội dung |
|---|---|
| **Khi nào** | Mỗi lần có quyết định tác giả được chốt (NA-3), hoặc mỗi định lý chuyển trạng thái |
| **Bảng tiến độ** | Thêm cột "Số định lý `PROVED`" để theo dõi tiến bộ thật |
| **Lịch sử** | Thêm một dòng cho mỗi lần khóa (đã thêm dòng Phase 52) |

---

## 7. Lộ trình theo giai đoạn P0–P5

Ánh xạ hành động Phase 52 vào lịch 65 tuần của `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`.

| Giai đoạn | Tuần | Giờ | Hành động Phase 52 | Sản phẩm |
|---|---|---|---|---|
| **P0** | 1–8 | 247 | **NA-1..NA-4** (chốt quyết định + đóng biên) | `REVISED_DECISION` cập nhật; `07_` D-4 chốt |
| **P1** | 9–16 | 233 | **NA-5** (KC-1/BFL), **NA-7** (SEA 2025), **NA-13** (CE-5..CE-9) | Bảng đối chiếu BFL; bảng đối chiếu SEA 2025 |
| **P2** | 17–28 | 360 | **NA-6** (FRESH), **NA-9** (EQ52-1), **NA-10** (P2/P3/P4) | `src/`, oracle, harness; bản nháp định lý |
| **P3** | 29–40 | 338 | **NA-11** (T1), **NA-14** (đo \(\mathrm{CR}^{+}\)), **NA-12** (T2/T3/T4) | `results/`, \(\mathcal{F}(B)\) |
| **P4** | 41–52 | 382 | **NA-8**, thủ bản, artefact | Bản thảo, artefact, P7 (tài liệu mô hình toán học) |
| **P5** | 53–65 | 390 | Rà soát, đối chiếu reviewer, nộp | Bản thảo cuối |

> **Lưu ý về P1:** NA-5 (đối chiếu BFL) nằm ở **P1** — đúng như khuyến nghị Q7 của Phase 51
> và §7.6 của `PHASE52_PROOF_OBLIGATIONS.md`. **Không** nên dồn NA-5 sang P3: nếu T1 hoá ra là
> BFL viết lại thì phải **biết sớm** để đổi framing, không phải lúc viết bản thảo.

---

## 8. Ngân sách giờ — ước tính Phase 52

| Hạng mục | Ước lượng | Mức |
|---|---|---|
| NA-1 — chốt Q1 | 2 giờ | Trung bình |
| NA-2 — chốt Q2–Q8 | 8 giờ | Cao |
| NA-3 — cập nhật sổ đăng ký | 2 giờ | Thấp |
| **NA-4** — đóng trường hợp biên | **6 giờ** | **Cao** (giá trị/giờ cao nhất) |
| **NA-5** — KC-1 / BFL | **8 giờ** | **Cao** (rủi ro lớn nhất) |
| NA-6 — `FRESH` (P5/P6/P7) | 16 giờ | Cao (rủi ro lý thuyết cao nhất) |
| NA-7 — SEA 2025 | 4 giờ | Trung bình |
| NA-8 — sửa T3 trong `07_` | 1 giờ | Thấp |
| NA-9 — EQ52-1 → `PROVED` | 12 giờ | Cao |
| NA-10 — P2/P3/P4 → `PROVED` | 30 giờ | Cao |
| NA-11 — T1 | 20 giờ | Cao |
| NA-12 — T2/T3/T4 | 48 giờ | Cao |
| NA-13 — CE-5..CE-9 | 20 giờ | Trung bình |
| NA-14 — đo \(\mathrm{CR}^{+}\) | 10 giờ | Cao |
| NA-15..NA-17 — đồng bộ | 6 giờ | Thấp |
| **TỔNG** | **≈ 193 giờ** | |

> **So với ngân sách:** 193 giờ ≈ **10%** của 1.950 giờ. Đây là chi phí cho **giai đoạn lý thuyết**
> (chứng minh + phản ví dụ), **không** bao gồm thực nghiệm (P3) và viết bản thảo (P4/P5).
>
> **Điểm kiểm soát:** nếu thời gian bị ép, theo `18_...` §3.3 — **giữ** NA-4, NA-5, NA-9, NA-10,
> NA-11, NA-14; **bỏ** trước NA-13d/e (CE-8, CE-9), NA-12c (T4 định lượng), NA-8 (đã ghi nhận
> trong tài liệu Phase 52 nên không mất).
>
> **Lưu ý:** theo Q6 (Phase 51), thời gian **sửa khung** không tính vào 1.950 giờ nhưng **phải nêu**
> trong bài báo. Các hạng mục Phase 52 nằm **giữa ranh giới** này — NA-4 và NA-15..NA-17 là
> **sửa khung**; NA-5..NA-14 là **nghiên cứu**.

---

## 9. Điều kiện Go/No-Go cho Giai đoạn tiếp theo

### 9.1. G0 — Chốt quyết định (đầu Giai đoạn 1)

| # | Điều kiện | Kiểm tra |
|---|---|---|
| 1 | Q1–Q8 đều có trạng thái `ACCEPTED` hoặc `REJECTED` | `PHASE52_AUTHOR_DECISION_REGISTER.md` |
| 2 | Không còn hàng "chờ tác giả" trong sổ đăng ký | Quét `PENDING` |
| 3 | Nếu Q1 = (a) một biến tối thiểu → `07_` D-4 và `03_` §1.5 đã đồng bộ | Kiểm tra thủ công |

### 9.2. G-L — Lý thuyết đủ để viết bản thảo (đầu Giai đoạn 2)

| # | Điều kiện | Trạng thái hiện tại |
|---|---|---|
| 1 | PO52-EQ1 ở trạng thái `PROVED` | ❌ `MACHINE-CHECKED` |
| 2 | PO52-P2 ở trạng thái `PROVED` | ❌ `MACHINE-CHECKED` |
| 3 | PO52-P4 ở trạng thái `PROVED` | ❌ `MACHINE-CHECKED` |
| 4 | PO52-P5/P6/P7 có lập luận (không nhất thiết `PROVED`) | ❌ `NOT STARTED` |
| 5 | KC-1 đã đối chiếu BFL | ❌ Chưa làm |
| 6 | B1–B6 đã kiểm chứng máy | ❌ Chưa làm |

### 9.3. G-E — Thực nghiệm đủ (đầu Giai đoạn 2, song song)

| # | Điều kiện | Trạng thái hiện tại |
|---|---|---|
| 1 | Harness tạo được âm tính giả (CE-3) | ✅ Có — qua CT-1..CT-6 |
| 2 | \(\mathrm{CR}^{+}\) đã đo với biến tối thiểu | ❌ Chưa đo |
| 3 | \(\mathcal{F}(B)\) đã dựng | ❌ Chưa |

### 9.4. Kết luận hiện tại

> **Kết luận Go/No-Go hiện tại: `CONDITIONAL GO`** — giữ nguyên như Phase 51.
>
> Lý do: các cổng G-L và G-E **chưa** đạt, nhưng **đều nằm trong tầm tay** với ngân sách
> đã ước lượng ở §8, và **không** có phát hiện nào cho thấy khung là bất khả thi.
>
> **Điểm cần chú ý:** Phase 52 **không** tạo ra bằng chứng mới nào ngoài kiểm chứng máy.
> Nó **giảm rủi ro** (định nghĩa không còn mâu thuẫn, trường hợp biên được gọi tên, phản ví dụ
> được lưu) chứ **không** tiến triển lý thuyết. Vì vậy trạng thái **không đổi** so với Phase 51 —
> và đó là trạng thái **đúng**.

---

## 10. Điều tác giả cần làm ngay

| # | Việc | Ước lượng | Ưu tiên |
|---|---|---|---|
| **1** | Đọc `PHASE52_AUTHOR_DECISION_REGISTER.md` và đóng **Q1** | 2 giờ | **Tuyệt đối** |
| **2** | Đóng **Q2–Q8** (đặc biệt Q8 — gần như đã chốt) | 8 giờ | Cao |
| **3** | Chạy NA-4 — bổ sung 6 trường hợp biên vào `phase52_verify.py` | 6 giờ | Cao |
| **4** | Chạy NA-5 — đọc BFL và đối chiếu điều kiện soundness | 8 giờ | **Cao nhất** |
| **5** | Cập nhật `README.md` + `EXECUTION_STATUS_VI.md` sau khi chốt | 1 giờ | Thấp |

> **Tổng 5 việc đầu: ≈ 25 giờ.** Sau đó khung sẵn sàng cho Giai đoạn 1 (chiến lược chứng minh).

---

## 11. Cảnh báo cuối

| # | Cảnh báo |
|---|---|
| **W1** | **`PROVEN = 0`.** Không định lý nào được chứng minh. Bài báo **không** được dùng từ "chúng tôi chứng minh" cho bất kỳ mệnh đề nào ở thời điểm hiện tại. |
| **W2** | **Kiểm chứng máy ≠ chứng minh.** 23/23 PASS là bằng chứng **có điều kiện** rằng harness phát hiện được lỗi — **không** phải bằng chứng tổng quát. |
| **W3** | **Không tìm được phản ví dụ ≠ định lý đúng.** Nếu NA-13 không dựng được CE-5..CE-9, phải viết rõ điều đó và hạ trạng thái của T2/T3/T4 xuống `UNVERIFIED`. |
| **W4** | **KC-1 chưa làm ⇒ chưa biết T1 có đáng publish không.** NA-5 là hạng mục có giá trị/giờ cao nhất — **không** bỏ qua. |
| **W5** | **Po52-P5 (`FRESH`) là bổ đề rủi ro cao nhất.** Nếu chỉ chứng minh được yêu cầu sound mà không chứng minh được yêu cầu chi phí, RQ1 chỉ đạt **một phần** — và bài báo phải nói rõ. |
| **W6** | **T3 trong `07_` §5.1 đang phát biểu sai chiều.** NA-8 sửa nhanh (1 giờ) nhưng **phải** làm trước khi viết T3. |
| **W7** | **RB-1.1 là nhánh pivot hợp lệ.** Nếu NA-14 cho thấy \(\mathrm{CR}^{+}\) không đạt với biến tối thiểu, **chuyển nhánh** là quyết định đúng, không phải thất bại. |

---

## 12. Nguồn tham khảo

- `PHASE52_AUTHOR_DECISION_REGISTER.md` — Q1–Q8 (tất cả `PENDING`)
- `PHASE52_FORMAL_DEFINITIONS_VI.md` — D52-0..D52-16
- `PHASE52_PROOF_OBLIGATIONS.md` — P1–P17, T1–T4, đồ thị phụ thuộc
- `PHASE52_COUNTEREXAMPLES.md` — CE-1..CE-9, CEA-1..CEA-6, CT-1..CT-6
- `PHASE52_CONSISTENCY_REPORT.md` — 6 lớp C1–C6, 7 lỗi ERR-52-01..07
- `07_KHUNG_DINH_LY_VA_BO_DE.md` — T1–T4, P1–P17, CE-1..CE-9, KC-1..KC-9
- `17_RUI_RO_VA_GO_NO_GO.md` — RB-1.1, RB-3.2, K4b, tiêu chí giết
- `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md` — lịch 65 tuần, 1.950 giờ
- `_tools/audit/phase52_verify.py` + `phase52_verify_output.txt`
- `_tools/audit/phase52_consistency_scan.py` + `phase52_consistency_output.txt`

---

**Tài liệu kết thúc.**
