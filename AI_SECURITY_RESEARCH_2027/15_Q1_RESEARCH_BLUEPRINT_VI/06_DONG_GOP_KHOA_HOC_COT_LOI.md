# ĐÓNG GÓP KHOA HỌC CỐT LÕI — Phase 36

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Nguyên tắc chi phối:** *"việc kết hợp các đặc tính đã tồn tại không tự động tạo thành tính mới."*
> Tài liệu này **bắt buộc** chỉ ra đóng góp nào thực sự mới, và **từ chối** tuyên bố những gì
> không phải.

---

## 1. Phép thử đóng góp

Một mục chỉ là **đóng góp khoa học** nếu vượt qua cả ba phép thử:

| Phép thử | Câu hỏi | Nếu không |
|---|---|---|
| **P-1 — Khác biệt về hàm** | Cấu trúc này làm một việc mà cấu trúc sẵn có **không làm được**? | Không phải đóng góp, chỉ là biến thể |
| **P-2 — Khác biệt về bảo đảm** | Bảo đảm nào được mới, hoặc mở rộng, mà **không phá** bảo đảm cũ? | Không phải đóng góp về lý thuyết |
| **P-3 — Khác biệt về định lượng** | Có phát biểu định lượng nào **mới** (không phải hệ quả của định lý đã biết)? | Đóng góp mô tả, không phải đóng góp lý thuyết |

**Áp dụng P-1/P-2/P-3 cho từng đặc tính của dự án:**

| Đặc tính | P-1 (khác biệt hàm) | P-2 (bảo đảm) | P-3 (định lượng) | Kết luận |
|---|---|---|---|---|
| Một phần (partial) | ✗ — BFL, GRAIL, Landmark đã có | ✗ | ✗ | **KHÔNG PHẢI đóng góp.** Phải trích dẫn là prior art |
| Âm tính sound (sound-negative) | ✗ — BFL đã có cho tĩnh thuần | ✗ | ✗ | **KHÔNG PHẢI đóng góp.** Phải trích dẫn |
| Động (dynamic) | ✗ — DLCR, DAGGER, DBL, SEA 2025 | ✗ | ✗ | **KHÔNG PHẢI đóng góp** |
| Ràng buộc nhãn (label-constrained) | ✗ — DLCR, Landmark, Chen & Singh | ✗ | ✗ | **KHÔNG PHẢI đóng góp** |
| **Âm tính sound + động + ràng buộc nhãn + một phần (tổ hợp)** | **✓** — Không công trình nào trong corpus 900 bài chiếm ô này | **?** | **?** | **Ứng viên #1 — nhưng phải qua Phase 39** |
| **Ngân sách bộ nhớ như tham số tối ưu** | **✓** — Đưa bộ nhớ vào *bài toán* thay vì thành phẩm thuộc tính | **?** | **?** | **Ứng viên #2** |
| **Điều kiện chứng nhận (FRESH) + đặc trưng trade-off** | **?** | **?** | **?** | **Ứng viên #3** |
| Ứng dụng AI Agent | ✗ — NeuroTaint/PACE/TTP đã có provenance | ✗ | ✗ | **KHÔNG PHẢI đóng góp.** Chỉ là instantiation |

---

## 2. Đóng góp cốt lõi được chọn

### 2.1. Đóng góp chính (CORE)

> **Một phương pháp chỉ mục một phần, có giới hạn bộ nhớ, hỗ trợ cập nhật tăng dần, với bảo đảm hình
> thức rằng nó không đưa ra chứng nhận vắng mặt sai đối với truy vấn khả đạt ràng buộc nhãn.**

Nhưng phải phân rã đúng:

| # | Thành phần | Trạng thái | Lưu ý |
|---|---|---|---|
| C-1 | **Điều kiện chứng nhận** (`FRESH`) — một vị từ có tên, kiểm tra được, có chi phí nêu rõ, mà một kết luận `FALSE` phải thỏa | **PROPOSED DESIGN** | Đây là **phần cốt lõi nhất**. Khung cũ gọi nó là "vật thể mở lớn nhất trong thiết kế" |
| C-2 | **Bằng chứng rằng tổ hợp này tồn tại** (một cấu trúc cụ thể thỏa điều kiện chứng nhận) | **RESEARCH HYPOTHESIS** | Là nội dung của T1 |
| C-3 | **Đặc trưng trade-off** bộ nhớ ↔ khả năng chứng nhận | **RESEARCH HYPOTHESIS** | Là nội dung của T4 |

**Điểm quan trọng:** đóng góp không phải là "một chỉ mục mới". Đó là:

1. **Một điều kiện chứng nhận được phát biểu và kiểm tra được** — vật thể mà ngành đang thiếu
   (GAP-09, CE-6).
2. **Bằng chứng rằng điều kiện đó khả thi** trong tổ hợp mà chưa ai làm.
3. **Đặc trưng cái giá** của việc giữ bảo đảm đó dưới ngân sách bộ nhớ.

> **Đây là đóng góp bền vững** vì nó tồn tại **ngay cả khi phần lý thuyết thất bại**:
> - Nếu C-2 thất bại (không tồn tại chỉ mục) → điều kiện chứng nhận + phản chứng vẫn là kết quả.
> - Nếu C-3 thất bại (trade-off không đẹp) → C-1 + C-2 vẫn là một đóng góp lý thuyết.
> - Nếu cả hai thất bại → vẫn còn C-1 như một **đặc tả** và **harness kiểm chứng** — và đó là
>   sản phẩm cộng đồng (xem `14_SAN_PHAM_DONG_GOP_CONG_DONG.md`).

### 2.2. Ba mức đóng góp

#### Mức 1 — Minimum Viable Scientific Contribution (MVSC)

> **Điều kiện hoàn thành:** có một phát biểu toán học chính xác của bài toán, có một điều kiện
> chứng nhận được định nghĩa, và một **harness kiểm chứng vi phạm** chứng minh rằng một hiện thực
> cụ thể **không** vi phạm soundness trên một lớp đồ thị đã định nghĩa.

| # | Hạng mục | Nội dung | Tiêu chí kiểm chứng |
|---|---|---|---|
| MVSC-1 | Phát biểu bài toán | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §9, bản ngắn cho bài báo | Xem lại bởi một người ngoài; phải hiểu không cần đọc tài liệu khác |
| MVSC-2 | Định nghĩa `FRESH` | Vị từ có tên, kiểm tra được, chi phí nêu rõ | Có thể viết hàm kiểm tra độc lập mà không cần đọc mã chỉ mục |
| MVSC-3 | Oracle độc lập | DFS/BFS trực tiếp trên đồ thị lọc nhãn | Hai hiện thực oracle độc lập cho kết quả giống nhau |
| MVSC-4 | Harness vi phạm | So sánh 3 chiều chỉ mục × oracle; phát hiện tổ hợp cấm | Chủ động gây lỗi → harness **phải bắt được** |
| MVSC-5 | Kết quả âm đo được | Báo cáo trường hợp harness **không** tìm thấy vi phạm, và giới hạn phạm vi | Nêu rõ giới hạn, không ghi "chứng minh đúng" |

> **MVSC là mức tối thiểu đủ để nộp một bài.** Nếu T1 không chứng minh được, MVSC vẫn là một bài
> **phương pháp + công cụ** — và đó là nhánh D-D, vốn có giá trị độc lập.

#### Mức 2 — Target Q1 Scientific Contribution (TQSC)

> **Điều kiện hoàn thành:** MVSC **+** một định lý soundness được chứng minh **+** đặc trưng trade-off
> **+** so sánh định lượng với các baseline trên cùng workload.

| # | Hạng mục | Nội dung | Tiêu chí kiểm chứng |
|---|---|---|---|
| TQSC-1 | **T1 — Soundness** được chứng minh | Xem `07_KHUNG_DINH_LY_VA_BO_DE.md` | Chứng minh đầy đủ; đối chiếu với định lý đã biết; nêu rõ giả định |
| TQSC-2 | **T4 — Trade-off** (định tính hoặc định lượng) | Phụ thuộc \(\sigma\), họ chính sách, lớp đồ thị | Không phải hệ quả trực tiếp của định lý đã biết |
| TQSC-3 | **T3 — Bảo trì** (định tính hoặc định lượng) | Chi phí cập nhật khấu hao với hàm tiềm năng | Có hàm tiềm năng cụ thể; đối chiếu đo |
| TQSC-4 | Đường biên thực nghiệm \(\mathcal{F}(B)\) | ≥8 điểm ngân sách, ≥5 instance/cấu hình, CI bootstrap | Bảng kết quả đầy đủ theo mẫu |
| TQSC-5 | So sánh ≥3 cấu trúc thay thế | Chứng minh đường biên không chỉ là artefact của một cấu trúc | Bảng so sánh cạnh tranh |
| TQSC-6 | Baseline đầy đủ | DLCR, Landmark, SEA 2025, DFS-lọc-nhãn, D-1 | Báo cáo đủ 6 chỉ số §2.3 |
| TQSC-7 | Tính mới đã qua Phase 39 | Vòng tìm kiếm có hệ thống sau 06/12/2026 | Báo cáo phương pháp tìm kiếm đầy đủ, kể cả những gì không tìm thấy |

> **TQSC là mức đích của 1.950 giờ.** Nếu đạt TQSC, đề tài có cơ hội thực tế tại Q1.

#### Mức 3 — Stretch Contribution (SC)

> **Không bao giờ là điều kiện bắt buộc.** Được ghi ở đây để tác giả biết hướng đi khi có thời gian.

| # | Hạng mục | Ghi chú |
|---|---|---|
| SC-1 | Mở rộng lên **U2** (edge-insert giữa đỉnh cũ) | Biến "phạm vi mở rộng" thành "kết quả" |
| SC-2 | Đặc trưng cho **hai** họ chính sách (conjunctive + monotone) | Tăng chiều sâu lý thuyết |
| SC-3 | Đặc trưng phụ thuộc **thứ tự chèn** | Trực tiếp liên quan đến F-01 |
| SC-4 | Đối tượng **chứng nhận tự kiểm tra** (self-certifying) | Nâng giá trị thực tế cho runtime monitor |
| SC-5 | Phân tích **phụ thuộc tham số cấu hình** | Cho phép bảo đảm hiệu quả tốt hơn |
| SC-6 | Kết quả âm có giá trị về **ranh giới khả thi** | Chỉ làm nếu H1-d được chứng minh |

---

## 3. Những tuyên bố bị CẤM

Danh sách này là **ràng buộc bắt buộc**, không phải gợi ý. Bản gốc ở
`NOVELTY_VERIFICATION_REPORT.md` §7 đã cấm một số mục; bộ khung mới cấm thêm.

> **⚠ Đính chính Phase 51 — bổ sung một tuyên bố cấm.**
>
> | # | Tuyên bố bị cấm | Vì sao |
> |---|---|---|
> | **N-17** | *"Việc dùng antichain tối thiểu (\(\operatorname{amin}\)) để chứng nhận âm tính sound là đóng góp mới"* | Đây là **kỹ thuật chuẩn hoá** đã biết (đảo chiều của antichain tối đa), không phải phát minh. Bài báo **phải** nói rõ đây là **chuẩn hoá kỹ thuật**, và tính mới phải nằm ở **tổ hợp** (một phần + âm tính sound + động U1 + ngân sách bộ nhớ), **không** nằm ở cơ chế antichain |
>
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3.

### 3.1. Cấm tuyên bố về tính mới

| # | Tuyên bố cấm | Vì sao |
|---|---|---|
| N-1 | "chỉ mục đầu tiên hỗ trợ truy vấn khả đạt ràng buộc nhãn" | DLCR (PVLDB 2022) đã làm |
| N-2 | "chỉ mục đầu tiên có chứng nhận vắng mặt cho reachability" | Họ BFL đã làm cho tĩnh thuần |
| N-3 | "chỉ mục một phần đầu tiên cho reachability" | GRAIL (PVLDB 2010) đã làm |
| N-4 | "chỉ mục đầu tiên kết hợp soundness và động" | BFL + DLCR đã cho từng phần; cần nói rõ tổ hợp |
| N-5 | "chưa có công trình nào tồn tại" | Tra cứu theo tên đã bỏ sót 7 bài (CE-9) |
| N-6 | "đây là nguyên tắc thiết kế mới" | CSUR §5.1 đã phát biểu; abstract interpretation đã có |
| N-7 | "lần đầu tiên áp dụng khoảng trống cho AI Agent" | NeuroTaint/PACE/TTP đã áp dụng |
| N-8 | "chứng nhận âm tính mới" | **Âm tính sound** đã có (BFL). Điều **mới** là *điều kiện chứng nhận*, không phải *khái niệm* |
| N-9 | "chỉ mục có bảo đảm soundness cho đồ thị động với nhãn" | Đây là **claim trước khi có bằng chứng**. Chỉ được nói sau khi T1 chứng minh và Phase 39 không tìm thấy bản trước |

> **N-9 là mục nguy hiểm nhất.** Nó *đúng* như một mô tả thiết kế — và vì vậy rất dễ bị viết ra.
> Nhưng ở thời điểm hiện tại nó là một **UNVERIFIED CLAIM**. Công thức an toàn trước khi có bằng chứng:
> *"Chúng tôi thiết kế và phân tích một chỉ mục một phần có bảo đảm soundness đối với truy vấn khả
> đạt ràng buộc nhãn trên đồ thị append-only"*.

### 3.2. Cấm tuyên bố về kết quả

| # | Tuyên bố cấm | Vì sao |
|---|---|---|
| N-10 | Bất kỳ con số thực nghiệm nào trước khi chạy | Dữ liệu giả là vi phạm nghiêm trọng nhất |
| N-11 | "chứng minh đúng" khi mới chỉ kiểm chứng thực nghiệm | Phải phân biệt `PROVED` / `VERIFIED BY TESTING` / `NOT YET` |
| N-12 | "hợp thức hóa" và "tồn tại" bị dùng như nhau | Cảnh báo B-4 của khung cũ |
| N-13 | "APEX không bao giờ chậm hơn brute force" | **F-05 — đã bị chứng minh sai.** Thay bằng điều kiện hòa vốn |
| N-14 | "prototype là sound" | F-01/F-02/F-03 — đã biết là sai |
| N-15 | "kết quả chứng minh AI Agent an toàn" | Không được. Chỉ nói về *đồ thị đã quan sát* |
| N-16 | Bất kỳ tuyên bố nào về khả năng công bố Q1 | Không thể lường trước |

### 3.3. Tuyên bố ĐƯỢC PHÉP (có điều kiện)

| # | Tuyên bố | Điều kiện |
|---|---|---|
| A-1 | "Chúng tôi nghiên cứu chỉ mục một phần sound-negative cho LCR động" | Luôn được — mô tả hướng |
| A-2 | "Tổ hợp này được CSUR 2025 §5.1 nêu là thách thức mở" | Kèm trích dẫn nguyên văn |
| A-3 | "Chúng tôi đặc trưng vùng khả thi, cung cấp một cấu trúc dưới điều kiện chính sách nêu rõ, và chứng minh tính soundness của nó" | **Chỉ sau khi** T1 chứng minh và Phase 39 hoàn tất |
| A-4 | "Kết quả của chúng tôi cho thấy [đặc trưng]" | Chỉ sau khi có số liệu thực |
| A-5 | "Chúng tôi đo được recall chéo phiên giảm 100 % → 3 %" | Được — nhưng phải ghi rõ đây là **kết quả của TTP**, không phải của đề tài này |

---

## 4. Đóng góp theo RQ

| RQ | Đóng góp tương ứng | Định lý | Bằng chứng |
|---|---|---|---|
| **RQ1** | Điều kiện chứng nhận + bằng chứng khả thi | T1, T2 | Chứng minh + differential harness |
| **RQ2** | Đặc trưng trade-off bộ nhớ–chứng nhận | T4 | Chứng minh (định tính/định lượng) + đường biên thực nghiệm |
| **RQ3** | Cơ chế bảo trì tăng dần | T3 | Chứng minh khấu hao + đo |
| *(dùng chung)* | Harness kiểm chứng + oracle + bộ workload | — | **Đóng góp có giá trị độc lập** |

---

## 5. Vì sao harness lại là một đóng góp

Điều này có vẻ phụ, nhưng không phải:

1. **GAP-07 nêu rõ** chưa có differential certification harness cho runtime agent guard.
2. **TTP** (Byrd 2026) tự nêu trong §8 rằng phần lớn điều nó tuyên bố **chưa được chứng minh**,
   và đề xghị *"Formal proofs of P1, P2, P4 … for a journal/venue version"*. Một harness là
   **bước đầu** của việc đó — và nó cho phép bất kỳ ai kiểm tra claim của TTP.
3. Nó là **nhánh dự phòng D-D**, tức nếu lý thuyết thất bại, đóng góp vẫn còn.

> **Điều kiện để harness là đóng góp có giá trị:** nó phải **tìm ra lỗi thật**, không chỉ chứng minh
> một implementation cụ thể đúng. Nếu nó bắt được F-01/F-02/F-03 trên một prototype có vẻ hợp lý,
> đó là bằng chứng mạnh về giá trị của nó.

---

## 6. Ma trận đóng góp × reviewer

| | Reviewer 1: Lý thuyết & thuật toán | Reviewer 2: Tính mới | Reviewer 3: Thực nghiệm & AI Sec |
|---|---|---|---|
| **Đóng góp chính** | Điều kiện chứng nhận + T1 | Tổ hợp chưa ai làm | Đường biên thực nghiệm + harness |
| **Câu hỏi khó nhất với đóng góp này** | "Chứng minh điều gì mà chưa ai chứng minh? Tại sao không phải hệ quả của BFL?" | "Ai đã làm tổ hợp này rồi mà bạn không đọc?" | "Ứng dụng chỉ là ví dụ minh hoạ thì sao?" |
| **Câu trả lời phải có** | Chứng minh tường minh điều kiện `FRESH` không phải hệ quả của bất kỳ điều kiện nào đã biết | Báo cáo Phase 39 với phương pháp và phạm vi đầy đủ | Định vị ứng dụng là **instantiation**, không phải claim |
| **Điểm yếu tiềm ẩn** | Có thể chứng minh rằng mọi điều kiện sound-negative đều có dạng tương tự → đóng góp yếu đi | Một bài báo trong corpus bị bỏ sót | Reviewer bảo mật thấy ứng dụng quá mỏng |
| **Giảm thiểu** | Nêu rõ khác biệt cấu trúc (vị từ có chi phí, không phải điều kiện tồn tại) | Phase 39 + snowballing hai vòng | Bổ sung instantiation chất lượng (không phải trọng tâm) |

---

## 7. Đóng góp **không** của đề tài — danh sách tường minh

Bài báo **phải** có một mục "Đóng góp không phải của chúng tôi" hoặc tương đương trong phần
Related Work / Discussion. Điều này là chiến lược giảm rủi ro reviewer, không phải khiêm tốn.

| Đóng góp của người khác | Nguồn |
|---|---|
| Nguyên tắc "chỉ mục một phần không có âm tính giả là thách thức mở" | CSUR 2025 §5.1 |
| Nguyên tắc siêu xấp xỉ bảo toàn (cơ chế) | Abstract interpretation / conservative data-flow |
| Cấu trúc chỉ mục một phần với âm tính sound cho reachability tĩnh thuần | Họ BFL |
| Chỉ mục một phần cho reachability (âm tính giả) | GRAIL, PVLDB 2010 |
| Chỉ mục một phần + ràng buộc nhãn (dương tính giả) | Landmark, SIGMOD 2017 |
| Chỉ mục động + nhãn đầy đủ | DLCR, PVLDB 2022 |
| Chỉ mục tĩnh + nhãn đầy đủ (bao đóng nén theo interval) | Chen & Singh, ACM TODS 2021 |
| Chỉ mục tĩnh + ràng buộc nối chuỗi nhãn | RLC, ICDE 2023 |
| Chỉ mục append-only chính xác cho reachability thuần | SEA 2025 |
| Ngữ nghĩa ba giá trị cho reachability | FMR / bounded-visit semantics |
| Đo biên soundness của taint trên provenance DAG | TTP, Byrd 2026 |
| Tạo đồ thị provenance cho agent | NeuroTaint, PACE |
| Định nghĩa CAR và bộ metric | Workspace (đã định nghĩa ở Phase 18) |

---

## 8. Câu hỏi còn mở về đóng góp

| # | Câu hỏi | Trạng thái | Khi nào trả lời |
|---|---|---|---|
| O-1 | Tổ hợp "một phần + sound-negative + động + nhãn" còn trống **sau** Phase 39 không? | **OPEN QUESTION** | Phase 39 |
| O-2 | Điều kiện `FRESH` có thực sự **khác** về cấu trúc so với điều kiện soundness của BFL không, hay chỉ là điều kiện của BFL được phát biểu lại? | **OPEN QUESTION** — **rủi ro lớn nhất về đóng góp** | Trong lúc viết phần Proof |
| O-3 | Định lý trade-off có thể đủ mạnh để là đóng góp lý thuyết, hay chỉ đủ để là đóng góp thực nghiệm? | **OPEN QUESTION** | RQ2 |
| O-4 | Nếu C-2 thất bại (không tồn tại chỉ mục), đóng góp còn đủ để nộp Q1 không, hay phải xuống Q2? | **OPEN QUESTION** | Sau GATE G3 |
| O-5 | Đối tượng chứng nhận tự kiểm tra có khả thi mà không phá vỡ ngân sách bộ nhớ không? | **OPEN QUESTION** | `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` |

> **O-2 là rủi ro lớn nhất.** Nếu điều kiện `FRESH` chỉ là điều kiện soundness đã biết được viết lại
> theo ngữ nghĩa ba giá trị, thì đóng góp lý thuyết là **đóng góp định nghĩa**, và bài báo phải tự
> hạ kỳ vọng xuống TQSC-4/TQSC-5 (đóng góp thực nghiệm + công cụ). Đây là đánh giá trung thực
> mà tài liệu này phải nêu, không giấu.

---

## 9. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` §1, §3.1, §6, §7
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` CE-1, CE-4, CE-5, CE-9
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` GAP-02, GAP-03, GAP-06, GAP-07, GAP-08, GAP-09
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.4 (B-4), §10, §20 (F-05), §21
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` §2.3, §4.1
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/04_CAU_HOI_NGHIEN_CUU.md`

**Tài liệu tham khảo đã xác minh:**
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737` (§5.1)
- Chen & Singh, ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- Zhang et al., ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- Byrd, A., Zenodo preprint 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348`
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955`
- GRAIL, PVLDB 3(1–2):32–41, 2010 — DOI `10.14778/1920841.1920879`
- Bulteau et al., *Incremental Reachability Index*, SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9`
- M2HL, PVLDB 18(7):2005–2017, 2025 — DOI `10.14778/3734839.3734840`
