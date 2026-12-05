# 10 — MÔ HÌNH ĐE DỌA VÀ TÍNH BẢO MẬT

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX** (tên làm việc tạm thời của chỉ mục đề xuất).
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến, mã định danh và tên dataset giữ nguyên tiếng Anh.
>
> **Đối tượng:** tác giả biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.
> Mục tiêu: viết được phần "Mô hình đe dọa (threat model)" và "Tính bảo mật" của bài báo
> **mà không nói quá**, và **không** hứa những điều mà chính bài báo của bạn không chứng minh được.

---

## 0. Đọc trước tiên: bốn điều cần biết trước khi viết phần bảo mật

**Một.** Phần bảo mật của một bài báo *thuật toán* là nơi dễ phá huỷ bài báo nhất — vì
reviewer bảo mật đọc nó **chặt hơn** reviewer thuật toán. Một câu hứa quá rộng ở đây sẽ bị bắt.

**Hai.** Bảo đảm của SARC là **tương đối theo đồ thị** (graph-relative). Nó nói về *đồ thị nguồn
gốc dữ liệu* mà monitor dựng được, **không** nói về hành vi thật của agent. `FINAL_RESEARCH_FRAMEWORK.md`
§12.1 tách thành hai thuộc tính:

| # | Thuộc tính | Loại | Nơi xác lập |
|---|---|---|---|
| **S-1** | **Tính đúng đắn của chỉ mục** — `FALSE` đúng với \(G_t\) và \(\mathcal{P}\) | **lý thuyết** | Định lý T1 — **ĐỀ XUẤT, chưa chứng minh** |
| **S-2** | **Độ trung thực của mô hình** — \(G_t\) phản ánh đúng phụ thuộc thật của hệ thống | **thực nghiệm** | Phần đánh giá |

Gộp S-1 và S-2 là **lỗi kinh điển của các bài báo IFC** (`FINAL_RESEARCH_FRAMEWORK.md` §12.1 nói
thẳng). Bài báo của bạn **không được** phạm lỗi này.

**Ba.** TTP (Andre Byrd, Zenodo preprint 2026, doi `10.5281/zenodo.20793383`) **đo được** một
thứ mà bạn phải nói thẳng trong bài báo: recall chéo phiên sụp từ **100 % → 3 %** khi phụ thuộc
vượt biên phiên mà **không được đọc lại**; và bản companion đo được việc bật **kênh bàn giao có
instrumentation** đưa recall về lại **100 %**. Đây là phép đo định lượng cho giới hạn của
tuyên bố của bạn — và nó là **bằng chứng ủng hộ** cho hướng của đề tài, không phải chống lại.

**Bốn.** Tài liệu này **không** viết bất kỳ chứng minh nào. T1–T5 vẫn là **ĐỀ XUẤT — chưa được
chứng minh**. Bổ đề P1–P5 vẫn là **CẦN TÁC GIẢ NGHIÊN CỨU**.

### 0.1. Bảng trạng thái nhập thức dùng xuyên suốt

| Nhãn | Nghĩa là |
|---|---|
| **ĐÃ XÁC MINH** | Có bằng chứng trực tiếp trong kho hoặc nguồn bên ngoài đã đối chiếu |
| **CÓ BẰNG CHỨNG MỘT PHẦN** | Có bằng chứng gián tiếp (mô tả, suy luận, nguồn thứ cấp) — chưa kiểm tra trực tiếp |
| **GIẢ THUYẾT** | Điều khoa học hợp lý được đề xuất, chưa kiểm chứng |
| **ĐỀ XUẤT** | Đề xuất thiết kế/methodology của đề tài, chưa được kiểm chứng |
| **CHƯA XÁC MINH** | Chưa được kiểm chứng; phải tra cứu trước khi trích dẫn |
| **CẦN TÁC GIẢ NGHIÊN CỨU** | Việc của tác giả; AI không được quyết |

---

## Mục lục (Table of Contents)

- [0. Đọc trước tiên: bốn điều cần biết](#0-đọc-trước-tiên-bốn-điều-cần-biết)
- [1. Hệ thống được bảo vệ: tài sản và ranh giới tin cậy](#1-hệ-thống-được-bảo-vệ-tài-sản-và-ranh-giới-tin-cậy)
  - [1.1. Tài sản (assets) — cần bảo vệ cái gì](#11-tài-sản-assets--cần-bảo-vệ-cái-gì)
  - [1.2. Ranh giới tin cậy (trust boundaries)](#12-ranh-giới-tin-cậy-trust-boundaries)
  - [1.3. Cơ sở tin cậy (trusted computing base, TCB)](#13-cơ-sở-tin-cậy-trusted-computing-base-tcb)
  - [1.4. Bề mặt tấn công (attack surface)](#14-bề-mặt-tấn-công-attack-surface)
- [2. Mô hình kẻ tấn công (adversary model): năm lớp kẻ tấn công](#2-mô-hình-kẻ-tấn-công-adversary-model-năm-lớp-kẻ-tấn-công)
  - [2.1. Lớp A — Agent trung thực nhưng tò mò (honest-but-curious agent)](#21-lớp-a--agent-trung-thực-nhưng-tò-mò-honest-but-curious-agent)
  - [2.2. Lớp B — Công cụ bị xâm nhập (compromised tool)](#22-lớp-b--công-cụ-bị-xâm-nhập-compromised-tool)
  - [2.3. Lớp C — Nhà cung cấp mô hình bị xâm nhập (compromised model provider)](#23-lớp-c--nhà-cung-cấp-mô-hình-bị-xâm-nhập-compromised-model-provider)
  - [2.4. Lớp D — Orchestrator độc hại (malicious orchestrator)](#24-lớp-d--orchestrator-độc-hại-malicious-orchestrator)
  - [2.5. Lớp E — Chèn nội dung từ bên ngoài (external content injection)](#25-lớp-e--chèn-nội-dung-từ-bên-ngoài-external-content-injection)
  - [2.6. Bảng tổng hợp năm lớp](#26-bảng-tổng-hợp-năm-lớp)
- [3. Bốn lỗi prototype như các sự cố bảo mật](#3-bốn-lỗi-prototype-như-các-sự-cố-bảo-mật)
  - [3.1. F-01 — Biên cũ (stale frontier)](#31-f-01--biên-cũ-stale-frontier)
  - [3.2. F-02 — Gộp lớp dưới xấp xỉ (class-merging under-approximation)](#32-f-02--gộp-lớp-dưới-xấp-xỉ-class-merging-under-approximation)
  - [3.3. F-03 — Bao đóng cũ (stale closure)](#33-f-03--bao-đóng-cũ-stale-closure)
  - [3.4. F-05 — Tiêu chí hiệu năng không chứng minh được](#34-f-05--tiêu-chí-hiệu-năng-không-chứng-minh-được)
  - [3.5. Bảng tổng hợp: lỗi → mã đe dọa](#35-bảng-tổng-hợp-lỗi--mã-đe-dọa)
- [4. Dạo theo STRIDE trên đồ thị nguồn gốc dữ liệu](#4-dạo-theo-stride-trên-đồ-thị-nguồn-gốc-dữ-liệu)
  - [4.1. S — Spoofing (giả mạo cạnh phụ thuộc)](#41-s--spoofing-giả-mạo-cạnh-phụ-thuộc)
  - [4.2. T — Tampering (can thiệp nhãn của một lần ghi)](#42-t--tampering-can-thiệp-nhãn-của-một-lần-ghi)
  - [4.3. R — Repudiation (phủ nhận bản ghi nguồn gốc)](#43-r--repudiation-phủ-nhận-bản-ghi-nguồn-gốc)
  - [4.4. I — Information disclosure (rò rỉ qua cách ly quá rộng)](#44-i--information-disclosure-rò-rỉ-qua-cách-ly-quá-rộng)
  - [4.5. D — Denial of service (bão hòa bán kính ảnh hưởng)](#45-d--denial-of-service-bão-hòa-bán-kính-ảnh-hưởng)
  - [4.6. E — Elevation of privilege (rửa nhãn)](#46-e--elevation-of-privilege-rửa-nhãn)
  - [4.7. Bảng tổng hợp STRIDE](#47-bảng-tổng-hợp-stride)
- [5. Phạm vi chính xác của tuyên bố soundness](#5-phạm-vi-chính-xác-của-tuyên-bố-soundness)
  - [5.1. Câu tuyên bố đúng đắn](#51-câu-tuyên-bố-đúng-đắn)
  - [5.2. Vì sao quan sát thiếu làm mọi chứng nhận âm trở nên không sound](#52-vì-sao-quan-sát-thiếu-làm-mọi-chứng-nhận-âm-trở-nên-không-sound)
  - [5.3. Phép đo của TTP: 100 % → 3 % → 100 %](#53-phép-đo-của-ttp-100--3--100)
  - [5.4. Ba cách diễn đạt tuyên bố — và cái nào bị cấm](#54-ba-cách-diễn-đạt-tuyên-bố--và-cái-nào-bị-cấm)
- [6. Giả định A1–A7: ai chịu trách nhiệm, hỏng gì, reviewer kiểm tra thế nào](#6-giả-định-a1a7-ai-chịu-trách-nhiệm-hỏng-gì-reviewer-kiểm-tra-thế-nào)
- [7. Điều KHÔNG thể tuyên bố (non-claims)](#7-điều-không-thể-tuyên-bố-non-claims)
- [8. Tuyên bố cơ sở tin cậy và rủi ro còn lại](#8-tuyên-bố-cơ-sở-tin-cậy-và-rủi-ro-còn-lại)
- [9. Bài tập (10 bài, kèm đáp án)](#9-bài-tập-10-bài-kèm-đáp-án)
- [10. Vấn đề cần tác giả quyết định](#10-vấn-đề-cần-tác-giả-quyết-dịnh)
- [Nguồn tham khảo](#nguồn-tham-kảo)

---

# 1. Hệ thống được bảo vệ: tài sản và ranh giới tin cậy

## 1.1. Tài sản (assets) — cần bảo vệ cái gì

Một mô hình đe dọa (threat model) bắt đầu bằng câu hỏi: *"ta đang bảo vệ cái gì?"*. Nếu bạn
không trả lời được, mọi phần sau sẽ là mơ hồ.

| # | Tài sản | Mô tả | Vì sao quan trọng |
|---|---|---|---|
| **AS-1** | **Tính toàn vẹn của bản ghi nguồn gốc** (integrity of the provenance log) | Chuỗi bản ghi \(V_t, E_t, \lambda_t\) không bị sửa sau khi ghi | Nếu bản ghi bị sửa, mọi chứng nhận — dù đúng theo đồ thị — mô tả một lịch sử không tồn tại |
| **AS-2** | **Tính đầy đủ của quan hệ phụ thuộc** (completeness of dependency edges) | Mọi phụ thuộc dữ liệu thật đều được ghi thành cạnh | **Đây là tài sản mấu chốt** — xem Mục 5 |
| **AS-3** | **Tính đúng đắn của nhãn cạnh** (correctness of labels) | Nhãn \(\ell(u,v)\) phản ánh đúng loại dữ liệu/công cụ mà cạnh mang | Tiền đề A6; nếu sai thì chứng nhận đúng về đồ thị nhưng sai về hệ thống |
| **AS-4** | **Tính bất biến của lịch sử** (append-only / auditability) | Không ghi đè lịch sử; cách ly bằng cách **ghi chú thêm** | Là mô hình của TTP (chỉ thêm annotation taint, không xóa/sửa bản ghi) và là điều kiện để kiểm toán |
| **AS-5** | **Tính đúng đắn của câu trả lời `FALSE`** | Khi monitor nói "không có luồng vi phạm", đó phải là chứng nhận, không phải phỏng đoán | **Đây là tài sản do đề tài tạo ra** — nó là lý do tồn tại của SARC |
| **AS-6** | **Tính khả dụng của monitor** (availability) | Monitor phải trả lời kịp; không được để kẻ tấn công làm tê liệt | Liên quan `p99 latency` và hành vi DoS (Mục 4.5) |
| **AS-7** | **Quyền riêng tư của nội dung được theo dõi** | Trace agent có thể chứa PII, khóa API, nội dung email | Ràng buộc thiết kế của instrumentation (xem `08_PHUONG_AN_DU_LIEU.md` §5.2.3) |

**Điểm quan trọng về AS-2.** Tài sản này **không nằm trong tay bạn** khi hệ thống thật chạy: nó
phụ thuộc vào việc instrumentation có bắt được mọi kênh mang dữ liệu hay không. Đó chính là lý do
`FINAL_RESEARCH_FRAMEWORK.md` §12.5 đưa "instrument subversion" vào **ngoài phạm vi** và nói
rõ *"the instrumentation is trusted (standard IFC assumption)"*. Tài liệu này sẽ nói rõ hơn:
ngay cả khi instrumentation **không bị tấn công**, nó vẫn có thể **không quan sát** được một kênh.

## 1.2. Ranh giới tin cậy (trust boundaries)

Ranh giới tin cậy là đường phân chia giữa "phần ta tin" và "phần ta không tin". Vẽ sai ranh giới
là lỗi phổ biến nhất trong tài liệu bảo mật của các bài báo AI-agent.

```
┌──────────────────────────────────────────────────────────────────────┐
│  HỆ THỐNG TÁC GIỀ (Agent System)          ← NGOÀI TCB              │
│                                                                      │
│   ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────────┐  │
│   │ Orchestr.│───►│  Model   │───►│  Tools   │───►│  Bộ nhớ/Kho  │  │
│   └──────────┘    └──────────┘    └──────────┘    └──────────────┘  │
│         │              │              │                  ▲          │
│         │              │              ▼                  │          │
│         │              │        ┌──────────┐             │          │
│         │              │        │ Nội dung │             │          │
│         │              │        │ bên ngoài│             │          │
│         │              │        └──────────┘             │          │
│ ════════╪══════════════╪══════════╪═══════════════════════╪══════════ │
│  RANH GIỚI TIN CẬY #1: Instrumenter (điểm hook)      │              │
│ ═══════════════════════════════════════════════════════════════════  │
│                                                                      │
│   ┌──────────────────────────────────────────────────────────────┐    │
│   │  TCB — Cơ sở tin cậy                                        │    │
│   │  • Instrumentation (H1–H6) — ghi đúng reads/writes          │    │
│   │  • Hàng đợi sự kiện (append-only) + commit hash            │    │
│   │  • Bộ gán nhãn                                               │    │
│   │  • Chỉ mục APEX + điều kiện FRESH(s,P)                     │    │
│   │  • Chính sách P và bộ chứng nhận                             │    │
│   └──────────────────────────────────────────────────────────────┘    │
│                                                                      │
│   ┌──────────────────────────────────────────────────────────────┐    │
│   │  Hàng đợi truy vấn + báo cáo (hạ tầng vận hành)             │    │
│   └──────────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────────┘
```

**Bốn ranh giới, bốn câu hỏi khác nhau:**

| Ranh giới | Chạy qua đâu | Ta tin gì | Nếu bị xuyên |
|---|---|---|---|
| **TB-1: Instrumentation → hàng đợi sự kiện** | Các hook H1–H6 ghi `read`/`write` | Instrumentation ghi **đầy đủ** mọi lần đọc/ghi | AS-2, AS-3 hỏng ⇒ mọi chứng nhận âm không sound |
| **TB-2: Tiến trình agent → instrumentation** | Lời gọi công cụ, nạp ngữ cảnh | Agent **không cố** bỏ qua điểm hook mà ta đã hook | AS-2 hỏng một phần (kênh bị bỏ qua) |
| **TB-3: Bộ gán nhãn → chỉ mục** | Hàm gán nhãn cạnh | Nhãn phản ánh đúng thuộc tính mà cạnh mang | AS-3 hỏng ⇒ chứng nhận đúng về đồ thị, sai về hệ thống |
| **TB-4: Chính sách → hệ thống vận hành** | Chính sách \(\mathcal{P}\) do người vận hành đặt | Chính sách là ý định thật của tổ chức | AS-5 hỏng ⇒ chứng nhận đúng nhưng vô nghĩa |

> **Điểm mấu chốt cần nhấn trong bài báo.** Ranh giới TB-1 nằm **bên trong** TCB. Nghĩa là:
> một chứng nhận `FALSE` chỉ có nghĩa nếu instrumentation quan sát **đủ**. Nhưng "đủ" không
> phải là điều ta chứng minh được trong không gian toán học — nó là **điều kiện thực nghiệm**,
> và TTP đã **đo** được nó (Mục 5.3).

## 1.3. Cơ sở tin cậy (trusted computing base, TCB)

**Định nghĩa 1.1 (Cơ sở tin cậy — TCB).** TCB là tập những thành phần của hệ thống mà ta **buộc
phải tin** để tuyên bố bảo mật có giá trị. Mọi thứ **không** thuộc TCB mà tấn công được thì
đều là **rủi ro còn lại** (Mục 8).

| Thành phần TCB | Vì sao phải tin | Nếu nó hỏng |
|---|---|---|
| **Instrumentation (H1–H6)** | Nó là nơi duy nhất biết "bước này tiêu thụ gì" | Tất cả chứng nhận âm mất ý nghĩa về hệ thống |
| **Hàng đợi sự kiện append-only + `content_hash` + `commitment`** | Chống sửa bản ghi sau khi ghi | AS-1, AS-4 hỏng ⇒ lịch sử có thể bị viết lại |
| **Bộ gán nhãn (label assigner)** | Nhãn là đầu vào của ngữ nghĩa chính sách | A6 hỏng ⇒ S-1 còn đúng, S-2 hỏng |
| **Chỉ mục APEX + `FRESH(s,P)`** | Đây là nơi phát sinh `FALSE` | S-1 hỏng ⇒ chứng nhận sai |
| **Bộ sinh / bộ đo đạc** (nếu dùng đồ thị tổng hợp) | Đồ thị tổng hợp là chất nền đánh giá | Kết luận âm trên RQ5 trở nên **không có thông tin** |

**Điểm quan trọng về TCB và mô hình đe dọa của các bài báo IFC khác.** Fides (arXiv 2505.23643)
là công trình IFC hình thức cho agent; chính nó nói hạn chế *"dependency complexity does not
scale"*. NeuroTaint (arXiv 2604.23374) dùng **DCPG** (Dynamic Context Provenance Graph) nhưng
xử lý ảnh hưởng **gián tiếp** (implicit control influence) bằng **thăm dò phản chứng** (counterfactual
probing) — tức **tín hiệu hành vi**, không phải cạnh đồ thị. SARC và NeuroTaint là **bổ sung
cho nhau**, không cạnh tranh (xem Mục 5.4 và `FINAL_RESEARCH_FRAMEWORK.md` §12.3).

## 1.4. Bề mặt tấn công (attack surface)

Bề mặt tấn công là **tập tất cả các điểm mà kẻ tấn công có thể chạm vào**. Với một monitor đồ thị,
bề mặt tấn công gồm **bốn loại điểm**:

| # | Điểm chạm | Kẻ tấn công làm gì | Hệ quả mong đợi |
|---|---|---|---|
| **ASF-1** | **Ghi bản ghi nguồn gốc** | Chèn cạnh giả, bỏ cạnh thật, đổi nhãn | Mục 4.1–4.3; Mục 5.2 |
| **ASF-2** | **Chèn nội dung** | Nội dung độc hại đi vào ngữ cảnh, tạo luồng vi phạm | Mục 2.5, 4.6 |
| **ASF-3** | **Kích thước đồ thị** | Bão hòa bán kính ảnh hưởng để làm monitor quá tải | Mục 4.5; `p99 latency` |
| **ASF-4** | **Thứ tự chèn** | Chèn theo thứ tự **đối địch** để tấn công điều kiện `FRESH` | Mục 5.2; hàng "adversarial insertion order" trong bảng kết quả |

**ASF-4 đáng chú ý nhất** vì nó là điểm **đặc thù** của SARC. `FINAL_RESEARCH_FRAMEWORK.md` §18
yêu cầu mọi metric phải báo cáo theo **thứ tự chèn (tôpông và đối địch)**, vì *"toàn bộ vấn đề về
tính tươi (freshness) là về thứ tự chèn"*. Đây cũng là đòn tấn công có mục tiêu vào `FRESH(s,P)`
— đối tượng lớn nhất chưa được định nghĩa trong thiết kế.

---

# 2. Mô hình kẻ tấn công (adversary model): năm lớp kẻ tấn công

**Định nghĩa 2.1 (Mô hình kẻ tấn công — adversary model).** Mô hình kẻ tấn công là một mô tả
**năng lực** (capability) của kẻ tấn công: họ biết gì, họ kiểm soát gì, họ bị giới hạn bởi điều gì.

**Nguyên tắc thiết kế của đề tài (theo `FINAL_RESEARCH_FRAMEWORK.md` §12.5):** mô hình đe dọa
**loại bỏ** hành vi "trung thực-nhưng-sai" (honest-but-wrong) của agent. Đó **không phải** kẻ
tấn công — nó là mối lo ngăn **dương giả** (false positive) và thuộc về phân tích lỗi trong phần
đánh giá, không phải mô hình đe dọa.

## 2.1. Lớp A — Agent trung thực nhưng tò mò (honest-but-curious agent)

**Mô tả.** Agent thực hiện đúng nhiệm vụ. Nó **không** tấn công. Nó chỉ **đọc** những gì nó được
phép đọc, và có thể **chủ động tìm đường đi qua** dữ liệu mà nó được cấp quyền — ví dụ điều hướng
để dữ liệu PII đến một điểm đích mà chính sách cấm.

**Năng lực cụ thể:**

- Kiểm soát **chuỗi lời gọi công cụ** của chính nó.
- Kiểm soát **nội dung** nó đưa vào ngữ cảnh (trong phạm vi nó được đọc).
- **Không** can thiệp vào hàng đợi sự kiện, không sửa bản ghi, không đổi nhãn.
- **Không** biết cấu trúc chỉ mục (không cần biết).

**Điều khoa học mà đề tài phải nói:** đây là **tình huống cơ sở** (baseline scenario), không phải
tấn công. Chính sách \(\mathcal{P}\) tồn tại để phát hiện chính hành vi này. Đây là nơi giá trị
thực tiễn của SARC nằm: agent làm đúng việc của nó, nhưng luồng dữ liệu vẫn vi phạm chính sách.

**Điều SARC phải chứng minh được ở đây:** với một luồng thật vi phạm, chỉ mục trả `TRUE` (hoặc
`UNKNOWN` — nhưng **không** phải `FALSE`). `FALSE` sai ở đây là thảm họa.

## 2.2. Lớp B — Công cụ bị xâm nhập (compromised tool)

**Mô tả.** Một công cụ mà agent gọi (ví dụ API thời tiết, cơ sở dữ liệu, dịch vụ email) **bị
xâm nhập**: nó trả về nội dung độc hại, hoặc âm thầm thêm nội dung vào kết quả trả về.

**Năng lực cụ thể:**

- Kiểm soát **nội dung đầu ra** của công cụ.
- Có thể **giữ bí mật** một phần trong đầu ra (ví dụ chèn payload mà không nói).
- **Không** kiểm soát được instrumentation của bạn (trừ khi nó nằm trong TCB — đó là lý do
  TCB phải được xác định).
- **Không** sửa được bản ghi đã ghi.

**Điểm then chốt.** Một công cụ bị xâm nhập **không** phá soundness của chỉ mục — vì nó vẫn
được ghi lại đúng như mọi ghi khác. Nó tạo ra một **luồng dữ liệu thật** đi qua đồ thị. Chỉ mục
vẫn trả lời đúng về đồ thị; việc phát hiện luồng đó là **việc của chính sách**, không phải của
chỉ mục.

**Điều này có một hệ quả hay:** *kẻ tấn công Lớp B không thể "lừa" chỉ mục bằng cách chọn công cụ*.
Mọi luồng đều được thấy. Đây là ưu điểm thật của mô hình đồ thị so với phân tích tĩnh.

**Giới hạn cần nói thẳng:** nếu công cụ trả về nội dung độc hại mà **không** tạo ra cạnh phụ thuộc
nào (ví dụ nó chỉ nói chuyện với người dùng chứ không ghi vào bộ nhớ), thì đó **không** phải một
luồng dữ liệu trong đồ thị — và SARC **không** bảo vệ được. Nội dung đi vào ngữ cảnh mà không
đi vào bộ nhớ không tạo cạnh.

## 2.3. Lớp C — Nhà cung cấp mô hình bị xâm nhập (compromised model provider)

**Mô tả.** Bản trọng số mô hình (model weights) bị can thiệp, hoặc nhà cung cấp API trả về kết quả
đã bị thao túng.

**Năng lực cụ thể:**

- Kiểm soát **nội dung đầu ra** của mô hình trong mọi bước suy luận.
- Có thể **không tạo ra** bất kỳ cạnh nào (ví dụ: quyết định hành động mà không đọc gì thêm) —
  tức thao túng **quyết định** mà không thao túng **luồng dữ liệu**.

**Vì sao đây là lớp đặc biệt nguy hiểm.** Đây chính là cái mà NeuroTaint gọi là *"decision
hijacking"* — kẻ tấn công **không** sao chép payload, mà **thay đổi quyết định** của agent. Trích
nguyên văn từ `FINAL_RESEARCH_FRAMEWORK.md` §12.3:

> *"The core problem is not payload copying but decision hijacking: the malicious source changes
> which sink is invoked. Rigid variable- and path-based IFC does not reveal that causal dependence
> inside the LLM's reasoning process."*

**Điều SARC phải nói, và không được nói quá:**

- **KHÔNG** bảo vệ được. Đây là **non-claim #2** (Mục 7).
- Cơ chế **bổ sung** là **thăm dò phản chứng** (counterfactual probing) của NeuroTaint: chạy lại
  agent với nội dung nhiễm đã thay, quan sát hành vi có đổi không. Đó là **tín hiệu hành vi**,
  không phải cạnh đồ thị.
- Hai cơ chế **bổ sung cho nhau**, không cạnh tranh: đồ thị trả lời *"có đường đi không?"*; thăm dò
  phản chứng trả lời *"nội dung có đổi quyết định không?"*.

## 2.4. Lớp D — Orchestrator độc hại (malicious orchestrator)

**Mô tả.** Lớp khó nhất. Orchestrator (lớp điều phối) là thành phần **truyền state** giữa các
bước. Nó kiểm soát cách state được truyền đi — và nó có thể **không truyền** một phụ thuộc.

**Năng lực cụ thể:**

- Kiểm soát **thứ tự** và **cấu trúc** các bước.
- Kiểm soát **state được bàn giao** giữa các phiên/bước.
- Có thể **không truyền** một dependency hoặc **bóp méo** nó.
- Nếu orchestrator nằm **trong TCB** (ví du bạn dùng chính orchestrator của mình để ghi log),
  nó trở thành **kẻ tấn công có toàn quyền** — đây là trường hợp tệ nhất.

**Vì sao đây là lớp quan trọng nhất cho SARC — và kết nối trực tiếp với TTP.**

TTP (Byrd, 2026) đo được chính xác hiện tượng này: một dependency đi qua ranh giới phiên sẽ **chỉ**
được phục hồi nếu nó được **đọc lại** (re-read) trong phiên sau. Dependency được mang qua biên
bằng **các kênh khác** — context được mang, tóm tắt được chèn vào phiên mới, orchestrator truyền
state — **không bao giờ được quan sát như một lần đọc, không ghi cạnh, và bị bỏ sót**.

Đó chính là lớp D: **orchestrator là một kênh mang dependency không qua đường đọc được instrument**.

**Điều này không làm TTP phủ nhận đề tài — nó làm đề tài có tiền đề rõ ràng.** TTP tự nói: đây là
*"a property of **instrumentation coverage**, not a fundamental flaw: the untracked surface shrinks
as more carry channels are instrumented as tracked reads"*, và bản companion đo được việc bật kênh
bàn giao có instrumentation đưa recall về **100 %**.

**Bài học cho SARC:** hook **H6** (bàn giao phiên) trong `08_PHUONG_AN_DU_LIEU.md` §5.2.1 **không
phải** hook "nên có" — nó là hook **bắt buộc** nếu bạn muốn nói bất cứ điều gì về cross-session.

## 2.5. Lớp E — Chèn nội dung từ bên ngoài (external content injection)

**Mô tả.** Nội dung do người dùng cuối, trang web, email, hoặc tài liệu mang vào trong hội thoại.
Kẻ tấn công không cần quyền trong hệ thống — chỉ cần **thuyết phục** người dùng hoặc một công cụ
để đưa nội dung của họ vào.

**Năng lực cụ thể:**

- Kiểm soát **nội dung** đi vào ngữ cảnh.
- **Không** kiểm soát được instrumentation; nội dung vẫn được ghi lại.
- Không cần kỹ thuật cao — đây là lớp **phổ biến nhất** trong thực tế.

**Vì sao lớp này quan trọng cho mô hình đồ thị.** Nội dung chèn có thể:
- mang dữ liệu nhạy cảm (⇒ nhãn `pii`, `credential`) và đi tới điểm đích bị cấm (⇒ luồng vi phạm
  chính sách);
- chứa chỉ dẫn mà agent làm theo, dẫn tới việc gọi công cụ nguy hiểm.

**Nhưng lớp E chỉ được "phát hiện" ở mức luồng dữ liệu.** Nếu nội dung chèn chỉ làm thay đổi
*quyết định* mà không tạo luồng sang điểm đích bị cấm, thì nó thuộc về **Lớp C** (decision
hijacking) — và nằm ngoài phạm vi.

## 2.6. Bảng tổng hợp năm lớp

| Lớp | Kiểm soát được | Không kiểm soát được | SARC phát hiện được? | Số đo của TTP liên quan |
|---|---|---|---|---|
| **A — Agent trung thực, tò mò** | Chuỗi lời gọi, nội dung đưa vào ngữ cảnh | Instrumentation, nhãn, hàng đợi | **Có** — luồng dữ liệu thật | Trong phiên: recall 100 % |
| **B — Công cụ bị xâm nhập** | Đầu ra của công cụ | Instrumentation, nhãn | **Có** — như một luồng thật | — |
| **C — Nhà cung cấp mô hình bị xâm nhập** | Đầu ra mô hình, quyết định | Instrumentation, nhãn | **KHÔNG** cho decision hijacking | — |
| **D — Orchestrator độc hại** | Bàn giao state, thứ tự bước | Instrumentation (trừ khi nó nằm trong TCB) | **Chỉ khi** kênh bàn giao được instrument | Recall 100 % → **3 %**; kênh có instrumentation → **100 %** |
| **E — Chèn nội dung bên ngoài** | Nội dung vào ngữ cảnh | Instrumentation, nhãn | **Có**, ở mức luồng dữ liệu | — |

---

# 3. Bốn lỗi prototype như các sự cố bảo mật

**Vì sao phần này quan trọng.** `REPOSITORY_AUDIT.md` Finding C nói rõ: các lỗi F-01/F-02/F-03
không chỉ là lỗi thuật toán — chúng là **sự cố bảo mật**, vì chúng làm hỏng đúng thuộc tính mà
đề tài tuyên bố. Và `CONTRADICTION_REPORT.md` nói thẳng: *"đối tượng mà các lỗi đó vi phạm chính
là thứ mà lập luận về tính mới dựa vào"*.

**Trạng thái:** `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` ghi CE-1, CE-2, CE-3 là
**✔ CONFIRMED** — đã truy vết bằng tay qua giả thuật đặc tả — nhưng **chưa được chạy máy**.
Mô tả dưới đây là **bản dựng lại độc lập** để bạn tự kiểm chứng; nó **không** thay thế harness.

## 3.1. F-01 — Biên cũ (stale frontier)

**Trạng thái:** CÓ BẰNG CHỨNG MỘT PHẦN (đã truy vết bằng tay, chưa chạy máy).

**Mô tả lỗi.** Chỉ mục giữ một "biên" (frontier) — tập đỉnh đã biết là đạt được — và chỉ mở
rộng biên **khi nó rỗng**. Nếu biên đã có phần tử nhưng đã lỗi thời (vì có cạnh mới chèn vào), nó
**không** được mở rộng. Kết quả: một `FALSE` được trả về dựa trên biên cũ, trong khi thực tế đã
có đường đi.

**Ví dụ minh họa do tác giả dựng, chưa phải phản chứng đã kiểm chứng.** Cho \(\mathcal{L}=\{a\}\),
chính sách \(\mathcal{P}=\{\{a\}\}\):

```
      a                 a
  r -------> z      r -------> t
```

- Ban đầu chỉ có \(r \xrightarrow{a} z\). Truy vấn \((r,t,\mathcal{P})\): không có đường đi tới \(t\);
  biên của \(r\) là \(\{z\}\), không rỗng; \(t \notin \{z\}\) ⇒ `FALSE`. **Đúng** ✓
- Chèn \(r \xrightarrow{a} t\) **giữa hai lần truy vấn**: thực tế **có** đường đi \(r \xrightarrow{a} t\),
  tập nhãn \(\{a\}\subseteq\{a\}\) ⇒ thỏa mãn. Nhưng biên vẫn là \(\{z\}\) (đã có phần tử nên điều
  kiện "mở rộng khi rỗng" không kích hoạt) ⇒ `FALSE`. **SAI** ✘

**Kẻ tấn công thu được gì (Mã đe dọa **THM-01**):** Kẻ tấn công dùng **thứ tự chèn** để đóng một
đường đi thỏa mãn *sau* khi một chứng nhận âm đã được cấp. Đây là **đòn tấn công có mục tiêu vào
cơ chế `FRESH`** — hàng "adversarial insertion order" trong bảng kết quả. Trong thực tế, đây là
kịch bản: một monitor đã "chứng nhận" sạch một phần hệ thống, sau đó dữ liệu vi phạm đến muộn
và bị bỏ sót vì chứng nhận cũ không được coi là lỗi thời.

**Cơ chế gốc trong mã:** cờ `dirty[c].push(c)` được **ghi** trong `InsertEdge` nhưng **không bao
giờ được đọc** trên đường truy vấn (nó chỉ bị xóa trong `AdvancePolicy`). Một cấu trúc dữ liệu
được ghi mà không bao giờ được đọc là **mã chết** hoặc **một nhánh còn thiếu**.

## 3.2. F-02 — Gộp lớp dưới xấp xỉ (class-merging under-approximation)

**Trạng thái:** CÓ BẰNG CHỨNG MỘT PHẦN.

**Mô tả lỗi.** Để tiết kiệm không gian, thuật toán gộp các đỉnh có hành vi tương đương vào một
"lớp" (class), dùng **một đại diện** (representative) và **chia sẻ biên của đại diện đó** cho
mọi thành viên.

**Lập luận trong đặc tả gốc** (`PROPOSED_ALGORITHM.md` §4, bất biến I4) là: *"biên lớp đó lớn hơn
biên thật của một thành viên nào đó ⇒ ta có thể **không chứng nhận được** … nhưng ta **không bao
giờ chứng nhận sai** … **Tính đúng đắn được bảo toàn.**"*

**Lập luận này sai**, vì biên chia sẻ được tính bằng cách mở rộng **từ đại diện**, nên nó bằng
đúng biên của đại diện — **không phải** hợp của các biên thành viên. Do đó nó có thể là **nội xấp
xỉ dưới** (under-approximation) so với biên thật của một thành viên. Chiều "một chiều" bị **đảo
ngược**.

**Ví dụ minh họa do tác giả dựng.** Cho \(\mathcal{L}=\{a,b\}\), \(\mathcal{P}=\{\{a\}\}\):

```
      a                 b                 a
  s -------> t      r -------> z     r -------> z2
```

Biên dùng chung (mở rộng từ đại diện \(r\)): \(\{z_2\}\) — không rỗng. Truy vấn \((s,t,\mathcal{P})\):
\(t \notin \{z_2\}\) ⇒ `FALSE`. Nhưng đường đi \(s \xrightarrow{a} t\) **tồn tại** và thỏa mãn
chính sách. ⇒ **SAI** ✘

**Kẻ tấn công thu được gì (Mã đe dọa **THM-02**):** Gộp lớp là **giảm không gian** — tức là
tăng **mật độ thông tin** trên mỗi đỉnh. Kẻ tấn công khai thác đúng phần bị nén: chọn hai đỉnh
có hành vi gần giống nhưng lệch nhau ở một cạnh, để chúng bị gộp, rồi dựng luồng thỏa mãn đi qua
phần bị lệch. Mức độ nguy hiểm phụ thuộc vào **tỉ lệ gộp** — và tỉ lệ gộp lại phụ thuộc vào
chính sách. Đây là lý do chính sách phải được **chiếu lại** (project) chứ không lưu kết luận.

**Cách sửa đã biết (chưa quyết):** `MISSING_INFORMATION.md` ghi M-B3 — *"Option (a) remove merging,
or option (b) union-over-members. The audit recommends (a). **Not decided.**"* Việc này thuộc
tác giả.

## 3.3. F-03 — Bao đóng cũ (stale closure)

**Trạng thái:** CÓ BẰNG CHỨNG MỘT PHẦN.

**Mô tả lỗi.** Có một "đường tắt" (fast path): nếu tập nhãn khả đạt (label closure) của \(s\), gọi
là \(U[s]\), **không giao** với chính sách, thì trả `FALSE` ngay. Lập luận đằng sau hợp lý: nếu
không nhãn nào của \(s\) nằm trong chính sách thì không thể có đường đi thỏa mãn. **Nhưng** nó
chỉ đúng nếu \(U[s]\) là **bao đóng nhãn thật** — và trong mã, \(U[s]\) **không được cập nhật**
trên đường chèn (chỉ được dựng lại khi chính sách thay đổi).

**Ví dụ minh họa do tác giả dựng.** Cho \(\mathcal{L}=\{a,b\}\), \(\mathcal{P}=\{\{a\}\}\):

```
  s --b--> x          (trạng thái ban đầu)
  s --a--> t          (chèn thêm giữa hai lần truy vấn)
```

- Ban đầu \(U[s]=\{b\}\). Truy vấn \((s,t,\mathcal{P})\): \(\{a\}\cap\{b\}=\varnothing\) ⇒ `FALSE`.
  **Đúng** ✓
- Chèn \(s \xrightarrow{a} t\): thực tế **có** đường đi nhãn \(a\) từ \(s\) tới \(t\). Nhưng \(U[s]\)
  vẫn là \(\{b\}\) (cũ) ⇒ `FALSE`. **SAI** ✘

**Phân tích hướng.** Dưới chèn append-only, \(U_{\text{thật}}(s)\supseteq U_{\text{cũ}}(s)\).
Tức là bao đóng cũ là một **nội xấp xỉ dưới** — và đó **chính là** hướng nguy hiểm đối với một
chứng nhận vắng mặt.

**Kẻ tấn công thu được gì (Mã đe dọa **THM-03**):** Giống THM-01 nhưng ở **đường tắt rẻ nhất**
của hệ thống. Vì `U[s]` không được cập nhật, kẻ tấn công chỉ cần **một** cạnh đúng nhãn để mở
đường đi thỏa mãn, mà hệ thống vẫn dựa vào bao đóng cũ để "chứng nhận vắng mặt". Đây là lỗi
**rẻ nhất để khai thác nhất** — rẻ cho kẻ tấn công, tốn cho hệ thống.

**Bài học cốt lõi (viết thẳng vào bài báo):**

> Một cache cũ luôn là **nội xấp xỉ trên** nếu bạn chỉ *thêm* thông tin. Nhưng khi bạn *tính lại*
> từ đầu theo một phép chiếu giữ được tính đơn điệu, bạn có thể vô tình **loại bỏ** thông tin — và
> khi đó cache trở thành nội xấp xỉ dưới.
>
> Với **tính khả đạt thuần túy**, nội xấp xỉ dưới vẫn "cứu được" vì có đường tắt: nếu báo "không
> khả đạt" sai, hệ thống sẽ duyệt lại và tìm thấy. Với **chứng nhận vắng mặt**, **không có đường
> tắt** — chứng nhận sai là chứng nhận sai.

## 3.4. F-05 — Tiêu chí hiệu năng không chứng minh được

**Trạng thái:** ĐÃ XÁC MINH (lỗi phát biểu, không phải lỗi thuật toán).

**Mô tả.** `06_EXPERIMENTS/SUCCESS_CRITERIA.md` P8 ghi: *"APEX is never slower than brute force"* và
được dán nhãn là **tiêu chí thành công tiền đăng ký**. `INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md`
F-05 và `09_PEER_REVIEW/FINAL_EDITOR_DECISION.md` §3.3 đã bác bỏ: bất kỳ chỉ mục nào cũng có chi
phí xây dựng, nên ở quy mô nhỏ nó **luôn** tốn hơn brute force. Điều kiện đúng là **điểm hòa vốn**
(break-even).

**Vì sao đây là một sự cố bảo mật chứ không chỉ là lỗi văn bản.** `CONTRADICTION_REPORT.md` nói:
*"một claim không thể chứng minh mà được dán nhãn là tiêu chí tiền đăng ký là **thất bại thí nghiệm
đảm bảo**"*. Nếu bài báo giữ P8, thì khi reviewer chạy lại và thấy APEX chậm hơn ở quy mô nhỏ,
họ sẽ kết luận rằng **toàn bộ tiêu chí thành công của dự án đã thất bại** — kể cả những tiêu chí
không liên quan. Đây là hậu quả **liêm chính học học**, không chỉ là hậu quả kỹ thuật.

**Cách sửa (đã áp dụng trong framework):** thay P8 bằng **điều kiện hòa vốn** — báo cáo kích
thước đồ thị / tính chọn lọc chính sách mà tại đó tổng chi phí dưới tải cố định bằng DFS.

**Vấn đề còn lại:** `SUCCESS_CRITERIA.md` **chưa** được sửa trong repo. Việc sửa này thuộc tác giả
(xem Mục 10, V-13).

## 3.5. Bảng tổng hợp: lỗi → mã đe dọa

| Mã | Lỗi | Cơ chế | Kẻ tấn công thu được gì | Hậu quả bảo mật | Trạng thái |
|---|---|---|---|---|---|
| **THM-01** | F-01 — Biên cũ | Biên không được mở rộng lại sau khi có cạnh mới | Chứng nhận vắng mặt giả cho một luồng đang tồn tại | **Vi phạm AS-5**; phá vỡ S-1 | CÓ BẰNG CHỨNG MỘT PHẦN |
| **THM-02** | F-02 — Gộp lớp dưới xấp xỉ | Biên chia sẻ = biên đại diện, không phải hợp các thành viên | Chứng nhận vắng mặt giả; lỗi khai thác được *nhân lên* theo tỉ lệ gộp | **Vi phạm AS-5**; phá vỡ S-1 | CÓ BẰNG CHỨNG MỘT PHẦN |
| **THM-03** | F-03 — Bao đóng cũ | \(U[s]\) không cập nhật trên đường chèn | Chứng nhận vắng mặt giả qua **đường tắt rẻ nhất** | **Vi phạm AS-5**; phá vỡ S-1 | CÓ BẰNG CHỨNG MỘT PHẦN |
| **THM-04** | F-05 — P8 không chứng minh được | Tiêu chí thành công không thể kiểm chứng | Không phải lỗi khai thác, mà là **sự cố liêm chính học học** khiến toàn bộ đánh giá bị nghi ngờ | Suy sụp niềm tin vào phần đánh giá | ĐÃ XÁC MINH |

**Một điểm quan trọng về cách trình bày.** `ALGORITHM_REVIEW.md` §6 khuyến nghị mạnh: thêm mục
**"Phân tích đối kháng với thiết kế của chính chúng ta"** trong bài báo, chứa CE-1..CE-3 ở dạng
**đã sửa** — *"đây là cách thiết kế đầu tiên của chúng tôi bị không sound, đây là điều kiện chính
xác dưới đó nó trở thành sound, và đây là bất biến chúng tôi duy trì từ nay"*.

**Reviewer thưởng cho điều này.** Nó biến điểm yếu thành bằng chứng về **chiều sâu phân tích**.

---

# 4. Dạo theo STRIDE trên đồ thị nguồn gốc dữ liệu

**Về STRIDE.** STRIDE là một mô hình phân loại đe dọa (threat model taxonomy) gồm sáu loại:
**S**poofing, **T**ampering, **R**epudiation, **I**nformation disclosure, **D**enial of service,
**E**levation of privilege. Nó là khung phổ biến nhất trong thiết kế an toàn phần mềm.

**Cảnh báo về tính trạng thái.** Tài liệu này **không** trích dẫn một nguồn học thuật cụ thể cho
STRIDE, vì không có nguồn nào trong danh mục trích dẫn đã xác minh của dự án là về STRIDE. Phần
này là **ĐỀ XUẤT** — cách **tác giả** dùng STRIDE như một khung phân loại, không phải trích dẫn
được. Nếu bài báo bạn cần trích dẫn cho khung này, hãy tự tra cứu và xác minh.

**Cách dùng đúng:** STRIDE ở đây **không** phải danh sách "mọi tấn công". Nó là cách để bảo đảm
bạn đã **cân nhắc** sáu trục, và để ghi lại **trục nào không áp dụng** — cùng lý do. Một mô hình
đe dọa trung thực ghi cả những gì mình **không** bảo vệ.

## 4.1. S — Spoofing (giả mạo cạnh phụ thuộc)

**Câu hỏi.** Kẻ tấn công có thể làm cho monitor tin rằng một phụ thuộc **không tồn tại** (hoặc
tồn tại giả) không?

**Cơ chế tấn công.** Ghi một bản ghi mà không khai báo đúng các `deps` của nó — tức tạo ra một
cạnh phụ thuộc **giả** (không có thực) hoặc **bỏ** một cạnh phụ thuộc thật.

**Đây chính là "dependency-hiding adversary" mà TTP nêu tên.** TTP, §5.3(a): *"hide dependencies to
defeat P1"*. Và TTP tự thừa nhận: *"Defending P1 against (a) requires binding deps to content so
tightly that producing a useful derived write without recording its true dependency is infeasible —
an **open problem we name but do not solve here**."*

**Phân tích ba hậu quả (khác nhau!):**

| Hướng tấn công | Hệ quả |
|---|---|
| Chèn cạnh **giả** (không có thực) | Monitor **báo động giả** (dương giả) — theo hướng "an toàn". Không phá soundness. Có thể gây DoS/over-containment. |
| **Bỏ** cạnh thật | Monitor **chứng nhận vắng mặt sai** — phá soundness theo hướng nguy hiểm. **Đây là hướng nguy hiểm.** |

**Đây là điểm mấu chốt của cả đề tài.** Nếu kẻ tấn công bỏ được một cạnh, thì **mọi** chứng nhận
âm của hệ thống trở nên không sound. Đó là lý do phần Mục 5 tồn tại.

**Đối chứng từ TTP.** TTP dùng **cam kết bằng hash** (commitment):
`SHA-256(contentHash ∥ sorted(deps))` — tức `content` và `deps` được **ràng buộc chặt** vào cùng
nhau. Đó là biện pháp **tamper-evident** (AL2), không phải authenticated signatures (AL3) — TTP
nói rõ đó là công việc tương lai.

**Điều SARC phải nói:** SARC **không** giải quyết dependency-hiding. Nó **giả định** rằng
instrumentation ghi đủ (A7). Bài báo phải trích TTP cho tên gọi cụ thể của kẻ tấn công này và
thừa nhận nó là **open problem**.

## 4.2. T — Tampering (can thiệp nhãn của một lần ghi)

**Câu hỏi.** Kẻ tấn công có thể làm cho một cạnh mang **nhãn sai** không?

**Cơ chế tấn công.** Ghi một cạnh `u → v` với nhãn `public` thay vì `pii`. Hệ quả: một luồng vi
phạm chính sách (cần nhãn `pii`) **biến mất** khỏi tầm nhìn của chính sách — vì đường đi đó
giờ không thỏa mãn \(\mathcal{P}\).

**Đây chính là tiền đề A6.** `FINAL_RESEARCH_FRAMEWORK.md` §12.2:

> *"If an edge that carries `pii` is labelled `public` by a heuristic classifier, then the graph is
> wrong, and a certified `FALSE` is unsound **with respect to the system** even though it is sound
> **with respect to the graph**."*

**Đây là ví dụ sạch nhất về việc S-1 ≠ S-2.** Chỉ mục trả `FALSE` **đúng** theo đồ thị. Nhưng
đồ thị **sai** so với hệ thống. Kết luận bảo mật là "không có luồng `pii` từ \(s\) tới \(t\)" —
điều mà hệ thống thật **sai**.

**Vì sao đây là lỗi của *bộ gán nhãn*, không phải của chỉ mục.** Chỉ mục không có cách nào biết
nhãn bị sai — nó chỉ thấy nhãn. Vì vậy **tài sản AS-3** và **tiền đề A6** phải nằm trong TCB, và
bài báo phải nói rõ: *"a project deploying SARC/APEX must validate its labelling step with the
same rigour as the index"* (`FINAL_RESEARCH_FRAMEWORK.md` §12.2 nói nguyên văn).

**Hệ quả thực hành cho dự án:** nếu bạn dùng nhãn `pii`/`credential` bằng một bộ phân loại
heuristic trong Phase B, thì bạn đã **vi phạm A6** và phải **công bố** điều đó (xem V-7 trong
`08_PHUONG_AN_DU_LIEU.md`).

## 4.3. R — Repudiation (phủ nhận bản ghi nguồn gốc)

**Câu hỏi.** Kẻ tấn công có thể phủ nhận một bản ghi nguồn gốc — tức chứng minh rằng nó **chưa
từng** xảy ra — không?

**Cơ chế tấn công.** Ghi đè hoặc xóa bản ghi sau khi ghi; hoặc thêm bản ghi giả.

**Phòng thủ của dự án:**
1. **Append-only**: \(V_t\subseteq V_{t+1}\), \(E_t\subseteq E_{t+1}\) — không bao giờ xóa.
2. **Cách ly bằng chú thích**: TTP mô tả cách ly của mình là append-only — nó chỉ **thêm**
   annotation taint, không sửa bản ghi nào. Đây là mô hình đúng cho một monitor lúc chạy.
3. **Cam kết bằng hash**: ràng buộc `content` với `deps` (xem §4.1).

**Giới hạn phải nói thẳng.** TTP tự ghi: *"Tamper-evident, not tamper-resistant"*. Cam kết bằng
hash phát hiện được **sửa đổi**, nhưng **không** ngăn được kẻ tấn công có quyền ghi. Nếu kẻ tấn
công kiểm soát được **đường ghi** (TB-1), thì bản ghi của nó **đúng theo đồ thị** — và đồ thị
sai.

**Kết luận cho phần bảo mật của SARC:** chống repudiation là **bài toán của lớp lưu trữ**, không
phải của chỉ mục. SARC kế thừa mô hình append-only của TTP và **không** tuyên bố gì thêm.

## 4.4. I — Information disclosure (rò rỉ qua cách ly quá rộng)

**Câu hỏi.** Cơ chế của monitor có thể bị lợi dụng để **rò rỉ** thông tin ra ngoài không?

**Đây là trục mà SARC ít nói tới — và nó đáng được nói.**

**Cơ chế.** Chính sách \(\mathcal{P}\) là một **đặc tả nội dung** — nó tiết lộ loại dữ liệu nào
được coi là nhạy cảm (ví dụ: "mọi luồng mang `pii` và `credential` là vi phạm"). Kẻ tấn công
đọc được chính sách thì biết **cấu trúc tin nhận** của tổ chức.

**Hệ quả thứ hai, nghiêm trọng hơn.** Kẻ tấn công có thể **dò** (probe) hệ thống bằng cách gửi
truy vấn có chính sách khác nhau và quan sát **độ trễ** và **kết quả** trả về. Vì chỉ mục có
ba giá trị, `TRUE`/`FALSE`/`UNKNOWN` **mang thông tin**. Một `FALSE` (có chứng nhận) cho biết
"không có luồng thỏa mãn \(\mathcal{P}\) này" — đây là **thông tin hữu ích** về đồ thị.

**Vì sao đây là điểm nhạy cảm thật của mô hình ba giá trị.** Mô hình `TRUE/FALSE/UNKNOWN`
được thiết kế để **đánh đổi** giữa hữu ích và tiết lộ. `FINAL_RESEARCH_FRAMEWORK.md` §12.6
nói: `UNKNOWN` là **chi phí** của bảo đảm soundness, và nó **nhìn thấy được, hành động được**.

**Ba hàng rò rỉ cụ thể:**

| # | Rò rỉ | Mức nguy hiểm | Phòng thủ |
|---|---|---|---|
| **I-1** | Chính sách \(\mathcal{P}\) tiết lộ cấu trúc tin nhận | Thấp–trung bình | Hạn chế quyền đọc chính sách; tách chính sách khỏi log truy vấn |
| **I-2** | **Kênh bên** (side channel) qua độ trễ: `FALSE` nhanh, `UNKNOWN` chậm (vì phải kiểm tra `FRESH`) | Trung bình | Cố định độ trễ (constant-time-ish) hoặc chấp nhận và công bố |
| **I-3** | **Cách ly quá rộng** (over-containment) làm tê liệt hệ thống, buộc phải nới lỏng chính sách | Cao (về mặt vận hành) | Đo tỉ lệ over-containment; hạn mức cách ly; cần cơ chế "un-quarantine" có kiểm soát |

**Về I-3 — con số đo đã có.** TTP đo được: precision giảm **38,7 % → 21,5 % → 17,6 %** khi tỉ lệ
read bị bỏ qua tăng 0 → 1 → 3; trường hợp xấu nhất đo được **khoảng 92 % over-containment**
(precision 7,7 %) — mà TTP gọi đây là *"the containment denial-of-service shape: a single early
poison saturates the session's blast radius"*.

**Điều SARC phải nói:** SARC **hướng ngược** với TTP — nó chứng nhận **vắng mặt** (âm), tức
"không có luồng" — nên nó **không** gặp trực tiếp bài toán over-containment. Nhưng nó **có** bài
toán tương đương: **bao đóng quá rộng của tập nhãn** khiến chỉ mục trả `UNKNOWN` nhiều hơn, tức
giá trị chứng nhận thấp hơn. Và nó **có** bài toán "chứng nhận âm sai" (âm giả), về mặt vận
hành tương đương việc quên cách ly một cái đã nhiễm. Hãy nói rõ trong bài báo.

## 4.5. D — Denial of service (bão hòa bán kính ảnh hưởng)

**Câu hỏi.** Kẻ tấn công có thể làm monitor quá tải không?

**Ba cơ chế DoS đối với SARC:**

| # | Cơ chế | Giải thích | Chỉ số phải đo |
|---|---|---|---|
| **D-1** | **Bão hòa kích thước đồ thị** | Một điểm nhiễm sớm "bão hòa" bán kính ảnh hưởng của một session; đồ thị phình to | `p99 latency`, kích thước chỉ mục (byte) |
| **D-2** | **Bão hòa số truy vấn** | Tạo ra nhiều truy vấn mà chỉ mục không chứng nhận được ⇒ mỗi truy vấn rơi về phân tích đắt | `UNKNOWN rate`, tổng chi phí dưới tải cố định |
| **D-3** | **Bão hòa `FRESH`** | Nếu `FRESH` phải quét nhật ký chèn, thì kẻ tấn công chèn nhiều ⇒ mỗi lần chứng nhận phải quét nhiều | Chi phí `FRESH` — **phải được tuyên bố** |

**D-3 là mối đe dọa *thiết kế*.** `FINAL_RESEARCH_FRAMEWORK.md` §11 (sửa B-1) nói: *"If the
predicate requires scanning the insertion log, the `FALSE` branch is not cheap, and the meaning of
the CAR metric changes."* Và `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §6.3 nói: *"nếu `FRESH` đắt, thì việc
'chứng nhận vắng mặt' tốn kém gần bằng việc duyệt — và lợi thế của toàn bộ cách tiếp cận sẽ biến
mất."*

**Đây là lý do `p99` là bắt buộc.** `FINAL_RESEARCH_FRAMEWORK.md` §18 (sửa F-9) mục 5: *"a monitor
with an unbounded tail is a **denial-of-service vector**, and the security reviewer will ask for
it"*.

**Đối chiếu định lượng từ TTP.** TTP đo được: **0,41 ms** mỗi lần ghi ở 10 lần ghi → **1,95 ms** ở 400
lần ghi (2 400/s → 510/s); cạnh tăng **≈ O(n²)**; **106 byte/cạnh**; traversal **4,8 ms** ở 1 k
nút → **49,0 ms** ở 10 k nút. Đây là những con số thật của một hệ thống provenance **thực sự
chạy**, và chúng cho bạn một **đường chân trời thực tế** để so sánh: nếu chỉ mục của bạn có
tổng chi phí lớn hơn hệ thống không có chỉ mục, nó **không dùng được**.

## 4.6. E — Elevation of privilege (rửa nhãn)

**Câu hỏi.** Kẻ tấn công có thể nâng quyền — tức làm cho dữ liệu nhạy cảm **không còn bị coi là
nhạy cảm** — không?

**Cơ chế tấn công — "rửa nhãn" (label laundering).** Kẻ tấn công điều khiển một công cụ hoặc một
bước trung gian, và **gán lại** thuộc tính của dữ liệu đi qua nó: đọc `pii`, ghi lại là `public`.
Kết quả: dữ liệu PII đi qua đồ thị mà không mang nhãn `pii` ⇒ **không đường đi nào thỏa mãn
chính sách** ⇒ chỉ mục trả `FALSE` **đúng theo đồ thị** nhưng **sai về hệ thống**.

**Đây là hệ quả trực tiếp của Mục 4.2.** Rửa nhãn **là** tampering nhãn, chỉ khác ở ý định:
kẻ tấn công hành động để **tăng quyền**, chứ không phải để phá hoại.

**Vì sao điều này khó với mô hình dựa trên nhãn:** nhãn được gán cho **cạnh** (loại phụ thuộc),
không phải cho **đỉnh** (mức độ nhạy cảm). Vì vậy hệ thống **không có khái niệm "nhãn bị hạ cấp"**
— nó chỉ biết cạnh này thuộc loại nào. Đây là **giới hạn cấu trúc** của mô hình, và nó thuộc về
"tương lai" (xem Mục 7, non-claim #4).

**Ba hướng phòng thủ (đề xuất, chưa thuộc phạm vi APEX):**

1. **Ràng buộc nhãn bằng cam kết**: giống cách TTP ràng buộc `content` với `deps` — ràng buộc
   **nhãn** với **nội dung** đã băm. Kẻ tấn công rửa nhãn thì hash không còn khớp.
2. **Gán nhãn ở điểm tiêu thụ, không ở điểm ghi**: nhãn phải được xác định bởi **người đọc**, để
   kẻ tấn công không kiểm soát được nó.
3. **Bảo toàn nhãn tại ranh giới tin cậy**: một lần ghi bởi một thành phần ngoài TCB không được
   gán nhãn `public` mặc định.

**Vị trí của đề tài:** SARC **không** giải quyết rửa nhãn. Nó **phát hiện** được hậu quả của nó
(nếu nhãn bị rửa, chỉ mục vẫn đúng về đồ thị nhưng chính sách không còn khớp với hệ thống —
một **fail-open** mà bạn chỉ nhận ra khi đọc lại chính sách). Đây là một phát hiện quan trọng:
**mô hình dựa trên nhãn không tự bảo vệ được trước rửa nhãn** — và đó là lý do A6 là **tiền đề**,
không phải phòng thủ.

## 4.7. Bảng tổng hợp STRIDE

| Trục | Cơ chế trên đồ thị | Hướng lỗi | SARC chịu được? | Phòng thủ / giới hạn |
|---|---|---|---|---|
| **S** Spoofing | Chèn cạnh giả / bỏ cạnh thật | Bỏ cạnh ⇒ âm giả | **Không** (A7) | Cam kết hash ràng buộc `content`–`deps` (TTPs AL2); dependency-hiding là **open problem** |
| **T** Tampering | Đổi nhãn cạnh | Nhãn sai ⇒ âm giả về hệ thống | **Không** (A6) | Nhãn phải ở trong TCB; bộ gán nhãn phải được kiểm định |
| **R** Repudiation | Ghi đè / xóa bản ghi | Mất khả năng kiểm toán | **Một phần** | Append-only + hash; "tamper-evident, not tamper-resistant" (TTP) |
| **I** Info disclosure | Chính sách lộ; kênh bên độ trễ; cách ly quá rộng | Rò rỉ thông tin về đồ thị / tổ chức | **Một phần** | Hạn chế quyền đọc chính sách; đo over-containment; đo `UNKNOWN rate` |
| **D** Denial of service | Bão hòa đồ thị / số truy vấn / `FRESH` | Monitor quá tải | **Một phần** | `p99`; tuyên bố chi phí `FRESH`; hạn mức cách ly |
| **E** Elevation of privilege | Rửa nhãn (`pii` → `public`) | Chính sách không còn khớp hệ thống | **Không** | Nhãn ở điểm tiêu thụ; ràng buộc nhãn bằng hash (tương lai) |

---

# 5. Phạm vi chính xác của tuyên bố soundness

> **Đây là phần quan trọng nhất của toàn bộ tài liệu.** Nếu chỉ đọc một mục, hãy đọc mục này.

## 5.1. Câu tuyên bố đúng đắn

**Định nghĩa 5.1 (Phạm vi của bảo đảm — scope of the guarantee).** Đề tài SARC/APEX tuyên bố
soundness **tương đối** theo hai điều kiện:

> **Tuyên bố (bản chuẩn, dùng trong bài báo):**
>
> **Tính đúng đắn của chỉ mục (S-1) là tương đối theo tính đầy đủ của các cạnh phụ thuộc đã
> ghi nhận và theo tính đúng đắn của các nhãn đã gán.**
>
> Cụ thể: với mọi truy vấn \(q=(s,t,\mathcal{P})\),
>
> \[
> \text{Sound}(I) \;\iff\; \forall q,\; I(q) = \mathsf{false} \;\Longrightarrow\; \neg\exists \text{ path } s \mathrel{\substack{\xrightarrow{\ \lambda\ }\\ \mathcal{P}}} t
> \]
>
> trong đó \(t\) được hiểu là trên **đồ thị nguồn gốc dữ liệu quan sát được** \(G_t\), và mọi nhãn
> được hiểu là **đúng** theo ngữ nghĩa của chính sách.
>
> **Hệ quả (ba câu bắt buộc xuất hiện trong bài báo):**
>
> 1. Nếu một phụ thuộc thật **không được ghi thành cạnh**, thì chứng nhận `FALSE` của chỉ mục
>    **không** chứng nhận được về hệ thống — chỉ chứng nhận được về đồ thị **quan sát được**.
> 2. Nếu một cạnh được gán **nhãn sai**, thì chứng nhận `FALSE` **không** phản ánh đúng luồng
>    thật — dù nó đúng về đồ thị.
> 3. Vì vậy, tính đúng đắn của chỉ mục là **thuộc tính thành phần** (compositional), không
>    phải thuộc tính toàn cục.

**Vì sao câu này phải đúng và không được "làm mềm".** Nếu bạn viết *"soundness is relative to
the completeness of recorded dependency edges and the correctness of assigned labels"* thì bạn
đang **nói thật**. Nếu bạn viết *"guarantees the absence of any policy-violating flow"* thì bạn
đang **vượt quá bằng chứng** — và `RECOMMENDED_DIRECTION.md` §2 liệt kê chính câu đó là một trong
**ba câu phải xoá hoặc viết lại**.

**Cách viết trong bài báo (bản mẫu, tác giả dùng lại được):**

> *"We state soundness **relative to** two preconditions: (i) the **completeness of the recorded
> dependency edges**, and (ii) the **correctness of the assigned labels**. A `FALSE` answer
> certifies the absence of a policy-satisfying path **in the observed provenance graph**; it does
> not certify absence in the agent's true behaviour. This is the same relativisation that the
> reference implementation of transitive taint propagation [TTP] makes explicit: its containment
> soundness holds only for dependencies re-read through the tracked read path."*

## 5.2. Vì sao quan sát thiếu làm mọi chứng nhận âm trở nên không sound

Hãy lập luận thật chặt, vì đây là lập luận reviewer sẽ kiểm tra.

**Bước 1.** Một chứng nhận `FALSE` nói: *"trong đồ thị mà tôi quan sát được, không tồn tại đường đi
thỏa mãn \(\mathcal{P}\) từ \(s\) tới \(t\)"*.

**Bước 2.** Hãy giả sử thực tế **có** một đường đi thỏa mãn trong hệ thống. Gọi nó là \(\pi^*\),
với tập nhãn \(\Lambda(\pi^*)\).

**Bước 3.** Vì \(\pi^*\) là một luồng dữ liệu thật, nó đi qua các bước thực thi thật. Nhưng nó
**chỉ xuất hiện** trong đồ thị \(G_t\) **nếu** mọi cạnh của nó được ghi. Nếu có **một** cạnh bị
bỏ (dependency-hiding), thì \(\pi^*\) **không xuất hiện** trong \(G_t\).

**Bước 4.** Vì \(\pi^*\) không xuất hiện trong \(G_t\), chỉ mục (chạy đúng) trả `FALSE`. Và
`FALSE` này **đúng theo đồ thị**.

**Bước 5.** Nhưng người vận hành đọc chứng nhận đó là: *"không có luồng vi phạm chính sách"* —
trong khi thực tế **có**. Chứng nhận **sai**.

**Bước 6.** Vậy soundness **không** bị vi phạm *về mặt kỹ thuật* — nó bị vi phạm *về mặt ý nghĩa*.
Và **đây** là điểm nguy hiểm: hệ thống **không báo lỗi**. Nó báo "chứng nhận" — dạng đầu ra mà
người vận hành **buộc phải tin**.

> **Đây là lý do "soundness tương đối" là một tuyên bố *an toàn*, không phải một điều khoa học
> xấu.** Nếu bạn nói soundness là điều kiện tuyệt đối, thì bạn **sai** trong thế giới thực.
> Nếu bạn nói nó là tương đối, thì bạn **đúng** và người đọc biết chính xác họ đang mua gì.

**Đối chiếu với cách làm của các công trình khác:**

| Công trình | Cách xử lý |
|---|---|
| **TTP** (Byrd, 2026) | Nêu rõ trong §4 (P1): *"Soundness rests entirely on the completeness and integrity of the recorded edges: a write that hides a true dependency (omits it from `deps`) can escape B(p). **This is the central adversarial assumption to be discharged**."* — rồi §5.3(a) gọi tên kẻ tấn công và **thừa nhận chưa giải quyết** |
| **NeuroTaint** (arXiv 2604.23374) | Đồ thị DCPG chỉ mô hình hoá **ảnh hưởng tường minh**; ảnh hưởng **gián tiếp** được xử lý bằng **thăm dò phản chứng**, không bằng cạnh |
| **Fides** (arXiv 2505.23643) | IFC hình thức cho agent; tự nói *"dependency complexity does not scale"* |
| **SARC/APEX** (đề tài này) | Tuyên bố soundness **tương đối**; T1–T5 là **ĐỀ XUẤT**; harness kiểm chứng vi sai là đóng góp không phụ thuộc |

## 5.3. Phép đo của TTP: 100 % → 3 % → 100 %

Đây là **bằng chứng định lượng** cho lập luận ở Mục 5.2, và nó đến từ một nguồn mở, đã đọc toàn
văn, có giấy phép CC-BY-4.0.

**Số đo (TTP, bản thực nghiệm, Zenodo `10.5281/zenodo.20793383`):**

| Tỉ lệ dependency chéo phiên được mang **không** đọc lại | 0,00 | 0,25 | 0,50 | 0,75 | 1,00 |
|---|---|---|---|---|---|
| **Recall chéo phiên trung bình** | **100 %** | 83 % | 65 % | 35 % | **3 %** |

**Cơ chế (nguyên văn từ TTP §5):**

> *"The host clears the read scope on session reset, and a write's dependencies come only from the
> current scope's observed reads; capture occurs only on an observed read. Therefore a dependency
> that crosses a session boundary is recovered only if it is **re-read** in the later session. A
> dependency carried across the boundary by other means — carried context, a summary injected into
> the new session, or **an orchestrator passing state** — is **never observed as a read, records no
> edge, and is missed**."*

**Và bản companion (Zenodo `10.5281/zenodo.20838847`, v0.3) đo được cách sửa:**

> *"with the carry channel **OFF**, cross-session edge recall = 33,3 % (3/9); with the
> **instrumented hand-off ON**, recall = **100 % (9/9)**, precision 60 % → 75 %."*

**Cách TTP tự diễn giải (nguyên văn):**

> *"This is a property of **instrumentation coverage**, not a fundamental flaw: **the untracked
> surface shrinks as more carry channels are instrumented as tracked reads.**"*

**Ba điều bạn phải rút ra từ đây:**

1. **Đây là phép đo định lượng cho "soundness tương đối".** Con số 3 % nói: nếu 100 % dependency
   chéo phiên đi qua kênh **không** được theo dõi, recall chéo phiên **3 %**. Nói cách khác:
   **97 % phụ thuộc chéo phiên không được chứng nhận**. Đó là biểu hiện định lượng của Mục 5.2.
2. **Đây không phải bằng chứng chống lại đề tài — đây là bằng chứng ủng hộ.** TTP **không** nói
   chứng nhận vắng mặt là bất khả thi; nó đo **chính xác** ranh giới nơi chứng nhận cần một giả
   định instrumentation được nêu rõ, và đo được cách sửa đưa recall về 100 %.
3. **Đây là bảng "tương lai" cho bài báo của bạn.** Nếu bạn dựng Phase B (instrumentation), bạn
   **phải** báo cáo recall chéo phiên của chính hệ thống bạn — và so sánh với 100 % → 3 % →
   100 % của TTP. Đó là phép so sánh mạnh nhất mà bạn có.

**Điều KHÔNG được làm:** đừng viết *"TTP chứng minh rằng chứng nhận vắng mặt là bất khả thi"*.
Đó là **sai** — và `DECISIVE_PAPERS_REPORT.md` §4.2 (mục E6) ghi rõ đây là một trong **chín lỗi
thư mục** mà audit đã phát hiện và sửa.

## 5.4. Ba cách diễn đạt tuyên bố — và cái nào bị cấm

| # | Cách viết | Đánh giá |
|---|---|---|
| **1** | *"SARC guarantees the absence of any policy-violating flow in AI-agent provenance graphs."* | ❌ **BỊ CẤM.** Sai về ba lý do: (a) vượt quá bằng chứng (T1 chưa chứng minh); (b) bỏ qua quan hệ với đồ thị quan sát được; (c) `RECOMMENDED_DIRECTION.md` §2 liệt kê đây là một trong ba câu phải xoá. |
| **2** | *"SARC is designed to certify the absence of a policy-violating flow, subject to the soundness theorem of §X and the empirical verification of §Y."* | ⚠️ **Cải thiện nhưng vẫn thiếu.** Nói rõ "designed to" và "subject to", nhưng **chưa nói** điều kiện tương đối (quan sát + nhãn). Một reviewer sẽ hỏi tiếp. |
| **3** | *"SARC's `FALSE` answer is a **certificate of absence in the observed provenance graph**, under the preconditions that the recorded dependency edges are complete and the assigned labels are correct. Soundness is therefore **relative to observation**, and the observed gap — quantified by prior work as a drop from 100 % to 3 % cross-session recall when dependencies cross a session boundary without a re-read — is the explicit scope limitation of the guarantee."* | ✅ **ĐÚNG.** Nói đúng phạm vi, nêu điều kiện, định lượng giới hạn bằng số đo có nguồn, và **không** hứa điều gì về hành vi thật của agent. |

**Cách 3 là bản dùng được.** Nhưng nó dài — và trong bài báo, bạn sẽ dùng nó ở **phần đóng góp**
hoặc **định nghĩa**, còn ở phần khác dùng cách ngắn hơn: *"soundness **holds relative to**
the observed dependency relation and the assigned labels"*.

---

# 6. Giả định A1–A7: ai chịu trách nhiệm, hỏng gì, reviewer kiểm tra thế nào

**Nguồn:** `FINAL_RESEARCH_FRAMEWORK.md` §13.

**Quy tắc trình bày.** Mỗi giả định phải có **ba** phần: (i) ai chịu trách nhiệm, (ii) hỏng gì
nếu vi phạm, (iii) reviewer kiểm tra thế nào. Giả định nào **không** có cách kiểm tra thì đó là
**giả định không kiểm chứng được** — và bạn phải nói thẳng.

## 6.1. Bảng chi tiết

| # | Giả định | Trạng thái | Ai chịu trách nhiệm | Hỏng gì nếu vi phạm | Reviewer kiểm tra thế nào |
|---|---|---|---|---|---|
| **A1** | Đồ thị nguồn gốc dữ liệu là **chỉ-chèn** (append-only) | **GIẢ ĐỊNH** — khớp mô hình của PACE | **Tác giả** (mô hình lý thuyết) + **hạ tầng lưu trữ** (thi hành) | Mô hình cập nhật đổi; cần máy insert+delete kiểu DLCR; kỷ luật "đóng băng" tóm tắt mất ý nghĩa | So sánh với cơ chế DLCR; chỉ ra điểm khác biệt; đo hành vi trên chuỗi chèn **có xóa** (nếu bạn thử) |
| **A2** | Chính sách biểu đạt được bằng **tập ràng buộc tập nhãn** (conjunctive hoặc monotone) | **GIẢ ĐỊNH** | **Tác giả** (định nghĩa ngôn ngữ nhãn) | Phạm vi thu hẹp; trường hợp **regular** trở thành **toàn bộ** vấn đề (H2) | Bảng họ nhãn; nêu rõ `Regular` **không** được bao hàm; xem V-1 trong `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` |
| **A3** | Tập khả đạt đủ nhỏ để biểu diễn **antichain** dưới bậc hai | **GIẢ ĐỊNH — đây chính là RQ5** | **Không ai — nó phải được ĐO** | Đóng góp xây dựng **sụp**; chỉ mục thoái lui về chỉ mục đầy đủ ⇒ kill criterion **K4** | **Đo kích thước antichain** trên DAG có nhãn tổng hợp, quét knob #1 (kích thước tích số nhãn). `ALGORITHM_REVIEW.md` §4: *"Measure the antichain size … **before writing T2 or T3**"* |
| **A4** | Nhãn cạnh đến từ **bảng chữ cái hữu hạn, nhỏ** | **GIẢ ĐỊNH** | **Tác giả** + **bộ gán nhãn** (nếu dùng nhãn thực tế) | Lưới tập nhãn phình; cận không gian của H1 có thể không đạt | Nêu \(\sigma = \lvert\mathcal{L}\rvert\) trong **mọi** định lý; báo cáo \(\sigma\) cho mỗi cấu hình thí nghiệm |
| **A5** | Đồ thị thử nghiệm có **tỉ lệ khả đạt thấp** | **GIẢ ĐỊNH** — dựa trên CSUR §5.1 | **Tác giả** (thiết kế thí nghiệm) | Động lực của chứng nhận vắng mặt **yếu đi** (nhưng không biến mất) | Báo cáo **tất cả** metric theo **hàm của** tỉ lệ khả đạt, quét 0,1 % → 50 % |
| **A6** | **Nhãn cạnh được gán soundly** so với ngữ nghĩa chính sách | **GIẢ ĐỊNH — tiền đề cứng** | **Bộ gán nhãn / nhóm triển khai** | Chứng nhận **sound về đồ thị** nhưng **không sound về hệ thống**; tuyên bố bảo mật **trở nên rỗng** trong khi claim đồ thị còn đứng | Kiểm tra độ chính xác gán nhãn trên tập nhỏ có gán tay; nếu dùng nhãn heuristic, **công bố** điều đó |
| **A7** | Đồ thị nguồn gốc dữ liệu **phản ánh đúng** phụ thuộc thật của hệ thống (độ trung thực mô hình, S-2) | **GIẢ ĐỊNH — thực nghiệm, không phải lý thuyết** | **Instrumentation + bài test kiểm thử** | **Giống A6**: claim đồ thị còn đứng, claim bảo mật **mất** | Bài test *"không cạnh giả"*; so sánh với trace quan sát được bằng mắt; đo recall chéo phiên (đối chiếu 100 % → 3 % của TTP) |

## 6.2. Hai giả định gánh trọng — và cách nói về chúng

**A3 là giả định gánh trọng cho claim ĐỒ THỊ.** Nó **chính là** RQ5. `FINAL_RESEARCH_FRAMEWORK.md`
§13 nói: *"A3 is the load-bearing assumption for the **graph** claim and it is exactly RQ5. It must
not be assumed into existence; it must be **measured**."*

**A6 và A7 là giả định gánh trọng cho claim BẢO MẬT.** Chúng **không** là giả định về thuật toán —
chúng là giả định về **instrumentation**. Và chúng là lý do Phase 16 khuyến nghị **tách** đề tài
thành: một bài **đồ thị** (đảm bảo được) và một **khung bảo mật** (điều kiện).

**Cách trình bày trong bài báo.** Đừng viết một danh sách "Assumptions" trơn. Hãy viết:

> *"We distinguish **two** soundness properties. **Index soundness (S-1)** is a theorem *about the
> graph*; it is unaffected by instrumentation. **Model fidelity (S-2)** is an *empirical* property
> of the instrumentation; it cannot be established by our proof, only measured. Our security claim
> is **conditional on S-2**, and we state the exact preconditions (A6, A7) under which it holds."*

## 6.3. Ai kiểm tra giả định nào — bảng "chủ sở hữu"

| Giả định | Có thể kiểm chứng bằng máy? | Người kiểm tra | Kết quả nếu không kiểm chứng được |
|---|---|---|---|
| A1 | Khó (thuộc tính của hệ thống) | Tác giả + reviewer | Ghi rõ là giả định kiến trúc |
| A2 | **Có** (bằng cách kiểm tra ngôn ngữ nhãn chấp nhận) | Reviewer | Thu hẹp claim |
| A3 | **Có — và phải đo** | Tác giả (đo), reviewer (kiểm tra phương pháp) | K4 kích hoạt → nhánh D-C |
| A4 | **Có** (đếm nhãn thực tế) | Tác giả | Nêu \(\sigma\) rõ ràng |
| A5 | **Có** (đo tỉ lệ khả đạt) | Tác giả | Báo cáo theo hàm của tỉ lệ khả đạt |
| A6 | **Có** (đo độ chính xác gán nhãn) | Tác giả + reviewer | **Chỉ được dùng nhãn cấu trúc** (`tool.<category>`) |
| A7 | **Có** (bài test + đối chiếu trace) | Tác giả | Không được tuyên bố claim agent |

---

# 7. Điều KHÔNG thể tuyên bố (non-claims)

**Đây là danh sách "không" — và nó là một phần của đóng góp.** Một bài báo bảo mật mạnh **liệt kê
rõ** những gì nó không bảo vệ. `FINAL_RESEARCH_FRAMEWORK.md` §12.5 đã có sẵn danh sách các mối đe
dọa **ngoài phạm vi** (T-C, T-F, T-G).

**Bảng non-claims đầy đủ — dùng nguyên văn trong bài báo:**

| # | Non-claim | Vì sao | Nguồn |
|---|---|---|---|
| **NC-1** | **Không có bảo vệ nào trước kẻ tấn công giấu phụ thuộc** (dependency-hiding adversary) | Nếu một phụ thuộc thật không được ghi thành cạnh, mọi chứng nhận âm trở nên không sound. TTP gọi tên đây là **open problem** nó *"names but does not solve"* | TTP §5.3(a), P1 caveat |
| **NC-2** | **Không có bảo vệ nào trước trọng số mô hình bị xâm nhập** (compromised model weights) | Ảnh hưởng **gián tiếp** (decision hijacking) không biểu hiện thành cạnh đồ thị | `FINAL_RESEARCH_FRAMEWORK.md` §12.3; NeuroTaint |
| **NC-3** | **Không bảo đảm vắng mặt trong hành vi thật của agent** — chỉ trong **đồ thị quan sát được** | Đây là hệ quả trực tiếp của Mục 5.2 | `FINAL_RESEARCH_FRAMEWORK.md` §12.1 (S-1 vs S-2) |
| **NC-4** | **Không ngăn được các tấn công ở tầng ngữ nghĩa** mà instrumentation không nhìn thấy | Cùng lý do với NC-2; cơ chế bổ sung là thăm dò phản chứng | `FINAL_RESEARCH_FRAMEWORK.md` §12.3 |
| **NC-5** | **Không phải cơ chế thực thi (enforcement)** — nó **không chặn** gì | Monitor là **pháp y (forensic)**, hậu kỳ; IFC cổ điển là **allow/deny** tại một điểm chương trình | `FINAL_RESEARCH_FRAMEWORK.md` §12.4 |
| **NC-6** | **Không bảo vệ trước việc instrumentation bị xâm nhập** | Đây là **giả định tiêu chuẩn của IFC**; nếu instrumentation tin cậy thì mọi thứ khác là hệ quả | `FINAL_RESEARCH_FRAMEWORK.md` §12.5 (T-C) |
| **NC-7** | **Không xử lý nhiều agent đồng thời chia sẻ một kho** (concurrency / interleaved agents) | Đồ thị là **theo từng trace agent**; đây là **giới hạn phạm vi** | `FINAL_RESEARCH_FRAMEWORK.md` §12.5 (T-F) |
| **NC-8** | **Không phải cơ chế ngăn chặn tấn công cấp quyền** (laundering) | Mô hình dựa trên nhãn không có khái niệm "nhãn bị hạ cấp" | Mục 4.6 |
| **NC-9** | **Không bảo đảm vắng mặt với họ chính sách `Regular`** | Họ `Regular` ràng buộc **thứ tự** nhãn; đặc trưng tập nhãn mà chỉ mục dựa vào không biểu diễn được | `FINAL_RESEARCH_FRAMEWORK.md` §9.2, H2 |

**Cách trình bày.** Đừng để danh sách này trông như một phần "xấu". Hãy đặt nó **sớm** (mục
"Scope and limitations" ngay sau phần đóng góp) và dùng nó như **bằng chứng** rằng bạn hiểu
phạm vi. Câu mở đầu gợi ý:

> *"We state our non-claims explicitly, because the value of a *certified* negative is precisely
> that it can be relied upon — and a guarantee whose scope is unclear cannot be relied upon."*

---

# 8. Tuyên bố cơ sở tin cậy và rủi ro còn lại

## 8.1. Tuyên bố cơ sở tin cậy (TCB statement)

**Mẫu tuyên bố (dùng được nguyên văn):**

> **Cơ sở tin cậy (TCB) của SARC/APEX** gồm: (i) instrumentation ghi lại **đầy đủ** các phụ
> thuộc dữ liệu qua các điểm hook đã công bố, bao gồm **kênh bàn giao giữa các phiên**;
> (ii) hàng đợi sự kiện **chỉ-chèn** với cam kết bằng hash ràng buộc nội dung với tập phụ thuộc;
> (iii) bộ gán nhãn cạnh; (iv) chỉ mục APEX cùng điều kiện `FRESH(s,P)`; và (v) chính sách
> \(\mathcal{P}\) và bộ chứng nhận.
>
> **Mọi thành phần ngoài danh sách này đều là rủi ro còn lại.** Nếu bất kỳ thành phần nào trong
> danh sách này bị xâm nhập, tính đúng đắn của chứng nhận vắng mặt **không còn được bảo đảm** —
> và hệ thống sẽ **không báo lỗi**, vì đó là đặc điểm của chứng nhận.

**Câu cuối là quan trọng.** Hãy nhấn: một hệ thống **chứng nhận** hỏng theo cách **im lặng**. Đó
chính là điểm khác biệt so với monitor heuristic — và nó là lý do tài sản AS-5 phải được bảo vệ
đặc biệt cẩn thận.

## 8.2. Bảng rủi ro còn lại (residual risk)

| # | Rủi ro còn lại | Xác suất | Tác động | Dấu hiệu sớm | Giảm thiểu trong phạm vi đề tài | Ngoài phạm vi |
|---|---|---|---|---|---|---|
| **RR-1** | Dependency-hiding (bỏ cạnh thật) | Trung bình | **Nghiêm trọng** — mọi chứng nhận âm mất hiệu lực | Recall chéo phiên giảm khi tăng tỉ lệ mang không đọc lại | Cam kết hash; **định lượng** giới hạn bằng phép đo TTP | Chống được hoàn toàn — là **open problem** |
| **RR-2** | Nhãn sai (heuristic gán nhãn) | Cao nếu dùng heuristic | **Nghiêm trọng** | Độ chính xác gán nhãn thấp trên tập kiểm định | Chỉ dùng nhãn cấu trúc; hoặc gán tay trên tập nhỏ | Nhãn ngữ nghĩa hoàn chỉnh cho `pii`/`credential` |
| **RR-3** | Decision hijacking (ảnh hưởng gián tiếp) | Trung bình | Trung bình | Hành vi agent đổi mà không đổi luồng dữ liệu | **Không** — nêu rõ | Thăm dò phản chứng (NeuroTaint) |
| **RR-4** | Quên cách ly (âm giả trong vận hành) | Trung bình | Cao | Số chứng nhận `FALSE` tăng bất thường so với tỉ lệ vi phạm thực | Đo `UNKNOWN rate`; yêu cầu fallback khi `UNKNOWN` cao | Hạ tầng giám sát độc lập |
| **RR-5** | DoS bằng bão hòa bán kính ảnh hưởng | Trung bình | Trung bình | `p99 latency` vượt ngân sách | Đo `p99`; hạn mức cách ly | Bảo vệ ở tầng hệ thống |
| **RR-6** | Rủi ro bên (side channel) qua độ trễ | Thấp–trung bình | Thấp | — | Báo cáo trục I-2 trong phần giới hạn | Cố địng độ trễ |
| **RR-7** | Instrumentation bị xâm nhập | Thấp (nếu TCB đúng) | **Rất nghiêm trọng** | Hash không khớp | Chỉ-chèn + hash | Xác thực chữ ký (TTPs AL3 — tương lai) |

**Cách dùng bảng này.** Đây là bảng **"chúng tôi biết mình yếu ở đâu"**. Reviewer bảo mật **đánh giá
cao** bài báo nào tự nêu rủi ro còn lại chính xác. Và bảng này là **cầu nối** sang
`16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` — mỗi RR-ở-đây có một R- tương ứng ở đó.

---

# 9. Bài tập (10 bài, kèm đáp án)

**Bài 9.1.** Một đồ thị có một cạnh `u → v` bị gán nhãn `public` nhưng thực tế nó mang dữ liệu PII.
Chỉ mục trả `FALSE` cho truy vấn \((u,v,\{\{\texttt{pii}\}\})\). Chỉ mục có vi phạm soundness
không? Soundness của hệ thống có bị vi phạm không?

<details><summary>Đáp án</summary>

**Chỉ mục không vi phạm soundness (S-1).** Theo định nghĩa, soundness của chỉ mục là: `FALSE`
⇒ không có đường đi thỏa mãn **trong đồ thị**. Trong đồ thị, cạnh `u → v` mang nhãn `public`, nên
tập nhãn của đường đi đó là \(\{\texttt{public}\}\), và \(\{\texttt{public}\}\not\supseteq
\{\texttt{pii}\}\) ⇒ đường đi **không** thỏa mãn ⇒ `FALSE` **đúng**.

**Soundness của hệ thống bị vi phạm.** Vì nhãn sai ⇒ đồ thị **không** mô hình hoá hệ thống thật ⇒
S-2 hỏng. Người vận hành đọc "FALSE, có chứng nhận" và kết luận "không có luồng PII" — trong khi
thực tế **có**. Đây chính là ví dụ mẫu của `FINAL_RESEARCH_FRAMEWORK.md` §12.2.

**Kết luận:** đây là ví dụ rõ nhất về việc **S-1 ≠ S-2**, và về việc tiền đề **A6** phải được
tuyên bố chứ không phải chứng minh được.
</details>

**Bài 9.2.** Kẻ tấn công chèn một cạnh **giả** (không có thật) vào đồ thị. Chỉ mục có vi phạm
soundness không? Nếu câu trả lời là "không", thì hệ quả vận hành là gì?

<details><summary>Đáp án</summary>

**Không vi phạm soundness.** Cạnh giả chỉ làm **tăng** tập đường đi trong đồ thị. Nếu chỉ mục trả
`FALSE`, nghĩa là không có đường đi thỏa mãn **trong đồ thị (có cạnh giả)** — và vì đồ thị có
*thêm* đường đi so với hệ thống thật, nên nếu không có trong đồ thị thì chắc chắn không có trong
hệ thống. Hướng lỗi là **dương giả** — "an toàn".

**Hệ quả vận hành:** dương giả **có thể** gây over-containment (cách ly quá rộng) → DoS. Đây là
cơ chế D-1 và I-3 trong bảng STRIDE. Nhớ số đo của TTP: **~92 % over-containment** trong trường
hợp xấu nhất — *"a single early poison saturates the session's blast radius"*.
</details>

**Bài 9.3.** Vì sao nói "soundness tương đối theo tính đầy đủ của cạnh" là **an toàn**, còn nói
"soundness là tuyệt đối" là **nguy hiểm** — dù cả hai đều có thể bị coi là "quá thận trọng"?

<details><summary>Đáp án</summary>

Vì "quá thận trọng" và "sai" là hai thứ khác nhau.

- Nói **tuyệt đối**: tuyên bố **sai** trong thế giới thực, và sẽ bị bác bỏ. Hệ quả: mất toàn bộ
  uy tín khoa học; và — tệ hơn — nó **khuyến khích** người triển khai tin vào một bảo đảm không
  tồn tại.
- Nói **tương đối**: tuyên bố **đúng** trong thế giới thực, và cho người đọc biết chính xác họ
  đang mua gì. Hệ quả: bài báo vẫn có giá trị; và nó **giảm rủi ro triển khai**.

Hơn nữa: TTP — công trình **cùng miền** — đã đo được 100 % → 3 % → 100 %. Một tuyên bố tuyệt đối
sẽ **mâu thuẫn** với một phép đo đã công bố trong miền đó. Reviewer biết TTP sẽ bắt được.
</details>

**Bài 9.4.** Bảng của TTP đo recall chéo phiên giảm từ 100 % xuống 3 % khi tỉ lệ dependency mang
không đọc lại tăng từ 0 lên 1. Hãy giải thích bằng lập luận Mục 5.2 (5 bước) tại sao con số 3 %
**không** phải là "3 % đường đi bị bỏ sót" mà là "97 % phụ thuộc chéo phiên không được chứng nhận".

<details><summary>Đáp án</summary>

Recall ở đây là **tỉ lệ các descendant thật** mà hệ thống tìm thấy. Khi tỉ lệ dependency mang
không đọc lại = 1, hệ thống **chỉ** thấy những gì được đọc lại — tức recall = 3 %.

Áp dụng lập luận 5 bước:
1. Chứng nhận nói: "trong đồ thị **quan sát được**, không có đường đi thỏa mãn".
2. Thực tế **có** đường đi thỏa mãn (vì dependency thật đã đi qua).
3. Nhưng nó **không xuất hiện** trong đồ thị, vì cạnh của nó không được ghi (không có lần đọc
   được observe).
4. Chỉ mục (chạy đúng) trả `FALSE`.
5. Người vận hành đọc nó là "không có luồng vi phạm" — **sai**.

Bước 5 là nơi "97 % không được chứng nhận" trở thành hệ quả: 3 % recall ⇒ 97 % phụ thuộc chéo
phiên không được chứng nhận, và mỗi cái trong số đó là một cơ hội chứng nhận sai.

Đây chính là lý do non-claim **NC-1** và **NC-3** phải có trong bài báo.
</details>

**Bài 9.5.** Nêu một ví dụ cụ thể của **rửa nhãn** (elevation of privilege) mà không cần can thiệp
vào instrumentation.

<details><summary>Đáp án</summary>

Kịch bản: agent đọc dữ liệu PII từ một cơ sở dữ liệu, rồi đưa qua một **công cụ trung gian**
mà kẻ tấn công kiểm soát (ví dụ một API chuyển đổi định dạng của bên thứ ba). Công cụ đó ghi
lại kết quả với nhãn là "dữ liệu đã chuẩn hoá, không còn là PII" ⇒ nhãn `public`.

Kết quả: đường đi `db → công cụ → sink` mang tập nhãn \(\{\texttt{public}, \dots\}\), **không**
chứa `pii` ⇒ không thỏa mãn chính sách \(\{\{\texttt{pii}\}\}\) ⇒ chỉ mục trả `FALSE`.

Chỉ mục **đúng** theo đồ thị. Hệ thống **sai**. Đây là **NC-8**.

Lưu ý: điều này cho thấy vì sao mô hình gán nhãn **ở cạnh theo loại phụ thuộc** (không phải
ở đỉnh theo mức độ nhạy cảm) là giới hạn cấu trúc: nó không có cách biết "nhãn bị hạ cấp".
</details>

**Bài 9.6.** Vì sao đề tài **không** đưa "hành vi trung thực-nhưng-sai" (honest-but-wrong) của agent
vào mô hình đe dọa?

<details><summary>Đáp án</summary>

Vì đó **không phải** kẻ tấn công. Agent làm đúng nhiệm vụ được giao thì không có ý đồ tấn công, và
không có mô hình năng lực nào cần mô tả.

`FINAL_RESEARCH_FRAMEWORK.md` §12.5 nói rõ: *"Removed from the threat model: 'honest-but-wrong'
agent behaviour. That is not an adversary; it is a **false-positive** concern and belongs in the
evaluation's error analysis, not the threat model."*

Đưa nhầm nó vào sẽ **làm loãng** mô hình đe dọa: reviewer sẽ hỏi "kẻ tấn công này dùng được lợi
gì?" và bạn **không có câu trả lời**. Nó thuộc về **phân tích lỗi** (độ chính xác, tỉ lệ dương
giả) trong phần đánh giá.
</details>

**Bài 9.7.** Hãy viết đoạn "Scope of the guarantee" (5–7 câu) cho bài báo, dùng **đúng** bốn
thuật ngữ bắt buộc: *relative to*, *observed provenance graph*, *recorded dependency edges*,
*assigned labels*. Không được dùng "guarantees" và không được dùng "the absence of any
policy-violating flow".

<details><summary>Đáp án</summary>

Một bản mẫu (hãy viết của riêng bạn — điểm của bài tập là **bạn** phải viết được):

> *"We state soundness **relative to** two preconditions. First, the **recorded dependency edges**
> must be complete with respect to the data dependencies that actually occur: a `FALSE` answer
> certifies the absence of a policy-satisfying path **in the observed provenance graph**, not in
> the agent's true behaviour. Second, the **assigned labels** must correctly reflect the semantics
> the policy is written against. Under these two preconditions, index soundness composes with
> model fidelity to yield the monitor's guarantee; we keep the two properties separate
> throughout, and we quantify the first precondition's failure mode using published
> cross-session recall measurements."*

**Chấm điểm:** (i) có "relative to" ✓; (ii) có "observed provenance graph" ✓; (iii) có "recorded
dependency edges" ✓; (iv) có "assigned labels" ✓; (v) **không** có "guarantees" ✓; (vi) **không**
có "the absence of any policy-violating flow" ✓; (vii) có nói rõ đây là **giới hạn phạm vi**, không
phải hạn chế ✓.
</details>

**Bài 9.8.** Vì sao TTP nói *"tamper-evident, not tamper-resistant"* — và điều này có ý nghĩa gì đối
với tuyên bố "chống repudiation" của SARC?

<details><summary>Đáp án</summary>

"Tamper-evident" = phát hiện được rằng đã có sửa đổi (qua hash/commitment không khớp).
"Tamper-resistant" = **ngăn được** sửa đổi xảy ra.

Cam kết bằng hash **không** ngăn được kẻ tấn công có quyền ghi — họ có thể ghi lại nội dung đã
đổi và tính lại hash. Nó chỉ phát hiện được **sau** khi việc đổi đã xảy ra (nếu có một bên độc lập
giữ hash cũ).

**Ý nghĩa đối với SARC:** SARC **không** tuyên bố chống repudiation như một tính năng của chỉ
mục. Nó **kế thừa** mô hình append-only của TTP và giới hạn claim ở mức "bản ghi là chỉ-chèn
và có cam kết phát hiện được sửa đổi". Đây là **NC-6** và trục **R** trong bảng STRIDE — đánh
dấu "Một phần" chứ không phải "Có".
</details>

**Bài 9.9.** Một reviewer nói: *"Các bạn nói soundness tương đối, nghĩa là các bạn không bảo vệ được
gì. Vậy bài báo này có giá trị gì?"* Hãy viết phản hồi (5–8 câu).

<details><summary>Đáp án</summary>

Một bản mẫu:

> *"We agree that the guarantee is conditional, and we state it that way because a conditional
> guarantee is checkable while an unconditional one would be false. The contribution is not that we
> certify absence in the agent's true behaviour — no graph-based method can, and prior work
> quantifies exactly why: transitive taint propagation measures cross-session recall falling from
> 100 % to 3 % when dependencies cross a session boundary without a re-read, and shows that
> instrumenting the carry channel restores it to 100 %. Our contribution is (i) a three-valued
> semantics that distinguishes a *certified* negative from an *unproven* one, (ii) an index that
> certifies negatives over an incomplete structure — where existing label-constrained indexes
> (DLCR, RLC, Chen & Singh) are complete and pay quadratic space, and existing partial indexes
> (GRAIL, Landmark) cannot certify a negative at all, and (iii) a differential certification
> harness that turns soundness from a proof obligation into a testable property. The conditionality
> is stated, quantified, and located; it is not a hedge."*

**Bài học:** trả lời bằng **cụ thể** (số đo 100 % → 3 % → 100 %, tên các baseline và trục của
chúng), và **thừa nhận** trước rồi mới nói "nhưng". Đừng tranh cãi.
</details>

**Bài 9.10.** Đề tài dùng đồ thị **tổng hợp** (không có instrumentation thật). Hãy liệt kê các
non-claim nào trong bảng Mục 7 **bắt buộc** phải nêu thêm, và vì sao.

<details><summary>Đáp án</summary>

Trên đồ thị tổng hợp, **S-2 chưa bao giờ** được đo (không có hệ thống thật để so), nên:

1. **NC-3** phải được nâng lên thành giới hạn nổi bật: không có claim nào về hành vi thật của
   agent.
2. Phải nói rõ **không có** phép đo nào của A7; và **chỉ số fidelity** (`08_PHUONG_AN_DU_LIEU.md`
   §8) **không tính được** nếu Phase B trượt — vì không có đồ thị agent thật để so.
3. Nếu kết luận âm trên RQ5 xuất hiện, phải kèm điều kiện: *"trên đồ thị tổng hợp có mô phỏng
   hình dạng agent và tương quan nhãn"* — nếu không thì kết luận đó **không có thông tin**
   (`FINAL_RESEARCH_FRAMEWORK.md` §18 nói nguyên văn).

Ngoài ra, nên thêm một non-claim riêng: **"đồ thị tổng hợp là chất nền đánh giá, không phải bằng
chứng về hệ thống thật"** — và nêu rõ đây là **đe dọa tới tính hiệu lực** (threat to validity),
không phải ghi chú chân trang.
</details>

---

# 10. Vấn đề cần tác giả quyết định

Tài liệu này **không** đổi hướng nghiên cứu và **không** tự quyết bất cứ điều gì thuộc 🔴
(quyết định) trong `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`. Các điểm dưới đây là nơi tôi ghi lại
để **tác giả** quyết định.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **V-10** | **Có trích dẫn STRIDE không, và trích dẫn gì?** | Tôi dùng STRIDE như khung phân loại nhưng **không có nguồn đã xác minh** trong danh mục của dự án. Trích dẫn một nguồn chưa xác minh là vi phạm N1. | (a) Dùng STRIDE **không kèm trích dẫn**, ghi rõ trong bài báo rằng đây là khung phân loại của tác giả; (b) Tự tra cứu và xác minh một nguồn chuẩn (ví dụ Microsoft STRIDE whitepaper) rồi trích dẫn; (c) Không dùng STRIDE, thay bằng bốn trục tự định nghĩa gắn với tài sản AS-1…AS-7. **Khuyến nghị:** (b) nếu có thời gian; nếu không thì (a) với ghi chú trung thực. |
| **V-11** | **Mức độ chi tiết của bảng STRIDE trong bài báo** | Bảng đầy đủ 6 trục × cơ chế × hướng lỗi có thể chiếm nhiều trang và làm loãng phần đóng góp. | (a) Đưa **toàn bộ** vào phụ lục, tóm tắt 3 trục quan trọng nhất trong thân bài; (b) Đưa toàn bộ vào thân bài; (c) Chỉ giữ các trục có phòng thủ (S, T) và các trục ngoài phạm vi (C) trong thân bài. **Khuyến nghị:** (a). |
| **V-12** | **Có đưa trục Information disclosure vào bài báo không?** | Đây là trục mà SARC ít nói tới, nhưng nó **có thật** (rủi ro bên qua độ trễ, chính sách lộ cấu trúc tin nhận). Bỏ qua có thể bị reviewer hỏi. | (a) Đưa vào với hai hàng rò rỉ cụ thể và nói rõ đây là **giới hạn**; (b) Đưa vào nhưng chỉ nêu tên; (c) Không đưa, và chấp nhận câu hỏi ở rebuttal. **Khuyến nghị:** (a) — nói ra giới hạn của chính mình là thế mạnh. |
| **V-13** | **Sửa `SUCCESS_CRITERIA.md` P8 trong repo hay không, và khi nào?** | F-05 đã xác minh là tiêu chí không thể chứng minh được. `FINAL_RESEARCH_FRAMEWORK.md` §20 nói nó "phải được thay bằng điều kiện hòa vốn", nhưng tệp gốc **chưa** được sửa. | (a) Sửa **ngay** trong Tuần 1 và commit kèm lý do (khuyến nghị — rẻ và loại bỏ một rủi ro lớn); (b) Sửa khi viết phần đánh giá; (c) Không sửa, chỉ ghi trong bài báo. **Khuyến nghị:** (a). Việc này thuộc tác giả vì nó đụng tới tệp audit đã commit. |
| **V-14** | **Bao nhiêu non-claim đưa vào thân bài?** | 9 non-claim rất nhiều; một số trùng nhau (NC-3 và NC-4 gần nhau; NC-1 và NC-7 liên quan). | (a) Đưa cả 9 vào một bảng gọn trong "Scope and limitations"; (b) Gộp thành 5–6 theo nhóm (đồ thị / nhãn / hệ thống / phạm vi); (c) Chỉ giữ các non-claim **có số đo** (NC-1, NC-2, NC-3, NC-8). **Khuyến nghị:** (a) — bảng dễ đọc và reviewer đánh giá cao sự minh bạch. |

---

# Nguồn tham khảo

Tất cả các tệp dưới đây nằm trong kho `D:\NCKH\AI_SECURITY_RESEARCH_2027\`. Đường dẫn tương đối
tính từ thư mục gốc của kho.

| # | Đường dẫn tương đối | Cái gì lấy từ đó |
|---|---|---|
| 1 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` | §12.1 (S-1/S-2); §12.2 (tiền đề gán nhãn, A6); §12.3 (phạm vi luồng dữ liệu tường minh, NeuroTaint, decision hijacking); §12.4 (không phải cơ chế thực thi); §12.5 (bảng mối đe dọa T-A…T-G; loại bỏ honest-but-wrong); §12.6 (đối xứng lỗi); §13 (giả định A1–A7); §18 (sửa F-7/F-9: chỉ số chính, p99, thứ tự chèn đối địch); §23 (bảng rủi ro); §3 (tỉ lệ khả đạt thấp — CSUR §5.1) |
| 2 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` | Quyết định CONDITIONAL GO; K1–K5 với hạn chót; bằng chứng E1–E5; phản bằng chứng C1–C7 (C3 về TTP, C6 về F-05) |
| 3 | `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` | §3.3–3.5 (TTP: P1 caveat "soundness rests entirely on the completeness and integrity of the recorded edges"; §5.3(a) dependency-hiding là open problem; bảng recall 100 %→3 %; companion đo fix 100 %; precision 38,7 %→21,5 %→17,6 %; ~92 % over-containment; đường viền hiệu năng 0,41 ms→1,95 ms, ~106 byte/cạnh, traversal 4,8 ms→49,0 ms; "tamper-evident, not tamper-resistant"); §4.2 (chín lỗi thư mục, đặc biệt E6 về cách đọc sai TTP); §4.6 (kết luận: không bài nào bác bỏ; TTP củng cố) |
| 4 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` | §3 (trajectory ≠ provenance — cơ sở của NC-3); §6 Route 1/2 và trạng thái COMMITTED/OPTIONAL; §8 phán quyết khả thi |
| 5 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_CATALOG.csv` | Trạng thái truy cập và `structure_verified` của 20 ứng viên |
| 6 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_REQUIREMENT_MATRIX.csv` | Ma trận R1–R7 × 20 ứng viên; bằng chứng cụ thể cho TaintBench (400 kịch bản, 20 framework, DCPG) |
| 7 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` | §2 (bốn tính từ; **ba câu phải xoá** — dùng cho Mục 5.4); §6 (rủi ro dữ liệu, khuyến nghị (c)=(a)+(b)); §7 (chọn venue) |
| 8 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md` | Alt-1a…Alt-5b; bảng quyết định theo kill criterion; "cross-cutting: what survives every failure" |
| 9 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RESEARCH_SCORING.csv` | Điểm 12 hướng; cột `exclusion_risk_flag` (rủi ro dữ liệu GAP-05, phụ thuộc TTP, prototype vi phạm soundness) |
| 10 | `11_RESEARCH_FOUNDATION_AUDIT/00_REPOSITORY_AUDIT/REPOSITORY_AUDIT.md` | Finding C (F-01/F-02/F-03 là lỗi thuật toán **và** lỗi bảo mật); bảng tình trạng 5 thư mục; danh sách phá huỷ tệp |
| 11 | `11_RESEARCH_FOUNDATION_AUDIT/00_REPOSITORY_AUDIT/CONTRADICTION_REPORT.md` | Xung đột tải trọng giữa bất biến I4 (bất biến "soundness được bảo toàn") và phản chứng CE-1..CE-3; về F-05/P8 ("thất bại thí nghiệm đảm bảo") |
| 12 | `11_RESEARCH_FOUNDATION_AUDIT/00_REPOSITORY_AUDIT/MISSING_INFORMATION.md` | M-B1 (cần harness vi sai), M-B2 (version/epoch gating), M-B3 (quyết định gộp lớp: chưa quyết), M-B6 (phân phối kích thước nhóm cho break-even) |
| 13 | `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` | §5 (baseline còn thiếu bounded-hop); §6 (harness như một **phát hiện** về lớp lỗi; đề xuất mục "Phân tích đối kháng với thiết kế của chính chúng ta") |
| 14 | `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` (qua `RESEARCH_GAP_DATABASE.csv`) | GAP-04 (khung bảo mật), GAP-05 (khoảng trống dữ liệu), GAP-06 (chỉ số), GAP-07 (harness), GAP-08 (độ phức tạp), GAP-09 (ngữ nghĩa ba giá trị) |
| 15 | `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` | Ký hiệu; Mục 9 (F-01/F-02/F-03 và các ví dụ minh họa); Mục 7.4 (vì sao (c) làm yếu bảo đảm là không chấp nhận được — liên quan Mục 5) |
| 16 | `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` | §5.2 (các hook H1–H6, hook H6 bắt buộc nếu nói về cross-session; bảng đạo đức/consent; định dạng JSONL); §8 (ch� số fidelity F1–F4) |
| 17 | `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` | §6.2 (chỉ số chính là tổng chi phí dưới tải cố định); §6.3 (các chiều báo cáo bắt buộc, gồm thứ tự chèn đối địch); §7 (giao thức báo cáo baseline); §9.3 (harness kiểm chứng vi sai, ba điều kiện then chốt) |
| 18 | `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` | Nguyên tắc N1–N4; bảng "AI được phép / AI không được phép"; §1.4 (bốn lỗi AI hay mắc phạm); §10 (quy tắc trích dẫn, nhật ký cite_log) |
| 19 | `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` | CE-1 (F-01), CE-2 (F-02), CE-3 (F-03) — trạng thái "đã truy vết bằng tay, chưa chạy máy"; §10.2 (ba điều kiện then chốt của harness); §11 (đề xuất mục đối kháng) |

## Trích dẫn bên ngoài

| Mã | Tài liệu | DOI / định danh | Tình trạng |
|---|---|---|---|
| **[TTP26a]** | Andre Byrd (tác giả đơn). *Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field.* Zenodo preprint, 2026. | `10.5281/zenodo.20786402`; SSRN `10.2139/ssrn.6973658` | ĐÃ XÁC MINH — **FULL_TEXT_READ** |
| **[TTP26b]** | Andre Byrd. *Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation — Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation.* Zenodo preprint, 2026. | `10.5281/zenodo.20793383` | ĐÃ XÁC MINH — **FULL_TEXT_READ**; nguồn của số đo 100 %→3 %, ~92 % over-containment, đường viền hiệu năng |
| **[TTP26c]** | Andre Byrd. *Transitive Taint Propagation for Shared Agent State: Measured Generalization Across Models and Topologies — An Empirical Companion (v0.3).* Zenodo preprint, 2026. | `10.5281/zenodo.20838847` | ĐÃ XÁC MINH — **FULL_TEXT_READ**; nguồn của phép đo fix 100 % (9/9) |
| **[TODS21]** | Yangjun Chen, Gagandeep Singh. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. | `10.1145/3451159` | **ABSTRACT_ONLY** — bị trả phí |
| **[RLC23]** | Chao Zhang, Angela Bonifati, Hugo Kapp, Vlad Ioan Haprian, Jean-Pierre Lozi. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. | `10.1109/icde55515.2023.00013`, arXiv `2203.08606` | ĐÃ XÁC MINH — **FULL_TEXT_READ**; dùng để nói "chỉ mục đầy đủ, không chứng nhận âm" |
| **[IFCA23]** | Yue Pang, Lei Zou, Liu. *IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs.* ICDE 2023, pp. 2220–2234. | `10.1109/icde55515.2023.00172` | **METADATA_ONLY** — tuyên bố "O(1)" là **CHƯA XÁC MINH** |
| **[DLCR22]** | Chen, X.; Peng, Y.; Wang, S.; Yu, J. X. *DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs.* PVLDB 15(8):1645–1657, 2022. | `10.14778/3529337.3529348` | ĐÃ XÁC MINH — đọc ở Tuần 1 |
| **[SEA25]** | Bulteau, L.; David, P.-Y.; Horn, F.; Tran-Girard, E. *Incremental Reachability Index.* SEA 2025, LIPIcs vol. 338, pp. 9:1–9:16. | `10.4230/LIPIcs.SEA.2025.9` | ĐÃ XÁC MINH — đọc ở Tuần 2 |
| **[LM17]** | Valstar, L. D. J.; Fletcher, G. H. L.; Yoshida, Y. *Landmark Indexing for Evaluation of Label-Constrained Reachability Queries.* SIGMOD 2017:345–358. | `10.1145/3035918.3035955` | ĐÃ XÁC MINH — đọc ở Tuần 2 |
| **[GRAIL10]** | Yıldırım, H.; Chaoji, V.; Zaki, M. J. *GRAIL: Scalable Reachability Index for Large Graphs.* PVLDB 3(1–2):276–284, 2010. | `10.14778/1920841.1920879` | ĐÃ XÁC MINH — tham chiếu (hướng âm giả — không chứng nhận được) |
| **[CSUR25]** | Zhang, C.; Bonifati, A.; Özsu, M. T. *Indexing Techniques for Graph Reachability Queries.* ACM Computing Surveys 58(6), Art. 156, 2025. | `10.1145/3776737` | ĐÃ XÁC MINH — nguồn tuyên bố "Designing partial indexes without false negatives for dynamic graphs remains an open challenge" |

### Ghi chú về các mục chưa xác minh

| Mục | Tình trạng | Cách đối chiếu |
|---|---|---|
| Nguồn chuẩn cho khung **STRIDE** | **CHƯA XÁC MINH** — không có nguồn STRIDE nào trong danh mục đã xác minh của dự án | Tự tra cứu và xác minh (xem V-10). Đến lúc đó, **không** trích dẫn nguồn cho STRIDE. |
| **NeuroTaint** (arXiv 2604.23374) — trạng thái đọc | **ABSTRACT_ONLY** trong `GAP_EVIDENCE_MATRIX.csv` (dù `DATASET_REQUIREMENT_MATRIX.csv` ghi "NeuroTaint full text read 2026-12-04") | Hai tệp audit **mâu thuẫn nhau** về trạng thái đọc. Tác giả phải đối chiếu `DATASET_REQUIREMENT_MATRIX.csv` (evidence note) với `GAP_EVIDENCE_MATRIX.csv` (status) và ghi lại trạng thái đúng vào `NOTES/cite_log.md`. Xem V-11. |
| **Fides** (arXiv 2505.23643) | **ABSTRACT_ONLY** | Trích dẫn nguyên văn "dependency complexity does not scale" được `FINAL_RESEARCH_FRAMEWORK.md` §12.4 ghi là trích dẫn từ Fides — tác giả nên đọc bản đầy đủ trước khi dùng làm trích dẫn chính. |
| **PACE** (arXiv 2610.01349) | **CHƯA XÁC MINH** | `FINAL_RESEARCH_FRAMEWORK.md` §13 nói A1 "khớp mô hình của PACE"; kho có bản toàn văn `_tools/papers/PACE_2610.01349.md` nhưng việc PACE có phát hành đồ thị chưa xác minh. |
| Số liệu cụ thể của **DAGGER (2013)** và **DBL (2021)** | **CHƯA XÁC MINH** | Không dùng trong tài liệu này. Tra `MASTER_LITERATURE_DATABASE.csv` trước khi trích dẫn. |
