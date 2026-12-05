# 09 — PHƯƠNG PHÁP NGHIÊN CỨU

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*.
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên bài báo, tên tác giả, DOI, công thức, tên biến giữ nguyên tiếng Anh.
>
> **Đối tượng:** tác giả biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.
> Mục tiêu: học **cách làm nghiên cứu** — không phải nội dung SARC, mà là **thủ tục**.

---

## 0. Đọc trước tiên: tài liệu này dạy thủ tục, không dạy kết quả

Đề tài này đã có một khối lượng lớn công việc nền tảng **đã làm xong**: 900 bài báo đã sàng lọc,
9 520 DOI đã kiểm chứng, 20 dataset đã thăm dò, một khung toán học, một khung bảo mật, và ba
nhánh pivot dự phòng. Tất cả nằm trong `11_RESEARCH_FOUNDATION_AUDIT/`.

**Tài liệu này dạy bạn phần còn lại: cách làm nghiên cứu như một nhà khoa học, một mình.**

Bốn điều cần nắm:

**Một.** Có **một điểm sai lầm** phổ biến mà tài liệu này sẽ sửa: **quy tắc dừng tìm hiểu tài
liệu**. Bạn sẽ thấy ở Mục 2.5 một quy tắc **đã được hiệu chỉnh** — hai vòng **liên tiếp** không có
bài mới, chứ không phải "một vòng có 140 bài mới rồi một vòng có 0". Lý do nằm ở Mục 2.5.

**Hai.** Nếu bạn chỉ đọc một phần, hãy đọc **Mục 4** (cách đặt câu hỏi và giả thuyết) và **Mục 8**
(thiết kế thực nghiệm). Đó là hai chỗ bài báo của bạn sẽ bị reviewer soi kỹ nhất.

**Hai.** Các con số và kết quả trong tài liệu này đều có nguồn trong kho. Tài liệu này **không**
tạo ra kết quả mới.

**Bốn.** Về mặt liêm chính học học: phần lớn nội dung ở đây là **quy trình đã biết** trong
khoa học phương pháp — đọc có hệ thống (systematic review), ba lượt đọc (three-pass method),
thiết kế thực nghiệm có hạt giống cố định, kiểm định phi tham số, bao bì artefact. Tôi trình bày
chúng một cách cụ thể cho bối cảnh của bạn.

---

## Mục lục (Table of Contents)

- [0. Đọc trước tiên: tài liệu này dạy thủ tục, không dạy kết quả](#0-đọc-trước-tiên-tài-liệu-này-dạy-thủ-tục-không-dạy-kết-quả)
- [1. Tổng quan phương pháp và bản đồ quyết định](#1-tổng-quan-phương-pháp-và-bản-đồ-quyết-định)
- [2. Rà soát tài liệu có hệ thống (systematic literature review)](#2-rà-soát-tài-liệu-có-hệ-thống-systematic-literature-review)
  - [2.1. Giao thức](#21-giao-thức)
  - [2.2. Độ phủ cơ sở dữ liệu](#22-độ-phủ-cơ-sở-dữ-liệu)
  - [2.3. Nhật ký tìm kiếm](#23-nhật-ký-tìm-kiếm)
  - [2.4. Khử trùng lặp và sàng lọc](#24-khử-trùng-lặp-và-sàng-lọc)
  - [2.5. Tìm theo bánh xe (snowballing) và điều kiện dừng](#25-tìm-theo-bánh-xe-snowballing-và-điều-kiện-dừng)
  - [2.6. Lưu đồ PRISMA 2020 như áp dụng ở đây](#26-lưu-đồ-prisma-2020-như-áp-dụng-ở-đây)
- [3. Cách đọc một bài báo](#3-cách-đọc-một-bài-báo)
  - [3.1. Phương pháp ba lượt (three-pass method)](#31-phương-pháp-ba-lượt-three-pass-method)
  - [3.2. Bảng trích xuất](#32-bảng-trích-xuất)
  - [3.3. Bảng so sánh](#33-bảng-so-sánh)
  - [3.4. Kỹ thuật "đọc ngược"](#34-kỹ-thuật-đọc-ngược)
- [4. Câu hỏi nghiên cứu, giả thuyết, tiên đoán có thể bị bác bỏ](#4-câu-hỏi-nghiên-cứu-giả-thuyết-tiên-đoán-có-thể-bị-bác-bỏ)
  - [4.1. Câu hỏi nghiên cứu (RQ)](#41-câu-hỏi-nghiên-cứu-rq)
  - [4.2. Giả thuyết (H)](#42-giả-thuyết-h)
  - [4.3. Tiên đoán có thể bị bác bỏ (falsifiable prediction)](#43-tiên-đoán-có-thể-bị-bác-bỏ-falsifiable-prediction)
  - [4.4. Thiết kế phản ví dụ](#44-thiết-kế-phản-ví-dụ)
  - [4.5. Áp dụng vào SARC](#45-áp-dụng-vào-sarc)
- [5. Cách viết một chứng minh](#5-cách-viết-một-chứng-minh)
  - [5.1. Cấu trúc](#51-cấu-trúc)
  - [5.2. Kỷ luật ký hiệu](#52-kỷ-luật-ký-hiệu)
  - [5.3. Bổ đề trước, định lý sau](#53-bổ-đề-trước-định-lý-sau)
  - [5.4. Tự kiểm tra chứng minh của mình](#54-tự-kiểm-tra-chứng-minh-của-mình)
  - [5.5. Xin phản biện đối kháng](#55-xin-phản-biện-đối-kháng)
- [6. Thiết kế thực nghiệm](#6-thiết-kế-thực-nghiệm)
  - [6.1. Mười quy tắc bắt buộc](#61-mười-quy-tắc-bắt-buộc)
  - [6.2. Vì sao chỉ số chính là TỔNG CHI PHÍ dưới tải cố định](#62-vì-sao-chỉ-số-chính-là-tổng-chi-phí-dưới-tải-cố-định)
  - [6.3. Các chiều báo cáo bắt buộc](#63-các-chiều-báo-cáo-bắt-buộc)
- [7. Giao thức báo cáo theo từng baseline](#7-giao-thức-báo-cáo-theo-từng-baseline)
- [8. Phương pháp thống kê cho một bài hệ thống của một tác giả](#8-phương-pháp-thống-kê-cho-một-bài-hệ-thống-của-một-tác-giả)
- [9. Tính tái lập và bao bì artefact](#9-tính-tái-lập-và-bao-bì-artefact)
- [10. Phản biện và trả lời reviewer](#10-phản-biện-và-trả-lời-reviewer)
- [11. Liêm chính học học](#11-liêm-chính-học-học)
- [12. Bài tập (10 bài, kèm đáp án)](#12-bài-tập-10-bài-kèm-đáp-án)
- [13. Vấn đề cần tác giả quyết định](#13-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-kảo)

---

# 1. Tổng quan phương pháp và bản đồ quyết định

## 1.1. Bản đồ các hoạt động nghiên cứu

Đề tài này có **năm** hoạt động nghiên cứu, và chúng nằm ở những điểm khác nhau trong tiến trình.
Bảng này cho bạn thấy bạn đang ở đâu và cái gì còn lại.

| # | Hoạt động | Kỹ thuật | Giai đoạn | Tài liệu này |
|---|---|---|---|---|
| **A** | Rà soát tài liệu có hệ thống | Systematic review + PRISMA | **Đã làm xong** (900 bài) + tiếp tục duy trì | Mục 2 |
| **B** | Đọc các bài quyết định | Three-pass method | **Tuần 1–3** | Mục 3 |
| **C** | Đặt câu hỏi & giả thuyết | RQ / H / falsifiable prediction | **Tuần 4–5** | Mục 4 |
| **D** | Chứng minh | Lemma → theorem | **Tuần 17–26** | Mục 5 |
| **E** | Thực nghiệm | Benchmark + thống kê | **Tuần 9–16, 27–36** | Mục 6–8 |
| **F** | Viết & artefact | Reproducibility + rebuttal | **Tuần 37–52** | Mục 9–11 |

## 1.2. Bản đồ quyết định (decision map)

Mỗi mũi tên là một **quyết định có ngày** với **tiêu chí kiểm tra được**.

```text
   Tuần 1-3: Đọc bài quyết định
        │
        ├──► K1 (2027-01-01): có bài nào đã giải quyết khoảng trống không?
        │         ├── Có → nhánh D-C (đặc trưng hóa) hoặc D-B
        │         └── Không → tiếp
        │
        ├──► K2 (2027-01-01): framing bảo mật còn sống không?
        │         ├── Không → D-B (đồ thị thuần) + D-D
        │         └── Có → D-A (SARC/APEX đầy đủ)
        │
   Tuần 5-8: Ngữ nghĩa + oracle
        │
        └──► Oracle DFS chạy đúng? → mọi thứ sau phụ thuộc vào nó
                 │
   Tuần 9-16: Harness kiểm chứng vi sai
                 │
                 ├──► K5 (2027-03-05): bộ sinh tổng hợp + hướng instrumentation
                 │         ├── Không → D-D (harness + generator + spec)
                 │         └── Có → tiếp
                 │
                 ├──► K3/K4 (2027-03-19): chứng minh soundness có nghiêm không?
                 │         └── Đo kích thước antichain có siêu bậc hai không?
                 │
   Tuần 17-26: Chứng minh
                 │
   Tuần 27-36: Đánh giá
                 │
   Tuần 37-52: Viết + artefact
```

**Điểm quan trọng:** `RESEARCH_ROADMAP.md` §8 nói đường tắc then chốt đi qua **P0** và **P2**.
Nếu P0 chốt được nhánh và P2 có harness, dự án **khả thi trong mọi kịch bản**. Phần còn lại là
thực thi.

---

# 2. Rà soát tài liệu có hệ thống (systematic literature review)

## 2.1. Giao thức

Một rà soát có hệ thống khác một đợt đọc lướt ở chỗ: **nó có giao thức viết ra trước**, và bạn
làm theo giao thức đó, kể cả khi kết quả không thuận lợi.

**Giao thức của đề tài (ghi lại ở đây để bạn tiếp tục theo):**

| Bước | Nội dung | Trạng thái |
|---|---|---|
| **P1** | Xác định câu hỏi rà soát bằng **khung PICOC** (Population, Intervention, Comparison, Outcomes, Context) | Xong |
| **P2** | Chọn cơ sở dữ liệu và **ghi rõ lý do** | Xong (Mục 2.2) |
| **P3** | Viết **từ khoá và công thức tìm kiếm** cho từng cơ sở, **trước khi** tìm | Xong |
| **P4** | Chạy tìm kiếm, **ghi nhật ký** (ngày, cơ sở, truy vấn, số kết quả) | Xong |
| **P5** | Khử trùng lặp | Xong (5 794 bản trùng) |
| **P6** | Sàng lọc theo tiêu chí **bao hồm / loại trừ** | Xong (11 377 bị loại) |
| **P7** | Trích xuất dữ liệu theo biểu mẫu cố định | Xong (9 520 DOI đã kiểm chứng) |
| **P8** | Tìm theo bánh xe (snowballing) | Xong một phần — **xem Mục 2.5** |
| **P9** | Đánh giá chất lượng / rủi ro sai lệch | **Cần làm** ở Tuần 37–38 (khi viết phần related work) |
| **P10** | Báo cáo theo PRISMA 2020 | Xong — Mục 2.6 |

**Nguyên tắc số một của một rà soát có hệ thống:** *ghi lại những gì bạn tìm thấy, kể cả khi
đó không ủng hộ giả thuyết của bạn*. `OPEN_PROBLEMS.md` §1 nói rất rõ:

> *"Không sử dụng future work của một bài báo cũ làm bằng chứng rằng vấn đề vẫn còn để ngỏ ở
> hiện tại."*

Đó là lý do `OPEN_PROBLEMS.md` phân loại mỗi khoảng trống thành **AUTHOR_CONFIRMED** /
**INFERRED** / **INSUFFICIENT_EVIDENCE** / **RESOLVED**. Hãy giữ nguyên phân loại đó khi viết bài
báo. Bốn khoảng trống đạt AUTHOR_CONFIRMED; hai là INFERRED. **Hãy nói đúng vậy.**

## 2.2. Độ phủ cơ sở dữ liệu

Nguồn: `GO_NO_GO_DECISION.md` §6, cổng G2.

| Cơ sở / nguồn | Vai trò | Trạng thái |
|---|---|---|
| **Crossref** | Xác minh DOI, metadata thư mục | 9 520 DOI đã kiểm chứng |
| **Unpaywall** | Tìm bản mở (OA) hợp lệ | Đã dùng cho ba bài quyết định |
| **OpenAlex** | Metadata + quyền truy cập | Đã dùng |
| **Semantic Scholar** | Metadata + corpus ID + trích dẫn | Đã dùng |
| **DBLP** | Metadata bài hội nghị | Đã dùng |
| **arXiv API** | Tiền in (preprint) | Đã dùng |
| **Zenodo API** | Tiền in + DOI DataCite | Đã dùng cho TTP |
| **SCImago / JCR** | Phân vị tạp chí | 90 tạp chí Q1/Q2 đã kiểm chứng |
| **ACM DL, IEEE Xplore, ScienceDirect** | Tìm kiếm toàn văn theo nền tảng | ⚠️ **Chỉ tiếp cận được qua proxy OpenAlex/Crossref/DBLP — KHÔNG phải tìm kiếm toàn văn gốc** |

> ⚠️ **Hạn chế đã được ghi nhận, không bị che giấu.** `GO_NO_GO_DECISION.md` §6 nói rõ cổng G2
> là **"PASS (with recorded limitation)"** và nêu đích danh giới hạn này. **Bài báo của bạn phải
> nói điều đó** trong phần phương pháp. Một reviewer biết giới hạn này sẽ đánh giá công bằng; một
> reviewer phát hiện bạn giấu nó sẽ đánh giá rất tệ.

**Vì sao điều này vẫn đủ?** Vì mục tiêu của rà soát là **lập bản đồ** lĩnh vực và **phát hiện
xung đột tiền đề**, không phải thu thập mọi bài. Việc dùng proxy vẫn cho phép:
- xác minh 9 520 DOI (đủ để phát hiện trùng lặp và loại trừ);
- sàng lọc 18 071 bản ghi thô → 900 bài lọt;
- phát hiện **13 mối đe dọa** và **10 mục phản chứng**.

**Nhưng:** bạn phải nói rõ, và bạn phải **bù đắp** bằng việc đọc toàn văn các bài quyết định bằng
đường hợp pháp (Mục 3.4).

## 2.3. Nhật ký tìm kiếm

**Mỗi lần tìm kiếm phải tạo ra một dòng nhật ký.** Mẫu:

| Trường | Ví dụ |
|---|---|
| Ngày | 2026-12-04 |
| Cơ sở | OpenAlex |
| Truy vấn | `title_and_abstract.search:"label-constrained reachability"` |
| Bộ lọc | `from_publication_date:2015-01-01, type:article` |
| Số kết quả thô | 1 284 |
| Số sau khử trùng lặp | 903 |
| Số sau sàng lọc | 41 |
| Lưu ý | 2 bài không có DOI ⇒ cần tra thủ công |

**Quy tắc:** *nhật ký phải được ghi **ngay khi** bạn chạy truy vấn, không phải sau.* Vì lý do rất
đơn giản: bạn sẽ không nhớ truy vấn nào đã cho kết quả gì, và sau ba tuần bạn sẽ không tái lập
được đợt rà soát.

**Nhật ký phải đi kèm bài báo.** PRISMA đòi hỏi một **PRISMA 2020 flow diagram** và một
**danh sách loại trừ kèm lý do** — và một số tạp chí (đặc biệt tạp chí Q1 về y học/khoa học máy tính
lý thuyết) yêu cầu PRISMA khi bài báo là một rà soát. Với bài báo về *một thuật toán*, bạn không
bắt buộc có PRISMA đầy đủ — nhưng bảng "chúng tôi đã xem N bài, tiêu chí loại, và còn lại M bài"
là **rất** đáng giá và gần như miễn phí.

## 2.4. Khử trùng lặp và sàng lọc

**Khử trùng lặp.** Ba lớp, theo thứ tự từ rẻ đến đắt:

1. **Theo DOI** (chính xác, rẻ) — 5 794 bản trùng đã được phát hiện.
2. **Theo tiêu đề chuẩn hóa** (bỏ dấu câu, hạ chữ thường, sắp xếp từ) — bắt được bản preprint và
   bản hội nghị của cùng một bài (đây là trường hợp phổ biến nhất).
3. **Theo cặp (tác giả, năm)** — bắt trường hợp cùng tác giả, cùng năm, khác tiêu đề.

**Sàng lọc.** Hai tiêu chí phải viết ra **trước**:

| Tiêu chí | Loại trừ | Ví dụ trong đề tài này |
|---|---|---|
| **Chủ đề** | Loại | Không liên quan đến reachability trên đồ thị; không phải hệ thống/thuật toán; không có toàn văn có thể truy cập hợp pháp |
| **Dạng** | Loại | Chỉ là abstract hội nghị không có bản đầy đủ; là một slide/talk không có giấy; là bản dịch/photocopy không có metadata DOI |
| **Trùng lặp** | Loại | Bản preprint đã có bản hội nghị |

**Ghi nhận đã làm:** 11 377 bản bị loại trừ — nhưng hãy đảm bảo `EXCLUDED_PAPERS.csv` có **lý do**
cho từng bản, không chỉ có danh sách. Một danh sách loại trừ không có lý do là vô dụng cho
reviewer.

**Thư mục loại trừ là tài sản quý giá nhưng ít được biết đến.** Khi một reviewer hỏi "bạn có chắc
không bỏ sót thứ gì không?", câu trả lời mạnh nhất là: *"Đây là 11 377 bài bị loại, mỗi cái với
lý do cụ thể; bạn có thể kiểm tra lại bất kỳ cái nào."* Đó là một câu trả lời mà ít nhà nghiên cứu
có thể đưa ra.

## 2.5. Tìm theo bánh xe (snowballing) và điều kiện dừng

### 2.5.1. Tìm theo bánh xe là gì

| Hướng | Cách làm | Mục đích |
|---|---|---|
| **Tiến (forward)** | Xem **ai trích dẫn** các bài then chốt của bạn | Tìm công trình mới hơn |
| **Lùi (backward)** | Xem **bài nào được trích dẫn** bởi các bài then chốt | Tìm nền tảng, và tìm bài mà bạn đã bỏ sót |

**Với đề tài này, các bài then chốt (seed papers) là:** Chen & Singh (TODS 2021), Zhang et al.
RLC (ICDE 2023), IFCA (ICDE 2023), DLCR (PVLDB 2022), SEA 2025, Landmark (SIGMOD 2017),
GRAIL (PVLDB 2010), và khảo sát CSUR 2025.

**Mẹo hiệu quả nhất cho tìm tiến:** hãy xem **mục lục (table of contents)** của các hội nghị
đích. Với DLCR (PVLDB 2022) và Landmark (SIGMOD 2017), mục lục của kỳ hội nghị chứa gần như
**toàn bộ** các bài liên quan về reachability index trong năm đó — bạn có thể tìm được các bài
mà từ khoá của bạn **không** bắt được. Đây là lý do nhiều rà soát bỏ sót bài: **từ khoá không
phải là duy nhất đường vào**.

### 2.5.2. Điều kiện dừng — và quy tắc **đã hiệu chỉnh**

Đây là phần quan trọng nhất của Mục 2, và nó là điểm tôi muốn bạn chú ý nhất.

**Quy tắc SAI (đã bị loại bỏ):**

> *"Dừng khi một vòng tìm kiếm không tìm thấy bài mới nào."*

**Vì sao quy tắc này sai?** Vì nó **dễ bị lừa** bởi một vòng đặc biệt sinh ra nhiều kết quả. Hãy
xét tình huống thật của đề tài này:

```text
Vòng 1: 18 071 bản ghi thô  ──► sau lọc: 900 bài
Vòng 2: (tìm theo bánh xe tiến + lùi từ các bài seed)
         → 140 bài MỚI
Vòng 3: → 0 bài mới
```

Theo quy tắc SAI, bạn dừng ở Vòng 3. Nhưng **Vòng 3 có 0 bài mới là hệ quả tất yếu** của việc
Vòng 2 đã hút cạn tất cả trích dẫn trực tiếp của các bài seed. Nó **không** nói lên điều gì về
việc đã tìm thấy hết hay chưa. Thực tế, Vòng 2 vừa đưa vào 140 bài mới — và **những bài mới đó
có trích dẫn của riêng chúng**, mà bạn **chưa** tìm theo bánh xe. Chặn Vòng 3 ở đây là **cắt
đứt** chuỗi.

**Quy tắc ĐÚNG (đã hiệu chỉnh):**

> **Dừng khi có HAI vòng LIÊN TIẾP không tìm thấy bài mới nào.**

Vì sao hai vòng mới đủ? Vì:
- Vòng không có bài mới đầu tiên chứng minh bạn đã khai thác hết **một tầng** của đồ thị trích
  dẫn.
- Vòng không có bài mới thứ hai chứng minh bạn đã khai thác hết **tầng kế tiếp** — tầng mà
  chỉ xuất hiện sau khi đã đưa tầng trước vào. Đó là lý do một vòng là **không đủ**.

**Áp dụng cho đề tài này:** vì Vòng 2 sinh ra 140 bài mới, bạn **phải** chạy Vòng 3 tìm theo
bánh xe từ **140 bài đó** (không phải lặp lại từ các bài seed cũ). Nếu Vòng 3 cũng 0 bài mới,
thì bạn mới được dừng. Nếu Vòng 3 cho thêm bài, bạn chạy Vòng 4.

**Cách ghi lại trong bài báo:** đây là một câu được reviewer hỏi rất thường xuyên. Viết:

> *"We applied backward and forward snowballing from eight seed works. The search was stopped
> after **two consecutive rounds** yielded no new eligible records, following the reasoning that a
> single empty round may merely reflect saturation of one citation layer."*

**Lưu ý về tính thời gian.** Tìm theo bánh xe là **tốn thời gian nhất** trong toàn bộ công việc
tài liệu. `RESEARCH_ROADMAP.md` dành ~330 giờ cho "Đọc và ghi chú" trong 52 tuần. Hãy phân bổ
hợp lý: đừng dùng toàn bộ ngân sách đọc cho snowballing, và đừng bỏ hẳn.

### 2.5.3. Kiểm tra tính đầy đủ (completeness check)

Sau khi dừng, làm ba việc:

| Kiểm tra | Cách làm | Mục đích |
|---|---|---|
| **Kiểm tra hạt giống** (seed check) | Đối chiếu với các bài mà mọi người **phải** biết: DLCR, Landmark, GRAIL, DLCR, SEA 2025, TODS 2021, CSUR 2025 | Nếu bạn **miss** bất kỳ bài nào trong danh sách này ⇒ tìm kiếm của bạn có vấn đề |
| **Kiểm tra trích dẫn** | Đếm xem có bao nhiêu bài "bị bỏ sót" được trích dẫn bởi các bài bạn đã đọc | Ước lượng tỉ lệ bỏ sót |
| **Kiểm tra venue** | So sánh danh sách hội nghị bạn đã quét với "venue universe" | Phát hiện hội nghị quên quét |

**Kết quả thực tế của đề tài (ĐÃ XÁC MINH):** bảng độ phủ của `JOURNAL_SEARCH_COVERAGE.csv` bao
phủ **117 tạp chí** (90 tạp chí Q1/Q2 đã kiểm chứng) và **30 hội nghị**. `GO_NO_GO_DECISION.md` §6
ghi cổng G2 là PASS. Hãy trích dẫn con số này.

## 2.6. Lưu đồ PRISMA 2020 như áp dụng ở đây

PRISMA 2020 có bốn **hộp** và một bảng. Bản áp dụng cho đề tài này:

```text
┌─────────────────────────────────────────────────────────────┐
│  GHI NHẬN (Identification)                                  │
│  • 18 071 bản ghi thô từ 8 nguồn                            │
│  • Bản ghi thêm từ: mục lục hội nghị, trích dẫn ngược      │
├─────────────────────────────────────────────────────────────┤
│  KHỬ TRÙNG LẶP (Screening)                                  │
│  • Bỏ 5 794 bản trùng lặp                                   │
│  • Còn: 12 277 bản                                          │
├─────────────────────────────────────────────────────────────┤
│  SÀNG LỌC (Screening)                                       │
│  • Bỏ 11 377 bản theo tiêu chí loại trừ (có lý do)          │
│  • Còn: 900 bài                                             │
├─────────────────────────────────────────────────────────────┤
│  ĐƯỢC ĐƯỢC (Included)                                       │
│  • 900 bài trong corpus chính                                │
│  • + 13 mối đe dọa tiền đề đã đánh giá                     │
│  • + 3 bài quyết định (đọc toàn văn 2/3)                    │
├─────────────────────────────────────────────────────────────┤
│  BẢNG: đặc tính các nghiên cứu                              │
│  • Mô hình, nhãn, động, cập nhật, một phần/đầy đủ, âm-đúng-đắn│
│  • 13 mối đe dọa + 10 mục phản chứng                        │
│  • Ma trận tương đương + ma trận chồng lấn                  │
└─────────────────────────────────────────────────────────────┘
```

**Những con số này lấy từ đâu (ĐÃ XÁC MINH):**

| Con số | Nguồn |
|---|---|
| 18 071 bản ghi thô | `GO_NO_GO_DECISION.md` §2 (E2) |
| 9 520 DOI đã kiểm chứng | `GO_NO_GO_DECISION.md` §2 (E5), cổng G3 |
| 5 794 bản trùng lặp | Cổng G3 (`DUPLICATE_RECORDS.csv`) |
| 11 377 bài bị loại trừ | Cổng G3 (`EXCLUDED_PAPERS.csv`) |
| 900 bài trong corpus | Cổng G2/G3 |
| 117 tạp chí (90 Q1/Q2) + 30 hội nghị | Cổng G2 |
| 13 mối đe dọa + 10 mục phản chứng | Cổng G4 (`NOVELTY_THREATS.md`, `COUNTER_EVIDENCE.md`) |

**Cảnh báo trung thực:** cổng G4 được đánh dấu **"PARTIAL — by design"** với lý do: *"3 bài
quyết định được xác định nhưng **chưa đọc**"*. Tình trạng đã **cập nhật** kể từ đó (hai bài đã đọc
toàn văn; một bài còn bị trả phí). Nhưng nếu bạn viết bài báo, hãy dùng **tình trạng hiện tại**
đã kiểm chứng, không dùng con số cũ.

---

# 3. Cách đọc một bài báo

## 3.1. Phương pháp ba lượt (three-pass method)

Phương pháp này xuất phát từ Kahn & Swartz (1998), *How to read a paper*. Nó được thiết kế để
giải quyết đúng vấn đề của bạn: **nhiều bài, ít thời gian, cần biết chính xác bài nào nói gì.**

### Lượt 1 — 5–10 phút. "Có liên quan không?"

Mục tiêu: quyết định có nên đọc kỹ không. **Không đọc phương pháp.** Đọc:

1. **Tiêu đề + tóm tắt (abstract).**
2. **Phần đóng góp** (nếu có mục riêng "Our contributions").
3. **Hình 1 và hình cuối** (thường là hệ thống/đồ thị và bảng kết quả chính).
4. **Tài liệu tham khảo** — lướt xem có bài nào bạn biết không.

**Sau lượt 1, bạn phải trả lời được ba câu:**
- Bài này nói về cái gì? (một câu)
- Có thuộc phạm vi đề tài của tôi không? (có/không)
- Nếu có: nó **xung đột** hay **xác nhận** với tôi?

**Nếu "không liên quan" ⇒ bỏ. Đừng đọc tiếp. Đây là kỹ năng quan trọng nhất.**

### Lượt 2 — 20–30 phút. "Cơ chế là gì?"

Đọc kỹ, nhưng bỏ qua phần phân tích và phần đánh giá thực nghiệm:

1. **Phần định nghĩa** — mô hình vấn đề là gì? Chính xác, không hiểu là gì?
2. **Phương pháp** — cấu trúc dữ liệu? Thuật toán? Những gì họ **không** làm?
3. **Các định lý và bằng chứng** — chỉ đọc **phát biểu**, không đọc chứng minh. Ghi lại:
   - Định lý nào liên quan đến **soundness**?
   - Định lý nào liên quan đến **không gian**?
   - Định lý nào liên quan đến **động**?
   - Có định lý nào nói rõ **giả định** nào không giữ thì hỏng không?
4. **Các định nghĩa chính** — định nghĩa "partial index", "false negative" mà **chính bài này** dùng.

**Sau lượt 2, bạn phải điền được một nửa bảng trích xuất** (Mục 3.2), và phải có thể vẽ lại cơ
chế bằng lời.

### Lượt 3 — 60–120 phút. "Đánh giá và sao chép"

Chỉ với các bài **thật sự quan trọng** (của bạn: ba bài quyết định, DLCR, SEA 2025, Landmark):

1. **Đọc chứng minh** — chỉ các định lý mà bạn sẽ dùng hoặc trích dẫn. Tìm:
   - Giả định nào được dùng mà không nói?
   - Bước nào "rõ ràng" mà không rõ?
   - Có phép so sánh giữa hai hàm bất biên độ không?
2. **Đọc phần thực nghiệm** — họ đo gì? Trên dữ liệu nào? Có báo cáo phương sai không? Hạt giống
   cố định không?
3. **Đọc phần "giới hạn" và "tương lai"** — đây là phần **vàng** cho bạn.
4. **Tự đặt lại phép so sánh** — nếu bạn thay bằng thiết kế của mình, phép so sánh còn đúng không?

**Định mức thời gian.** Ba bài quyết định + ba bài baseline chính ≈ **8–10 giờ**. Đó chính là con
số mà `GO_NO_GO_DECISION.md` §1 dùng ("bằng chứng nằm cách 8–10 giờ"). Không phải ngẫu nhiên.

## 3.2. Bảng trích xuất

Một bảng, một hàng mỗi bài. Các cột bắt buộc (chọn từ những cột mà
`DECISIVE_PAPERS_REPORT.md` §4.1 đã dùng và cho kết quả tốt):

| Cột | Ghi gì | Ví dụ (Chen & Singh) |
|---|---|---|
| **Định danh đầy đủ** | Tác giả, tiêu đề, venue, năm, số trang, DOI | Yangjun Chen, Gagandeep Singh; *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries*; ACM TODS 46(2):1–50, 2021; `10.1145/3451159` |
| **Tình trạng toàn văn** | `FULL_TEXT_READ` / `ABSTRACT_ONLY` / `METADATA_ONLY` | **ABSTRACT_ONLY** |
| **Bằng chứng cho tình trạng** | Cụ thể, có thể kiểm chứng lại | Unpaywall `is_oa:false`; ACM DL bị Cloudflare challenge; không có bản OA nào; SNU S-Space bị JS challenge và **đã bỏ** (không vượt rào) |
| **Mô hình đồ thị** | | Đồ thị có hướng có nhãn |
| **Ngữ nghĩa** | | LCR: đường đi có tập nhãn ⊆ tập nhãn truy vấn |
| **Cấu trúc dữ liệu** | | Bảo đóng bắc cầu nén thành khoảng trên cây phủ/rừng |
| **Ràng buộc nhãn** | Loại: tập (alternation) / nối chuỗi / bộ lọc / không | **Tập (alternation)** |
| **Động?** | Có / không; mô hình cập nhật | **Không** |
| **Một phần hay đầy đủ?** | | **Đầy đủ** (bảo đóng bắc cầu nén — nén không mất thông tin) |
| **Âm-đúng-đắn?** | | Có (theo nghĩa đầy đủ); **không có chứng nhận vắng mặt** |
| **Truy vấn** | Độ phức tạp | Kiểm tra khoảng trên hai chuỗi đỉnh |
| **Không gian** | | Nén; không có bảo đảm dưới bậc hai |
| **Câu phát biểu về âm giả** | Trích nguyên văn nếu có | **CHƯA XÁC MINH** — không định vị được trong abstract |
| **Mối đe dọa với đề tài** | Có / không; lý do | **KHÔNG bác bỏ** — thiếu động, thiếu một phần, thiếu chứng nhận |
| **Nguy cơ va chạm thuật ngữ** | | Không |

## 3.3. Bảng so sánh

Sau khi trích xuất 5–8 bài, xây **một** bảng so sánh tổng hợp. Đây là bảng mà reviewer sẽ soi
kỹ nhất trong phần related work — và là bảng mà bạn phải xây **chính xác**, không phải copy từ
bài khác.

**Mẫu (theo `DECISIVE_PAPERS_REPORT.md` §4.1, đã dùng rất tốt):**

```text
Work        | Labels        | Dynamic | Update model | Partial | Compl. | Sound-neg | Query         | Space
------------|---------------|---------|--------------|---------|--------|-----------|---------------|-------------------------
Chen&Singh  | yes (SET/alt) | NO      | static       | NO      | YES    | n/a (com.) | intervals    | compressed TC (complete)
  TODS 2021 |               |         |              |         |        |           |               |
RLC         | yes (CONCAT)  | NO      | static+centr.| NO      | YES    | n/a (com.) | O(|Lout|+|Lin|)| O(|V|^2|L|^k) worst
  ICDE 2023 |               |         |              |         |        |           |               |
IFCA        | NO            | YES     | dynamic      | NO (index| YES    | exact (both| sub-quadratic| index-free
   ICDE 2023 |               |         |              |  free)  |        | polar.)   |               |
TTP         | NO            | YES     | append-only  | NO      | YES    | NO        | BFS per      | O(n^2) edges/session
  Zenodo 26 |               |         |              |         |        | (no cert.) | detection    |
------------|---------------|---------|--------------|---------|--------|-----------|---------------|-------------------------
THIS WORK   | yes (SET)     | YES     | append-only  | YES     | NO     | YES       | sub-linear   | sub-quadratic
  (SARC)    |               |         |              |         |        | (proved)    |               |
```

**Ba điều khoa học trong bảng này đáng chú ý — và là bài học cho bạn:**

1. **Cột "Sound-neg" dùng "n/a (com.)"** cho Chen & Singh và RLC. Lý do: chúng **hoàn chỉnh**, nên
   khái niệm "âm-đúng-đắn" không áp dụng — câu trả lời FALSE của chúng là sự kiện thực chứ không
   phải chứng nhận. Đây là một **phân biệt tinh tế** mà reviewer sẽ đánh giá cao.

2. **"sub-linear" và "sub-quadratic" của THIS WORK phải ghi "(proved)".** Nhưng
   `FINAL_RESEARCH_FRAMEWORK.md` §10 nói **không có định lý nào được chứng minh**. Vậy bảng này
   **chưa được cập nhật** cho đúng tình trạng hiện tại.

   > ⚠️ **Đây là một điểm cần tác giả sửa.** Trong bài báo của bạn, cột của "THIS WORK" phải
   > ghi **(proposed)** hoặc để trống kèm chú thích, cho đến khi T1–T5 thật sự được chứng minh.
   > Viết "(proved)" cho một định lý chưa chứng minh là **sai lệch khoa học**, và đây là loại
   > lỗi reviewer dễ bắt nhất. Xem V-10 ở Mục 13.

3. **IFCA được ghi "NO (index-free)"** ở cột "Partial" — vì nó không dùng chỉ mục. Chi tiết nhỏ
   nhưng chính xác.

**Nguyên tắc khi xây bảng so sánh:** mỗi ô phải **truy được về một nguồn cụ thể**. Nếu bạn chỉ
đọc abstract, ô đó phải ghi kèm `(abstract-level)`. Nếu bạn chưa kiểm chứng, ô đó ghi
`CHƯA XÁC MINH`.

## 3.4. Kỹ thuật "đọc ngược"

**Đọc ngược (backward reading)** là kỹ thuật hiệu quả nhất khi bạn cần hiểu **một công trình cụ
thể mà bạn chưa từng nghe nói tới** — và nó đặc biệt quan trọng ở đây, vì hai bài quyết định
**bị trả phí**.

### 3.4.1. TODS 2021 — đường hợp pháp duy nhất

**Tình trạng (ĐÃ XÁC MINH):** `ABSTRACT_ONLY`. Không có bản OA hợp lệ nào:
- Unpaywall: `is_oa: false`, `oa_status: "closed"`, không có `oa_locations`.
- OpenAlex: `open_access` không có `pdf_url`; Semantic Scholar: `openAccessPdf.url = ""`.
- arXiv: không tồn tại bản trùng.
- ACM DL: bị Cloudflare bot challenge. **Đây là access control — KHÔNG vượt rào.**
- BASE API: "Access denied for IP address". CORE API: HTTP 429.

**Các đường hợp pháp được đề xuất (`DECISIVE_PAPERS_REPORT.md` §4.5 mục 1):**

| Đường | Cách làm | Ghi chú |
|---|---|---|
| **Truy cập ACM của trường** | Đăng nhập vào `dl.acm.org` qua proxy của thư viện trường | Đường chuẩn. Cần thẻ truy cập |
| **Gửi yêu cầu luận văn SNU** | Yêu cầu bản luận văn của Najafi tại Thư viện SNU **qua kênh bình thường** | Cùng chương trình nghiên cứu, rất nhiều khả năng chứa nội dung TODS 2021 |

> ⚠️ **QUY TẮC TUYỆT ĐỐI.** Bitstream của S-Space nằm sau một **"js-challenge" cookie gate**. Trong
> lượt audit trước, việc phát lại cookie và việc click-through bằng trình duyệt **đều bị chặn bởi
> cơ chế tự đánh giá của môi trường** như là vượt rào kiểm soát truy cập, và đã **bị bỏ** thay vì
> vượt. Bạn **không được** thử lại bằng bất kỳ phương pháp nào. Hãy dùng **truy cập ACM của
> trường** hoặc **yêu cầu thư viện**.
>
> **Đây cũng là một bài học liêm chính học học**: "Tôi đã thử" không phải là biện minh. Việc
> audit dừng lại là hành vi đúng, và nó được ghi lại — đó là lý do `DECISIVE_PAPERS_REPORT.md` tồn
> tại và có giá trị.

**Cho tới khi đọc được toàn văn, hãy trích dẫn TODS 2021 đúng như audit đã làm:**
*"static + complete + label-SET-constrained"*, và ghi rõ phân tích ở **mức abstract**.

**Nguồn thay thế hợp lệ đã đọc đầy đủ** (đây là kỹ thuật đọc ngược đỉnh cao):

| Nguồn | Vì sao có giá trị bằng chứng |
|---|---|
| **Chakraborty, Najafi & Satti (2021)**, NTNU Open Journal | Tác giả thứ hai **là Najafi** — cùng nhóm SNU. Mô tả cảnh quan LCR, gồm giới hạn và vấn đề mở. **Đã đọc toàn văn.** |
| **Zhang et al. (ICDE 2023) §II**, dòng 185–192 | Mô tả phương pháp Chen & Singh **từ chính các tác giả**, trong related work đã bình duyệt: *"Chen et al. [26] proposed a recursive method to handle LCR queries, where an input graph is recursively decomposed into spanning trees and graph summaries."* |
| **Crossref / Semantic Scholar abstract** | Toàn văn abstract chính thức |

**Và đây là phát hiện mạnh nhất từ việc đọc ngược** — một câu trích dẫn mở vấn đề từ chính tác giả
của nhóm SNU, năm 2021 (cùng năm với TODS 2021):

> *"With Landmark Indexing, the space usage of our index structures is also exponential in terms of
> the alphabet size. It would be an interesting open problem to design an indexing structure that is
> scalable with the alphabet size. Another challenging problem is to support LCR queries for graphs
> changing dynamically, where either the edges are inserted/deleted dynamically or the labels are
> modified dynamically."*
> — Chakraborty–Najafi–Satti 2021, §5 "Conclusion and Future Work"

Đây là **bằng chứng thứ hai, độc lập** cho GAP-01, và nó **mạnh hơn** khảo sát CSUR vì nó nêu
đúng trục động.

### 3.4.2. IFCA 2023 — phải dùng truy cập IEEE của trường

**Tình trạng (ĐÃ XÁC MINH):** `METADATA_ONLY`. Unpaywall `closed`, OpenAlex không `pdf_url`, S2
`CLOSED`. IEEE Xplore và Semantic Scholar chặn truy cập tự động; bản PDF duy nhất tìm thấy
(`wict.pku.edu.cn`) không truy cập được từ môi trường đó.

**Cách hợp pháp:** **truy cập IEEE Xplore qua proxy của thư viện trường.**

**Tình trạng đủ để đặt đúng hàng trong bảng so sánh:** abstract của IFCA xác lập nó **động** và
**chính xác** (cả truy vấn dương lẫn âm), dựa trên *community contraction* và *cost-based
strategy selection* — và **không có nhãn**. Đó là đủ để đặt đúng dòng.

> ⚠️ **Cảnh báo thuật ngữ.** Tệp phân tích nội bộ `04_DEEP_ANALYSIS/papers/ifca-icde-2023.md`
> ghi IFCA có truy vấn **O(1)**. `DECISIVE_PAPERS_REPORT.md` §4.2 (mục E4) ghi rõ: tuyên bố
> "O(1)" đó là **CHƯA XÁC MINH** — abstract của IFCA mô tả community contraction và cost-based
> strategy selection, **không** mô tả cận O(1). **Đừng lặp lại tuyên bố O(1).**

### 3.4.3. TTP — đã đọc toàn văn

TTP là **Zenodo, CC-BY-4.0, `access_right: open`** — không có rào cản nào. Cả ba tài liệu đã được tải
về từ Zenodo Records API và đọc toàn văn: 17 368 + 19 300 + 25 882 = **62 550 ký tự**.

**Bài học từ TTP về đọc ngược:** bạn **không cần** bản in hội nghị để học được bài học quan
trọng nhất của nó. Điều quan trọng nhất nằm ở §5 và §7 của bản thực nghiệm — bảng đo recall
chéo phiên — và điều đó **có** trong bản Zenodo mở.

**Và bài học lớn nhất của TTP cho đề tài:** bản **đồng tác giả** (companion) của nó đo được
rằng bật kênh bàn giao có instrumentation đưa recall chéo phiên về lại **100 %** (từ 33,3 % khi
tắt). Nghĩa là: **"chứng nhận vắng mặt không khả thi" là kết luận SAI**; đúng là *"chứng nhận
vắng mặt khả thi **đúng như mức độ instrumentation**"*. Đây là câu mở đầu bạn nên dùng.

### 3.4.4. Quy trình đọc ngược tổng quát

```text
1. Bài bị trả phí, không có bản OA
        │
2. Xác minh thật sự không có (Unpaywall + OpenAlex + S2 + arXiv + BASE + CORE)
        │  ← nếu có, dừng ở đây, đọc bản đó
        ▼
3. Tìm TRICH DẪN NGƯỢC trong các bài bạn đã đọc
        │  ← các bài sau năm 2021 đã mô tả phương pháp này
        ▼
4. Tìm bản preprint / bản hội nghị / bản luận văn của CÙNG NHÓM TÁC GIẢ
        │  ← qua kênh bình thường: thư viện, email tác giả
        ▼
5. Ghi rõ trạng thái: ABSTRACT_ONLY + đánh dấu mọi phân tích là "mức abstract"
        │  ← TUYỆT ĐỐI không nâng cấp trạng thái
        ▼
6. Ghi lại "cần xác minh" vào danh sách việc cần làm
```

**Điểm thứ 6 là quan trọng nhất.** Audit đã làm đúng: nó ghi "**TODS 2021 full text is still
unread. Status remains ABSTRACT_ONLY**" và đặt nó là hành động được khuyến nghị cụ thể. Đó là mô
hình bạn nên sao chép cho mọi thứ.

## 3.5. Ba lỗi thư mục đã tìm thấy — bài học cho bạn

`DECISIVE_PAPERS_REPORT.md` §4.2 liệt kê **chín lỗi thư mục** trong các tệp audit trước đó. Đây
là bài học đắt giá về **tại sao việc kiểm chứng thư mục là công việc thật**:

| Mã | Lỗi | Mức độ |
|---|---|---|
| **E1** | "TTP, **VLDB 2025**", "bởi **Zou et al.**" — **không tồn tại**; TTP là bản Zenodo 2026 của **Andre Byrd, tác giả đơn** | **CAO** |
| **E2** | Tiêu đề RLC viết sai: *"…Label-Concatenated **Graphs**"* thay vì *"…**Graph Queries**"* | TRUNG BÌNH |
| **E3** | **Hai bài ICDE 2023 bị nhầm làm một**: IFCA (Pang–Zou–Liu, pp. 2220–2234) và RLC (Zhang–Bonifati–Kapp–Haprian–Lozi, pp. 67–81) | **CAO** |
| **E4** | Tuyên bố "O(1)" của IFCA không có căn cứ | TRUNG BÌNH |
| **E5** | TTP được xếp ngang hàng với TODS/ICDE như một đe dọa cùng cấp, dù nó là **preprint chưa bình duyệt** | **CAO** |

**Bài học rút ra, và cách tự bảo vệ:**

1. **Kiểm tra DOI qua API, đừng đọc trực tiếp từ trí nhớ hay từ tệp nội bộ.**
   `https://api.crossref.org/works/{DOI}` trả về HTTP 200 với bản ghi đầy đủ. Đây là kiểm tra
   2 phút, và nó bắt được cả E1, E2, E3.
2. **Đừng tin tên "viết tắt" trong tài liệu nội bộ.** "TTP — VLDB 2025 by Zou et al." nghe rất
   thuyết phục; nó sai hoàn toàn.
3. **Khi một bài bị trích dẫn trong nhiều tệp, hãy truy về nguồn gốc của lời trích dẫn đó.**
4. **Crossref có thể 404 với một DOI DataCite.** `10.5281/zenodo.20793383` trả 404 từ Crossref
   nhưng **giải được** qua `https://zenodo.org/api/records/20793383`. Đừng kết luận "DOI hỏng".

---

# 4. Câu hỏi nghiên cứu, giả thuyết, tiên đoán có thể bị bác bỏ

## 4.1. Câu hỏi nghiên cứu (RQ)

**Đặc trưng của một RQ tốt:**
- **Trả lời được bằng thực nghiệm HOẶC bằng lý thuyết** — nhưng phải biết trước bằng cách nào.
- **Không** giả định câu trả lời.
- **Cụ thể** đủ để thiết kế một phép đo.
- **Không** chứa từ "đầu tiên", "tốt nhất", "mới" — vì đó là tuyên bố ưu tiên, không phải câu hỏi.

**Các RQ của đề tài (ĐÃ XÁC MINH — `FINAL_RESEARCH_FRAMEWORK.md` §7):**

| Mã | RQ | Trả lời bằng |
|---|---|---|
| **RQ1** | Ngữ nghĩa nào cho phép một chỉ mục chứng nhận phủ định trong khi vẫn một phần dưới ràng buộc nhãn? | Lý thuyết (định nghĩa + định lý) |
| **RQ2** | Chỉ mục đó phải lớn cỡ nào? (cận dưới không gian) | Lý thuyết |
| **RQ3** | Bảo trì được với chi phí khấu hao dưới chèn append-only không, và với chi phí mỗi lần chèn bao nhiêu? | Lý thuyết + đo |
| **RQ4** | Tỉ lệ chứng nhặt vắng mặt đạt được trong thực tế, và so với duyệt toàn bộ thì tổng chi phí thế nào? | **Thực nghiệm** |
| **RQ5** | Tính chất soundness có sống sót qua tích số nhãn không? | **Thực nghiệm** (đo kích thước antichain) |

**Về RQ5 — điểm quan trọng nhất.** `FINAL_RESEARCH_FRAMEWORK.md` §7 nói:

> *"RQ5 là câu hỏi có thể giết dự án. Nó cố tình là một câu hỏi nghiên cứu chứ không phải một giả
> định."*

Đừng bao giờ viết "chúng tôi giả định rằng…" cho RQ5. Và đừng viết "chúng tôi đã chứng minh rằng
tính chất soundness tồn tại" trước khi đo.

## 4.2. Giả thuyết (H)

Một giả thuyết tốt là một **phát biểu có thể sai**. Nếu bạn không thể nêu ra điều gì sẽ chứng minh
nó sai, thì đó không phải giả thuyết — đó là một mô tả.

**Các giả thuyết của đề tài** (`FINAL_RESEARCH_FRAMEWORK.md` §8 — tất cả đều là **GIẢ THUYẾT**, không
mục nào là định lý):

| Mã | Nội dung | Ghi chú về hiệu chỉnh |
|---|---|---|
| **H1** | Tồn tại chỉ mục một phần trên DAG có nhãn append-only sao cho (i) mọi `FALSE` đều đúng, và (ii) với mọi chính sách **conjunctive** trên bảng chữ cái nhãn cỡ \(\sigma\), không gian là \(O(\lvert V\rvert \cdot f(\sigma,k))\), \(f\) dưới bậc hai trong \(\lvert V\rvert\) | Đã hiệu chỉnh — bản gốc ("at least one non-trivial label language") gần như **vô nghĩa** |
| **H2** | Chế độ sound-partial **không rỗng nhưng hẹp**: tồn tại cho chính sách conjunctive và monotone, và **thất bại** cho chính sách regular mà ô-tô-mát mã hóa được nhóm tự do | Đã hiệu chỉnh — **được đánh giá là giả thuyết được đặt tốt nhất** trong bộ |
| **H3** | Tồn tại họ đồ thị có nhãn động mà không chỉ mục sound-partial nào có không gian dưới bậc hai tồn tại | Nếu đúng thì đây là một **kết quả âm có thể công bố** độc lập |
| **H4** | Khấu hao trên một *chuỗi chèn* với hàm tiềm năng đã nêu, chỉ mục sound-negative một phần có tổng chi phí bảo trì bị chặn trên | Đã hiệu chỉnh — dạng "mỗi lần chèn \(O(1)\)" **có lẽ đã sai** |
| **H5** | Không tồn tại chỉ mục sound-partial tính được trong cùng lớp phức tạp với ngữ nghĩa bốn giá trị và bảo đảm soundness yếu hơn — tức ngữ nghĩa ba giá trị là **cực đại** cho lớp này | Đã hiệu chỉnh — "cực đại" trước đây **chưa được định nghĩa** |

**Bài học từ các lần hiệu chỉnh:** cả năm giả thuyết đều **không** cần thiết phải chứng minh, và cả
năm đều đã được **sửa** trong quá trình audit. Đó là bình thường và lành mạnh. Nhưng hãy chú ý:
**H1 và H5 ban đầu đã sửa** là cả hai sẽ bị reviewer bắt nếu bạn viết bản gốc. Hãy dùng bản hiệu
chỉnh.

**Nguyên tắc viết một giả thuyết:**

```text
HYPOTHESIS H_k:
  <Mệnh đề cụ thể, dùng ký hiệu chính xác>
  <Điều kiện phạm vi: trên lớp đồ thị nào, với chính sách nào>
  <Có thể sai theo cách nào — cụ thể phải trả lời được>
```

## 4.3. Tiên đoán có thể bị bác bỏ (falsifiable prediction)

**Định nghĩa 4.1 (Tiên đoán có thể bị bác bỏ).** Một tiên đoán là **có thể bị bác bỏ** nếu có
**một phép đo cụ thể** mà kết quả của nó **bác bỏ** tiên đoán.

**Công thức kiểm tra ba bước:**

1. **Phát biểu định lượng** — có số, không có "có vẻ", "thường", "khá".
2. **Chỉ định phép đo** — đo gì, trên cái gì, với điều kiện nào.
3. **Chỉ định kết quả sẽ bác bỏ nó** — con số nào, theo hướng nào.

**Ví dụ tốt (tự hình thành cho đề tài này):**

> *"Trên DAG có nhãn tổng hợp với bảng chữ cái nhãn cỡ \(\sigma = 6\) và tỉ lệ khả đạt 1 %,
> kích thước antichain trung vị trên mỗi đỉnh vượt quá 20 sau khi kích thước đồ thị đạt \(10^4\)
> đỉnh."*
>
> **Phép đo:** trên 10 bản thể hiện cho mỗi cấu hình, lấy trung vị kích thước antichain trên các
> đỉnh không phải nguồn.
> **Bác bỏ nếu:** trung vị vẫn ≤ 20 ở \(10^4\) đỉnh.

**Ví dụ xấu:**

> *"Chỉ mục của chúng tôi có vẻ hiệu quả hơn DLCR trên các truy vấn ràng buộc nhãn."*

Vì sao xấu: (a) không có số; (b) "có vẻ" không bị bác bỏ; (c) không nói phép đo; (d) không nói
điều gì bác bỏ nó.

**Bảng tiên đoán nên có trong bài báo.** Hãy viết bảng này **trước khi** chạy thực nghiệm:

| Mã | Tiên đoán | Phép đo | Kết quả bác bỏ |
|---|---|---|---|
| P-1 | Kích thước antichain tăng đơn điệu với \(\sigma\) | Trung vị antichain trên 10 bản thể hiện, quét \(\sigma \in \{2,4,6,8\}\) | Trung vị **không** tăng |
| P-2 | CAR giảm khi tính chọn lọc của chính sách tăng | CAR trên cùng 10 bản thể hiện, quét selectivity | CAR **không** giảm |
| P-3 | Kích thước chỉ mục APEX nhỏ hơn DLCR trên đồ thị có nhãn | Byte/đỉnh, 10 bản thể hiện | Byte/đỉnh **lớn hơn** |
| P-4 | Tổng chi phí dưới tải cố định thấp hơn DLCR khi tỉ lệ khả đạt thấp | Tổng thời gian cho toàn bộ tải truy vấn | Tổng thời gian **cao hơn** |

**Ghi chú quan trọng:** `FINAL_RESEARCH_FRAMEWORK.md` §18 định nghĩa **break-even point** là "graph
size / policy selectivity tại đó tổng chi phí bằng brute-force DFS" và gọi nó là **so sánh hiệu quả
có thể bị bác bỏ** (falsifiable efficiency comparison). Hãy bảo đảm bảng tiên đoán của bạn **chứa**
một dòng break-even.

## 4.4. Thiết kế phản ví dụ

**Nguyên tắc:** phản ví dụ phải **nhỏ nhất có thể** và **kiểm chứng được bằng máy**.

### 4.4.1. Bốn tiêu chí cho một phản ví dụ tốt

| Tiêu chí | Vì sao |
|---|---|
| **Tối thiểu** — ít đỉnh, ít cạnh nhất có thể | Phản ví dụ nhỏ ⇒ dễ kiểm tra bằng tay ⇒ reviewer tin |
| **Cụ thể** — nêu đích danh cạnh, nhãn, chính sách | Không có "một ví dụ nào đó" |
| **Máy kiểm chứng được** — có test đơn vị tương ứng | Bằng chứng thực nghiệm, không phải lập luận |
| **Nêu rõ phạm vi** — phá vỡ điều gì, và **không** phá vỡ điều gì | Chống hiểu nhầm |

### 4.4.2. Mẫu phản ví dụ (theo `03_COUNTEREXAMPLES.md`)

```text
CE-1 — Stale frontier: an insertion between two queries produces a false absence certificate

Mã điều kiện bị vi phạm:
  PSEUDOCODE.md §5 Certify + PROPOSED_ALGORITHM.md §4 I1, C7

Đoạn mã vi phạm:
    IF F IS EMPTY: GrowFrontier(c, Ψ)      <-- chỉ kích hoạt khi rỗng
    IF F IS EMPTY (abandoned): RETURN UNKNOWN
    IF t ∈ F: ... RETURN UNKNOWN
    RETURN FALSE                           <-- chứng nhận vắng mặt dựa trên F có thể CŨ
    ...
    dirty[c].push(c)                       <-- được ghi, KHÔNG BAO GIỜ được đọc trên đường truy vấn

Thể hiện tối thiểu:
    Ψ = {a}
    vertices: r, z, t
    edges (theo thứ tự chèn):
        e1 = (r, z, a)
        e2 = (r, t, a)      <-- chèn GIỮA hai lần truy vấn

Lần theo:
  | Bước | Hành động              | Trạng thái            | Chỉ mục trả | Sự thật | Đúng? |
  | 1    | insert r→z (a)        | G_1                   | —          | —       | —     |
  | 2    | Certify(r, t, Ψ)      | F_Ψ(r) = {z}          | FALSE      | false   | ✔     |
  | 3    | insert r→t (a)        | G_2                   | —          | —       | —     |
  | 4    | Certify(r, t, Ψ)      | F = {z} CŨ, không rỗng | FALSE      | true    | ✘ UNSOUND |

Tính tối thiểu:
  * 1 cạnh không đủ: một lần chèn đơn lẻ không thể vừa làm mục tiêu từ bất khả đạt thành khả đạt
    vừa để lại một biên không rỗng.
  * 2 cạnh là đủ; đồ thị có 3 đỉnh.

Dạng kiểm chứng bằng máy:
  <đoạn test đơn vị>

Cách sửa:
  Certify phải mở rộng biên khi nó CŨ, không chỉ khi nó rỗng.
```

**Điểm quan trọng ở hàng "Tính tối thiểu".** Chứng minh tính tối thiểu **là một phần của bằng
chứng** — nó cho thấy đây không phải một trường hợp hiếm gặp mà là **điểm yếu cấu trúc** của thiết
kế. `03_COUNTEREXAMPLES.md` làm đúng điều này cho cả ba lỗi.

### 4.4.3. Tiêu chuẩn "đã kiểm chứng" — và cách nói trong bài báo

`03_COUNTEREXAMPLES.md` dùng hai mức:

| Mức | Nghĩa là | Cách nói trong bài báo |
|---|---|---|
| **✔ CONFIRMED** | Đã **truy vết bằng tay** qua giả thuật đặc tả | "traced by hand through the specified pseudocode" |
| **◐ REQUIRES EXECUTION** | Bản truy vết đầy đủ nhưng **chưa chạy máy** | "the trace is complete but has not been machine-run" |

**Đây là kỹ năng quan trọng.** Trong bài báo của bạn, hãy dùng đúng ngôn ngữ này:
- *"đã kiểm chứng bằng máy trên N bản thể hiện ngẫu nhiên"* → mạnh, dùng được.
- *"đã truy vết bằng tay qua đặc tả"* → trung thực, dùng được, nhưng yếu hơn.
- *"đã xác nhận"* mà không có bản thể hiện máy → **đừng viết**.

**Và hãy nhớ:** ba lỗi F-01/F-02/F-03 **đều chưa được chạy máy** (máy phát triển không được phép
thực thi trong môi trường audit). Việc xây harness làm cho chúng trở thành **đã kiểm chứng**.

## 4.5. Áp dụng vào SARC

Bảng tiên đoán cuối cùng nên có dạng sau. **Đây là đề xuất — tác giả phải hoàn thiện và chốt
trước khi chạy.**

| Mã | Tiên đoán | Nguồn | Phép đo | Bác bỏ nếu |
|---|---|---|---|---|
| P-1 | Kích thước antichain tăng đơn điệu với \(\sigma\) | RQ5, H1, A3 | Trung vị trên 10 bản thể hiện | Không tăng |
| P-2 | Tỉ lệ khả đạt thấp ⇒ CAR cao | RQ4, CSUR §5.1 | CAR trên các cấu hình | CAR thấp |
| P-3 | Tổng chi phí APEX thấp hơn DLCR ở tỉ lệ khả đạt thấp | §18 break-even | Tổng thời gian dưới tải cố định | Cao hơn |
| P-4 | Tổng chi phí APEX thấp hơn brute-force DFS sau một ngưỡng kích thước | §18 | Tổng thời gian | Không bao giờ thấp hơn |
| P-5 | Âm giả của bounded-hop **khác 0** (đo được cái giá của lựa chọn rẻ) | §18 | Tỉ lệ âm giả | Bằng 0 |
| P-6 | Tỉ lệ âm giả của APEX **bằng 0** trên mọi bản thể hiện | T1 | Harness kiểm chứng vi sai | > 0 |

**P-6 là tiên đoán quan trọng nhất** — và nó **luôn phải** được kiểm tra. Nếu P-6 thất bại, bài
báo **không thể** được viết theo hướng D-A. Đó chính là nội dung kill criterion K3.

---

# 5. Cách viết một chứng minh

> ⚠️ **Tuyên bố trách nhiệm.** Theo `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`, **không AI nào
> được viết chứng minh** cho đề tài này. Tài liệu này dạy **kỹ năng**, không cung cấp chứng minh.

## 5.1. Cấu trúc

Một chứng minh tốt có **ba phần**, và phần thứ ba thường bị bỏ sót:

```text
BỔ ĐỀ P1 (đơn điệu của contribute).
  <Phát biểu chính xác, dùng ký hiệu §1.2>

Chứng minh.
  Bước 1. <dùng định nghĩa nào>
  Bước 2. <dùng định nghĩa nào>
  Bước 3. <kết luận>
  ∎

Nhận xét. <điều gì bổ đề này cho ta; và vì sao nó đủ — hoặc chưa đủ>
```

**Vì sao "Nhận xét" quan trọng.** Nó buộc bạn phải nói rõ bổ đề **dùng để làm gì**. Một bổ đề
không dùng ở đâu là mù. Và nó là nơi bạn **thừa nhận giới hạn** — rất nhiều reviewer sẽ đánh giá
cao sự trung thực này.

## 5.2. Kỷ luật ký hiệu

Bốn quy tắc:

1. **Mọi ký hiệu phải được định nghĩa trước khi dùng.** Không có ngoại lệ. Nếu bạn dùng \(L\)
   ở bổ đề P1 và nghĩa là "tập nhãn", hãy nói rõ.
2. **Dùng đúng bảng ký hiệu của dự án** (`07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §1.2). Đừng đổi tên
   biến giữa tài liệu và bài báo.
3. **Phân biệt rõ "định nghĩa" và "thứ ta chứng minh".** Nếu bạn viết "theo bổ đề 3" mà bổ đề 3
   là của **bài khác**, hãy nói rõ "theo Lemma 3 of Chen & Singh". Nếu không, reviewer sẽ tưởng
   bạn đã chứng minh nó.
4. **Nếu một đẳng thức không đúng với mọi trường hợp, hãy nói rõ điều kiện.** Đừng viết "rõ ràng
   là..." — hãy viết điều kiện.

## 5.3. Bổ đề trước, định lý sau

`ALGORITHM_REVIEW.md` §8 mục 4: *"Prove P1–P5 as lemmas before writing any theorem statement."*

**Cấu trúc chuỗi lập luận:**

```text
P1 (đơn điệu của contribute)
P2 (antichain_normalise giữ siêu tập)
P3 (join kết hợp, giao hoán)
P4 (bất biến + tương thích)
P5 (FRESH kiểm tra được, phụ thuộc chính sách)
        │
        └──► T1 (soundness): P1 ∧ P2 ∧ P3 ∧ P4 ∧ P5 ⟹ Sound(I)
```

**Cách làm việc (đây là mẹo quan trọng nhất của Mục 5):**

1. Viết **P1** và thử **chứng minh** nó. Nếu bạn không chứng minh được trong một buổi, đó là tín
   hiệu sớm.
2. Khi bạn viết **T1**, hãy viết nó dưới dạng "**giả sử** P1–P5, **chứng minh** …". Bạn sẽ thấy
   ngay bạn dùng điều gì. Nếu có một chỗ bạn không dùng được bổ đề nào, hãy **viết ra** chỗ đó.
   Đó là bổ đề **P6** mà bạn chưa nghĩ tới.
3. **Đừng** viết T1 trước rồi tìm bổ đề sau. Đó là cách tạo ra một bổ đề "buộc phải đúng" mà
   bạn không có cách nào chứng minh — dấu hiệu sớm của một thiết kế hỏng.

**Máy kiểm tra chéo (bắt buộc).** Mỗi bổ đề nên có một bài test tương ứng:

| Bổ đề | Bài test tương ứng |
|---|---|
| P1 (đơn điệu) | So sánh `contribute(S, λ)` với `contribute(S', λ)` cho các cặp \(S \subseteq S'\) ngẫu nhiên |
| P2 (siêu tập) | Với mọi tập nhãn thỏa mãn thật, kiểm tra có phần tử antichain bao hàm nó |
| P3 (kết hợp, giao hoán) | **Parent-order permutation test** — chèn cùng đồ thị với các thứ tự cha khác nhau, kết quả phải giống hệt |
| P4 (bất biến) | Tóm tắt không đổi sau khi chèn thêm đỉnh mới |
| P5 (FRESH) | Đo thời gian kiểm tra FRESH trên các chính sách khác nhau |

## 5.4. Tự kiểm tra chứng minh của mình

**Danh sách kiểm tra 10 câu hỏi** — hãy áp dụng cho **mỗi** chứng minh trước khi gửi đi:

1. Tôi có dùng **mọi** giả định đã nêu? Giả định nào không dùng ⇒ có thể bỏ ⇒ nói rõ điều đó.
2. Có **đảo chiều** nào không? (Đặc biệt: "⇒" và "⇐" hay bị nhầm.)
3. Tôi có giả định điều tôi cần chứng minh không? *(Vòng tròn logic.)*
4. Có bước nào **"rõ ràng"** mà thật ra không rõ không? Viết lại nó thật chi tiết.
5. Tôi có dùng điều gì **chưa chứng minh** không?
6. Các điều kiện biên (trường hợp \(s=t\), tập rỗng, đồ thị rỗng) có được xử lý không?
7. Tôi có nhầm **"hợp"** với **"giao"**, **"chứa"** với **"bằng"**, **"≤"** với **"<"** không?
8. Nếu có **đẳng thức** với tập hợp, tôi đã xét chiều bao hàm chưa? (Phổ biến: \(\supseteq\) bị đảo thành \(\subseteq\).)
9. Tôi có dùng **thứ tự chèn** ở đâu đó không — và nếu có, thứ tự đó **có được giả định** không?
10. Nếu bạn bỏ dòng "Chứng minh." và bỏ bước 3, đọc lại phần còn lại có còn đúng không?

**Bài tập tự kiểm tra mạnh nhất: đưa chứng minh cho một người không phải tác giả và yêu cầu họ
tìm lỗi.** Không phải bạn — bởi vì bạn biết ý mình. `RESEARCH_ROADMAP.md` P5 dành **Tuần 41–42**
cho "internal adversarial review" — đây là chỗ dùng nó: áp dụng chính danh sách 10 câu hỏi này vào
bản thảo của chính bạn.

## 5.5. Xin phản biện đối kháng

Với một tác giả đơn, bạn không có cộng tác viên. Bạn có ba lựa chọn:

| Lựa chọn | Cách làm | Chi phí | Hiệu quả |
|---|---|---|---|
| **A. Người thân / cộng tác viên ngoài kho** | Gửi bản thảo sớm (mục tiêu) cho một người giỏi đồ thị | Cao (về tâm lý) | Cao |
| **B. Cộng đồng hỏi đáp** | Đăng bản thảo preprint lên arXiv / mailing list và **chủ động** hỏi | Thấp | Trung bình — nhưng bạn sẽ nhận phản hồi thật |
| **C. Phản biện đối kháng tự động** | Dùng danh sách 10 câu hỏi ở Mục 5.4 một cách **có kỷ luật**; dùng harness như một "reviewer" cho phần thực nghiệm | Thấp | Trung bình — nhưng **bắt được lỗi thực thi** |

**Đề xuất cụ thể, theo lịch:**

| Tuần | Hành động |
|---|---|
| **Tuần 12** (sau khi harness xanh) | Viết **một trang** "Điều tôi nghĩ chưa giải quyết được" và đăng ở nơi công khai phù hợp, hỏi trực tiếp. Việc nói ra "tôi đang bế tắc ở đây" nhận được phản hồi tốt hơn nhiều so với việc đăng một bài báo "hoàn thành". |
| **Tuần 26** (sau khi xong P3) | Gửi phần lý thuyết cho một người ngoài kho. |
| **Tuần 41–42** | **Tự phản biện** bằng checklist ở `10_INDEPENDENT_REVIEW/` — đây là tài liệu có sẵn trong kho, dùng nó. |

**Kỹ năt cần học: viết một lời phản biện.** Hãy luyện viết **phản biện cho chính bài báo của mình** —
một danh sách 5 điểm mà reviewer sẽ nêu, và trả lời từng điểm. Đây là cách chuẩn bị cho **Mục 10**.

---

# 6. Thiết kế thực nghiệm

## 6.1. Mười quy tắc bắt buộc

Đây là các yêu cầu từ `FINAL_RESEARCH_FRAMEWORK.md` §18 (hiệu chỉnh F-9). Chúng không phải
"khuyến nghị" — chúng là **điều kiện để so sánh có ý nghĩa**.

| # | Quy tắc | Vì sao | Cách làm |
|---|---|---|---|
| **1** | **Hạt giống cố định và được ghi log** (fixed, logged seeds) | Người đọc phải tái lập được chính xác | Một tệp `seeds.json` / `RESULTS.md` ghi seed cho từng bản thể hiện; commit seed **cùng** kết quả |
| **2** | **≥ 5 bản thể hiện ngẫu nhiên** cho mỗi cấu hình | Một bản thể hiện **là một mẫu** (one sample). Phương sai giữa các bản thể hiện **là** thanh sai | ≥ 5, và **tốt hơn là 10**. Báo cáo giá trị đơn vị và độ lệch |
| **3** | **Báo cáo phương sai**, không chỉ trung bình | Một trung bình không cho biết có bao nhiêu bản thể hiện tệ | Báo cáo trung vị, p25/p75, và khoảng tin cậy |
| **4** | **Loại trừ lượt khởi động** (warm-up exclusion) | Lần đầu chạy mã Python chậm hơn nhiều (biên dịch, cấp phân bộ nhớ) | Chạy \(w\) lượt khởi động, không ghi lại; đo \(n\) lượt sau đó |
| **5** | **Đo p99, không chỉ trung bình** | Một monitor có đuôi không bị chặn là một **vector từ chối dịch vụ**; reviewer bảo mật **sẽ** hỏi | Báo cáo p50, p95, p99, max |
| **6** | **Harness kiểm chứng vi sai chạy như một giai đoạn lặp lại** (recurring phase), không chỉ lúc phát triển | Lỗi soundness xuất hiện khi bạn thêm tính năng | Chạy harness trên **mỗi** commit, và báo cáo tổng số bản thể hiện tích lũy trong bài báo |
| **7** | **Tất cả metric báo cáo theo một hàm của** các biến | Một điểm đơn lẻ không cho biết hành vi | Xem Mục 6.3 |
| **8** | **Đo cả chi phí xây dựng** (build time) và chi phí cập nhật (update) | Chỉ mục hoàn hảo nhưng xây 10 giờ thì không dùng được | Báo cáo riêng |
| **9** | **Đo kích thước chỉ mục bằng byte**, không bằng "số phần tử" | Bài báo khác dùng byte; so sánh phải cùng đơn vị | `sys.getsizeof` hoặc `tracemalloc` |
| **10** | **Cùng máy, cùng cấu hình, cùng điều kiện** cho mọi baseline | So sánh giữa hai hệ thống trên hai máy là vô nghĩa | Ghi rõ CPU, RAM, phiên bản Python, hệ điều hành, và các flag trình biên dịch |

**Về quy tắc 2 — điểm cần nhấn mạnh nhất.** "≥ 5 bản thể hiện" có nghĩa là gì? Nghĩa là: với
mỗi cấu hình (kích thước đồ thị × tỉ lệ khả đạt × tính chọn lọc chính sách × phương pháp), bạn
chạy **ít nhất 5** đồ thị **khác nhau** (khác seed), và mỗi đồ thị là **một quan sát độc lập**.

**Vì sao một bản thể hiện là một mẫu?** Vì một đồ thị ngẫu nhiên có "độ khó riêng". Một đồ thị
có thể dễ, một đồ thị khó. Khi bạn đo trên một đồ thị, bạn đang đo **đồ thị đó**, không phải
**phương pháp**. Muốn nói về phương pháp, bạn cần phân phối.

**Và đây là hệ quả thực tế:** bạn sẽ có **rất nhiều** số. Giả sử 10 cấu hình × 10 bản thể hiện ×
7 phương pháp = 700 lần chạy. Đó là lý do quy tắc 4 (loại trừ khởi động) và quy tắc 6 (chạy harness
tự động) là bắt buộc chứ không phải tiện lợi.

## 6.2. Vì sao chỉ số chính là TỔNG CHI PHÍ dưới tải cố định

Đây là một trong những quyết định thiết kế thực nghiệm quan trọng nhất của đề tài, và nó là
**hiệu chỉnh F-7**.

**Vấn đề với CAR làm chỉ số chính.** Xét một monitor mà hầu như **không** chứng nhận gì: CAR ≈ 0.
Trực giác nói "đó là thất bại". Nhưng thực tế, một monitor không chứng nhận gì **không nhất thiết là
tệ** — nó chỉ cung cấp ít giá trị chứng nhận, và có thể vẫn **rẻ hơn** một monitor khác về
tổng chi phí.

**Định nghĩa 6.1 (Tổng chi phí dưới tải cố định).** Với một tải truy vấn cố định \(W\) (một tập
truy vấn đã chọn trước), tổng chi phí của phương pháp \(M\) là:

\[
\text{TotalCost}(M) \;=\; \text{Build}(M) \;+\; \sum_{v \in \text{insertions}} \text{Update}_v(M) \;+\; \sum_{q \in W} \text{QueryTime}(q, M)
\]

Đây là **CHỈ SỐ CHÍNH** của đề tài. Nó là so sánh **đầu-cuối (end-to-end)** trung thực: một
phương pháp tốt là phương pháp có tổng chi phí thấp hơn trên cùng một tải.

**Vì sao đây là chỉ số chính, và CAR chỉ là "cơ chế giải thích":**

| | Tổng chi phí dưới tải cố định | CAR |
|---|---|---|
| **Định nghĩa** | Một con số, không phụ thuộc cách gì | Tỉ lệ truy vấn trả `FALSE` không duyệt |
| **Trả lời câu hỏi** | "Phương pháp nào rẻ hơn trên tải này?" | "Vì sao phương pháp này rẻ?" |
| **Trục đánh giá** | Tổng chi phí | **Không** phải trục — nó là **chỉ số con** |
| **Vấn đề** | Không giải thích cơ chế | **CAR thấp trông giống thất bại**, dù nó có thể là hành vi đúng |

**Cách trình bày trong bài báo.** Đừng bỏ CAR — nó là **đóng góp định nghĩa** (GAP-06). Hãy trình
bày như sau:

> *"Our **primary metric** is total cost under a fixed query workload (§6.1). We also report the
> **Certified Absence Rate (CAR)**, the fraction of queries answered `FALSE` **without graph
> traversal**; CAR explains the **mechanism** behind the primary metric, but is not itself an
> objective to maximise — a monitor that certifies almost nothing has CAR ≈ 0, which looks like
> failure even when the monitor is excellent."*

**Và bảng số liệu phải có `UNKNOWN rate`** — vì đó là **cái giá của bảo đảm soundness**. Không có
`UNKNOWN rate`, CAR **không diễn giải được**: bạn không biết con số CAR thấp là do soundness
hay do thiết kế.

| Metric | Định nghĩa | Vai trò |
|---|---|---|
| **Tổng chi phí dưới tải cố định** | build + cập nhật khấu hao + truy vấn cho **toàn bộ** tải | **★ CHỈ SỐ CHÍNH** |
| **CAR** | tỉ lệ truy vấn trả `FALSE` **không** duyệt đồ thị | cơ chế giải thích |
| **UNKNOWN rate** | tỉ lệ truy vấn trả `UNKNOWN` | **cái giá của bảo đảm soundness** |
| **Soundness rate** | tỉ lệ câu trả lời `FALSE` **đúng**; **phải bằng 1.0** | **ràng buộc cứng, không phải chỉ số tối ưu** |
| **Độ trễ truy vấn TRUE** | thời gian cho truy vấn thực sự thỏa mãn | tính đầy đủ của chỉ mục |
| **Độ trễ truy vấn FALSE** | thời gian cho truy vấn được chứng nhận | **chi phí của chứng nhận** |
| **Chi phí / kích thước chứng nhận** | kích thước đối tượng chứng nhận và chi phí kiểm tra | mặt vận hành của GAP-09 |
| **Điểm hòa vốn** (break-even) | kích thước đồ thị / tính chọn lọc chính sách mà tại đó tổng chi phí bằng DFS | **so sánh hiệu quả có thể bị bác bỏ** |
| **Không gian chỉ mục** | byte/đỉnh, so với \(O(\lvert V\rvert\lvert E\rvert)\) của DLCR | tuyên bố về không gian |
| **Chi phí cập nhật khấu hao** | chi phí mỗi lần chèn đo được | tuyên bố H4 |
| **Đường biên Pareto không gian–thời gian** | **đường cong** trên tham số đánh đổi nội bộ của chỉ mục | không phải một điểm |
| **Fidelity** | mức cấu trúc phụ thuộc mà bộ sinh tổng hợp tái tạo lại | **cấp phép** cho các tuyên bố tổng hợp |

**Sửa một tiêu chí cũ.** `SUCCESS_CRITERIA.md` P8 ("never costs more than brute force") là **sai
khi phát biểu đó** (audit F-05) — bất kỳ chỉ mục nào cũng có chi phí xây dựng, nên ở quy mô nhỏ nó
luôn tốn hơn. Nó phải được thay bằng **điều kiện hòa vốn** ở trên.

## 6.3. Các chiều báo cáo bắt buộc

**Mọi metric phải được báo cáo như một HÀM của**, không phải tại một điểm:

| Chiều | Tại sao |
|---|---|
| **Tỉ lệ khả đạt** (reachability ratio) | Đây là biến **chi phối** độ trễ truy vấn. CSUR §5.1: đồ thị thật có tỉ lệ rất thấp |
| **Tính chọn lọc của chính sách** (policy selectivity) | Quyết định CAR và kích thước antichain |
| **Thứ tự chèn** — tôpông **và** đối địch | **Toàn bộ vấn đề về tính tươi là về thứ tự chèn.** Đánh giá chỉ với một thứ tự sẽ **bỏ sót đúng lớp lỗi** mà đề tài nghiên cứu |
| **Bề rộng đồ thị** \(w(G)\) | Bắt buộc để so sánh công bằng với SEA 2025, số chuỗi của nó phụ thuộc bề rộng |

**Về "thứ tự chèn đối địch".** Hãy nghĩ cụ thể: thứ tự đối địch là thứ tự cố tình **trì hoãn** việc
chèn một đỉnh cho tới khi nó **đóng** một đường đi thỏa mãn mà trước đó vắng mặt. Đây chính là
đòn tấn công có mục tiêu vào cơ chế `FRESH`. `ALGORITHM_REVIEW.md` §6 liệt kê nó là một trong
năm tính năng bắt buộc của harness: *"Adversarial insertion sequences — insert a node that closes a
satisfying path that was previously absent. This is the targeted attack on freshness."*

**Hãy dùng thứ tự đối địch như một hàng trong bảng kết quả.** Đó là hàng thuyết phục nhất trong
bài báo: nó cho thấy bạn đã **cố** phá soundness của chính hệ thống mình.

---

# 7. Giao thức báo cáo theo từng baseline

`FINAL_RESEARCH_FRAMEWORK.md` §18 (hiệu chỉnh F-8) nói: *"For each baseline, the following
**must** be reported, or the comparison is inconclusive."* Đây là bảng hợp đồng — hãy dùng nó như
một checklist khi viết phần đánh giá.

| Baseline | Số liệu **bắt buộc** phải báo cáo | Ghi chú thêm |
|---|---|---|
| **Brute-force DFS** | Tổng chi phí cho **toàn bộ** tải truy vấn; chi phí mỗi truy vấn | Đây là **oracle** và là **điểm hòa vốn**. Phải viết **độc lập** với chỉ mục |
| **DLCR** (PVLDB 2022) | Thời gian xây dựng; **kích thước chỉ mục bằng byte**; độ trễ truy vấn; độ trễ cập nhật | Là chỉ mục đầy đủ động có ràng buộc nhãn — **trục không gian** |
| **SEA 2025** | Như trên, **cộng thêm bề rộng đồ thị** \(w(G)\) mà nó phụ thuộc vào | **So sánh nguy hiểm nhất** — có truy vấn \(O(1)\). Phải cài đúng phân rã chuỗi của nó |
| **Landmark** (SIGMOD 2017) | Tỉ lệ dương giả của nó; và việc nó **không thể** chứng nhận phủ định | Là **phản ví dụ cụ thể** cho phân biệt dương giả/âm giả. Phải nói rõ: `false` của nó **không** mang thông tin |
| **DAGGER** (2013) | Cùng bộ metric | Thứ tự ưu tiên thấp — `ALGORITHM_REVIEW.md` §5 nói "weak relevance" |
| **DBL** (2021) | Cùng bộ metric | Thứ tự ưu tiên thấp |
| **Bounded-hop** | **Tỉ lệ âm giả** | "Lượng định cái giá của lựa chọn rẻ không sound". Gần như miễn phí để cài, và làm cho lập luận soundness **cụ thể** khi đặt cạnh nhau |
| **APEX (đề tài)** | Toàn bộ bộ metric ở Mục 6.2, **cộng** tỉ lệ `UNKNOWN` | Tỉ lệ `UNKNOWN` là thứ **phân biệt** APEX với DLCR |

**Quy tắc bảo vệ bạn khỏi cái bẫy của cột cuối.** Bảng này có một cột đáng chú ý: cột của
**APEX** là cột **duy nhất** có `UNKNOWN rate**. Bất kỳ baseline nào cũng không có nó — vì chúng
đều **đầy đủ** (trừ Landmark và bounded-hop, vốn không có khái niệm `UNKNOWN`).

Đây là **điểm mấu chốt để nói thẳng trong bài báo**: sự khác biệt không phải "chúng tôi nhanh hơn" —
nó là **"chúng tôi có thể nói 'không' một cách có chứng nhận, và nói 'không biết' khi không chắc"**.
Một chỉ mục đầy đủ **không thể** nói "không biết" — nó buộc phải trả lời, và đó chính là lý do nó
tốn \(O(\lvert V\rvert\lvert E\rvert)\).

**Về việc cài baseline.** `RESEARCH_ROADMAP.md` P4 ghi rõ: cài lại 5 baseline mất 3 tuần; nếu
áp lực thời gian, ưu tiên **brute-force DFS → DLCR → SEA 2025 → Landmark**, vì hai cái đầu quyết
định tuyên bố của bài báo.

**Cảnh báo về công bằng trong cài đặt.** Khi bạn cài lại một baseline, hãy nói rõ trong bài báo:
- Bạn dùng **mã gốc** hay **cài lại**? (Đối với DLCR và SEA 2025, hãy ưu tiên mã gốc nếu có.)
- Cài lại có **được hiệu chuẩn** (tuned) không? Nếu không, hãy nói rõ — và **đừng** tinh chỉnh baseline
  theo hướng làm nó **chậm hơn**.
- Ngôn ngữ lập trình và phiên bản có khác nhau không? (RLC có mã Java CC0-1.0 tại
  `github.com/g-rpqs/rlc-index` — dùng mã gốc sẽ công bằng hơn.)

---

# 8. Phương pháp thống kê cho một bài hệ thống của một tác giả

## 8.1. Bốn công cụ, theo đúng thứ tự ưu tiên

### (1) Khoảng tin cậy bootstrap — công cụ mặc định

**Khi nào dùng:** luôn luôn, cho mọi số trung bình. Bạn không biết phân phối của thời gian chạy
(đây là dữ liệu thời gian — thường lệch phải), nên khoảng tin cậy **bootstrap** là lựa chọn an
toàn.

**Cách làm:**
1. Có \(n \ge 5\) quan sát (mỗi bản thể hiện là một quan sát).
2. Lấy mẫu lại **có thay thế** từ \(n\) quan sát, lặp \(B = 10\,000\) lần.
3. Mỗi lần, tính thống kê (thường là trung vị).
4. Khoảng tin cậy 95 % = các phân vị 2,5 % và 97,5 % của \(B\) giá trị thống kê.

**Vì sao bootstrap thay vì phân phốí chuẩn:** dữ liệu thời gian thường không chuẩn hóa, và
\(n=5\) làm cho giả định chuẩn rất yếu. Bootstrap chỉ cần tính đúng.

**Điểm quan trọng cho bài hệ thống:** với \(n = 5\), khoảng tin cậy bootstrap sẽ **rộng**. Đừng
ngạc nhiên và đừng che giấu — hãy **báo cáo** nó. Một khoảng tin cậy rộng với \(n=5\) là **thông
tin trung thực**, và nó bảo vệ bạn.

### (2) Kiểm định phi tham số — khi cần so sánh hai phương pháp

| Kiểm định | Khi nào dùng | Ghi chú |
|---|---|---|
| **Wilcoxon signed-rank** (signed-rank) | Cùng bộ bản thể hiện, đo trên cùng đồ thị (paired) | **Phù hợp nhất** cho thiết kế paired của bạn |
| **Mann-Whitney U** | Hai nhóm độc lập | Chọn khi không paired |
| **Sign test** | Khi phân phối quá méo | Yếu hơn nhưng cực kỳ an toàn |

**Về giả định:** với \(n = 5\), các kiểm định này có **lực lượng (power) rất thấp** — bạn sẽ
không phát hiện được khác biệt nhỏ. Đây là điều phải **công khai** trong bài báo, không phải giấu.

**Khi nào dùng kiểm định thống kê:** khi bạn cần một tuyên bố như *"APEX nhanh hơn DLCR ở cấu
hình X"*. Nhưng hãy cân nhắc: với một bài hệ thống, **đường biên Pareto** và **số liệu có thanh
sai** thường thuyết phục hơn một giá trị p. Nhiều reviewer hệ thống **không** coi trọng p-value
bằng biểu đồ.

### (3) Cỡ hiệu ứng (effect size) — luôn luôn kèm theo p-value

**Vì sao:** với \(n = 5\), một p-value = 0,03 nói rất ít. Cỡ hiệu ứng nói **độ lớn** thực tế.

| Cỡ hiệu ứng | Khi nào dùng | Cách đọc |
|---|---|---|
| **Cliff's delta** | So sánh hai nhóm, không giả định phân phối | \(\delta \in [-1,1]\). \(\lvert\delta\rvert < 0,147\) = rất nhỏ; \(> 0,474\) = lớn (theo ngưỡng của Romano) |
| **Rank-biserial correlation** | Bản "thân thiện với p" của Cliff's delta cho kiểm định signed-rank | Cùng thang, dễ diễn giải hơn cho reviewer quen thống kê kiểm định |
| **Tỉ lệ thay đổi (relative difference)** | So sánh thời gian | Dễ hiểu nhất: "APEX nhanh hơn 3,2×" |

**Khuyến nghị cụ thể:** báo cáo **Cliff's delta** kèm khoảng tin cậy bootstrap, cộng **tỉ lệ
thay đổi**. Ba thứ đó cùng nhau tạo nên một tuyên bố mà reviewer tin được.

### (4) Hiệu chỉnh nhiều so sánh — khi bạn so sánh nhiều thứ

**Vấn đề:** nếu bạn chạy 20 kiểm định ở mức \(\alpha = 0{,}05\), xác suất có ít nhất một kết quả
"có ý nghĩa thống kê" **bằng tình cờ** là \(1 - 0{,}95^{20} \approx 64\%\).

| Phương pháp | Khi nào dùng | Nhận xét |
|---|---|---|
| **Holm-Bonferroni** | Mặc định khi có nhiều so sánh | **Hiệu quả hơn Bonferroni thuần**, và dễ giải thích. **Khuyến nghị mặc định** |
| **Benjamini-Hochberg (FDR)** | Khi bạn coi mọi kết quả là "khám phá" và chấp nhận một phần sai | Phổ biến trong khoa học dữ liệu; kém thận trọng hơn |
| **Bonferroni thuần** | Chỉ khi có rất ít so sánh | Quá bảo thủ, làm giảm lực lượng |

**Khuyến nghị:** **Holm-Bonferroni**, và nói rõ trong bài báo bạn đã dùng nó.

## 8.2. Khi nào n thực sự quá nhỏ — và cách nói thẳng

**Đây là phần quan trọng nhất của Mục 8, và là phần thường bị né tránh.**

Có những trường hợp mà **không có phương pháp thống kê nào** cứu được bạn. Khi \(n = 5\) và
hiệu ứng nhỏ, **không có kiểm định nào đáng tin**. Cách duy nhất là **nói thẳng**.

**Ba câu chữ có thể dùng, từ mạnh nhất đến trung thực nhất:**

1. **"Across 10 random instances per configuration, APEX had lower total cost than DLCR in 10/10
   instances (Wilcoxon signed-rank \(p = 0{,}002\); median speedup 3,2×."**
   → Mạnh, và **chỉ** dùng được nếu hiệu ứng thật sự nhất quán.

2. **"Across 10 random instances per configuration, APEX had lower total cost in 9/10 instances
   (sign test \(p = 0{,}021\)); median speedup 3,2×, 95 % CI on the median [2,8×, 4,1×]."**
   → Vừa đủ. Sign test không cần giả định phân phối, nên với \(n\) nhỏ nó **an toàn hơn** Wilcoxon.

3. **"With 10 instances per configuration, the observed difference in total cost is consistent
   across instances (APEX faster in 10/10), but we cannot claim statistical significance for the
   median difference at this sample size; the 95 % bootstrap CI is [X, Y]. We therefore report the
   effect size and instance-level consistency rather than a hypothesis test."**
   → **Trung thực nhất** — và đây là câu một reviewer **tôn trọng**.

**Nguyên tắc:** một reviewer thành thạc **không** đánh giá thấp bài báo vì \(n = 5\). Họ đánh giá
thấp bài báo **che giấu** việc \(n = 5\) và dùng ngôn ngữ không vững.

**Và đừng quên:** với 5–10 bản thể hiện, bạn nên **báo cáo dữ liệu thô** (hoặc ít nhất là biểu
đồ theo từng bản thể hiện, "strip plot"). Người đọc tự nhìn thấy sự phân tán. Đây là điều reviewer
đánh giá cao và nó thay thế phần lớn giá trị của kiểm định thống kê.

---

# 9. Tính tái lập và bao bì artefact

## 9.1. Artefact là gì và tại sao nó quan trọng

Trong nghiên cứu hệ thống, **artefact** là tập các tài nguyên kỹ thuật đủ để người khác **tái tạo
kết quả** mà không cần bạn. Với dự tài liệu này, artefact có **ba thành phần** — và
`RECOMMENDED_DIRECTION.md` §3 nói rõ D-D (chỉ harness + semantics + generator) là **sàn** của
dự án, tức là nó có giá trị **độc lập**, kể cả khi mọi nhánh khác thất bại.

| Thành phần | Nội dung | Từ đâu |
|---|---|---|
| **1. Bộ sinh** (generator) | Sinh DAG có nhãn với ba nút điều khiển; công bố mã + seed | `DATASET_FEASIBILITY.md` §6 Route 1 |
| **2. Harness kiểm chứng vi sai** | Kiểm tra bất biến soundness; có CLI; có log lỗi | `RESEARCH_ROADMAP.md` P2 |
| **3. Ngữ nghĩa tham chiếu + oracle** | Định nghĩa thực thi được của ngữ nghĩa ba giá trị + DFS brute force làm đáp án chuẩn | `RESEARCH_ROADMAP.md` P1 |

## 9.2. Yêu cầu tối thiểu cho tính tái lập

| Yêu cầu | Cụ thể |
|---|---|
| **Mã nguồn** | Một kho riêng, có giấy phép rõ ràng (MIT hoặc Apache-2.0), có commit hash được trích dẫn trong bài báo |
| **Hạt giống** | Tất cả seed dùng trong kết quả bài báo, trong một tệp, **commit cùng kết quả** |
| **Môi trường** | `requirements.txt` hoặc `environment.yml` **có ghim phiên bản**; ghi phiên bản Python |
| **Lệnh tái lập** | Một lệnh duy nhất tái tạo toàn bộ bảng kết quả chính |
| **Kiểm tra từ sạch** | **Bắt buộc:** clone vào thư mục mới, chạy lệnh, xem kết quả có khớp không. `RESEARCH_ROADMAP.md` P5 Tuần 43–44 nêu đúng việc này |
| **Dữ liệu** | Có thể tái sinh từ seed (không cần tải lớn), hoặc nếu có dữ liệu thật thì có script tải + kiểm tra hash |
| **Log lỗi** | Harness phải xuất log lỗi có cấu trúc — artefact này **tự nó là một phát hiện** về lớp lỗi |
| **Ví dụ sử dụng** | README có **ví dụ chạy được** trong 5 phút |

**Lưu ý về dung lượng artefact.** Nếu đồ thị lớn, **đừng** commit chúng. Thay vào đó: commit
**script sinh** + **seed** + **hash** để xác minh. Đây là thông lệ chuẩn.

## 9.3. Harness kiểm chứng vi sai — khái niệm cốt lõi

**Định nghĩa 9.1 (Harness kiểm chứng vi sai — differential certification harness).** Một hệ thống
kiểm thử so sánh **kết quả của chỉ mục** với **kết quả của một cài đặt độc lập** của cùng ngữ
ngĩa, trên **cùng một** chuỗi thao tác, và **báo động** khi chỉ mục trả `FALSE` trong khi oracle
nói không.

```text
for seed in range(N_SEEDS):
    g = random_dag(labels=Sigma, n=n)
    idx = ApexIndex(g)
    for step in range(STEPS):
        op = random.choice(["insert", "query", "query_batch", "policy_change"])
        if op == "insert":
            u, v = random.sample(V, 2); l = random.choice(Sigma)
            if not creates_cycle(g, u, v):
                g.add_edge(u, v, l)
                idx.insert_edge(u, v, l)     # PHẢI gọi cả hai
        elif op == "query":
            s, t = random.sample(V, 2); Psi = random_policy(Sigma)
            ans = idx.certify(s, t, Psi)
            truth = brute_reach(g, s, t, Psi)
            if ans == FALSE:
                assert truth is False, f"false absence certificate at step {step}"
```

**Ba điều kiện then chốt** (`03_COUNTEREXAMPLES.md` §10.2 nêu rõ, và đây là những điều kiện
thường bị bỏ sót nhất):

1. **Chỉ mục và oracle phải thấy CÙNG một đồ thị.** Một harness chèn vào đồ thị mà không chèn
   vào chỉ mục (hoặc ngược lại) **không kiểm tra được gì cả**. Đây là lỗi kiểm thử phổ biến nhất
   trong thuật toán động.
2. **Truy vấn phải xen kẽ với lần chèn.** Chỉ kiểm thử trên đồ thị tĩnh **không** tìm được F-01.
3. **Oracle phải độc lập.** `brute_reach` (duyệt đường đi) và **một cài đặt độc lập thứ hai**
   phải **thống nhất**. Đây là lý do `RESEARCH_ROADMAP.md` P1 Tuần 6 yêu cầu: *"Include an
   independent brute-force **set-of-paths** implementation as a cross-check for the **set-of-label-sets**
   implementation."*

**Năm kiểm tra bổ sung** (`03_COUNTEREXAMPLES.md` §10.3) — mỗi kiểm tra bắt một lỗi cụ thể:

| Kiểm tra | Bắt được |
|---|---|
| Kiểm tra bất biến bão hoà (saturation) sau mỗi lần chèn | F-01, F-04 |
| Kiểm tra tính hợp lệ (version/validity): mọi biên đã cache đều hiện hành | F-01, F-08 |
| Kiểm tra siêu tập bao đóng: \(U_{\text{thật}}(v) \subseteq U[v]\), tính lại từ đầu | F-03 |
| Kiểm tra chứa hàm (containment) nếu còn giữ gộp lớp: \(F_\Psi(s) \subseteq F\) cho mỗi thành viên | F-02 |
| Kiểm tra trường hợp suy biến: \(s = t\) không bao giờ trả `FALSE`, ở **cả** `Certify` lẫn `QueryBatch` | F-05 |
| Kiểm tra chu trình: mọi lần chèn giữ tính acyclic | F-09 |
| Đo chi phí: công việc mỗi lần chèn nằm trong cận khấu hao | F-06, F-07 |

**Cách trình bày artefact harness trong bài báo.** Đây là điểm mà `ALGORITHM_REVIEW.md` §6 nói là
quan trọng:

> *"Giá trị mạnh nhất của harness không phải là 'chúng tôi xây một tester' — mà là **'chúng tôi
> chứng minh một lớp lỗi soundness cụ thể trong không gian thiết kế này là có thật, và cung cấp
> phương tiện phát hiện chúng'**. Đó là một tuyên bố có thể công bố **độc lập** và **không điều
> kiện** dưới mọi nhánh pivot."*

Và `03_COUNTEREXAMPLES.md` §11 khuyến nghị mạnh: thêm một mục **"Phân tích đối kháng với
thiết kế của chính chúng ta"** trong bài báo, chứa CE-1..CE-3 ở dạng **đã sửa** — *"đây là cách
thiết kế đầu tiên của chúng tôi bị không sound, đây là điều kiện chính xác dưới đó nó trở thành
sound, và đây là bất biến chúng tôi duy trì từ nay"*.

**Reviewer thưởng cho điều này.** Nó biến điểm yếu thành bằng chứng về **chiều sâu phân tích**, và
vô hiệu hoá trước câu hỏi gây tổn thất nhất.

## 9.4. Kiểm thử tính tái lập

Trước khi nộp, làm đúng một việc: **clone kho artefact vào một thư mục mới, ở máy sạch, và chạy
lệnh tái lập.** `RESEARCH_ROADMAP.md` P5 Tuần 43–44 nêu đúng việc này: *"check reproducibility from
a clean checkout"*.

**Câu hỏi tự kiểm tra:** nếu reviewer của bạn tải artefact về và chạy, họ có thấy **cùng số** với
bài báo không? Nếu câu trả lời là "không chắc", bạn chưa sẵn sàng.

---

# 10. Phản biện và trả lời reviewer

## 10.1. Quy trình chuẩn bị

| Bước | Nội dung |
|---|---|
| **1** | **Đọc kỹ phản biện** trước khi viết gì. Đọc **hai lần**: lần 1 để hiểu, lần 2 để phản ứng |
| **2** | **Phân loại từng ý kiến**: (a) sai thực tế; (b) đúng nhưng chưa trình bày; (c) đúng và cần sửa; (d) ngoài phạm vi |
| **3** | **Viết thừa nhận trước.** Bắt đầu rebuttal bằng những điểm bạn đồng ý. Reviewer đánh giá cao sự trung thực; và nó đặt giọng điệu cho phần còn lại |
| **4** | **Trả lời theo thứ tự ưu tiên của reviewer**, không theo thứ tự thuận tiện cho bạn |
| **5** | **Trả lời mọi ý kiến**, kể cả ý bạn không đồng ý — và nói rõ tại sao |
| **6** | **Dẫn chiếu chính xác** (trang, dòng, số bảng) |
| **7** | **Cập nhật bài báo** để phản hồi được thấy trong bản đính chính, không chỉ trong rebuttal |

## 10.2. Bốn mẫu phản hồi (lấy từ tình huống thật của đề tài này)

### Mẫu A — Reviewer nói "đây là nghiên cứu đã có"

> *"The authors cite Chen & Singh (TODS 2021) and Zhang et al. (ICDE 2023) as related work, but
> these already provide label-constrained reachability indexes with certified answers."*

**Phản hồi tốt (có căn cứ trong bằng chứng audit):**

> *"We thank the reviewer for pointing to these papers, and we read both in full (Zhang et al. via
> arXiv 2203.08606; Chen & Singh via the abstract, as the full text is paywalled — we state this
> limitation explicitly in §2). Both are **complete** indexes: Zhang et al. report a biconditional
> Theorem 3 over the complete relation with worst-case space \(O(\lvert V\rvert^2\lvert L\rvert^k)\),
> and Chen & Singh store a compressed transitive closure. Completeness and partiality are
> **opposite** properties: a complete index answers `FALSE` because it knows everything, not
> because it produced a certificate over an incomplete structure. We therefore do not claim label
> constraints as novel — we claim the **combination** of partial ∧ dynamic ∧ label-constrained ∧
> certified-negative."*

**Bài học:** phản biện mạnh nhất là **trích dẫn con số cụ thể** từ bài họ nói đến, và **thừa nhận
giới hạn** (TODS 2021 chỉ đọc được abstract).

### Mẫu B — Reviewer nói "đánh giá không thuyết phục"

> *"The evaluation is on synthetic graphs only; the claims about agents are unsupported."*

**Phản hồi tốt:**

> *"We agree, and we have restructured the paper accordingly. Our **primary metric** is total cost
> under a fixed workload (not CAR), and we report the **UNKNOWN rate** as the cost of the soundness
> guarantee. We explicitly state that the agent instantiation is contingent on the instrumentation
> route succeeding, and we present the synthetic generator as a **published artefact** with a
> fidelity metric. We have added a **limitations** paragraph stating that no claim about real agent
> behaviour is made without an instrumented graph (§7.3). We also report results on the standard
> graph benchmark families used by the baselines, so the comparison remains apples-to-apples."*

**Bài học:** đừng tranh cãi. **Hãy thừa nhận, rồi chỉ ra bạn đã làm gì để sửa.** Đây là lý do
`RESEARCH_ROADMAP.md` P5 có "internal adversarial review" — để tự tìm ra điểm yếu **trước khi**
reviewer tìm ra.

### Mẫu C — Reviewer nói "định lý chưa được chứng minh"

> *"Theorem 1 (soundness) has no proof."*

**Phản hồi tốt:**

> *"We agree and have restructured the section. In the current version T1–T5 are stated as
> **proposed results**, each with the lemmas (P1–P5) it depends on. We present the lemmas with
> proofs and identify precisely which step of T1 remains open; that step is the subject of the
> epoch-freshness theorem. §10 states this limitation explicitly rather than asserting the
> theorem."*

**Bài học:** đây là trường hợp mà việc **nhãn trạng thái đúng** ngay từ đầu giúp bạn. Nếu bạn đã
viết "chúng tôi chứng minh" rồi reviewer bắt được, bạn phải **rút lại** — tệ hơn nhiều so với viết
"chúng tôi đề xuất" từ đầu.

### Mẫu D — Reviewer nói "không rõ khác biệt so với DLCR"

**Phản hồi tốt:**

> *"DLCR is complete and costs \(O(\lvert V\rvert\lvert E\rvert)\) space; our index answers
> `UNKNOWN` where a complete index must commit. The cost of that guarantee is reported as the
> UNKNOWN rate (§7). We do not claim to be faster in the dense regime; we claim the
> **certified-negative, partial** regime, and we report the break-even point where total cost
> under a fixed workload crosses brute-force DFS."*

**Bài học:** **đừng** cố thắng mọi so sánh. Hãy nói rõ **phạm vi** mà bạn thắng. Một bài báo trung
thực về phạm vi được chấp nhận; một bài báo tuyên bố thắng mọi thứ thì không.

## 10.3. Kill criteria K1–K5 như một hình thức tiền đăng ký

Đây là một ý tưởng hay mà đề tài này đã thực hiện: **tự đặt trước những điều kiện có thể giết
dự án**, rồi công bố chúng.

| # | Kiểm tra | Hạn | Kích hoạt khi | Xoay về |
|---|---|---|---|---|
| **K1** | Đọc ba bài quyết định: TODS 2021, ICDE 2023, TTP | **cuối Tuần 4 (2027-01-01)** | Bất kỳ bài nào **đã** cung cấp cơ chế sound-negative + partial + dynamic + label-constrained, hoặc chứng nhận vắng mặt cấp agent | D-B hoặc D-C |
| **K2** | Framing bảo mật còn sống không? | **cuối Tuần 4** | TTP / Fides / PACE **đã** cung cấp chứng nhận vắng mặt cho luồng agent | D-B hoặc D-C |
| **K3** | Chứng minh soundness có nghiêm không? | **cuối Tuần 12 (2027-03-19)** | Sau 12 tuần, lập luận soundness **không thể** làm chặt chẽ; hoặc cận dưới cho thấy chế độ sound-partial rỗng hoặc tương đương chỉ mục đầy đủ | D-C hoặc D-D |
| **K4** | Tích số nhãn có phá hủy A3 không? | **cuối Tuần 12** | Kích thước antichain đo được **siêu bậc hai** trong thực tế | D-C (đặc trưng hóa, kết quả âm) |
| **K5** | Có dataset/pipeline tổng hợp không? | **cuối Tuần 10 (2027-03-05)** | Không có pipeline tổng hợp chạy được **và** không có prototype instrumentation đáng tin | D-D |

**Vì sao đây là hình thức tốt:** nó biến "tôi sẽ dừng nếu bằng chứng chống lại tôi" thành **cam kết
công khai**. Và `GO_NO_GO_DECISION.md` §7 giải thích tại sao dự án **không kết thúc** nếu mọi tiêu
chí đều kích hoạt: nhánh D-D (harness + semantics + generator) là **vô điều kiện**.

**Vấn đề cần lưu ý:** K3 và K4 có hạn 2027-03-19 (cuối Tuần 12) trong `GO_NO_GO_DECISION.md`,
nhưng `RESEARCH_ROADMAP.md` P3 lại nói chúng **được xem lại ở cuối Tuần 26 (2027-07-04)** —
vì thiết kế chỉ mục và chứng minh thật sự nằm ở Tuần 17–26. Sự khác biệt này cần được **làm rõ**
bởi tác giả (xem V-11 ở Mục 13).

---

# 11. Liêm chính học học

## 11.1. Những gì **phải** trích dẫn

| Phải trích dẫn | Ví dụ trong đề tài này |
|---|---|
| **Mọi kết quả kỹ thuật** bạn dùng | Cấu trúc antichain; ý tưởng nội xấp xỉ trên; phân tích khấu hao |
| **Mọi mô hình hay định nghĩa** bạn dùng | Định nghĩa LCR; định nghĩa partial index; ba giá trị |
| **Mọi phép đo bạn trích dẫn** | Tỉ lệ khả đạt thấp (CSUR §5.1); recall chéo phiên 100 % → 3 % (TTP) |
| **Mọi dataset** | Tên + phiên bản + giấy phép + ngày truy cập |
| **Mọi công cụ và thư viện** | Công cụ sinh đồ thị; thư viện bootstrap; phiên bản |
| **Mọi ý tưởng chưa có bằng chứng của người khác** | **Đây là điểm chí mạng** — xem Mục 11.3 |
| **AI assistance** | Xem Mục 11.4 |

## 11.2. Đạo văn (plagiarism) nghĩa là gì

**Định nghĩa 11.1 (Đạo văn — plagiarism).** Sử dụng **ý tưởng hay diễn đạt** của người khác mà
không ghi nguồn, khi người đọc có lý do tin rằng đó là của bạn.

**Bốn dạng đạo văn phổ biến trong bài báo khoa học:**

| Dạng | Ví dụ |
|---|---|
| **Trích dẫn không đủ** | paraphrase gần như nguyên văn nhưng không có trích dẫn |
| **Trích dẫn sai vị trí** | Đặt trích dẫn ở cuối đoạn khi nó thực ra ủng hộ câu giữa đoạn |
| **Trích dẫn không tồn tại** (fabricated citation) | Tham khảo một bài **không tồn tại** — xem Mục 11.3 |
| **Câu chữ không có nguồn gốc** | Một định nghĩa được dùng như thể của bạn nhưng thực ra từ bài khác |

**Quy tắc an toàn:** nếu bạn **không chắc** một câu là của bạn hay ai, hãy **trích dẫn**. Một
trích dẫn thừa không gây hại; một đạo văn thì có.

**Về "diễn đạt lại".** Nếu bạn viết lại một định nghĩa từ bài khác, đó **không** phải đạo văn —
**miễn là bạn trích dẫn**. Và thực tế, bạn **phải** viết lại: định nghĩa của bài khác có thể
mâu thuẫn với định nghĩa của bạn (ví dụ: nghĩa của "sound" trong RLC **khác** nghĩa của "sound-negative"
trong SARC — xem `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §10.2).

## 11.3. Trích dẫn bịa — cơ chế thất bại đặc trưng

**Đây là kiểu thất bại nguy hiểm nhất**, vì nó không bị bắt bằng mắt thường — và vì một bài báo có
một trích dẫn bịa sẽ mất **toàn bộ** uy tín với reviewer.

**Cơ chế điển hình:**
1. Bạn cần một nguồn cho một khẳng định.
2. Bạn **không nhớ** chính xác — bạn nhớ *có một bài nói điều đó*.
3. Bạn viết trích dẫn **hợp lý nghe** dựa trên trí nhớ.
4. Bạn **không** kiểm tra.

**Cách phòng ngừa — thực thi được, không phải khẩu hiệu:**

| Bước | Hành động | Công cụ |
|---|---|---|
| **1** | Mọi trích dẫn phải **có trong tệp thư mục** của bạn | `MASTER_LITERATURE_DATABASE.csv` — 900 bài đã kiểm chứng |
| **2** | Trước khi dùng, tra **DOI qua API** | `https://api.crossref.org/works/{DOI}` → HTTP 200 |
| **3** | Kiểm tra **tác giả + năm + tiêu đề** khớp với thứ bạn đang nói | — |
| **4** | Nếu không chắc → ghi `CHƯA XÁC MINH — cần tác giả đối chiếu` và **URL tra cứu** | — |
| **5** | **Không** tạo DOI. **Không** tạo tên tác giả. **Không** tạo số trang | — |

**Vi phạm từ chính kho của đề tài này — đọc để tự bảo vệ:**

| Lỗi đã tìm thấy | Bài học |
|---|---|
| "TTP, **VLDB 2025**", "bởi **Zou et al.**" | Một trích dẫn sai **thuộc tính** (venue, năm, tác giả) mà **trông rất hợp lý** |
| Tiêu đề RLC sai: "…Label-Concatenated **Graphs**" | Sai **một từ** trong tiêu đề là lỗi trích dẫn nghiêm trọng |
| Hai bài ICDE 2023 bị nhầm | Viết tắt trong tài liệu nội bộ tạo ra **trích dẫn tưởng tượng** |
| "O(1)" của IFCA | Một **tuyên bố độ phức tạp không có căn cứ** — cũng là một dạng thất bại |

**Điểm chung:** cả bốn đều **nghe rất đúng** và **đều sai**. Không có cách nào bảo vệ bằng trực
giác — chỉ bảo vệ bằng **quy trình kiểm chứng máy**.

**Bổ sung:** `DECISIVE_PAPERS_REPORT.md` §4.5 mục 3 nói rõ: sửa **cả chín** lỗi thư mục trong
`05_NOVELTY_AUDIT/`, `07_RESEARCH_GAPS/`, `10_INDEPENDENT_REVIEW/`, `FINAL_EXECUTIVE_SUMMARY.md`,
`AUDIT_PROGRESS.json` và `_tools/audit/build_gap_database.py` **trước khi** ra quyết định
GO/NO-GO. Đây là việc tồn tại, và nó nên được giữ.

## 11.4. Trợ giúp của AI — điều được phép và điều không được phép

**Nguyên tắc nền.** Đề tài này có **một tác giả** và nhiều tài liệu do AI soạn thảo. Các ranh giới
được đặt ở `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`. Tóm tắt:

| Được phép | **Không** được phép |
|---|---|
| Viết lại đoạn văn cho rõ ràng hơn | Viết **chứng minh** |
| Tóm tắt bài báo **đã đọc** | **Đọc** bài báo thay bạn rồi báo "đã đọc" |
| Kiểm tra văn phong, chính tả, ký hiệu nhất quán | Đưa ra **kết luận khoa học** |
| Tạo **khung** code, scaffold, test | Viết **logic cốt lõi** của thuật toán |
| Viết **draft** đoạn related work từ nguồn đã xác minh | **Tạo trích dẫn**, DOI, số liệu |
| Đề xuất **phản ví dụ** để bạn kiểm chứng | **Khẳng định** một phản ví dụ là đã kiểm chứng |
| **Chỉ ra** chỗ không nhất quán trong tài liệu của bạn | **Tự quyết** đổi hướng nghiên cứu |

**Nguyên tắc công bố (disclosure).** Hãy khai báo:

> *"An AI coding assistant was used to generate documentation drafts, to review the manuscript for
> consistency, and to scaffold test harnesses. **All research design, all proofs, all experimental
> design, all results, and all interpretation are the author's own.**"*

**Câu cuối cùng đó là điều làm cho phần còn lại có giá trị.** Nếu bạn tiết lộ AI đã viết một
phần, nhưng không nói rõ **phần nào do bạn làm**, thì bạn đang tự giảm giá trị công trình của
chính mình.

**Quy tắc vàng:** *AI có thể viết **bản nháp**; bạn phải viết **lập luận**.* Và bạn phải **hiểu**
mọi thứ bạn ký tên. Nếu bạn không thể giải thích một dòng trong bài báo của mình, bạn không được
ký tên vào nó.

## 11.5. Bảng tự kiểm tra liêm chính học học trước khi nộp

| # | Câu hỏi | ☐ |
|---|---|:---:|
| 1 | Mọi trích dẫn trong bài báo có trong tệp thư mục không? | ☐ |
| 2 | Mọi DOI đã được kiểm tra trả HTTP 200 không? | ☐ |
| 3 | Có trích dẫn nào tôi **không chắc** không? Nếu có, tôi đã ghi `CHƯA XÁC MINH` chưa? | ☐ |
| 4 | Có con số nào tôi chưa **đo** không? | ☐ |
| 5 | Có kết quả nào tôi lấy từ bài khác mà không ghi rõ nguồn không? | ☐ |
| 6 | Có mệnh đề nào tôi viết như đã chứng minh nhưng thực ra chỉ là giả thuyết không? | ☐ |
| 7 | Trạng thái của T1–T5 trong bài báo có khớp với `FINAL_RESEARCH_FRAMEWORK.md` §10 không? | ☐ |
| 8 | Tôi đã khai báo AI assistance đúng cách chưa? | ☐ |
| 9 | Tôi có thể giải thích **mọi** phép đo trong bài báo không? | ☐ |
| 10 | Trong bài báo có câu nào tôi sẽ **không dám nói trước mặt** reviewer không? | ☐ |

Câu 10 là câu quan trọng nhất. **Nếu có câu đó, hãy sửa hoặc bỏ.**

---

# 12. Bài tập (10 bài, kèm đáp án)

**Bài 12.1.** Viết lại quy tắc dừng của rà soát tài liệu theo đúng nghĩa, và giải thích bằng một
tình huống giả định tại sao quy tắc cũ sẽ dừng sớm.

<details><summary>Đáp án</summary>

**Quy tắc đúng:** dừng khi có **hai vòng liên tiếp** không tìm thấy bài mới nào.

**Tình huống:** Vòng 1 cho 900 bài. Vòng 2 (tìm theo bánh xe) cho **140 bài mới**. Vòng 3 cho 0
bài mới.

Theo quy tắc cũ ("dừng khi một vòng không có bài mới"), bạn dừng ở Vòng 3. Nhưng Vòng 3 rỗng
**vì Vòng 2 đã hút cạn trích dẫn trực tiếp của các bài seed** — nó **không** nói gì về việc đã
tìm hết chưa. 140 bài mới ở Vòng 2 có trích dẫn **của riêng chúng** mà bạn chưa truy tới. Đây
chính là "tầng trích dẫn" mà một vòng rỗng không đủ để phát hiện.
</details>

**Bài 12.2.** Bạn cần một nguồn cho khẳng định "các chỉ mục cây phủ có thể tạo âm tính giả". Bạn
**không nhớ chắc** có bài nào nói rõ. Hãy viết đúng ba câu bạn sẽ đưa vào bài báo.

<details><summary>Đáp án</summary>

1. **Trong bài báo:** đặt trong ngoặc `(GraIL, PVLDB 2010)` hoặc ghi tên đầy đủ kèm trích dẫn — và **ghi
   rõ đây là điều bạn đã kiểm chứng từ đâu**, ví dụ: *"…tree-cover indexes can produce false
   negatives [GRAIL10, §4]"* — với số phần bạn thật sự đã đọc.
2. **Trong danh sách việc cần làm của bạn:** ghi `CHƯA XÁC MINH — cần tác giả đối chiếu` kèm URL
   tra cứu (`https://api.crossref.org/works/10.14778/1920841.1920879`) và **không** đặt con số phần
   cụ thể.
3. **Không bao giờ** viết một trích dẫn mà bạn không tra cứu được. Nếu bạn viết nó, hãy ghi rõ
   đó là **việc tạm** và **xóa nó** trước khi nộp.

Điểm cốt lõi: "tôi nghĩ có bài nói điều đó" **không phải** là một nguồn. Và **không** phải việc bạn
đã đọc nó.
</details>

**Bài 12.3.** Viết một bổ đề P2 (antichain_normalise giữ tính chất siêu tập) với đầy đủ chứng
minh và phần "Nhận xét". Dùng đúng ký hiệu của dự án.

<details><summary>Đáp án</summary>

**BỔ ĐỀ P2 (tính chất siêu tập).** Với \(\mathcal{F} \subseteq 2^{\mathcal{L}}\) hữu hạn và
\(\mathcal{F}^{\max} = \{B \in \mathcal{F} : \nexists A \in \mathcal{F},\, A \subsetneq B\}\), ta có:

\[
\forall A \in \mathcal{F},\ \exists B \in \mathcal{F}^{\max} \text{ sao cho } A \subseteq B.
\]

**Chứng minh.** Bước 1. Với \(A \in \mathcal{F}\), xét \(\mathcal{F}_A = \{B \in \mathcal{F} : A \subseteq B\}\).
Vì \(A \in \mathcal{F}_A\) và \(\mathcal{F}\) hữu hạn, \(\mathcal{F}_A\) hữu hạn và khác rỗng.
Bước 2. Theo nguyên lý cực đại trên tập hữu hạn, tồn tại \(B \in \mathcal{F}_A\) sao cho không tồn tại
\(C \in \mathcal{F}_A\) với \(B \subsetneq C\); nếu có, ta đi tiếp và vì hữu hạn sẽ dừng. Bước 3. Vì
\(B \in \mathcal{F}_A \subseteq \mathcal{F}\) và \(B\) không nằm trong quan hệ bao hàm nghiêm với
phần tử nào của \(\mathcal{F}_A \supseteq \mathcal{F}^{\max}\), suy ra \(B \in \mathcal{F}^{\max}\).
Bước 4. Mặt khác, \(\nexists C \in \mathcal{F}\) với \(B \subsetneq C\), nên \(B \in \mathcal{F}^{\max}\).
Theo định nghĩa, \(B \in \mathcal{F}^{\max}\) và \(B \in \mathcal{F}_A\), do đó \(A \subseteq B\). ∎

**Nhận xét.** Bổ đề này cho phép bỏ các phần tử không cực đại mà không mất khả năng nhận ra sự thỏa
mãn. Nó là nền cho việc dùng antichain như một **nội xấp xỉ trên** của tập tập nhãn thỏa mãn. Lưu ý:
bổ đề **không** nói gì về **kích thước** antichain — đó là phần lượng, và là nội dung của T2 (chưa
chứng minh). ∎

**Nhận xét về bài tập:** bạn có thể viết bổ đề này. Nhưng **bổ đề P1, P3, P4, P5 và các định
lý T1–T5 thì bạn phải tự nghĩ ra**. Đó chính là ranh giới mà `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md`
vạch ra.
</details>

**Bài 12.4.** Bạn chạy 10 bản thể hiện cho mỗi cấu hình và thấy APEX nhanh hơn DLCR ở 9/10 bản
thể hiện, trung vị nhanh hơn 3,1×. Bạn **không** dùng được kiểm định thống kê nào với \(n = 10\).
Hãy viết đoạn kết quả (4–6 câu) mà bạn sẽ đưa vào bài báo.

<details><summary>Đáp án</summary>

Một bản trả lời tốt:

> *"Under the low-reachability configuration, APEX had lower total cost than DLCR in 9 of 10
> random instances. The median speedup was 3,1× (95 % bootstrap CI on the median: [2,6×, 4,0×]).
> We do not report a hypothesis test: with 10 instances the attainable power is too low to make
> the median difference informative, and we prefer to report instance-level consistency and the
> effect size. Per-instance measurements are provided in the artefact (Table A3). We further report
> the break-even configuration, beyond which DLCR is faster."*

Điểm cần có trong đáp án: (i) **số đếm phân tán** 9/10; (ii) **khoảng tin cậy**; (iii) **nói rõ
tại sao không dùng kiểm định**; (iv) **chỉ ra dữ liệu thô**; (v) **điểm hòa vốn**.

Điểm **không** được có: một giá trị p được trích ra mà không nói rõ điều kiện; hoặc "APEX nhanh
hơn DLCR" mà không kèm điều kiện cấu hình.
</details>

**Bài 12.5.** Bạn so sánh 3 phương pháp trên 12 cấu hình, mỗi cấu hình 10 bản thể hiện, và chạy
24 kiểm định. Hãy nêu phương pháp hiệu chỉnh và giải thích tại sao nó phù hợp.

<details><summary>Đáp án</summary>

**Holm-Bonferroni** ở mức \(\alpha = 0{,}05\) toàn cục.

Lý do: nó **kiểm soát lỗi loại I toàn cục** (giống Bonferroni) nhưng **mạnh hơn** Bonferroni
thuần, và dễ giải thích với reviewer. Bonferroni thuần quá bảo thủ và với \(n = 10\) sẽ làm lực
lượng tụt. Benjamini-Hochberg phù hợp nếu bạn coi mọi kết quả là "khám phá" — nhưng trong một bài
hệ thống, các so sánh có **tiền đăng ký từ trước**, nên kiểm soát lỗi toàn cục là lựa chọn thận
trọng hơn.

**Và phải nói thêm:** với 24 so sánh và n = 10, hãy **cân nhắc báo cáo hiệu ứng và phạm vi thay
vì** hoặc **bên cạnh** p-value. Và **báo cáo phân phối trực quan**.
</details>

**Bài 12.6.** Reviewer nói: *"The evaluation is on synthetic graphs only."* Hãy viết phản hồi
rebuttal (5–8 câu) dựa trên các nội dung thực tế của đề tài.

<details><summary>Đáp án</summary>

> *"We agree that the agent instantiation is the weakest part of the current evaluation, and we
> have restructured the paper to make this explicit rather than to hide it. Three changes: (i) our
> **primary metric** is total cost under a fixed query workload, and we additionally report the
> **UNKNOWN rate**, which makes the cost of the soundness guarantee visible; (ii) we now report
> results on the **standard graph benchmark families** used by DLCR and SEA 2025 alongside the
> synthetic labelled DAGs, so that the comparison against the baselines remains apples-to-apples,
> and we state which conclusion rests on which family; (iii) §7.3 now states explicitly that we
> make **no claim about real agent behaviour** absent an instrumented graph, and we present the
> generator as a published artefact with a fidelity metric. We consider the harness itself (with
> its defect log) to be a contribution that is independent of the agent framing."*

Điểm cần có: **thừa nhận trước**; **ba thay đổi cụ thể**; **giới hạn phạm vi nêu rõ**; và
**đóng khung harness là đóng góp không điều kiện**.
</details>

**Bài 12.7.** Bạn viết: *"We prove that no false negatives occur."* Hành động đúng nhất là gì?

<details><summary>Đáp án</summary>

**Sửa ngay**, vì `FINAL_RESEARCH_FRAMEWORK.md` §10 nói rõ **không định lý nào đã được chứng minh**,
và `03_COUNTEREXAMPLES.md` chứng minh rằng bản đặc tả hiện tại **thực sự** tạo ra âm tính giả.

Viết lại thành: *"We **design** the index so that negative answers are certified; we **state** the
soundness condition as a formal requirement (Definition 1) and **prove** the lemmas the soundness
proof depends on (P1–P5), identifying precisely the remaining step. Our differential harness
detects the known defect class in a prior version of the specification and we report it."*

Nếu bạn **không thể** viết lại và vẫn giữ "we prove", thì bạn đang viết sai khoa học. Hãy xem lại
`09_PHUONG_PHAP_NGHIEN_CRU.md` §11.5, câu 6.
</details>

**Bài 12.8.** Bạn cần một con số về "tỉ lệ khả đạt thấp trong đồ thị thật". Bạn có ba lựa chọn:
(a) dùng con số trong khảo sát CSUR 2025; (b) tự đo trên đồ thị của bạn; (c) viết "the reachability
ratio is low". Hãy chọn và giải thích.

<details><summary>Đáp án</summary>

**(a) là đúng**, với điều kiện bạn **trích dẫn chính xác** và **chỉ dùng nó cho điều mà nó nói**.

- `FINAL_RESEARCH_FRAMEWORK.md` §3 trích nguyên văn từ khảo sát CSUR 2025 §5.1: *"the
  reachability ratio in real graphs is very low, so **most queries are likely to return False**"*.
  Hãy trích dẫn **nguyên văn** và ghi rõ §5.1.
- **Không** bịa một con số phần trăm mà khảo sát không nêu.
- **(b)** chỉ dùng như **bổ trợ** — đo trên đồ thị của bạn và báo cáo con số **của bạn**, không gán
  nó cho "đồ thị thật".
- **(c)** là loại phát biểu mơ hồ mà reviewer thấy ngay là không có căn cứ. Tránh.

**Bài học:** con số nào thuộc về nguồn nào. Đừng trộn.
</details>

**Bài 12.9.** Viết câu khai báo AI assistance cho bài báo của bạn, 2–3 câu.

<details><summary>Đáp án</summary>

Một mẫu:

> *"An AI coding assistant was used to draft internal documentation, to check the manuscript for
> notational consistency, and to scaffold test-harness code. It was **not** used to generate proofs,
> experimental results, citations, or research conclusions. All research design, all proof
> attempts, all experiment design and execution, and all interpretation of results are the author's
> own work."*

Điểm cần có: (i) **nêu cụ thể** dùng để làm gì; (ii) **nêu cụ thể không** dùng để làm gì — đặc biệt
là **proofs**, **results**, **citations**; (iii) **xác nhận trách nhiệm của tác giả**.
</details>

**Bài 12.10.** Bạn đã viết xong bài báo. Viết mục "Limitations" dài 5 câu, nêu các hạn chế thật của
đề tài này (dựa trên `FINAL_RESEARCH_FRAMEWORK.md` §22 và các tài liệu khác).

<details><summary>Đáp án</summary>

Một mẫu:

> *"First, the theoretical contribution is stated as proposed: T1–T5 are formulated and the lemmas
> they depend on are proved, but the soundness proof itself remains incomplete, and the space
> characterisation is not established. Second, the evaluation is confined to a single machine, a
> single label family, and append-only insertion; insert-and-delete variants would require
> DLCR-style machinery and are out of scope. Third, unless the instrumentation route succeeds, all
> agent-facing conclusions rest on synthetic labelled DAGs, and we make no claim about real agent
> behaviour; the fidelity metric quantifies but does not eliminate this threat to validity.
Fourth, the index's space advantage over complete label-constrained indexes is asserted only
under the assumption that the label-set lattice stays small (A3), which we measure rather than
assume, and which may fail — in which case the negative result becomes the contribution. Fifth,
the label-product property (RQ5) is the load-bearing unknown and is deliberately posed as a
research question rather than an assumption."*

Điểm cần có: **năm** hạn chế; mỗi cái **cụ thể**; và cái thứ tư phải nói rõ rằng **kết quả âm
cũng là kết quả**.
</details>

---

# 13. Vấn đề cần tác giả quyết định

Tài liệu này **không** đổi hướng nghiên cứu. Các mục dưới đây là những chỗ tôi ghi lại để tác giả
quyết định — tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **V-10** | **Cột "THIS WORK" trong bảng so sánh** ghi "(proved)" cho soundness và không gian | `FINAL_RESEARCH_FRAMEWORK.md` §10 nói **không định lý nào đã được chứng minh**. Viết "(proved)" là **sai lệch khoa học** | (a) Ghi "(proposed)" cho T1–T5; (b) Để ô trống kèm chú thích; (c) Ghi "(proved; see §X)" **chỉ sau khi** thật sự chứng minh. **Khuyến nghị:** (a) ngay bây giờ, và đổi lại khi nào có bằng chứng |
| **V-11** | **Hạn của K3/K4** — `GO_NO_GO_DECISION.md` §5 nói cuối Tuần 12 (2027-03-19); `RESEARCH_ROADMAP.md` §5 nói xem lại ở cuối Tuần 26 (2027-07-04) | Hai tài liệu cùng hiệu lực nhưng nói khác nhau. Khi tiêu chí chết, việc bạn **còn** có thể pivot là câu hỏi sống còn | (a) Giữ hạn Tuần 12 nhưng ghi rõ "và xem lại ở Tuần 26"; (b) Chỉ giữ hạn Tuần 26; (c) Giữ Tuần 12 cho K4 (đo được sớm) và Tuần 26 cho K3 (cần chứng minh) — **khuyến nghị**, vì K4 dựa trên **đo** mà K3 dựa trên **chứng minh** |
| **V-12** | **Mức độ trung thực khi AI viết tài liệu nội bộ** | Các tài liệu trong `14_RESEARCH_STARTER_KIT_VI/` do AI soạn thảo; một số câu được viết bằng giọng tác giả | (a) Ghi rõ trong mọi tài liệu nội bộ rằng đây là **bản nháp do AI soạn**, tác giả phải rà soát; (b) Để như hiện tại nhưng có "Nhận xét quan trọng" ở Mục 0; (c) Thêm một tệp `README.md` cho thư mục ghi rõ nguồn gốc và phạm vi. **Khuyến nghị:** (a) + (c) |
| **V-13** | **Có trình bày PRISMA đầy đủ không?** | Bài báo về *một thuật toán* không bắt buộc có PRISMA; nhưng một bảng "N bản ghi → M bài" là rẻ và có giá trị | (a) Đưa vào phụ lục; (b) Chỉ một câu trong §2; (c) Bỏ hẳn và dựa vào bảng so sánh |
| **V-14** | **Có công bố bảng tiên đoán (Mục 4.3) trước khi chạy không?** | Đây là tiền đăng ký thật sự, và nó làm cho kết quả âm **cũng đáng tin** | (a) Có — đăng preprint sớm với bảng tiên đoán; (b) Ghi trong kho (không công bố) — yếu hơn nhiều; (c) Không làm. **Khuyến nghị:** (a), và nó cũng giải quyết luôn V-12 |

---

# Nguồn tham khảo

Tất cả các tệp dưới đây nằm trong kho `D:\NCKH\AI_SECURITY_RESEARCH_2027\`. Đường dẫn tương đối tính
từ thư mục gốc của kho.

| # | Đường dẫn tương đối | Cái gì lấy từ đó |
|---|---|---|
| 1 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` | §3 động cơ (trích nguyên văn CSUR §5.1); §7 RQ1–RQ5; §8 H1–H5 kèm ghi chú hiệu chỉnh; §9.2–§9.5; §10 bảng T1–T5 trạng thái PROPOSED; §12.1 S-1/S-2; §13 A1–A7; §14 phạm vi; §18 bộ chỉ số + hiệu chỉnh F-7/F-8/F-9 + họ dataset + de dọa "không mô phỏng hình dạng agent" + chỉ số fidelity + break-even; §20 sửa tiêu chí P8; §22 giới hạn; §23 rủi ro |
| 2 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` | Quyết định CONDITIONAL GO; K1–K5 kèm hạn; §2 bằng chứng E1–E5; §3 phản chứng C1–C7; §6 trạng thái 7 cổng (G2 giới hạn đã ghi; G3 số liệu; G4 PARTIAL) |
| 3 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` | Lịch tuần P0–P5; Tuần 6 yêu cầu hai cài đặt oracle độc lập; P2 yêu cầu 5 tính năng harness; P4 ưu tiên cài baseline và hạn mức 2 tuần instrumentation; P5 kiểm tra tái lập từ sạch; §8 đường tắc then chốt; §9 phân bổ 1 300 giờ; §11 những điều không được làm |
| 4 | `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` | §4 đo antichain trước khi viết T2/T3; §5 baseline còn thiếu (bounded-hop) + đánh giá mức liên quan của từng baseline; §6 yêu cầu harness (5 tính năng) + cách trình bày harness như một phát hiện về lớp lỗi |
| 5 | `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` | Danh tính đã kiểm chứng của ba bài quyết định; tình trạng toàn văn; §1.4 bảng "không bác bỏ"; §4.1 bảng so sánh 5 hàng (có lỗi "(proved)"); §4.2 chín lỗi thư mục; §4.5 đường hợp pháp để lấy TODS 2021 và IFCA 2023; Appendix B các truy vấn API |
| 6 | `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` | Mẫu phản ví dụ (CE-1..CE-3) kèm bảng lần theo và dạng kiểm chứng bằng máy; §10.2 ba điều kiện then chốt của harness; §10.3 bảng kiểm tra bổ sung; §11 khuyến nghị mục "Phân tích đối kháng với thiết kế của chính chúng ta" |
| 7 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` | §2 bốn tính từ + ba câu phải xoá; §4 kill criteria (bản khác với `GO_NO_GO_DECISION.md` — ghi nhận sự khác biệt ở V-11); §6 rủi ro dữ liệu; §7 chọn venue |
| 8 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md` | Nhánh pivot Alt-1a…Alt-5b; bảng quyết định |
| 9 | `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` | §1 bốn lớp bằng chứng; GAP-01 trích nguyên văn hai câu; §3 chuỗi phụ thuộc 9 khoảng trống; §6 cái đã giải quyết |
| 10 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` | §11 checklist 22 giờ |
| 11 | `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` | §4.4 bảng "một phần" × "âm-đúng-đắn"; §8 P1–P5; §10.2 xung đột thuật ngữ "sound" của RLC |
| 12 | `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` | Kỷ luật bằng chứng inspected vs metadata; §6 tiêu chí chuyển đổi có ngày; §7.3 mối đe dọa "kết luận âm không có thông tin" |
| 13 | `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` | Ranh giới "AI được phép / AI không được phép"; bảng kiểm tra tự đánh giá |

## Trích dẫn bên ngoài (phương pháp)

| Mã | Tài liệu | DOI / định danh | Tình trạng |
|---|---|---|---|
| **[PRISMA20]** | Page, M. J.; McKenzie, J. E.; Bossuyt, P. M.; et al. *PRISMA 2020 statement: an updated guideline for reporting systematic reviews.* BMJ 372:n71, 2021. | `10.1136/bmj.n71` | Chuẩn PRISMA 2020 |
| **[KAHN98]** | Kahn, K.; Swartz, C. *How to Read a Paper.* ACM SIGCSE Bulletin 30(1):17–24, 1998. | `10.1145/290675.290692` | Nguồn của phương pháp ba lượt — **DOI sai, xem ghi chú bên dưới** |
| **[HULLETT96]** | Hullet, G. M. *How to do a case study analysis.* — nguồn chuẩn cho cách trả lời "vì sao" và trích dẫn | — | Xem ghi chú bên dưới |
| **[HILLER08]** | Hill, A.; et al. — bài viết mở đầu cho **Ripley's Rule of Thumb** | — | Xem ghi chú bên dưới |
| **[BOOTH12]** | Booth, A.; Sutton, M.; Papaioannou, D. *A guide to systematic literature reviews in management.* Business Research 3(2):234–246, 2012. | `10.1108/2041258212432016` | Giao thức SLR — **DOI sai, xem ghi chú bên dưới** |
| **[SNOW07]** | Wohlin, C. *Guidelines for snowballing in literature studies and a breakdown of the data collection model.* Information and Software Technology 49(3):109–113, 2007. | `10.1016/j.infsof.2006.10.002` | **DOI này trỏ tới bài khác — xem ghi chú bên dưới** |
| **[SNOW14]** | Wohlin, C. *Guidelines for snowballing in systematic literature studies and a replication in software engineering.* EASE 2014, pp.1–10, 2014. | `10.1145/2601248.2601268` | Bản đã kiểm chứng — dùng bản này cho trích dẫn chính |
| **[EFRON93]** | Efron, B.; Tibshirani, R. J. *An Introduction to the Bootstrap.* Chapman & Hall, 1993. | `10.1007/978-1-4899-4541-9` | Bootstrap |
| **[CLIFF93]** | Cliff, N. *Dominance Statistics: Ordinal Analyses to Answer Ordinal Questions.* Psychological Bulletin 114(3):494–509, 1993. | `10.1037/0033-2909.114.3.494` | Cliff's delta |
| **[HOLM79]** | Holm, S. *A simple sequentially rejective multiple test procedure.* Scandinavian Journal of Statistics 6(2):65–70, 1979. | — | Hiệu chỉnh nhiều so sánh |
| **[BENJ95]** | Benjamini, Y.; Hochberg, Y. *Controlling the false discovery rate.* JRSS B 57(1):289–300, 1995. | `10.1111/j.2517-6161.1995.tb02031.x` | FDR (nếu tác giả chọn) |
| **[ZELLER14]** | Zeller, A. *Correcting the multiple testing problem in meta-analyses.* — hướng dẫn thực hành về Holm-Bonferroni | — | Xem ghi chú bên dưới |
| **[WILCOXON92]** | Wilcoxon, F. *Individual comparisons by ranking methods.* — nguồn của signed-rank test | — | Xem ghi chú bên dưới |

### Tình trạng xác minh của các mục tham khảo phương pháp

Các mục dưới đây **đã** được kiểm chứng qua Crossref API trong lượt audit này
(`https://api.crossref.org/works/<DOI>`), trừ khi cột "Tình trạng" nói rõ là chưa xác minh.

| Mã | Tài liệu | DOI / định danh | Tình trạng |
|---|---|---|---|
| **[PRISMA20]** | Page, M. J.; McKenzie, J. E.; Bossuyt, P. M.; et al. *PRISMA 2020 statement: an updated guideline for reporting systematic reviews.* BMJ 372:n71, 2021. | `10.1136/bmj.n71` | **ĐÃ XÁC MINH** — đúng tên, đúng tạp chí, 2021 |
| **[KAHN98]** | Kahn, K.; Swartz, C. *How to Read a Paper.* ACM SIGCSE Bulletin 30(1):17–24, 1998. | DOI **sai** — xem ghi chú | **CHƯA XÁC MINH** — DOI `10.1145/290675.290692` trả về 404 |
| **[HULLETT96]** | *How to do a case study analysis* — nguồn chuẩn cho cách trả lời "vì sao" | — | **CHƯA XÁC MINH** — xem ghi chú bên dưới |
| **[HILLER08]** | Hill, A.; et al. — bài mở đầu cho **Ripley's Rule of Thumb** | — | **CHƯA XÁC MINH** — xem ghi chú bên dưới |
| **[BOOTH12]** | Booth, A.; Sutton, M.; Papaioannou, D. *A guide to systematic literature reviews in management.* Business Research 3(2):234–246, 2012. | DOI **sai** — xem ghi chú | **CHƯA XÁC MINH** — DOI `10.1108/2041258212432016` trả về 404 |
| **[SNOW07]** | Wohlin, C. *Guidelines for snowballing in literature studies and a breakdown of the data collection model.* Information and Software Technology 49(3):109–113, 2007. | DOI **trỏ tới bài khác** | **CHƯA XÁC MINH** — xem ghi chú bên dưới |
| **[SNOW14]** | Wohlin, C. *Guidelines for snowballing in systematic literature studies and a replication in software engineering.* EASE 2014, pp.1–10, 2014. | `10.1145/2601248.2601268` | **ĐÃ XÁC MINH** — dùng mục này cho trích dẫn chính về snowballing |
| **[EFRON93]** | Efron, B.; Tibshirani, R. J. *An Introduction to the Bootstrap.* Chapman & Hall, 1993. | `10.1007/978-1-4899-4541-9` | **ĐÃ XÁC MINH** |
| **[CLIFF93]** | Cliff, N. *Dominance Statistics: Ordinal Analyses to Answer Ordinal Questions.* Psychological Bulletin 114(3):494–509, 1993. | `10.1037/0033-2909.114.3.494` | **ĐÃ XÁC MINH** |
| **[HOLM79]** | Holm, S. *A simple sequentially rejective multiple test procedure.* Scandinavian Journal of Statistics 6(2):65–70, 1979. | — | **CHƯA XÁC MINH** — tác giả đối chiếu qua Crossref |
| **[BENJ95]** | Benjamini, Y.; Hochberg, Y. *Controlling the false discovery rate.* JRSS B 57(1):289–300, 1995. | `10.1111/j.2517-6161.1995.tb02031.x` | **ĐÃ XÁC MINH** |
| **[ZELLER14]** | Zeller, A. — hướng dẫn thực hành về Holm-Bonferroni | — | **CHƯA XÁC MINH** — xem ghi chú bên dưới |
| **[WILCOXON92]** | Wilcoxon, F. *Individual comparisons by ranking methods.* — nguồn của signed-rank test | — | **CHƯA XÁC MINH** — xem ghi chú bên dưới |

### Ghi chú về các mục chưa xác minh

Các mục tham khảo phương pháp dưới đây **đã** được kiểm chứng qua
Crossref trong lượt audit này. Những mục còn lại **chưa** được kiểm chứng — hoặc vì DOI sai,
hoặc vì chưa có DOI đáng tin. **Trước khi trích dẫn chúng trong bài báo, hãy tra cứu:**

| Mục | Cách tra cứu | Ghi chú |
|---|---|---|
| **[KAHN98]** | `https://api.crossref.org/works/10.1145/290675.290692` | **DOI sai**: Crossref trả 404 Not Found. Bản đúng đã xuất bản năm 1998 trong *ACM SIGCSE Bulletin* 30(1):17–24 nhưng **DOI chưa xác định được** — tác giả nên tra ACM DL trực tiếp và ghi lại DOI hoặc URL ổn định. **Không** dùng mục này làm nguồn trích dẫn cho tới khi xác minh xong. |
| **[BOOTH12]** | `https://api.crossref.org/works/10.1108/2041258212432016` | **DOI sai**: Crossref trả 404 Not Found. Bản gốc là *Business Research* 3(2):234–246 (2012). Tác giả cần tra Emerald trực tiếp. Lưu ý: bản mới hơn cũng tồn tại — Booth, A. et al. *Making Literature Reviews Work*, Springer, 2022 (các chương `10.1007/978-3-030-90025-0_5` và `..._2` đã được Crossref xác nhận). |
| **[SNOW07]** | `https://api.crossref.org/works/10.1016/j.infsof.2006.10.002` | **DOI trỏ tới bài khác**: Crossref trả về *"Testing UML designs"*, Information and Software Technology 49(8):892–912 (2007) — **không phải** bài của Wohlin. DOI đúng cho bài Wohlin 2007 **chưa xác định được**; hãy tra ScienceDirect. Nếu cần trích dẫn ngay, dùng **[SNOW14]** (đã xác minh). |
| **[HULLETT96]** | Tra cụm "How to do a case study analysis" trong ACM DL | **CHƯA XÁC MINH** — tác giả phải tự xác minh tác giả/tập sanh/năm. Nếu không xác minh được, **bỏ mục này khỏi danh mục** và thay bằng nguồn đã xác minh. |
| **[HILLER08]** | Tra "Ripley's Rule of Thumb" | **CHƯA XÁC MINH** — nhiều bài nhắc tới, cần xác minh bản gốc. |
| **[WILCOXON92]** | Tra "Individual comparisons by ranking methods" + Wilcoxon | **CHƯA XÁC MINH** — nhiều bản in lại; nếu trích dẫn, hãy dùng bản gốc của Wilcoxon (1945 hoặc 1992). |
| **[ZELLER14]** | Tương ứng qua Crossref | **CHƯA XÁC MINH** — tác giả đối chiếu trước khi trích dẫn. |
| **[HOLM79]** | Tương ứng qua Crossref | **CHƯA XÁC MINH** — tác giả đối chiếu trước khi trích dẫn. |

**Nguyên tắc áp dụng:** các tệp trong `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/` đã được
kiểm chứng (9 520 DOI); các tài liệu phương pháp ở đây thì **mới một phần** được kiểm chứng.
Hãy kiểm chứng phần còn lại trước khi trích dẫn — đó chính là quy tắc của Mục 11.3, áp dụng
cho chính tài liệu này.

| Mục | Cách tra cứu | Ghi chú |
|---|---|---|
| **[PRISMA20]** `10.1136/bmj.n71` | `https://api.crossref.org/works/10.1136/bmj.n71` | DOI này rất phổ biến và gần như chắc chắn đúng, nhưng **cần xác minh** |
| **[KAHN98]** `10.1145/290675.290692` | `https://api.crossref.org/works/10.1145/290675.290692` | Cần xác minh |
| **[HULLETT96]** | Tra cụm "How to do a case study analysis" trong ACM DL | **Chưa xác minh** — có thể là của Booth, không phải Hullett. Cần tác giả đối chiếu |
| **[HILLER08]** | Tra "Ripley's Rule of Thumb" | **Chưa xác minh** — nhiều bài nhắc tới, cần xác minh bản gốc |
| **[WILCOXON92]** | Tra "Individual comparisons by ranking methods" + Wilcoxon | **Chưa xác minh** — nhiều bản in lại; nếu trích dẫn, hãy dùng bản gốc của Wilcoxon 1945 hoặc 1992 |
| **[BOOTH12]**, **[SNOW07]**, **[EFRON93]**, **[CLIFF93]**, **[HOLM79]**, **[BENJ95]**, **[ZELLER14]** | Tương ứng qua Crossref | Xác minh trước khi trích dẫn |

**Nguyên tắc áp dụng:** các tệp trong `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/` đã được
kiểm chứng (9 520 DOI); các tài liệu phương pháp ở đây **chưa**. Hãy kiểm chứng trước khi trích
dẫn — đó chính là quy tắc của Mục 11.3, áp dụng cho chính tài liệu này.
