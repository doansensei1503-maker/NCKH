# 23. Công việc chỉ tác giả phải tự thực hiện

**Dự án:** SARC / APEX — *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
**Bộ tài liệu:** `14_RESEARCH_STARTER_KIT_VI/`
**Ngày lập:** 2026-12-04
**Người đọc:** chính tác giả (một người, một tay), và bất kỳ ai hỗ trợ kỹ thuật cho tác giả.

---

## Mục lục

- [0. Vì sao tài liệu này tồn tại](#0-vì-sao-tài-liệu-này-tồn-tại)
- [1. Nguyên tắc phân định trách nhiệm](#1-nguyên-tắc-phân-định-trách-nhiệm)
- [2. Lịch trình tổng thể và các mốc chặn](#2-lịch-trình-tổng-thể-và-các-mốc-chặn)
- [3. Giai đoạn 0 — Chuẩn bị (Tuần 1–4)](3-giai-đoạn-0--chuẩn-bị-tuần-14-2027-01-04--2027-01-31)
- [4. Giai đoạn 1 — Ngữ nghĩa và oracle (Tuần 5–8)](4-giai-đoạn-1--ngữ-nghĩa-và-oracle-tuần-58-2027-02-01--2027-02-28)
- [5. Giai đoạn 2 — Bộ chứng nhận (Tuần 9–16)](5-giai-đoạn-2--bộ-chứng-nhận-tuần-916-2027-03-01--2027-04-16)
- [6. Giai đoạn 3 — Thiết kế chỉ mục và lý thuyết (Tuần 17–26)](6-giai-đoạn-3--thiết-kế-chỉ-mục-và-lý-thuyết-tuần-1726-2027-04-19--2027-06-25)
- [7. Giai đoạn 4 — Đánh giá và dữ liệu (Tuần 27–36)](7-giai-đoạn-4--đánh-giá-và-dữ-liệu-tuần-2736-2027-07-05--2027-09-12)
- [8. Giai đoạn 5 — Viết và artefact (Tuần 37–52)](8-giai-đoạn-5--viết-và-artefact-tuần-3752-2027-09-13--2027-12-31)
- [9. Bảng "AI được phép / AI không được phép"](9-bảng-ai-được-phép--ai-không-được-phép)
- [10. Quy tắc về trích dẫn và liêm chính học thuật](#10-quy-tắc-về-trích-dẫn-và-liêm-chính-học-thuật)
- [11. Rubric tự đánh giá](#11-rubric-tự-đánh-giá)
- [12. Vấn đề cần tác giả quyết định](#12-vấn-đề-cần-tác-giả-quyết-định)
- [13. Nguồn tham khảo](#13-nguồn-tham-khảo)

---

## 0. Vì sao tài liệu này tồn tại

Bộ khởi động `14_RESEARCH_STARTER_KIT_VI/` gồm bốn tài liệu dạy học bằng tiếng Việt. Ba tài liệu
đầu (07, 08, 09) dạy **kiến thức**: mô hình đồ thị, ngữ nghĩa ba giá trị, các họ nhãn, phương án
dữ liệu, và phương pháp nghiên cứu. Tài liệu này — tài liệu thứ tư — dạy **quy trình và trách
nhiệm cá nhân**.

Có một sự thật phải nói thẳng ở đây: **nghiên cứu không thể được ủy quyền.** Một mô hình ngôn ngữ
có thể viết ra một lập luận trông giống hợp lý; nó không thể *chứng minh* được điều đó, không thể
*đọc* được một bài báo mà nó chưa đọc, không thể *kiểm chứng* một DOI mà nó chưa truy vấn, và —
điểm mấu chốt — không thể **chịu trách nhiệm** trước ban biên tập khi một lập luận sai.

Vì vậy bốn mục tiêu của tài liệu này:

1. **Chỉ rõ công việc nào bắt buộc là của tác giả** và không thể ủy quyền.
2. **Gắn mỗi việc với một hạn chót có ngày** và một định nghĩa "xong" kiểm chứng được.
3. **Chỉ rõ việc nào AI được phép hỗ trợ** và việc nào AI bị cấm — không phải để hạn chế AI, mà
   để **bảo vệ tác giả** khỏi những lối mà AI hay mắc phạm.
4. **Ngăn việc đổi hướng nghiên cứu** xảy ra trong im lặng — mọi lo ngại về hướng đi phải được
   ghi lại và đưa cho tác giả quyết định, không tự ý đổi.

**Đặc điểm quan trọng của dự án SARC:** theo
`11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md`, dự án hiện ở trạng thái
**CONDITIONAL GO** (ngày 2026-12-04), với **năm tiêu chí giết (kill criteria) K1–K5** đã đặt sẵn
hạn chót. Đây không phải một dự án đã bắt đầu; đây là một dự án **đang chờ tác giả đọc ba bài
báo quyết định**. Bốn tuần đầu (Tuần 1–4) là tuần quyết định sống còn của toàn bộ kế hoạch.

---

## 1. Nguyên tắc phân định trách nhiệm

### 1.1 Bốn loại công việc

Mọi việc trong dự án này rơi vào một trong bốn loại:

| Loại | Ký hiệu | Ý nghĩa | AI có thể làm? |
|---|---|---|---|
| **Quyết định** | 🔴 | Ảnh hưởng hướng nghiên cứu, tiêu chuẩn chứng nhận, hay kết luận khoa học | **Không.** Tác giả tự quyết, bằng văn bản |
| **Sáng tạo tri thức** | 🟠 | Viết lập luận, đặt giả thuyết, thiết kế phản chứng, định nghĩa định nghĩa | **Không.** Tác giả tự viết; AI chỉ được góp ý về hình thức |
| **Thực thi có kiểm chứng** | 🟡 | Viết mã, chạy thí nghiệm, kiểm tra DOI, đọc bài đã mua | **Có**, với kiểm soát |
| **Thực thi không kiểm chứng** | 🟢 | Sao chép văn bản, định dạng, gộp bảng, kiểm tra lỗi chính tả | **Có** |

Quy tắc: **mọi việc 🔴 và 🟠 là của tác giả.** AI không được viết hộ, kể cả khi được hỏi.

### 1.2 Sáu nguyên tắc không thỏa hiệp

| # | Nguyên tắc | Nội dung |
|---|---|---|
| **N1** | **Không bịa trích dẫn** | Không trích dẫn một tài liệu chưa được xác minh. Không "nhớ" được DOI. Mọi DOI trong bài báo phải truy vấn được qua Crossref hoặc DataCite. |
| **N1b** | **Không bịa bằng chứng** | Không ghi "thí nghiệm cho thấy" nếu chưa chạy. Không ghi số liệu chưa đo. Không đoán giả định thay cho dữ liệu. |
| **N1c** | **Không bịa khoảng trống nghiên cứu** | Không tuyên bố "chưa ai nghiên cứu" mà không có bằng chứng tìm kiếm tài liệu. |
| **N2** | **Không bịa chứng minh** | Không viết chứng minh hộ tác giả. Xem [Mục 6](6-giai-đoạn-3--thiết-kế-chỉ-mục-và-lý-thuyết-tuần-1726-2027-04-19--2027-06-25). |
| **N3** | **Không bịa kết quả thí nghiệm** | Mọi bảng số liệu phải kèm lệnh tạo ra nó. Không dùng số liệu "minh họa" cho bài báo. |
| **N4** | **Không ký tên thay tác giả** | AI không ký tên tác giả. Mọi tệp AI tạo ra phải ghi rõ trong đầu tệp đã tiếp tục sửa. AI không phát hành code dưới tên tác giả. |

**Lưu ý về N3:** theo `FINAL_RESEARCH_FRAMEWORK.md` §19 và `GO_NO_GO_DECISION.md` §3 (C6), tiêu chí
hiệu năng P8 của workspace được ghi nhận là **sai như đã viết** (mã lỗi F-05). Những số liệu
hiệu năng cũ đã có trong workspace không được phép dùng lại làm số liệu thí nghiệm của bài báo.

### 1.3 Vì sao "giả định" vẫn bị cấm

Tài liệu 07 dạy rằng nếu bạn đo được `I(q) = false` thì bạn **đã chứng minh** không tồn tại đường đi.
Người mới dễ hiểu sai: "thôi giả định kết quả, rồi sau tính". Nhưng chứng minh chỉ có nghĩa
trong không gian mô hình, và chứng minh chỉ có nghĩa nếu nó *đúng*. Một "chứng minh giả" vẫn là
một chứng minh sai — chỉ khác ở chỗ nó khiến bạn tin vào nó.

Đây là mấu chốt của dự án: đề tài được đặt ra như một đề tài về **chứng nhận** (certification),
nếu tài liệu mà bạn viết chứa một chứng minh bịa, thì đề tài tự hủy. Đề tài về chứng nhận không
thể có một bằng chứng bịa.

Đối với lập luận thuần tuý nếu bạn viết bằng tay — không sao chép dán dán. Không dán một đoạn
AI sinh ra vào chứng minh và gọi đó là "chứng minh của tôi". Món này hỏng nhanh nhất, vì nó
cũng làm hỏng phần nào bạn **thật sự** hiểu.

### 1.4 Bốn cách AI sai lầm thường gặp — và cách phòng chặn

Đây là bốn kiểu lỗi tài liệu 09 đã cảnh báo. Chúng được liệt kê lại ở đây vì chúng là lý do tồn tại
của cả bộ ba tài liệu.

| Lỗi | Biểu hiện | Cách phòng chặn |
|---|---|---|
| **Trích dẫn bịa** | AI gọi một bài "nổi tiếng" với DOI nghe hợp lý | Mỗi DOI phải truy vấn được: `https://api.crossref.org/works/<DOI>`. Ghi kết quả vào nhật ký trích dẫn. |
| **Bằng chứng bịa** | AI viết "Zhang et al. cho thấy rằng..." khi chưa đọc | Chỉ được trích dẫn nội dung đã đọc bằng mắt; trạng thái đọc ghi trong bảng theo dõi |
| **So sánh bịa** | AI so sánh "hiệu năng của APEX tốt hơn DLCR gấp 10 lần" | Không có số liệu nào được ghi nếu chưa chạy; so sánh chỉ dùng số liệu từ lệnh đã chạy |
| **Khoảng trống bịa** | AI tuyên bố "chưa có công trình nào giải quyết vấn đề này" | Chỉ được tuyên bố sau khi có bảng tìm kiếm tài liệu có nguồn (PRISMA 2020) |

---

## 2. Lịch trình tổng thể và các mốc chặn

### 2.1 Các mốc chặn (gate) — những ngày không thể trượt

Các mốc dưới đây lấy từ `GO_NO_GO_DECISION.md` §5 và `RESEARCH_ROADMAP.md` §1. Chúng là **hạn
chót**, không phải mục tiêu — nếu trượt, dự án phải chuyển nhánh, không được "làm thêm một chút".

| Mốc | Ngày | Nội dung | Nếu trượt / không đạt |
|---|---|---|---|
| **G-1** | **2027-01-01** | **K1** — va chạm tiền nhiệm (prior-art collision): ba bài quyết định đã đọc đầy đủ | Chuyển nhánh **D-B** hoặc **D-C** |
| **G-2** | **2027-01-01** | **K2** — khung bảo mật dư thừa (security-framing redundancy): TTP / Fides / PACE đã đọc | Chuyển nhánh **D-B** hoặc **D-C**, hoãn khung agent sang bài sau |
| **G-3** | **2027-03-05** | **K5** — vướng dữ liệu (dataset blocker) | Chuyển nhánh **D-D** (bộ công cụ + bộ sinh + đặc tả) |
| **G-4** | **2027-03-19** | **K3** — bất khả thi lý thuyết (theoretical infeasibility) | Chuyển nhánh **D-C** hoặc **D-D** |
| **G-5** | **2027-03-19** | **K4** — rỗng sản phẩm nhãn (label-product emptiness) | Chuyển nhánh **D-C**, đóng khung lại đóng góp |
| **G-6** | **2027-07-04** | Xem lại K3/K4 sau khi có thiết kế chỉ mục thật (cuối Tuần 26) | Quyết định lại nhánh |
| **G-7** | **2027-09-05** | Củng cố K5 sau khi có dữ liệu thật (cuối Tuần 36) | Quyết định lại nhánh |

### 2.2 Ngân sách giờ (đã đặt sẵn trong `RESEARCH_ROADMAP.md` §9)

| Hoạt động | Giờ/tuần (đỉnh) | Tổng ước tính |
|---|---|---|
| Đọc tài liệu | 6 | 200 |
| Viết lý thuyết | 10 | 480 |
| Triển khai | 8 | 400 |
| Thí nghiệm | 5 | 250 |
| Viết bài | 3 | 150 |
| Quản lý, hành chính | 3 | 150 |
| **Tổng** | **~25** | **~1 300 h** |

**Cảnh báo thẳng thắn từ nguồn:** `RESEARCH_ROADMAP.md` §9 ghi rõ *1 300 h trong 52 tuần ≈ 25 h/tuần
— đây là nhiều hơn một việc làm toàn thời gian.* Nếu tác giả chỉ có dưới ~20 h/tuần, nguồn này
khuyến nghị chuyển sang nhánh **D-D**. Đừng phát hiện điều này vào Tuần 20.

### 2.3 Mẫu nhật ký tuần

Dùng mẫu này cho mọi tuần của 52 tuần. Sao chép vào `NOTES/CHECKPOINT_YYYY-Www.md`.

```
Tuần:              YYYY-Www
Ngày:              YYYY-MM-DD
Giờ thực tế:        ___ h  (mục tiêu: ___ h)

HOÀN THÀNH TUẦN NÀY:
  -

ĐỌC TUẦN NÀY:
  - (trích dẫn đầy đủ + trạng thái đọc: FULL_TEXT_READ / ABSTRACT_ONLY / METADATA_ONLY)

VIẾC TUẦN NÀY:
  - (ghi rõ: do ai viết? tác giả hay AI?)

MỐC CHẶN SẮP TỚI:
  - G-x ngày YYYY-MM-DD, trạng thái: (chưa tới / đang / đạt / trượt)

RỦI RO MỚI PHÁT HIỆN:
  - (ghi vào "Vấn đề cần tác giả quyết định" của tài liệu 23, KHÔNG tự xử lý)

GHI CHÚ AI:
  - (những chỗ AI đã viết và tác giả đã sửa — giữ lại để truy vết)
```

---

## 3. Giai đoạn 0 — Chuẩn bị (Tuần 1–4, 2027-01-04 → 2027-01-31)

> **Đây là giai đoạn quyết định.** Theo `RESEARCH_ROADMAP.md` §2, đây là bốn tuần có đòn bẩy cao nhất
> trong toàn bộ lịch trình, và **không được pha loãng bằng việc triển khai**. Không viết code
> APEX trước khi quyết định Tuần 4.

### 3.1 Môi trường làm việc

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 1.1 | Tạo `virtualenv`, cài Python 3.11+, `pytest`, `numpy`, `pandas`, `matplotlib` | 🟡 | Tuần 1 | `python -V` và `pip list` chạy được | Ảnh chụp terminal hoặc `NOTES/ENV.md` |
| 1.2 | Tạo cấu trúc thư mục: `src/apex/`, `tests/`, `benchmarks/`, `NOTES/`, `artefact/` | 🟡 | Tuần 1 | Cây thư mục tồn tại | Output `Get-ChildItem` |
| 1.3 | Thiết lập `pyproject.toml` với `pytest` config | 🟡 | Tuần 1 | `pytest --collect-only` chạy được | Nội dung `pyproject.toml` |
| 1.4 | Đo lường môi trường (CPU, RAM, Python, OS) | 🟡 | Tuần 1 | Có bảng máy/thiết bị | `NOTES/ENV.md` |
| 1.5 | Cài tập lệnh tra DOI qua Crossref/DataCite | 🟡 | Tuần 1 | Truy vấn một DOI hợp lệ trả về JSON | Ảnh chụp màn hình |

**AI được phép:** 🟡🟢. **AI bị cấm:** không tự ý thêm dependency không cần thiết; không chọn thay
tác giả giải pháp lưu trữ hay framework thí nghiệm.

### 3.2 Kỷ luật Git

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 2.1 | Khởi tạo repo `sarc-apex` **riêng biệt** cho dự án nghiên cứu (không dùng chung với `NCKH`) | 🟡 | Tuần 1 | `git init` xong, có `.gitignore` | Ảnh chụp terminal |
| 2.2 | `.gitignore`: `__pycache__/`, `*.pyc`, `.venv/`, `*.pdf` (nếu bản quyền), `data/raw/` | 🟡 | Tuần 1 | File tồn tại, đúng mục | Nội dung file |
| 2.3 | Cấu hình commit message theo Conventional Commits | 🟡 | Tuần 1 | Có tài liệu ngắn trong `CONTRIBUTING.md` | Nội dung file |
| 2.4 | **Một commit cho mỗi việc có nghĩa** — không gom nhiều việc vào một commit | 🟡 | Tuần 1 | `git log` sạch, mỗi commit một việc | `git log --oneline` |
| 2.5 | **Dừng trước mỗi commit:** chạy `pytest` và quét bí mật | 🟡 | Liên tục | Quét chạy sạch | Nhật ký quét |

**AI được phép:** 🟡🟢. **AI bị cấm:** không viết nội dung commit message mô tả thay tác giả một
quyết định khoa học. AI được phép gợi ý, tác giả ký.

### 3.3 Đọc bộ khởi động

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 3.1 | Đọc `05_NEN_TANG_TOAN_HOC.md` (toàn bộ) | 🟠 | Tuần 1 | Có ghi chú riêng cho mỗi mục chưa hiểu | `NOTES/W01_reading_05.md` |
| 3.2 | Đọc `06_NEN_TANG_AI_SECURITY.md` (toàn bộ) | 🟠 | Tuần 1 | Như trên | `NOTES/W01_reading_06.md` |
| 3.3 | Đọc `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` (toàn bộ) | 🟠 | Tuần 1 | Như trên | `NOTES/W01_reading_07.md` |
| 3.4 | Đọc `08_PHUONG_AN_DU_LIEU.md` (toàn bộ) | 🟠 | Tuần 1 | Như trên | `NOTES/W01_reading_08.md` |
| 3.5 | Đọc `09_PHUONG_PHAP_NGHIEN_CRU.md` (toàn bộ) | 🟠 | Tuần 1 | Như trên | `NOTES/W01_reading_09.md` |
| 3.6 | Đọc `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` (tài liệu này) | 🟠 | Tuần 1 | Như trên | `NOTES/W01_reading_23.md` |
| 3.7 | Làm **toàn bộ** 12 bài tập của tài liệu 07 | 🟠 | Tuần 2 | 12 đáp án, tự viết | `NOTES/W02_ex07_solutions.md` |
| 3.8 | Làm **toàn bộ** 10 bài tập của tài liệu 08 | 🟠 | Tuần 2 | 10 đáp án, tự viết | `NOTES/W02_ex08_solutions.md` |
| 3.9 | Làm **toàn bộ** 10 bài tập của tài liệu 09 | 🟠 | Tuần 2 | 10 đáp án, tự viết | `NOTES/W02_ex09_solutions.md` |
| 3.10 | Viết **1 trang** tóm tắt những gì đã hiểu | 🟠 | Tuần 2 | 1 trang, lời của tác giả | `NOTES/W02_one_page.md` |

**Quan trọng:** các bài tập có đáp án sẵn trong tài liệu. Bạn phải **tự làm trước, tự viết đáp án,
rồi mới mở phần đáp án** để so. Nhiều người mới sẽ đọc đáp án luôn — khi đó bài tập không còn tác
dụng gì. Đối với AI: **AI được phép giải thích lại bài tập, nhưng không được viết đáp án hộ bạn.**

**AI được phép:** 🟡🟢 (giải thích bài tập, giải thích lại). **AI bị cấm:** viết đáp án hộ; viết
tóm tắt 1 trang hộ.

### 3.4 Bản tuyên bố 1 trang bằng lời tác giả

> **Đây là việc duy nhất trong toàn bộ tài liệu này mà không thể ủy quyền theo bất kỳ nghĩa nào.**
> Nếu bạn chỉ có thể làm đúng một việc trong Tuần 1, hãy làm việc này.

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 4.1 | Viết **1 trang** bằng **lời của bạn**: vấn đề nghiên cứu là gì, tại sao quan trọng, điều gì đã biết, điều gì chưa biết, bạn dự định làm gì | 🔴 | Tuần 2 | 1 trang; không câu nào nghe như do AI viết | `NOTES/W02_statement.md` |
| 4.2 | Trong đó, giải thích **bằng lời của bạn** vì sao "chứng nhận vắng mặt" (absence certification) khác "trả lời không" | 🔴 | Tuần 2 | Có đoạn giải thích riêng | Như trên |
| 4.3 | Nêu rõ **tiêu chí thành công** của dự án: 2–3 tiêu chí kiểm chứng được, 2–3 tiêu chí thất bại | 🔴 | Tuần 2 | Danh sách rõ ràng | Như trên |
| 4.4 | **Tự đối chiếu** bằng mắt: đọc lại bản tuyên bố của mình, hỏi "phần nào không phải lời tôi?" | 🟠 | Tuần 2 | Có ghi chú đánh giá | Như trên |

**Cách kiểm tra "lời của tác giả":** nếu bạn giải thích cùng một ý cho hai người khác nhau và
hai người đó hiểu khác nhau, thì đó không phải lời của bạn. Và nếu bạn gửi bản tuyên bố cho AI
để nó "làm cho nó hay hơn" cho bạn, bạn đang phá hủy đúng thứ mà bạn đang cố xây.

**AI được phép:** 🟢 (góp ý về rõ ràng, không viết lại). **AI bị cấm:** viết, viết lại, "làm
đẹp", hoặc gợi ý câu chữ thay tác giả.

### 3.5 Ba lần đọc quyết định — việc bắt buộc có quyền truy cập thật

Đây là phần dễ làm ẩu nhất của dự án, vì nó đòi hỏi quyền truy cập mà bạn phải tự đi xin.
Ba bài này quyết định toàn bộ hướng đi (tiêu chí K1, K2 — hạn **2027-01-01**).

#### 3.5.1 Bài 1 — Chen & Singh, *ACM TODS* 2021

**Định danh đã xác minh:** Yangjun Chen, Gagandeep Singh. *Graph Indexing for Efficient Evaluation of
Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. DOI `10.1145/3451159`
**Trạng thái hiện tại trong workspace: `ABSTRACT_ONLY`** — chưa đọc bản đầy đủ.

| Bước | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 5.1 | Xác minh DOI qua Crossref | 🟡 | Tuần 1 | JSON trả về khớp tên/tập sanh/năm | `NOTES/cite_log.md` |
| 5.2 | **Đề nghị truy cập qua kênh hợp pháp** | 🟠 | Tuần 1 | Có email/yêu cầu đã gửi, có mã đăng nhập thư viện | Bản sao email |
| 5.3 | **Kênh A (ưu tiên):** ACM Digital Library qua quyền truy cập tổ chức (institutional ACM access) | 🟠 | Tuần 2 | Bản PDF đầy đủ đã tải | File PDF + ảnh chụp |
| 5.4 | **Kênh B (dự phòng):** yêu cầu luận văn thạc sĩ của **Mohammadsadegh Najafi** (SNU) qua **SNU Library** theo kênh bình thường | 🟠 | Tuần 2 | Yêu cầu đã gửi qua thư viện | Biên bản yêu cầu |
| 5.5 | **TUYỆT ĐỐI KHÔNG** dùng bitstream sau "js-challenge", không dùng kỹ thuật vượt kiểm soát truy cập | 🔴 | Liên tục | Không có lần truy cập nào như vậy trong nhật ký | Nhật ký truy cập |
| 5.6 | Đọc đầy đủ, lập bảng so sánh (phạm vi, cơ chế, tính đúng-đắn, động, nhãn, tính một phần, có chứng nhận âm?) | 🟠 | Tuần 3 | Bảng đầy đủ 1 trang | `NOTES/W03_decisive_readings.md` |
| 5.7 | Trả lời K1: nó có đặc tả vùng một phần âm-đúng-đắn không? | 🔴 | Tuần 4 | Câu trả lời rõ, trong văn bản | `REVISED_DECISION.md` |

> **Cảnh báo kỹ thuật quan trọng.** `DECISIVE_PAPERS_REPORT.md` §1.1 ghi rõ: bitstream SNU S-Space
> nằm sau một cổng cookie "js-challenge". Cả hai hướng — phát lại cookie thô và bấm chuột qua
> trình duyệt — đều đã bị chính sách truy cập của môi trường chặn và **đã bị từ bỏ**, không phải
> vượt qua. Bạn phải giữ nguyên ranh giới đó. Nếu bạn cần bản đầy đủ, hãy đi qua **SNU Library**
> hoặc quyền truy cập tổ chức — đó là con đường hợp pháp mà tác giả có thể đi.

> **Nếu không lấy được bản đầy đủ (kịch bản khả dĩ):** theo
> `DECISIVE_PAPERS_REPORT.md` §1.4, bài này **phải** được trích dẫn với tư cách
> *"static + complete + label-set-constrained"*, và mọi phân tích phải được đánh dấu là
> *abstract-level*. Đừng nâng trạng thái lên `FULL_TEXT_READ` nếu bạn chưa đọc bản đầy đủ.

#### 3.5.2 Bài 2 — IFCA, *ICDE* 2023

**Định danh đã xác minh:** Pang, Zou, Liu. *IFCA.* ICDE 2023, pp.2220–2234.
DOI `10.1109/icde55515.2023.00172`
**Trạng thái hiện tại: `METADATA_ONLY`** — chỉ có siêu dữ liệu, chưa đọc bản đầy đủ.

| Bước | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 6.1 | Xác minh DOI qua Crossref | 🟡 | Tuần 1 | JSON khớp | `NOTES/cite_log.md` |
| 6.2 | **Đề nghị truy cập qua quyền truy cập tổ chức IEEE** (IEEE Xplore institutional access) | 🟠 | Tuần 1–2 | Yêu cầu đã gửi, có mã đăng nhập | Bản sao email |
| 6.3 | Tải bản PDF đầy đủ hợp pháp | 🟠 | Tuần 2 | PDF có đủ trang bài | File PDF |
| 6.4 | **Cảnh báo nhầm lẫn bắt buộc:** bài này **KHÁC** với RLC (Zhang et al., `10.1109/icde55515.2023.00013`) | 🔴 | Tuần 2 | Ghi rõ hai bài trong nhật ký trích dẫn | `NOTES/cite_log.md` |
| 6.5 | Đọc đầy đủ; trả lời: IFCA có biến thể "một phần" không? Có nhãn không? | 🟠 | Tuần 3 | Bảng so sánh | `NOTES/W03_decisive_readings.md` |
| 6.6 | Trả lời K1 cho IFCA | 🔴 | Tuần 4 | Câu trả lời rõ | `REVISED_DECISION.md` |

> **Cảnh báo nhầm lẫn.** `DECISIVE_PAPERS_REPORT.md` §"Second headline finding" ghi rõ rằng audit
> trước đây đã **nhầm lẫn hai bài ICDE 2027 hoàn toàn khác nhau**. IFCA là Pang–Zou–Liu; RLC là
> Zhang–Bonifati–Kapp–Haprian–Lozi. Chúng có tác giả, mục và trang khác nhau. Bất kỳ bảng so sánh
> nào dựng mà gộp hai bài là một bảng **sai** — và đây đúng là loại lỗi mà một reviewer sẽ bắt.

#### 3.5.3 Bài 3 — TTP, Zenodo 2026 (Andre Byrd)

**Định danh đã xác minh:** Andre Byrd (tác giả duy nhất). *Transitive Taint Propagation for Shared
Agent State.* Chuỗi preprint Zenodo, 2026. DOIs `10.5281/zenodo.20786402` (lý thuyết),
`10.5281/zenodo.20793383` (thực nghiệm), `10.5281/zenodo.20838847` (companion), cùng
SSRN `10.2139/ssrn.6973658`. Giấy phép CC-BY-4.0.
**Trạng thái hiện tại: `FULL_TEXT_READ`** — cả ba tài liệu đã đọc đầy đủ trong workspace.

| Bước | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 7.1 | **Tự đọc lại** ba tài liệu TTP (đừng chỉ tin bản tóm tắt của audit) | 🟠 | Tuần 3 | Ghi chú đọc của bạn | `NOTES/W03_ttp_notes.md` |
| 7.2 | Xác minh ba DOI Zenodo qua DataCite/Zenodo API | 🟡 | Tuần 3 | JSON khớp | `NOTES/cite_log.md` |
| 7.3 | Ghi nhận **đường phân giải DOI khác nhau**: Crossref trả 404 cho DOI DataCite, nhưng DOI vẫn hợp lệ qua Zenodo | 🟡 | Tuần 3 | Cả hai lần tra đều ghi lại | `NOTES/cite_log.md` |
| 7.4 | Trả lời K2: TTP đã cho chứng nhận vắng mặt cho agent chưa? | 🔴 | Tuần 4 | Câu trả lời rõ | `REVISED_DECISION.md` |

> **Lưu ý về thực tế học thuật.** `DECISIVE_PAPERS_REPORT.md` §3 ghi rõ: **không có "Zou et al."**,
> **không có VLDB**, **không có năm 2025**. TTP là một preprint Zenodo 2026 của một tác giả duy
> nhất. Nếu bạn viết "TTP, VLDB 2025" trong bài báo, bạn vừa bịa vừa bị reviewer bắt.

> **Phát hiện quan trọng.** Cùng báo cáo ghi rõ TTP *đo* được rằng chứng nhận đúng-đắn **sụp đổ
> khi đi qua phiên** (recall 100 % → 3 %) — nghĩa là nó chỉ ra rằng chứng nhận vắng mặt **mỏng manh
> xuyên phiên**, chứ không phải là bất khả thi. Đây là **bằng chứng ủng hộ** cho hướng của dự án,
> và tác giả nên trích dẫn nó như vậy.

#### 3.5.4 Bảng điều khiển ba lần đọc quyết định

Dùng bảng này để trả lời K1/K2. **Không bỏ trống ô nào.**

| Tiêu chí | Chen & Singh, TODS 2021 | IFCA, ICDE 2023 | TTP, Zenodo 2026 |
|---|---|---|---|
| Tác giả (đầy đủ) | Yangjun Chen, Gagandeep Singh | Pang, Zou, Liu | Andre Byrd (duy nhất) |
| DOI | `10.1145/3451159` | `10.1109/icde55515.2023.00172` | `10.5281/zenodo.20786402` / `20793383` / `20838847` |
| Trạng thái đọc của bạn | ______ | ______ | ______ |
| Tĩnh hay động? | ______ | ______ | ______ |
| Ràng buộc nhãn? loại nào? | ______ | ______ | ______ |
| Trả lời chính xác hay một phần? | ______ | ______ | ______ |
| **Có chứng nhận âm (sound-negative)?** | ______ | ______ | ______ |
| **Có là động + ràng buộc nhãn + một phần + âm-đúng-đắn?** | ______ | ______ | ______ |
| Có giết D-A không? | ______ | ______ | ______ |

### 3.6 Quyết định nhánh D-A / D-B / D-C / D-D

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 8.1 | **Họp với chính mình** — trả lời K1 và K2 **bằng văn bản** | 🔴 | Tuần 4 | Câu trả lời rõ ràng, có lý do | `REVISED_DECISION.md` |
| 8.2 | **Audit prototype:** đọc code hiện có; liệt kê **mọi** chỗ lập luận đúng-đắn có thể hỏng | 🟠 | Tuần 4 | Danh sách điểm hỏng, đối chiếu F-01/F-02/F-03 | `NOTES/W04_prototype_audit.md` |
| 8.3 | Chọn nhánh: D-A (đề tài lý thuyết + thuật toán), D-B (thuật toán đồ thị thuần), D-C (đặc tả vùng một phần âm-đúng-đắn), D-D (bộ công cụ + bộ sinh + đặc tả) | 🔴 | Tuần 4 | **Nhánh được chốt, không còn mở** | `REVISED_DECISION.md` |
| 8.4 | Nếu D-A: lập danh sách venue ngắn (3–5 hội nghị) | 🟡 | Tuần 4 | Danh sách có ngày hội nghị và hạn nộp bài | `NOTES/venue_shortlist.md` |
| 8.5 | Nếu D-B/D-C: lập danh sách đọc lý thuyết tầng 2 | 🟡 | Tuần 4 | Danh sách bài, có DOI đã xác minh | `NOTES/reading_tier2.md` |

**Cảnh báo từ `RESEARCH_ROADMAP.md` §10:** *không bắt đầu triển khai chỉ mục trước quyết định
Tuần 4*. Nếu TODS 2021 đã đặc tả vùng một phần âm-đúng-đắn, thì toàn bộ phần triển khai
Tuần 17–26 là vô nghĩa và bạn đã mất 8 tuần.

**AI được phép:** 🟡🟢 — AI có thể chuẩn bị bảng trống, gợi ý câu hỏi đọc, kiểm tra DOI. **AI bị
cấm:** trả lời K1/K2 hộ bạn; viết `REVISED_DECISION.md` hộ bạn.

---

## 4. Giai đoạn 1 — Ngữ nghĩa và oracle (Tuần 5–8, 2027-02-01 → 2027-02-28)

> Theo `RESEARCH_ROADMAP.md` §3, giai đoạn này xây dựng **ngữ nghĩa** (semantics) và **oracle**
> (cơ sở tính toán chuẩn) — nền tảng mà mọi đối chiếu sau này dựa vào.

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 9.1 | Chốt định nghĩa chính thức: `G_t = (V_t, E_t, λ_t)`, tính append-only, họ nhãn, ngữ nghĩa ba giá trị | 🔴 | Tuần 5 | Một trang định nghĩa, không còn mơ hồ | `NOTES/W05_semantics.md` |
| 9.2 | Chốt nghĩa **âm tính giả** (false negative) trong *đúng hàm ý này* | 🔴 | Tuần 5 | Định nghĩa khớp tài liệu 09 §11 | Như trên |
| 9.3 | Viết **định nghĩa dự kiến** của `FRESH(s, P)` | 🟠 | Tuần 6 | Có định nghĩa; đánh dấu `FRESH` là **vận hành** | `NOTES/W06_fresh_predicate.md` |
| 9.4 | Viết định nghĩa của **chỉ mục một phần** (partial index) và **chỉ mục âm-đúng-đắn** (sound-negative index) | 🟠 | Tuần 6 | Hai định nghĩa độc lập, phân biệt rõ hai trục | Như trên |
| 9.5 | Xây **oracle tham chiếu** (reference oracle): brute-force DFS đơn giản, chậm, nhưng chắc chắn đúng | 🟡 | Tuần 6–7 | Oracle đúng trên mọi ví dụ nhỏ đã biết | `src/apex/oracle.py`, `tests/test_oracle.py` |
| 9.6 | Oracle xử lý **ba họ nhãn**: Singletons, Conjunctive, Monotone | 🟡 | Tuần 7 | Bộ test riêng cho từng họ | `tests/test_oracle_labels.py` |
| 9.7 | Oracle xử lý **ngữ nghĩa ba giá trị** (trả về TRUE/FALSE/UNKNOWN, không phải chỉ bool) | 🟡 | Tuần 7 | Bộ test kiểm tra tính ba giá trị | `tests/test_oracle_semantics.py` |
| 9.8 | **Đối chiếu chéo:** oracle trả lời giống brute-force tay trên ≥ 20 ví dụ nhỏ tự dựng | 🟡 | Tuần 8 | 20/20 khớp | `NOTES/W08_oracle_validation.md` |
| 9.9 | Chốt **thứ tự chèn (append-only insertion order)** trong oracle | 🟠 | Tuần 8 | Thứ tự được ghi rõ trong mã và tài liệu | Như trên |

**AI được phép:** 🟡🟢 — AI viết được phần lặp và phần test. **AI bị cấm:** định nghĩa giả
thuyết, định nghĩa `FRESH`, định nghĩa ngữ nghĩa.

---

## 5. Giai đoạn 2 — Bộ chứng nhận (Tuần 9–16, 2027-03-01 → 2027-04-16)

> Theo `RESEARCH_ROADMAP.md` §4. Đây là giai đoạn dựng **bộ chứng nhận vi sai** (differential
> certification harness) — công cụ đáng tin nhất bạn sẽ có, và cũng là công cụ bảo vệ bạn khỏi
> những lỗi âm tính giả mà bạn không nhìn thấy được.

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 10.1 | Thiết kế kiểm thử **vi sai** (differential testing): oracle độc lập làm chuẩn so với APEX | 🟡 | Tuần 9 | Thiết kế viết ra giấy trước khi viết mã | `NOTES/W09_harness_design.md` |
| 10.2 | Viết bộ sinh đồ thị ngẫu nhiên **tối giản** (vẽ tay, seed cố định) | 🟡 | Tuần 9–10 | Sinh được đồ thị theo seed | `src/apex/gen_simple.py` |
| 10.3 | Chạy kiểm thử vi sai trên ≥ 100 đồ thị ngẫu nhiên nhỏ | 🟡 | Tuần 10 | Không có sai lệch nào | `NOTES/W10_differential_run.md` |
| 10.4 | **Điểm chặn K5 (2027-03-05):** đánh giá tình trạng dữ liệu | 🔴 | Tuần 10 | Quyết định giữ/khỏi Phương án B, ghi vào `REVISED_DECISION.md` | `REVISED_DECISION.md` |
| 10.5 | **Điểm chặn K3/K4 (2027-03-19):** đánh giá lý thuyết | 🔴 | Tuần 12 | Quyết định giữ/khỏi hướng lý thuyết | `REVISED_DECISION.md` |
| 10.6 | Mở rộng kiểm thử vi sai lên đồ thị lớn hơn, có nhãn phức tạp | 🟡 | Tuần 13–14 | Không sai lệch; nếu có, đã phân tích nguyên nhân | `NOTES/W14_diff_large.md` |
| 10.7 | Dựng **bộ phản chứng nhỏ** (minimal counterexamples) từ mọi sai lệch tìm được | 🟡 | Tuần 15 | Mỗi sai lệch có một ví dụ tối thiểu tái lập được | `NOTES/W15_counterexamples.md` |
| 10.8 | Viết **đặc tả hành vi** (behavioural spec) của `FRESH` và ngữ nghĩa, dưới dạng tài liệu độc lập với code | 🟠 | Tuần 15–16 | Tài liệu mà người khác có thể kiểm tra code bằng nó | `artefact/SPEC.md` |
| 10.9 | Chốt **cách đo chi phí**: định nghĩa chính xác "tổng chi phí dưới tải cố định" (total cost under fixed workload) | 🔴 | Tuần 16 | Định nghĩa có thể đo được bằng code | `artefact/SPEC.md` |
| 10.10 | Chốt chiến lược nếu **K5 kích hoạt**: chuyển sang Phương án C (bộ sinh tổng hợp) | 🔴 | Tuần 16 | Kế hoạch dữ liệu mới được viết | `NOTES/W16_data_plan_revised.md` |

> **Ghi chú về bộ sinh.** Vị trí này là chỗ dễ vượt quá. Bộ sinh ở Tuần 9–10 là **tối giản**,
> chỉ để kiểm thử vi sai. Bộ sinh *hoàn chỉnh* có ba núm điều khiển (kích thước sản phẩm nhãn,
> tỉ lệ khả đạt, tính chọn lọc của chính sách) thuộc **Tuần 33–34** và phải mô phỏng **hình dạng
> agent** — nếu không, một kết quả âm trên RQ5 sẽ **không mang thông tin**. Xem tài liệu 08 §7.3.

---

## 6. Giai đoạn 3 — Thiết kế chỉ mục và lý thuyết (Tuần 17–26, 2027-04-19 → 2027-06-25)

> Theo `RESEARCH_ROADMAP.md` §5. Đây là giai đoạn **tốn nhiều giờ nhất và rủi ro nhất**.

### 6.1 Chỉ mục: phần viết code, phần thiết kế

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 11.1 | Thiết kế cấu trúc chỉ mục: **antichain / lattice** trên tập nhãn | 🟠 | Tuần 17–19 | Thiết kế viết ra giấy, có hình vẽ và ví dụ cụ thể | `NOTES/W17_index_design.md` |
| 11.2 | Cài đặt `INDEX_INSERT` và `QUERY` | 🟡 | Tuần 20–22 | Chạy được, vượt kiểm thử vi sai | `src/apex/index.py` |
| 11.3 | Xử lý **căng thẳng bất biến append-only**: chọn giữa (a) bản tóm tắt có phiên bản, (b) kiểm chứng lại lười, (c) nới lỏng bảo đảm | 🔴 | Tuần 20–22 | Lựa chọn của tác giả, có lý do, ghi vào `REVISED_DECISION.md` | `NOTES/W22_update_strategy.md` |
| 11.4 | **KHÔNG** chọn phương án (c) nới lỏng bảo đảm nếu đó là trình giám sát thời gian chạy | 🔴 | Tuần 22 | Nếu cân nhắc (c), phải có lập luận về tính dương của bảo đảm | Như trên |
| 11.5 | Xử lý ba lớp lỗi prototype: **F-01** (frontier cũ), **F-02** (gộp lớp → xấp xỉ dưới), **F-03** (bao đóng cũ) | 🟡 | Tuần 23–24 | Mỗi lỗi có test hồi quy (regression test) | `tests/test_f01_f02_f03.py` |
| 11.6 | Đo **chi phí cập nhật** (update cost) theo ngân sách giờ của `RESEARCH_ROADMAP.md` §5 | 🟡 | Tuần 25–26 | Có số liệu từ lệnh đã chạy | `NOTES/W26_update_cost.md` |

### 6.2 Lý thuyết: **KHÔNG AI ĐƯỢC VIẾT PHẦN NÀY**

> Theo `GO_NO_GO_DECISION.md` §5 (K3), T1 (định lý đúng-đắn) và T2 (đặc tả không gian) là hai
> việc nặng nhất của cả dự án. Chúng **đang ở trạng thái ĐỀ XUẤT, chưa chứng minh** — theo
> `ALGORITHM_REVIEW.md`, các bản dự thảo hiện có đều có lỗ hổng logic đã biết.

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 12.1 | Viết **định lý P1–P5** (bổ đề đi trước định lý) bằng lời của bạn | 🟠 | Tuần 17–19 | 5 bổ đề, mỗi bổ đề một trang, có ký hiệu rõ | `NOTES/W17_lemmas.md` |
| 12.2 | **Tấn công T1** (định lý đúng-đắn): cố chứng minh `Sound(I) ⟺ ∀q, I(q)=false ⟹ ¬∃ path` | 🟠 | Tuần 20–22 | Bản nháp đầy đủ, **kể cả khi thất bại** | `NOTES/W22_T1_attempt.md` |
| 12.3 | **Tấn công T2** (đặc tả không gian): khẳng định điều kiện cần và đủ | 🟠 | Tuần 23–24 | Bản nháp đầy đủ | `NOTES/W24_T2_attempt.md` |
| 12.4 | **Tấn công T3** (cận dưới): một nỗ lực nghiêm túc, kể cả khi thất bại | 🟠 | Tuần 25–26 | Bản nháp + phân tích vì sao thất bại (nếu có) | `NOTES/W26_T3_attempt.md` |
| 12.5 | Viết **T4** (cận khấu hao) và **T5** (tính cực đại) | 🟠 | Tuần 25–26 | Bản nháp; ghi rõ phần nào còn vướng | `NOTES/W26_T4_T5_attempts.md` |
| 12.6 | **Ghi lại cả những bản nháp thất bại** — đừng xoá | 🟠 | Liên tục | Lịch sử đầy đủ trong `NOTES/` | Toàn bộ `NOTES/` |
| 12.7 | Nếu K3 kích hoạt: chuyển sang nhánh **D-C** hoặc **D-D** | 🔴 | 2027-03-19 | Quyết định bằng văn bản | `REVISED_DECISION.md` |

> **Vì sao AI không được viết phần này — và đây là lý do kỹ thuật, không phải lý do nghi thức.**
> Một chứng minh là một chuỗi suy luận mà **mỗi bước phải đúng**. AI tạo ra chuỗi suy luận *trông*
> đúng — nó không kiểm tra được bước nào hợp lệ với bước trước. Nếu AI viết T1 và bạn dán vào,
> bạn sẽ không có khả năng phát hiện lỗi, vì bạn **chưa hiểu** bằng chứng mà nó dùng. Một
> chứng minh bạn không hiểu là một chứng minh bạn không thể sửa. Và một chứng minh bạa trong bài
> báo về *chứng nhận đúng-đắn* là tự sát.

**AI được phép:** 🟡🟢 — AI có thể đọc lại bản nháp của bạn và chỉ ra chỗ "mình chưa theo dõi
được", hỏi "bước này dựa vào định lý nào?". **AI bị cấm:** viết bản nháp chứng minh; gợi ý
cách chứng minh; viết lời giải thích bổ đề.

---

## 7. Giai đoạn 4 — Đánh giá và dữ liệu (Tuần 27–36, 2027-07-05 → 2027-09-12)

### 7.1 Cài đặt các đường cơ sở (baselines)

Theo `RESEARCH_ROADMAP.md` §6: **cài lại năm đường cơ sở là 3 tuần công việc.** Đây là kỳ vọng
thực tế, không phải biểu tượng.

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 13.1 | Cài **DLCR** (PVLDB 2022) | 🟡 | Tuần 27–29 | Chạy được trên bộ thử nghiệm chung | `src/baselines/dlcr/` |
| 13.2 | Cài **SEA 2025** (Bulteau et al.) | 🟡 | Tuần 27–29 | Như trên | `src/baselines/sea2025/` |
| 13.3 | Cài **Landmark** (SIGMOD 2017) | 🟡 | Tuần 27–29 | Như trên | `src/baselines/landmark/` |
| 13.4 | Cài **DAGGER** (2013) | 🟡 | Tuần 29 | Như trên | `src/baselines/dagger/` |
| 13.5 | Cài **DBL** (2021) | 🟡 | Tuần 29 | Như trên | `src/baselines/dbl/` |
| 13.6 | Cài **bounded-hop** và **brute-force DFS** | 🟡 | Tuần 29 | Như trên | `src/baselines/bounded.py` |
| 13.7 | **Giao thức báo cáo thống nhất** cho mọi đường cơ sở (bảng ở tài liệu 09 §13) | 🟡 | Tuần 29 | Mọi đường cơ sở báo cáo cùng bộ trường | `NOTES/W29_baseline_protocol.md` |
| 13.8 | Kiểm tra chéo: cài đặt của bạn có khớp với số liệu trong bài gốc không? | 🟡 | Tuần 30 | Bảng đối chiếu | `NOTES/W30_baseline_crosscheck.md` |

> **Cảnh báo:** nếu cài đặt của bạn cho kết quả khác bài gốc, **đừng** sửa con số cho khớp và
> cũng **đừng** bỏ qua. Hãy ghi lại sự khác biệt, giải thích nguyên nhân (khác phiên bản,
> khác phần cứng, khác cách đo), và báo cáo nó trong bài. Đây là **thông tin** không phải **phát lỗi**.

### 7.2 Thu thập dữ liệu theo Phương án B — **chỉ tác giả làm được**

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 14.1 | **Xin quyền truy cập hệ thống của bạn** (môi trường agent thật của bạn) | 🔴 | Tuần 30 | Quyền truy cập bằng văn bản | Email/bản cho phép |
| 14.2 | **Xin phê duyệt đạo đức (ethics review)** trước khi thu thập bất cứ dữ liệu nào | 🔴 | Tuần 30 | Phê duyệt bằng văn bản | Số hiệu phê duyệt |
| 14.3 | Viết kế hoạch instrumentation: hook H1–H6, ghi gì, định dạng JSONL, giữ gì, xoá gì | 🟠 | Tuần 31 | Kế hoạch viết ra giấy | `NOTES/W31_instrumentation_plan.md` |
| 14.4 | Lấy **đồng ý** (consent) của người dùng nếu dữ liệu chạm vào người dùng | 🔴 | Tuần 31 | Văn bản đồng ý | Bản đồng ý |
| 14.5 | Cài instrumentation trong hệ thống của bạn | 🟡 | Tuần 32 | Log chạy, đúng định dạng | File log mẫu |
| 14.6 | Xác minh log **không chứa PII** trước khi đưa vào kho | 🔴 | Tuần 32 | Kiểm tra tự động + kiểm tra bằng mắt | `NOTES/W32_privacy_check.md` |
| 14.7 | Thống nhất **kho dữ liệu** và cấu trúc thư mục | 🟡 | Tuần 32 | Kho có, có README | `artefact/data/README.md` |

> **Vì sao mục này không thể ủy quyền.** AI không thể xin quyền truy cập vào hệ thống của bạn,
> không thể ký giấy phê duyệt đạo đức, không thể lấy đồng ý của người dùng, và không thể đảm bảo
> dữ liệu mà nó tạo ra không chứa dữ liệu cá nhân. Đây là trách nhiệm pháp lý và đạo đức — không
> phải việc kỹ thuật.

### 7.3 Thiết kế bộ sinh tổng hợp (chỉ khi Phương án C được kích hoạt)

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 15.1 | Thiết kế bộ sinh có **ba núm điều khiển**: kích thước sản phẩm nhãn, tỉ lệ khả đạt, tính chọn lọc của chính sách | 🟠 | Tuần 33–34 | Đặc tả ba núm điều khiển | `NOTES/W33_generator_design.md` |
| 15.2 | Bảo đảm bộ sinh mô phỏng **hình dạng agent** (agent-shaped structure) | 🔴 | Tuần 33–34 | Có đặc tả cấu trúc agent + lý do | Như trên |
| 15.3 | Định nghĩa **độ trung thực** (fidelity) đo mức độ tái tạo cấu trúc | 🟠 | Tuần 33–34 | Công thức đo, có định nghĩa | Như trên |
| 15.4 | Cài bộ sinh | 🟡 | Tuần 34 | Sinh được, seed tái lập được | `src/apex/generator.py` |
| 15.5 | Đo độ trung thực trên dữ liệu instrumented của bạn | 🟡 | Tuần 35–36 | Bảng độ trung thực | `artefact/fidelity.md` |
| 15.6 | **Kiểm tra mối đe dọa:** nếu độ trung thực thấp, **kết luận âm trên RQ5 không mang thông tin** | 🔴 | Tuần 35–36 | Cảnh báo ghi rõ trong bài | `NOTES/W36_fidelity_verdict.md` |

### 7.4 Chạy thí nghiệm

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 16.1 | Chốt **độ lớn mẫu**: ≥ 5 thể hiện ngẫu nhiên mỗi cấu hình | 🟡 | Tuần 35–36 | ≥ 5 hạt giống khác nhau mỗi cấu hình | `NOTES/W35_sample_size.md` |
| 16.2 | **Ghi lại hạt giống** (seed) của mọi lần chạy | 🟡 | Trước mỗi lần chạy | Seed nằm trong tên file kết quả | Tên file kết quả |
| 16.3 | **Loại trừ phần nóng** (warm-up exclusion) | 🟡 | Trước mỗi lần chạy | Có quy ước ghi trong tài liệu | `NOTES/W35_protocol.md` |
| 16.4 | Đo **độ trễ p99**, không chỉ trung bình | 🟡 | Tuần 35–36 | Báo cáo p50/p95/p99 | File kết quả |
| 16.5 | **Chỉ số chính = TỔNG CHI PHÍ DƯỚI TẢI CỐ ĐỊNH**, không phải CAR | 🔴 | Tuần 35–36 | Bảng kết quả dùng đúng chỉ số chính | `NOTES/W35_protocol.md` |
| 16.6 | Báo cáo **khoảng tin bằng bootstrap** và dùng **hiệu ứng** (effect size) | 🟡 | Tuần 36 | CI 95 % cho mọi so sánh | `artefact/stats.md` |
| 16.7 | **Hiệu chỉnh nhiều so sánh** (Holm-Bonferroni) khi so nhiều cấu hình | 🟡 | Tuần 36 | Có bảng điều chỉnh | Như trên |
| 16.8 | **Nói thẳng khi n quá nhỏ** | 🟠 | Tuần 36 | Câu thành thật trong bài báo | `artefact/stats.md` |
| 16.9 | Đóng gói artefact: seed, mã, cấu hình, log | 🟡 | Tuần 36 | Artefact tái lập được từ đầu | `artefact/` |
| 16.10 | **Củng cố K5 (2027-09-05)** | 🔴 | Tuần 36 | Quyết định lại về dữ liệu | `REVISED_DECISION.md` |

---

## 8. Giai đoạn 5 — Viết và artefact (Tuần 37–52, 2027-09-13 → 2027-12-31)

> Theo `RESEARCH_ROADMAP.md` §7. **Giai đoạn này không phải giai đoạn "gõ xong"** — nó là giai đoạn
> mà mọi thứ đã xây xong phải được **viết ra sao cho đúng** và **đóng gói sao cho người khác
> chạy lại được**.

### 8.1 Viết bài

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 17.1 | Viết phần **đặt vấn đề** (Introduction) | 🟠 | Tuần 37 | Dùng lại được bản tuyên bố 1 trang của Tuần 2 | `paper/01_intro.md` |
| 17.2 | Viết phần **công trình liên quan** | 🟠 | Tuần 38 | Có bảng so sánh đúng, không gộp hai bài ICDE 2023 | `paper/02_related.md` |
| 17.3 | Viết phần **ngữ nghĩa và mô hình** | 🟠 | Tuần 39 | Khớp với `NOTES/W05_semantics.md` | `paper/03_model.md` |
| 17.4 | Viết phần **thuật toán** | 🟠 | Tuần 39–40 | Mã khớp với mã đã chạy | `paper/04_algorithm.md` |
| 17.5 | Viết phần **lý thuyết** — chỉ những gì đã chứng minh | 🟠 | Tuần 40–42 | Mọi định lý ghi rõ mức độ chắc chắn | `paper/05_theory.md` |
| 17.6 | Viết phần **đánh giá** | 🟠 | Tuần 42–44 | Chỉ số chính là tổng chi phí dưới tải cố định | `paper/06_eval.md` |
| 17.7 | Viết phần **đạo đức và giới hạn** | 🟠 | Tuần 44 | Nêu rõ giới hạn, không giấu kết quả xấu | `paper/07_ethics.md` |
| 17.8 | Viết phần **tài liệu tham khảo** | 🟡 | Tuần 45 | **Mọi DOI đã truy vấn qua Crossref/DataCite** | `paper/08_refs.bib` + `NOTES/cite_log.md` |
| 17.9 | **Chốt venue và nộp bài** | 🔴 | Theo hạn venue | Đã nộp, có mã nộp | Email xác nhận |
| 17.10 | **Trả lời phản hồi của reviewer** | 🔴 | Theo hạn | Phản hồi dài, trả lời từng ý | `paper/09_rebuttal.md` |
| 17.11 | Kiểm tra **không còn câu nào vi phạm N1–N4** | 🟠 | Trước khi nộp | Đọc lại toàn bộ bài, tự kiểm | `NOTES/W45_final_integrity_check.md` |

> **Mẹo thực tế về rebuttal.** Đừng viết phản hồi để "thắng reviewer". Viết để **sửa bài báo**,
> rồi ghi lại điều gì đã sửa. Nếu bạn không thể làm reviewer hài lòng, ít nhất hãy làm họ
> **tin** rằng bạn hiểu vấn đề.

### 8.2 Đóng gói artefact

| # | Việc | Loại | Hạn | "Xong" nghĩa là | Bằng chứng cần giữ |
|---|---|---|---|---|---|
| 18.1 | Artefact có `README` với lệnh tái lập **một lệnh** | 🟡 | Tuần 46 | Người khác chạy được từ số 0 | `artefact/README.md` |
| 18.2 | Bộ sinh **có hạt giống cố định** và tài liệu hạt giống | 🟡 | Tuần 46 | Chạy lại cho cùng kết quả | `artefact/seeds.md` |
| 18.3 | Đóng gói **oracle tham chiếu** (công cụ chứng nhận vi sai) | 🟡 | Tuần 46 | Có trong artefact | `artefact/oracle/` |
| 18.4 | Kiểm tra **giấy phép** cho mọi phần bên thứ ba | 🔴 | Tuần 46 | Mỗi phần có giấy phép ghi rõ | `artefact/LICENSE.md` |
| 18.5 | Công bố **trạng thái đọc** của các bài trích dẫn | 🟡 | Tuần 46 | Bảng trạng thái đọc | `artefact/reading_status.md` |
| 18.6 | Phát hành artefact cùng bài báo | 🟡 | Tuần 47 | Liên kết DOI Zenodo/GitHub | Liên kết DOI |

---

## 9. Bảng "AI được phép / AI không được phép"

Đây là bảng tổng hợp trưởng. Khi có nghi vấn, hãy quay về đây.

| Hạng mục | 🟢 AI được phép | 🟡 AI được phép, có kiểm soát | 🟠 AI chỉ góp ý | 🔴 AI cấm tuyệt đối |
|---|---|---|---|---|
| **Mô hình & ngữ nghĩa** | Tra cứu tên thuật ngữ, giải thích khái niệm | Vẽ sơ đồ minh họa | Góp ý định nghĩa của **tác giả** | Định nghĩa `G_t`, ngữ nghĩa ba giá trị, `FRESH` |
| **Lập luận & giả thuyết** | — | — | Hỏi "bước này dựa vào đâu?", phản biện | Viết giả thuyết, viết chứng minh, viết bổ đề |
| **Trích dẫn** | Tìm DOI **đã được tác giả xác minh** | Tra Crossref, điền bảng so sánh | — | **Bịa DOI, bịa tác giả/năm/tạp sanh, bịa số trang** |
| **Nội dung bài đọc** | Tóm tắt bài **tác giả đã cung cấp** | Trích xuất bảng từ PDF đã mua | — | Khẳng định nội dung bài **chưa đọc** |
| **Thí nghiệm** | Viết script, định dạng kết quả | Viết mã, chạy, vẽ đồ thị | Diễn giải xu hướng | **Bịa số liệu, bịa bảng, bịa lệnh chạy** |
| **Dữ liệu** | Viết parser, kiểm tra định dạng | Viết bộ lọc PII | — | Thu thập dữ liệu thật, xin quyền, ký phê duyệt đạo đức |
| **Mã nguồn** | Viết test, viết docstring, sửa lỗi | Viết phần lặp | Review thiết kế | Thay quyết định kiến trúc, chọn thuật toán thay tác giả |
| **Đạo đức & pháp lý** | Nhắc checklist | — | — | Lập hồ sơ phê duyệt, lấy đồng ý, quyết định ai là chủ sở hữu dữ liệu |
| **Venue & nộp bài** | Liệt kê hạn nộp | Soạn checklist | — | Chọn venue thay tác giả, ký tên, nộp dưới tên tác giả |
| **Phản hồi reviewer** | — | — | Sắp xếp ý reviewer | Viết phản hồi thay tác giả, cam kết sửa |
| **Hướng nghiên cứu** | Nêu lo ngại | — | **Ghi vào "Vấn đề cần tác giả quyết định"** | **Tự ý đổi hướng, tự bỏ RQ, tự đổi tiêu chí** |

### 9.1 Bốn câu hỏi tự kiểm trước khi giao việc cho AI

Hãy hỏi bốn câu này **mỗi lần**, không phải một lần:

1. **"Nếu tác giả phải giải thích điều này trước ban biên tập, tác giả có hiểu không?"**
   Nếu không — đừng giao.
2. **"Nếu AI làm sai, ai sẽ phát hiện, và khi nào?"** Nếu câu trả lời là "sẽ không ai phát hiện",
   đó là lý do để **không** giao.
3. **"Việc này có phải việc mà AI hay sai nhất không?"** Trích dẫn, số liệu, so sánh — đó là ba
   chỗ AI hay sai nhất. Càng ở những chỗ đó, càng phải tự làm.
4. **"Nếu tác giả bị hỏi về điều này ở buổi phản biện, tác giả có trả lời được không?"**
   Đây là câu quyết định. Nếu không, đó không phải việc của tác giả — và cũng không phải việc
   của AI.

---

## 10. Quy tắc về trích dẫn và liêm chính học thuật

### 10.1 Nhật ký trích dẫn — bắt buộc

Mỗi mục trích dẫn phải có một dòng trong `NOTES/cite_log.md`:

```
| Mã | Tái giả | Năm | Tên đầy đủ | DOI/định danh | Nguồn xác minh | Trạng thái đọc | Ngày kiểm tra |
|---|---|---|---|---|---|---|---|
```

Giá trị `Nguồn xác minh` phải là URL thật mà bạn đã truy vấn, ví dụ
`https://api.crossref.org/works/10.1145/3451159`.
Giá trị `Trạng thái đọc` chỉ nhận một trong ba giá trị: `FULL_TEXT_READ`, `ABSTRACT_ONLY`,
`METADATA_ONLY`. **Không có giá trị nào khác.**

### 10.2 Đạo đức AI — mức công bố tối thiểu

Theo thông lệ của các hội nghị CS, khi AI đóng góp đáng kể cho văn bản hoặc mã, cần **công bố**.
Tài liệu này đề xuất mức công bố sau — **tác giả nên kiểm tra hướng dẫn cụ thể của venue
mục tiêu trước khi nộp**, vì các hội nghị khác nhau yêu cầu khác nhau:

> *Phần tóm tắt, bảng biểu và một số lỗi chính tả trong bài báo này đã được hỗ trợ bởi trợ lý
> trợ lý ngôn ngữ do tác giả sử dụng. Mọi định nghĩa, mọi chứng minh, mọi quyết định nghiên cứu
> và mọi phân tích kết quả là của tác giả. Tác giả đã xác minh toàn bộ trích dẫn và toàn bộ số
> liệu được báo cáo.*

### 10.3 Những điều KHÔNG được làm

| Hành vi | Vì sao bị cấm |
|---|---|
| Trích dẫn một bài chỉ vì "nghe quen" | Đây là nguồn của **trích dẫn bịa** — lỗi bị phạt nặng nhất trong học thuật |
| Ghi "chúng tôi đã thử nghiệm" khi chưa chạy | **Bịa bằng chứng** — vi phạm nghiêm trọng nhất |
| Viết một chứng minh bằng AI rồi ghi là của mình | **Đạo đức** — và sẽ hỏng khi reviewer hỏi |
| Dùng số liệu minh họa trong bài báo | **Bịa kết quả thí nghiệm** |
| Bỏ qua kết quả bất lợi | Sai lệch chọn lọc (selective reporting) — vi phạm nghiêm trọng |
| Đóng gói lại một bản khác dưới dạng "đóng góp của chúng tôi" | **Đạo đức** và vi phạm bản quyền |
| Khai trừ phần AI đã viết | Khai trừ không trung thực |

---

## 11. Rubric tự đánh giá

Chấm điểm mỗi hạng mục **0–3** vào cuối mỗi quý. Điểm dưới 2 là cảnh báo.

| # | Hạng mục | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| 1 | **Đọc quyết định**: ba bài đã đọc đầy đủ, trạng thái đọc chính xác | Chưa đọc | Một bài | Hai bài | Cả ba, trạng thái ghi rõ |
| 2 | **Quyết định nhánh**: K1/K2 trả lời bằng văn bản, nhánh đã chốt | Chưa có | Có ghi chú rời | Có `REVISED_DECISION.md` | Đã chốt, có lý do và ngày |
| 3 | **Ngữ nghĩa**: định nghĩa không còn mơ hồ | Mơ hồ | Có nháp | Đã chốt | Đã chốt + có test |
| 4 | **Oracle**: độc lập, đã đối chiếu | Chưa có | Có code | Có test | Đã đối chiếu ≥ 20 ví dụ |
| 5 | **Bộ chứng nhận**: chạy trên ≥ 100 đồ thị, không sai lệch | Chưa có | < 50 | ≥ 100 | ≥ 100 + phân tích nguyên nhân |
| 6 | **Bổ đề P1–P5**: viết tay, đủ ký hiệu | Chưa có | Có nháp | Có bản nháp đầy đủ | Đã rà soát |
| 7 | **T1**: cố chứng minh | Chưa thử | Thử, bỏ dở | Bản nháp đầy đủ | Bản nháp đầy đủ, đã rà soát độc lập |
| 8 | **Trích dẫn**: mọi DOI đã truy vấn | Chưa có nhật ký | Có nhật ký | Đã truy vấn hết | Đã truy vấn hết + đúng trạng thái đọc |
| 9 | **Dữ liệu**: có nguồn thật, hoặc đã cam kết Phương án C có lý do | Không có | Đang tìm | Đã chọn hướng | Dữ liệu thật hoặc bộ sinh + độ trung thực đo được |
| 10 | **Thí nghiệm**: ≥ 5 mẫu, có seed, p99, CI | 1 mẫu | Nhiều nhưng thiếu seed | Đủ | Đủ + hiệu chỉnh nhiều so sánh |
| 11 | **Artefact**: tái lập được từ một lệnh | Chưa có | Có code | Có README | Tái lập được từ số 0 |
| 12 | **Bài báo**: không vi phạm N1–N4 | Chưa viết | Có nháp | Đã rà soát | Đã rà soát + đối chiếu độc lập |
| 13 | **Nhật ký AI**: biết chỗ nào AI viết và tác giả đã sửa | Không ghi | Ghi tệp | Ghi chi tiết | Ghi + đã đối chiếu lại |

**Tổng điểm tối đa: 39.** Nếu điểm ở bất kỳ hạng mục nào dưới 2, hãy coi đó là cảnh báo và xử
lý trước khi đi tiếp.

---

## 12. Vấn đề cần tác giả quyết định

Các mục dưới đây là những điểm mà quá trình audit **không tự quyết được**, hoặc là điểm mà một
người hỗ trợ kỹ thuật **không nên tự quyết**. Mỗi mục đưa ra lựa chọn và lý do, nhưng **không
lựa chọn thay tác giả**.

### V-1 — Ngân sách 25 h/tuần có thực tế không?

**Bối cảnh.** `RESEARCH_ROADMAP.md` §9 ước tính 1 300 h / 52 tuần ≈ 25 h/tuần, và ghi rõ đây là
"nhiều hơn một việc làm toàn thời gian". Nguồn cũng khuyến nghị: dưới ~20 h/tuần thì chuyển
sang nhánh **D-D**.

**Tại sao cần tác giả quyết:** chỉ tác giả biết mình có bao nhiêu giờ thực tế. Một kế hoạch 52
tuần dựa trên 25 h/tuần giả định sẽ thất bại ở Tuần 14 nếu thực tế là 15 h/tuần.

**Lựa chọn:** (a) cam kết ~25 h/tuần và giữ kế hoạch D-A; (b) giảm phạm vi sang D-B hoặc D-D
ngay từ đầu; (c) kéo dài lịch trình.

### V-2 — Nên chờ bản đầy đủ của TODS 2021 trước khi thiết kế chỉ mục?

**Bối cảnh.** TODS 2021 hiện là `ABSTRACT_ONLY`. Ba nguồn phụ đã đọc (NTNU 2021 của
Chakraborty–Najafi–Satti; phần Related Work của RLC ICDE 2023; abstract Crossref) đều cho thấy
nó là *static + complete + label-set-constrained* — tức **không** mô tả vùng một phần âm-đúng-đắn.
Nhưng đó là suy luận từ nguồn phụ, không phải từ bản đầy đủ.

**Tại sao cần tác giả quyết:** nếu bản đầy đủ có một đoạn về "partial" mà các nguồn phụ không
nêu, thì toàn bộ Tuần 17–26 có thể vô nghĩa.

**Lựa chọn:** (a) chờ bản đầy đủ trước khi thiết kế (chậm nhưng chắc); (b) thiết kế theo giả
định hiện tại, ghi rõ giả định, sửa nếu cần; (c) đi theo nhánh D-C/D-D vốn không phụ thuộc.

### V-3 — Có nên đưa TTP vào phần "công trình liên quan" khi nó là preprint chưa phải hội nghị?

**Bối cảnh.** TTP là preprint Zenodo 2026 của một tác giả duy nhất, CC-BY-4.0, chưa qua phản
biện hội nghị. Nhưng nó lại là nguồn bằng chứng mạnh nhất cho dự án (sụp đổ chứng nhận xuyên
phiên 100 % → 3 %).

**Tại sao cần tác giả quyết:** trích dẫn một preprint là hoàn toàn hợp lệ, nhưng cách diễn đạt
khác nhau. "Recent work shows…" khác với "A 2026 preprint reports…".

**Lựa chọn:** (a) trích dẫn với nhãn "preprint" rõ ràng; (b) không trích dẫn và tự trích dẫn hiện
tượng tương đương trong phần động; (c) chờ bản hội nghị.

### V-4 — Ngưỡng "độ trung thực" (fidelity) đủ để tin kết quả âm trên RQ5?

**Bối cảnh.** Nếu dùng Phương án C (bộ sinh tổng hợp), một kết quả âm trên RQ5 chỉ có thông tin
nếu bộ sinh tái tạo được hình dạng agent. Ngưỡng cụ thể chưa được đặt.

**Tại sao cần tác giả quyết:** ngưỡng nào là "đủ"? Đây là ngưỡng có tính đến ngữ nghĩa (đặc tả),
không có sẵn trong nguồn.

**Lựa chọn:** (a) đặt ngưỡng trước khi chạy (tiền đăng ký) để tránh hậu nghiệm; (b) đặt sau khi
nhìn kết quả (dễ hơn nhưng kém tin cậy); (c) báo cáo kết quả theo nhiều ngưỡng.

### V-5 — Có nên công bố kết quả âm (vùng một phần âm-đúng-đắn rỗng) như đóng góp chính?

**Bối cảnh.** `GO_NO_GO_DECISION.md` §5 (K3, K4) coi một kết quả "vùng rỗng" là **sống sót** và bản
thân nó là nhánh D-C — một kết quả đặc tả âm vẫn là đóng góp hợp lệ.

**Tại sao cần tác giả quyết:** nhiều tác giả coi kết quả âm là thất bại và cố giấu. Đây là quyết
định về cách bạn sẽ trình bày và cách bạn sẽ sống với nó.

**Lựa chọn:** (a) công bố trung thực và đóng khung là đặc tả; (b) nếu rỗng, tìm hướng khác; (c) giữ
nguyên kế hoạch D-A và ghi kết quả âm ở phần giới hạn.

---

## 13. Nguồn tham khảo

### 13.1 Tệp trong kho (workspace) đã tham khảo

| # | Đường dẫn tương đối | Nội dung dùng |
|---|---|---|
| 1 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` | Trạng thái CONDITIONAL GO; K1–K5 kèm hạn chót; nhánh D-A/D-B/D-C/D-D; bằng chứng E1–E5 và phản bằng chứng C1–C7; mã lỗi C6 (F-05) |
| 2 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` | Lịch 52 tuần, các tuần Tuần 1–4 và Tuần 9–12; §9 ngân sách 1 300 h; §10 cảnh báo "không triển khai trước quyết định Tuần 4"; mẫu checkpoint |
| 3 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` | Mô hình đồ thị, họ nhãn, ngữ nghĩa ba giá trị, nguyên tắc thiết kế, §19 về đường cơ sở và tiêu chí hiệu năng |
| 4 | `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` | Định danh chính xác ba bài quyết định; trạng thái `ABSTRACT_ONLY` / `FULL_TEXT_READ` / `METADATA_ONLY`; cảnh báo nhầm lẫn hai bài ICDE 2023; cảnh báo cổng js-challenge; sự phân giải DOI DataCite |
| 5 | `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` | Bổ đề P1–P5; đối tượng mở `FRESH(s, P)`; căng thẳng bất biến append-only; lỗ hổng logic đã biết trong các bản nháp |
| 6 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` | Yêu cầu cấu trúc R1–R7; kết luận 0/20 dataset đạt; checklist 22 giờ |
| 7 | `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` | Chuỗi phụ thuộc các khoảng trống; GAP-01 trích nguyên văn |
| 8 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` | Hướng được khuyến nghị và các nhánh dự phòng |
| 9 | `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` | Các phản chứng tối thiểu CE-1…CE-9 dùng làm mẫu |
| 10 | `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md` | Quy ước ký hiệu, ký pháp; mẫu văn phong song ngữ |
| 11 | `14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md` | Bối cảnh bảo mật AI-agent |
| 12 | `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` | Mô hình, họ nhãn, ngữ nghĩa ba giá trị, lỗi F-01/F-02/F-03, giới hạn của bản nháp lý thuyết |
| 13 | `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` | Ba phương án dữ liệu; tiêu chí chuyển đổi; mối đe dọa "kết luận âm không có thông tin" |
| 14 | `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` | Giao thức PRISMA 2020; quy tắc dừng snowballing đã sửa; giao thức báo cáo đường cơ sở; phương pháp thống kê |
| 15 | `AI_SECURITY_RESEARCH_2027/_tools/audit/secret_scan.py` | Mẫu quét bí mật để dùng trước mỗi commit |

### 13.2 Trích dẫn bên ngoài

Các mục dưới đây là mục đã được xác minh trong kho (xem `DECISIVE_PAPERS_REPORT.md`):

| Mã | Tài liệu | DOI / định danh | Trạng thái đọc |
|---|---|---|---|
| **[TODS21]** | Yangjun Chen, Gagandeep Singh. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. | `10.1145/3451159` | **ABSTRACT_ONLY** — cần quyền truy cập tổ chức ACM hoặc SNU Library |
| **[IFCA23]** | Pang, Zou, Liu. *IFCA.* ICDE 2023, pp.2220–2234. | `10.1109/icde55515.2023.00172` | **METADATA_ONLY** — cần quyền truy cập tổ chức IEEE |
| **[RLC23]** | Chao Zhang, Angela Bonifati, Hugo Kapp, Vlad Ioan Haprian, Jean-Pierre Lozi. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp.67–81. | `10.1109/icde55515.2023.00013` · arXiv `2203.08606` | **FULL_TEXT_READ** |
| **[TTP26a]** | Andre Byrd. *Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field.* Zenodo preprint, 2026. | `10.5281/zenodo.20786402` · SSRN `10.2139/ssrn.6973658` | **FULL_TEXT_READ** |
| **[TTP26b]** | Andre Byrd. *…: An Empirical Evaluation — Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation.* Zenodo preprint, 2026. | `10.5281/zenodo.20793383` | **FULL_TEXT_READ** |
| **[TTP26c]** | Andre Byrd. *…: Measured Generalization Across Models and Topologies — An Empirical Companion (v0.3).* Zenodo preprint, 2026. | `10.5281/zenodo.20838847` | **FULL_TEXT_READ** |
| **[PRISMA20]** | Page, M. J.; McKenzie, J. E.; Bossuyt, P. M.; et al. *PRISMA 2020 statement: an updated guideline for reporting systematic reviews.* BMJ 372:n71, 2021. | `10.1136/bmj.n71` | **ĐÃ XÁC MINH** qua Crossref |

**Lưu ý về DOI DataCite.** `DECISIVE_PAPERS_REPORT.md` §3 ghi rõ: `https://api.crossref.org/works/10.5281/zenodo.20793383`
trả HTTP 404, nhưng DOI **vẫn hợp lệ** qua `https://doi.org/10.5281/zenodo.20793383` và API Zenodo.
Đây là hiện tượng chỉ mục của Crossref đối với DOI đăng ký qua DataCite, **không** phải DOI hỏng.
Khi tra cứu, hãy dùng **Zenodo API** cho các DOI này.

**Nguyên tắc áp dụng:** mọi tài liệu phương pháp khác (Efron–Tibshirani 1993, Cliff 1993,
Benjamini–Hochberg 1995, Wohlin 2014, PRISMA 2020) được liệt kê và gắn nhãn xác minh trong
`09_PHUONG_PHAP_NGHIEN_CRU.md`. Dùng đúng mã trích dẫn đó khi viết bài.

---

*End of document. Tài liệu này là bản khởi đầu để tác giả sửa — mọi mục nên được điều chỉnh
cho phù hợp với hoàn cảnh thực tế của bạn.*
