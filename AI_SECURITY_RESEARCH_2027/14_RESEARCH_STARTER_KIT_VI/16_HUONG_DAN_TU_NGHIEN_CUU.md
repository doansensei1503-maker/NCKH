# 16 — HƯỚNG DẪN TỰ HỌC

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent
> Provenance Graphs*; thuật toán **APEX** (*Absence Proof EXactness* — tên làm việc tạm thời).
>
> **Ngôn ngữ:** tiếng Việt; thuật ngữ kỹ thuật song ngữ ở lần xuất hiện đầu. Tên bài báo, tên
> tác giả, DOI, công thức, tên biến, mã định danh giữ nguyên tiếng Anh.
>
> **Đối tượng:** biết Python cơ bản, yếu toán học, chưa có kinh nghiệm nghiên cứu.

---

## 0. Ai tài liệu này dành cho, và dùng nó như thế nào

Tài liệu này dành cho **một người** vừa bắt đầu nghiên cứu, có Python cơ bản, yếu toán, và
**không biết** nghiên cứu là gì.

**Có ba điều cần nói thẳng trước khi bắt đầu:**

1. **12 tuần không đủ để làm nghiên cứu.** Nó đủ để **bắt đầu** nghiên cứu một cách đúng
   cách, và đó mới là điều bạn cần. `10_KE_HOACH_15_THANG.md` là lịch 15 tháng cho **tới lúc
   nộp bài**; 12 tuần ở đây là lịch **học** — cần thiết để chuẩn bị cho 15 tháng đó.
2. **Bạn sẽ không hiểu hết.** Mục tiêu của 12 tuần là **hiểu đúng những gì quan trọng**, không
   phải hiểu tất cả. `READING_LIST.md` có **87 mục**; nếu bạn cố đọc hết trong 12 tuần, bạn sẽ
   không đọc được mục nào.
3. **Tài liệu này sẽ bị thay đổi.** Khi bạn hiểu rõ hơn, bạn sẽ thấy kế hoạch ở đây có chỗ
   sai. Đó là **điều tốt** — nghĩa là bạn đã tiến được. Ghi lại thay đổi vào `NOTES/`.

---

## Mục lục (Table of Contents)

- [0. Ai tài liệu này dành cho, và dùng nó như thế nào](#0-ai-tài-liệu-này-dành-cho-và-dùng-nó-như-thế-nào)
- [1. Thứ tự ưu tiên đọc trong READING_LIST.md](#1-thứ-tự-ưu-tiên-đọc-trong-reading_listmd)
- [2. Cách đọc một bài báo hệ thống hiệu quả](#2-cách-đọc-một-bài-báo-hệ-thống-hiệu-quả)
- [3. Môi trường Python tái lập được](#3-môi-trường-python-tái-lập-được)
- [4. Cách ghi chú để nó trở thành phần bài báo](#4-cách-ghi-chú-để-nó-trở-thành-phần-bài-báo)
- [5. Nhật ký nghiên cứu](#5-nhật-ký-nghiên-cứu)
- [6. Kế hoạch tự học 12 tuần](#6-kế-hoạch-tự-học-12-tuần)
  - ](#61-tuần-1-nền-tảng-và-môi-trường)
  - ](#62-tuần-2-toán-học-và-cấu-trúc-dữ-liệu)
  - ](#63-tuần-3-đồ-thị-nhân-quả-và-dòng-dữ-liệu)
  - ](#64-tuần-4-học-cách-đọc-bài-báo-hệ-thống)
  - ](#65-tuần-5-ngữ-nghĩa-và-chỉ-mục-đầu-tiên)
  - ](#66-tuần-6-oracle-và-kiểm-thử-vi-sai)
  - ](#67-tuần-7-bốn-họ-nhãn-và-ngữ-nghĩa-ba-giá-trị)
  - ](#68-tuần-8-bảo-đảm-an-toàn-và-giám-sát-runtime)
  - ](#69-tuần-9-tính-động-và-cập-nhật-tăng-dần)
  - ](#610-tuần-10-thiết-kế-thực-nghiệm-và-thống-kê)
  - ](#611-tuần-11-bốn-bài-quyết-định-và-tiêu-chí-giết)
  - ](#612-tuần-12-viết-và-đóng-gói-artefact)
- [7. Checklist "bạn đã sẵn sàng bắt đầu triển khai khi..."](#7-checklist-bạn-đã-sẵn-sàng-bắt-đầu-triển-khai-khi)
- [8. Bài tập (8 bài, kèm đáp án)](#8-bài-tập-8-bài-kèm-đáp-án)
- [9. Vấn đề cần tác giả quyết định](#9-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Thứ tự ưu tiên đọc trong READING_LIST.md

`READING_LIST.md` §5 đếm **87 mục**, ước tính **~213 giờ** đọc đầy đủ. Bạn không có 213 giờ
trong 12 tuần — bạn có khoảng **30 giờ/tuần × 12 = 360 giờ**, và **không phải giờ nào** cũng
dành cho đọc.

## 1.1. Bốn tầng, sắp lại theo "khi nào cần"

| Tầng trong `READING_LIST.md` | Mục | Giờ ước tính | Khi nào cần | Tổng |
|---|---|---|---|---|
| **Tier 1 + 1b** | 7 | ~28 h | **Tuần 1–4** (chặn quyết định GO) | ~28 h |
| **Tier 2** | 15 | ~62 h | Tuần 5–12 (nền thuật toán) | ~62 h |
| **Tier 3** | 14 | ~46 h | Tuần 8–12 (framing bảo mật) | ~46 h |
| **Tier 4** | ~40 (chọn lọc) | ~40 h | Tuần 11–12 (đọc mục tiêu 8–10 bài) | ~15 h (chọn lọc) |
| **Tier 5** | 6 | ~25 h | Tuần 10–12 (dữ liệu, bộ sinh) | ~12 h |
| **Tier 6** | 5 | ~12 h | Tuần 12+ (venue, artefact) | ~3 h |
| | | | | **~166 h** |

**166 giờ** đọc trong 12 tuần là **nhiều** — nhưng nó phải chia đều với code và viết. Xem
`10_KE_HOACH_15_THANG.md` để biết ngân sách thực tế cho giai đoạn đọc.

## 1.2. Bốn quy tắc đọc (theo `READING_LIST.md` §6)

1. **Đọc có câu hỏi.** Mỗi bài được đọc để trả lời một RQ hoặc một K-criterion. Đọc 900 bài
   không có cấu trúc là **bất khả thi** và tạo ra **không** gì dùng được.
2. **Ghi chú có cấu trúc** — một trang cho mỗi bài, với: vấn đề, cơ chế, soundness, động,
   nhãn, tính một phần, không gian, thời gian truy vấn, **cái nó không làm**, và "**cái này
   có đe dọa dự án không?**".
3. **Câu hỏi đe dọa là bắt buộc.** Nếu đọc xong mà không trả lời, bạn **chưa** đọc xong.
4. **Ghi lại kết quả âm.** "Bài này làm X, vì vậy dự án phải là Y-không-X" là ghi chú **giá
   trị nhất** mà một bài báo có thể tạo ra.

## 1.3. Bốn bài quyết định — đọc **trước mọi thứ khác**

`READING_LIST.md` §7 liệt kê bốn bài quyết định. Đây là **bốn bài** (không phải ba như
`GO_NO_GO_DECISION.md` §5 K1 ghi — xem VĐ-1 ở `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md`):

| # | Bài | Venue / Năm | DOI | Vai trò |
|---|---|---|---|---|
| 1 | **Reachability indexing survey** (CSUR) | ACM Computing Surveys 2025/2026 | xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` | Bản đồ đọc; bằng chứng cho khoảng trống |
| 2 | **Chen & Singh** | ACM TODS 46(2):1–50, 2021 | `10.1145/3451159` | **K1** — có thể đã đặc trưng hóa chế độ sound-partial |
| 3 | **IFCA** (Pang, Zou, Liu) | ICDE 2023, pp. 2220–2234 | `10.1109/icde55515.2023.00172` | **K1** — có hỗ trợ biến thể một phần không |
| 4 | **TTP** (Andre Byrd, tác giả duy nhất) | Zenodo preprint 2026 | `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847` | **K2** — có sẵn chứng nhận vắng mặt cấp tác tử không |

**Về TTP — một lưu ý về thân phận:** `GO_NO_GO_DECISION.md` §5 K1 ghi *"Zou et al., TTP,
VLDB 2025"*. Tài liệu đã xác minh sau đó cho thấy TTP là **Andre Byrd (tác giả duy nhất)**,
**preprint Zenodo năm 2026**, với ba DOI nêu trên — **không** phải "Zou et al., VLDB 2025".
Hãy dùng thân phận đã xác minh khi viết bất kỳ đâu.

**Quy tắc:** nếu bạn chỉ đọc **một** thứ trong 12 tuần này, hãy đọc **bốn bài này**. Chúng
quyết định toàn bộ hướng đi của dự án.

---

# 2. Cách đọc một bài báo hệ thống hiệu quả

Đây là kỹ năng có giá trị nhất bạn sẽ học. Người mới thường đọc bài báo **từ trang đầu đến
cuối**, và kết quả là: 3 giờ đọc, không nhớ gì, không viết được gì.

## 2.1. Ba lớp đọc — "đọc ba lần" (three-pass method)

Đây là phương pháp kinh điển của sư phạm khoa học, áp dụng rất tốt cho bài báo hệ thống.

| Lớp | Thời gian | Bạn làm gì | Bạn **không** làm gì |
|---|---|---|---|
| **Lớp 1 — Quét** | 10–15 phút | Đọc **tiêu đề, abstract, §1 (giới thiệu), §6/§7 (kết quả/kết luận), hình 1, bảng 1**. Đọc phần kết luận để biết họ **khẳng định** gì | **Không** đọc phương pháp, **không** đọc phân tích, **không** ghi chú chi tiết |
| **Lớp 2 — Cấu trúc** | 30–45 phút | Đọc phần liên quan, phát biểu bài toán, **phần đóng góp**, và **các phần thực nghiệm ở mức thiết kế** (bảng cấu hình, đồ thị kết quả chính). Ghi chú một trang | **Không** đọc lời chứng minh chi tiết, **không** đọc phụ lục |
| **Lớp 3 — Kỹ thuật** | 2–4 giờ | Chỉ khi bài thực sự cần. Đọc lời chứng minh, phân tích độ phức tạp, và **tìm điểm khác biệt so với thiết kế của bạn** | Không đọc phần không liên quan |

**Quy tắc quyết định:** bạn **không** được đọc lớp 3 cho một bài mà bạn không thể trả lời
"tôi đọc lớp 3 này để làm gì?". Ở dự án này, lớp 3 chỉ dành cho: **DLCR §4.1.6** (đoạn giải
thích vì sao chỉ mục một phần không thể chứng nhận phủ định), và **bốn bài quyết định**.

## 2.2. Mẫu ghi chú một trang (bắt buộc)

Mỗi bài đọc xong phải có **một** file trong `NOTES/papers/`, theo mẫu này:

```markdown
# <Tên viết tắt> — <Tên đầy đủ> — <Venue> <Năm>
Đọc ngày: <dd/mm/yyyy>   Đọc lớp: 1 / 2 / 3   Giờ: <h>

## 1. Vấn đề
<1–3 câu: bài giải quyết vấn đề gì, cho ai>

## 2. Cơ chế (1–3 câu)
<Chỉ phần cốt lõi. Không copy.>

## 3. Bảng đánh giá 5 trục
| Trục | Có? | Trích dẫn (số trang/§) |
|---|---|---|
| Sound-negative (âm đúng đắn) | ☐ Có ☐ Không ☐ Một phần | |
| Partial (một phần) | ☐ Có ☐ Không | |
| Dynamic (động) | ☐ Có ☐ Không | |
| Label-constrained (ràng buộc nhãn) | ☐ Có ☐ Không | |
| Certified agent-level absence | ☐ Có ☐ Không | |

## 4. Chi phí
- Không gian: <...>
- Truy vấn: <...>
- Xây dựng / cập nhật: <...>

## 5. CÁI NÓ KHÔNG LÀM
<Quan trọng nhất. Ví dụ: "không có nhãn"; "đầy đủ, không một phần";
"tĩnh, không động"; "không chứng nhận phủ định">

## 6. CÂU HỎI ĐE DỌA (bắt buộc)
Có đe dọa dự án không?  ☐ Có  ☐ Không
Nếu CÓ: dự án phải làm gì-không-làm?
Nếu KHÔNG: nó cho ta cái gì để dùng?

## 7. Ghi chú cần trích dẫn
- <trích dẫn nguyên văn, có số trang> → <ý nghĩa>

## 8. Trạng thái
☐ ĐÃ XÁC MINH   ☐ CÓ BẰNG CHỨNG MỘT PHẦN   ☐ CHƯA XÁC MINH
DOI đã tra cứu?  ☐ Có (URL: ____)  ☐ Chưa
```

## 2.3. Bốn mẹo cụ thể cho bài báo đồ thị

1. **Đọc §"thí dụ chạy" (running example) trước phần thuật toán.** Ví dụ chạy cho bạn biết
   thuật toán **làm gì** mà không cần đọc định nghĩa hình thức. Với DLCR, ví dụ chạy trên một
   đồ thị 5–6 đỉnh là đủ để hiểu toàn bộ ý tưởng.
2. **Bỏ qua lời chứng minh ở lớp 2, nhưng đọc phát biểu định lý.** Bạn cần biết họ **chứng
   minh gì**, không cần biết họ chứng minh **thế nào** (trừ khi bạn định dùng kỹ thuật đó).
3. **Tìm "cái bài này tự thừa nhận không làm".** Hầu hết bài báo đều có một câu như
   *"we do not consider dynamic updates"* hoặc *"we assume the label set is fixed"*. Câu đó là
   **vũ khí** của bạn — đó chính là khoảng trống.
4. **Đọc phần "threats to validity" / "limitations" của bài báo đó.** Nếu bài đó thừa nhận
   không xử lý nhãn, bạn **không** cần chứng minh điều đó.

## 2.4. Quy tắc "20 phút"

Nếu sau **20 phút** bạn không hiểu bài báo đang giải quyết vấn đề gì, **dừng lại**. Ghi:
*"không hiểu vì sao quan trọng"*. Viết câu đó vào `NOTES/papers/`. Nó là một **tín hiệu**
(rủi ro R-T-06/R-T-07 trong `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md`): nếu bạn không hiểu baseline, bạn
sẽ không tái lập được nó, và cột so sánh của bạn sẽ là vô nghĩa.

---

# 3. Môi trường Python tái lập được

**Mục tiêu:** một người khác (hoặc reviewer) chạy `make reproduce` trên máy của họ và được
**cùng kết quả**.

## 3.1. Yêu cầu phiên bản

- **Python 3.11 hoặc 3.12.** Không dùng 3.13 (một số gói chưa có wheel). Không dùng 3.9
  (một số cú pháp hiện đại không dùng được).
- Ghi phiên bản **chính xác** trong `pyproject.toml` và trong bài báo.

## 3.2. Bốn bước thiết lập (chạy một lần)

```powershell
# 1. Tạo môi trường ảo (virtual environment)
cd D:\NCKH\AI_SECURITY_RESEARCH_2027
py -3.11 -m venv .venv

# 2. Kích hoạt
.\.venv\Scripts\Activate.ps1

# 3. Nâng cấp pip và cài đặt công cụ ghim phiên bản
python -m pip install --upgrade pip
pip install pip-tools

# 4. Tạo requirements.txt ghim phiên bản
pip-compile requirements.in --output-file requirements.txt
```

**Tại sao dùng `pip-compile` thay vì viết tay:** `requirements.in` liệt kê các gói ở mức
"ý muốn" (`numpy`, `pandas`, `networkx`, `pytest`, `hypothesis`, `matplotlib`, `scipy`),
còn `requirements.txt` là **bản ghim phiên bản chính xác** có hash. Người khác cài
`requirements.txt` và nhận đúng môi trường của bạn.

## 3.3. Cấu trúc thư mục mã (đề xuất)

```
AI_SECURITY_RESEARCH_2027/
├── .venv/                      # không commit
├── requirements.in             # ý muốn
├── requirements.txt            # ghim phiên bản (COMMIT)
├── pyproject.toml              # cấu hình pytest + metadata
├── Makefile                    # lệnh tái lập
├── src/
│   ├── apex/                   # mã chỉ mục
│   │   ├── __init__.py
│   │   ├── model.py            # lớp đồ thị có nhãn
│   │   ├── semantics.py        # bốn họ nhãn, hàm thỏa mãn
│   │   ├── index.py            # thuật toán APEX
│   │   └── oracle.py           # oracle độc lập — file RIÊNG, không import apex
│   ├── harness/                # bộ chứng nhận vi sai
│   │   ├── differential.py
│   │   ├── properties.py       # Hypothesis
│   │   └── metamorphic.py
│   └── generators/             # bộ sinh DAG có nhãn
│       ├── families.py         # 5 họ đồ thị
│       └── labels.py           # 2 chế độ gán nhãn
├── tests/
│   ├── test_semantics.py
│   ├── test_differential.py
│   ├── test_properties.py
│   └── test_regression_F01.py  # bài test hồi quy cho F-01
├── scripts/
│   ├── run_experiments.py
│   └── make_tables.py          # sinh bảng từ dữ liệu thô
├── results/                    # dữ liệu thô (JSON/CSV) — COMMIT
├── NOTES/
└── PAPER/
    ├── semantics.md
    ├── theory.md
    ├── evaluation.md
    └── ...
```

**Quy tắc quan trọng nhất:** `src/apex/oracle.py` **không được** `import` bất kỳ thứ gì trong
`src/apex/`. Đó là toàn bộ ý nghĩa của "oracle độc lập" (`12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` §1).
Nếu oracle dùng chung hàm với chỉ mục, nó **không** là oracle.

## 3.4. Kiểm soát hạt giống (seed control) — phần quan trọng nhất

Mọi phép đo phải **tái lập được**. Quy tắc:

```python
# src/apex/seeding.py
import random

def make_rng(*parts) -> random.Random:
    """Tạo RNG có hạt giống ghi được.

    Hạt giống được tạo từ các thành phần có nghĩa, KHÔNG phải từ thời gian —
    nếu không, hai lần chạy sẽ cho hai kết quả khác nhau và không thể so sánh.
    """
    seed = hash(tuple(str(p) for p in parts)) % (2**32)
    return random.Random(seed)
```

**Quy tắc vàng của `18_TIEU_CHI_DANH_GIA_TIEN_DO.md`:** hạt giống phải **cố định và ghi log**.
Mỗi lần chạy thực nghiệm phải ghi:

| Trường | Ví dụ |
|---|---|
| `config_id` | `er_5000_sigma4_sel0.01` |
| `seed` | `20260115` |
| `harness_seed` | `987654321` |
| `timestamp` | `2026-12-15T14:23:01+07:00` |
| `python_version` | `3.11.9` |
| `platform` | `Windows-10-...` |
| `cpu_model` | từ `platform.processor()` |
| `git_commit` | `a1b2c3d` |

**Và:** commit **cùng kết quả** với mã. Một reviewer phải có thể chạy lại và được đúng con số
trong bài báo.

## 3.5. `Makefile` — bốn mục tiêu

```makefile
.PHONY: install test experiments tables reproduce clean

install:
	python -m pip install -r requirements.txt

test:
	python -m pytest tests/ -q --tb=short

experiments:
	python scripts/run_experiments.py --config configs/full.yaml --out results/

tables:
	python scripts/make_tables.py --results results/ --out PAPER/tables/

reproduce: install test experiments tables
	@echo "Done. Results in results/, tables in PAPER/tables/"

clean:
	rm -rf results/ .pytest_cache/ __pycache__/
```

**`reproduce` là mục tiêu mà reviewer sẽ chạy.** Nó phải chạy từ **checkout sạch** và tạo ra
**cùng** bảng.

## 3.6. Kiểm thử (pytest) — ba loại bạn cần ngay từ tuần 6

| Loại | Công cụ | Mục đích |
|---|---|---|
| **Đơn vị** | `pytest` | Kiểm tra hàm `project`, hàm thỏa mãn, hàm chèn |
| **Tính chất** (property-based) | `hypothesis` | Sinh đầu vào ngẫu nhiên và kiểm tra bất biến — xem `11` §5 |
| **Hồi quy** (regression) | `pytest` + file dữ liệu | Mỗi lỗi F-01/F-02/F-03 có **một** bài test riêng, tái hiện đúng lỗi đó |

**Bài test hồi quy là loại quan trọng nhất** và thường bị bỏ sót. Mẫu:

```python
# tests/test_regression_F02.py
"""Hồi quy cho F-02: gộp lớp dưới xấp xỉ gây âm tính giả.

Tái hiện từ: NOTES/failures/2026-11-xx-F02-minimal.json
KHÔNG được xoá test này. Nếu lỗi quay lại, nó phải fail.
"""
import json
from pathlib import Path

def test_F02_class_merging_under_approximation():
    case = json.loads(
        (Path(__file__).parent / "data" / "F02_minimal.json").read_text()
    )
    # oracle kiểm độc lập: phải có đường đi thỏa mãn
    assert oracle_has_satisfying_path(case) is True
    # chỉ mục: phải KHÔNG trả FALSE (đây là lỗi trước khi sửa)
    result = apex_query(case["graph"], case["query"])
    assert result != FALSE, "F-02 tái phát: chỉ mục trả FALSE cho câu hỏi có đường đi"
```

## 3.7. Kiểm tra nhanh xem môi trường có đúng không

Chạy lệnh này **mỗi tuần** (2 phút):

```powershell
.\.venv\Scripts\Activate.ps1
python -c "import sys, numpy, pandas, networkx, pytest, hypothesis; print(sys.version); print('OK')"
python -m pytest tests/ -q
git log -1 --format=%H
```

Nếu lệnh đầu in ra phiên bản Python **không phải** 3.11/3.12, bạn đang ở sai môi trường —
đây là nguyên nhân số 1 của "kết quả không tái lập được".

---

# 4. Cách ghi chú để nó trở thành phần bài báo

**Vấn đề:** bạn sẽ viết 4 000 giờ ghi chú và 40 giờ viết bài báo, rồi phát hiện bạn **không
nhớ** gì. Giải pháp: **ghi chú có cấu trúc, theo đúng cấu trúc bài báo, từ đầu.**

## 4.1. Bốn loại ghi chú và nơi chúng đi

| Loại | Ví dụ | Đi đâu |
|---|---|---|
| **Định nghĩa** | "Điều kiện soundness: ... (nguồn: `07` §3)" | `PAPER/semantics.md` |
| **Kết quả đo** | "byte/đỉnh = X ± Y ở cấu hình Z" | `results/` → bảng |
| **Quan sát từ tài liệu** | "DLCR §4.1.6 nói X (trích nguyên văn)" | `PAPER/related_work.md` |
| **Suy luận của bạn** | "→ Vì vậy chỉ mục một phần không thể chứng nhận phủ định" | `PAPER/related_work.md` (mục "Nguyên nhân khoảng trống") |

**Nguyên tắc phân biệt:** bạn **luôn** biết đâu là trích dẫn và đâu là suy luận của bạn. Khi viết
bài báo, bạn sẽ vô tình biến suy luận của mình thành "đã biết". Ghi rõ từ đầu.

## 4.2. Cấu trúc `PAPER/` khớp với cấu trúc bài báo

| File | § của bài báo | Nội dung |
|---|---|---|
| `PAPER/intro.md` | §1 | Đóng góp, khoảng trống, định nghĩa vấn đề |
| `PAPER/related_work.md` | §2 | Bảng so sánh + **nguyên nhân** khoảng trống |
| `PAPER/model.md` | §3 | Mô hình, ngữ nghĩa ba giá trị, điều kiện soundness |
| `PAPER/theory.md` | §4 | T1–T5 (ghi rõ trạng thái PROPOSED) |
| `PAPER/algorithm.md` | §5 | APEX, `FRESH`, độ phức tạp |
| `PAPER/evaluation.md` | §6 | Thiết kế thực nghiệm, kết quả |
| `PAPER/limitations.md` | §7 | Giới hạn đã biết, đe dọa độ tin cậy |
| `PAPER/tables/` | | File `.md` cho mỗi bảng |

**Và một quy tắc rất quan trọng:** `PAPER/limitations.md` **tồn tại từ ngày đầu tiên**, và bạn
**ghi vào đó ngay khi phát hiện** một giới hạn. Nếu bạn để dành viết nó vào cuối, bạn sẽ viết
nó vào cuối và nó sẽ **rỗng** hoặc **ngụy trang**.

## 4.3. Ghi chú trở thành § bài báo — quy trình 4 bước

```text
Bước 1  GHI CHÚ          "DLCR §4.1.6: 'partial indexes cannot certify negatives'
                           (trích nguyên văn, 2 câu)"
       ↓
Bước 2  CHUYỂN VÀO §2    "DLCR is the closest competitor [DLCR22]. Its §4.1.6
                           observes that partial indexes cannot certify negatives:
                           <trích dẫn>. We build on this: ... (nguồn của khoảng trống
                           nghiên cứu, xem §2.3)"
       ↓
Bước 3  KẾT NỐI          "...which is the gap we address in §3.2"
       ↓
Bước 4  KIỂM TRA          Mỗi câu trong §2 phải có một mục trong ma trận truy vết
                           (_SUP_12_TIEU_CHI_DANH_GIA_RQ.md §6)
```

**Bước 4 là bước bị bỏ nhiều nhất, và nó là bước chống lỗi hiệu quả nhất.**

## 4.4. Bốn loại ghi chú KHÔNG được dùng

| Loại | Vì sao không dùng |
|---|---|
| "Bài này hay" | Không dùng được. Viết lại thành: "bài này làm X, không làm Y" |
| Copy toàn bộ đoạn trích | Bản quyền + không phản ánh hiểu biết. Chép **một câu** có số trang |
| "Tôi nghĩ bài này có vấn đề" mà không có bằng chứng | Trở thành tuyên bố không được hỗ trợ. Hoặc bỏ, hoặc kiểm chứng |
| Ghi chú không có nguồn (không biết ở trang nào) | Không trích được. Khi đọc lại, bạn sẽ không tin nó |

---

# 5. Nhật ký nghiên cứu

Nhật ký nghiên cứu (research log) là **một tài liệu riêng**, khác ghi chú. Ghi chú là **về
tài liệu**; nhật ký là **về quá trình**.

## 5.1. Vì sao cần nhật ký

1. **Để tái tạo quyết định.** Sáu tháng sau, bạn sẽ hỏi "tại sao tôi lại chọn họ nhãn này?".
   Nhật ký trả lời.
2. **Để phát hiện trì hoãn.** Nếu 5 ngày liên tiếp không có mục tiêu nào hoàn thành, đó là
   tín hiệu cảnh báo sớm (R-TM-03).
3. **Để viết phần "Giới hạn" và "Công việc tương lai"** một cách trung thực — vì bạn đã ghi
   lại những gì đã thử và thất bại.
4. **Để bảo vệ đóng góp khi tác giả khác hỏi.** Nhật ký cho thấy ai làm gì khi nào.

## 5.2. Mẫu nhật ký hằng ngày

```markdown
## 2026-12-15 (Thứ Hai) — Tuần 02, ngày 2/5 — 6.0 h

### Hôm nay làm gì
- 4.0 h — đọc DLCR §4.1.6, ghi trích dẫn 2 câu vào NOTES/papers/DLCR.md
- 1.5 h — viết hàm project() cho họ Conjunctive trong src/apex/semantics.py
- 0.5 h — sửa 2 bài test pytest fail

### Tôi học được gì
- §4.1.6 của DLCR nói rõ: chỉ mục một phần dùng tập bao phủ (covering set) nên khi
  không tìm thấy đường đi trong tập đó, KHÔNG thể kết luận là không có đường đi.
  → Đây là nguồn gốc của khung "âm đúng đắn" (sound-negative) của dự án.
  (Nguồn: DLCR_vldb2022.md §4.1.6 — cần đối chiếu lại số trang khi viết bài.)

### Quyết định
- Tôi sẽ dùng "tập bao phủ" (covering set) làm cơ chế cơ sở cho APEX, và thêm
  điều kiện soundness để ràng buộc khi nào "không tìm thấy" được phép nâng thành FALSE.

### Vướng
- Chưa hiểu vì sao DLCR dùng "tập bao phủ" mà không dùng "đường đi đơn điệu" (single
  path) — cần đọc lại §3 của DLCR.

### Kế hoạch ngày mai
- Đọc DLCR §3 để hiểu covering set.
```

## 5.3. Năm quy tắc cho nhật ký

1. **Ghi mỗi ngày, dù chỉ 1 dòng.** Liên tục quan trọng hơn chi tiết.
2. **Ghi "quyết định" riêng.** Quyết định là thứ khó nhất để tái tạo.
3. **Ghi "vướng"** — đó là danh sách việc cần làm rõ. Nếu một mục "vướng" tồn tại quá
   2 tuần, nó là một **vấn đề** và cần được ghi vào sổ rủi ro (`13`).
4. **Ghi giờ thực tế**, không phải giờ dự kiến. Lệch này cho bạn biết lịch có thật không.
5. **Không xoá.** Kể cả khi bạn nghĩ sai. Nhật ký có giá trị **đặc biệt** ở những lúc bạn
   nghĩ sai.

## 5.4. Mẫu checkpoint hằng tuần

Theo `RESEARCH_ROADMAP.md` §10:

```markdown
# CHECKPOINT — Tuần NN (dd/mm – dd/mm/yyyy)

## 1. Giờ
- Kế hoạch: 30 h   Thực tế: ___ h   Lệch: ___ h

## 2. Mốc chặn giai đoạn
- Cổng chặn: ___
- Đạt?  ☐ Có ☐ Không
- Nếu không: hành động + hạn: ___

## 3. Tiêu chí giết
| K | Trạng thái | Ghi chú |
|---|---|---|
| K1 | | |
| K2 | | |
| K3 | | |
| K4 | | |
| K5 | | |

## 4. Bài báo
- Mục đã viết xong: ___
- Đoạn trích đã lưu trong PAPER/: ___

## 5. Kiểm thử
- Số bản thể hiện chạy: ___   `Soundness rate`: ___
- Lỗi mới phát hiện: ___

## 6. Rủi ro
- Tín hiệu cảnh báo sớm mới: ___
- Rủi ro nào tăng mức: ___

## 7. Tuần tới — ba việc lớn
1.
2.
3.
```

---

# 6. Kế hoạch tự học 12 tuần

**Cấu trúc mỗi tuần** (thống nhất):

| Mục | Nội dung |
|---|---|
| **Đọc** | Tài liệu trong bộ khởi động (mục § cụ thể) + tài liệu ngoài (tên + URL thật) |
| **Bài tập** | Việc cụ thể phải làm |
| **Artefact** | Một sản phẩm **kiểm chứng được** |
| **Tự kiểm** | Một câu hỏi tự kiểm tra — nếu không trả lời được, tuần đó chưa xong |

**Quy ước về giờ:** mỗi tuần 30 giờ. Phân bổ gợi ý: **đọc 40 %** (12 h), **code 40 %** (12 h),
**viết + ghi chú 20 %** (6 h).

---

## 6.1. Tuần 1 — Nền tảng và môi trường

| Mục | Nội dung |
|---|---|
| **Đọc** | `01_TONG_QUAN_DE_TAI.md` (toàn bộ — 30 phút). `02_BO_KHUNG_NGHIEN_CRU.md` §1–§4 (khung và O1–O7). `RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §7 (RQ) và §10 (T1–T5). Khảo sát CSUR §5.1 — bản lưu trữ: `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` §5.1 |
| **Đọc ngoài** | Python packaging basics: https://docs.python.org/3/tutorial/venv.html và https://pip.pypa.io/en/stable/tools/requirements/ |
| **Bài tập** | (1) Thiết lập môi trường theo [§3](#3-môi-trường-python-tái-lập-được). (2) Tạo `pyproject.toml`, `Makefile`, `requirements.in`. (3) Tạo `src/apex/` rỗng + `tests/` rỗng. (4) Viết `NOTES/LOG.md` và mục đầu tiên. (5) Tạo `NOTES/papers/` và file ghi chú cho **CSUR** |
| **Artefact** | `make test` chạy được và in ra `OK`; `requirements.txt` được commit; `NOTES/LOG.md` có mục ngày 1 |
| **Tự kiểm** | **Tôi có thể nói bằng một câu rằng dự án này cố gắng làm gì không?** Nếu câu trả lời dài hơn ba câu, hãy đọc lại `01` |
| **Giờ** | 12 h đọc · 12 h thiết lập + code · 6 h ghi chú |

**Bài tập cần thiết ở tuần này:** viết `PAPER/intro.md` với **ba câu** đóng góp (O1, O2, O5
theo `02` §4). Nếu bạn không viết được, bạn chưa hiểu dự án.

---

## 6.2. Tuần 2 — Toán học và cấu trúc dữ liệu

| Mục | Nội dung |
|---|---|
| **Đọc** | `05_NEN_TANG_TOAN_HOC.md` (toàn bộ). `02_BO_KHUNG_NGHIEN_CRU.md` §6 (H1–H5). `FINAL_RESEARCH_FRAMEWORK.md` §8 (giả thuyết), §13 (A1–A7) |
| **Đọc ngoài** | Định nghĩa hàm đơn điệu (monotone function) và lattice: https://en.wikipedia.org/wiki/Complete_lattice ; cách đọc định nghĩa lý thuyết — gợi ý: https://www.mathproofs.org/ |
| **Bài tập** | (1) Viết lại **định nghĩa** (không phải lời chứng minh!) của: tập khả đạt, hàm `project`, antichain trên các tập nhãn, đơn điệu của hàm `contribute`. (2) Viết 3 ví dụ tay với đồ thị 6 đỉnh: một trường hợp nhãn thỏa mãn, một không thỏa mãn, một chỉ mục "không tìm thấy" (→ `UNKNOWN`). (3) Cài `networkx` và viết hàm tạo đồ thị có nhãn đơn giản. (4) **Không** viết lời chứng minh cho T1 |
| **Artefact** | `NOTES/math/lattice_notes.md` — một trang với: định nghĩa, ví dụ tay, và **một câu hỏi còn mở** về toán học |
| **Tự kiểm** | **Tôi có phân biệt được "tập bao phủ" (covering set) và "đường đi đơn điệu" (single path) không, và tại sao cái thứ nhất dẫn tới âm tính giả không?** |
| **Giờ** | 12 h đọc · 12 h viết định nghĩa + code · 6 h ghi chú |

**Ghi chú quan trọng:** đây là tuần bạn **rất dễ** cảm thấy choáng. Nếu tuần này bạn hiểu được
**lattice** và **đơn điệu**, đó là **đủ** cho 3 tháng tới. Không cần hiểu chứng minh.

---

## 6.3. Tuần 3 — Đồ thị nhân quả và dòng dữ liệu

| Mục | Nội dung |
|---|---|
| **Đọc** | `06_NEN_TANG_AI_SECURITY.md` (toàn bộ). `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §1–§3 (mô hình + điều kiện soundness). `08_PHUONG_AN_DU_LIEU.md` §1–§4. `DATASET_FEASIBILITY.md` §6 (ba nút điều khiển, năm họ đồ thị) |
| **Đọc ngoài** | Graph Data Science (Caterini et al.), chương về labelled graphs: https://graspologic.org/stable/ ; SNAP datasets: https://snap.stanford.edu/data/ |
| **Bài tập** | (1) Vẽ **bằng tay** một đồ thị nhân quả tác tử giả lập: 8 đỉnh, nhãn trên cạnh, và một truy vấn ràng buộc nhãn. (2) Mô tả bằng lời cách một "tổ tiên" (ancestor) được xác định. (3) Tạo **một** đồ thị tổng hợp với nhãn bằng `networkx`, lưu thành JSON. (4) Đọc `DATASET_FEASIBILITY.md` và viết **một trang** về ba nút điều khiển — nút nào bạn sẽ kéo và nút nào bạn sẽ đẩy |
| **Artefact** | `NOTES/model/agent_graph_example.png` (vẽ tay hoặc bằng code) kèm `NOTES/model/agent_graph_example.md` giải thích từng cạnh và truy vấn |
| **Tự kiểm** | **Nếu một cạnh mang nhãn "dữ liệu cá nhân", cạnh đó có thể truyền sang cả hai chiều không? Tại sao?** (Gợi ý: xem `06` về luồng dữ liệu tường minh) |
| **Giờ** | 12 h đọc · 12 h vẽ + code · 6 h ghi chú |

---

## 6.4. Tuần 4 — Học cách đọc bài báo hệ thống

**Đây là tuần then chốt.** Nếu bạn không học được kỹ năng đọc bài báo, 15 tháng tới sẽ trôi
qua mà bạn vẫn không có một trích dẫn có số trang.

| Mục | Nội dung |
|---|---|
| **Đọc** | `15_DANH_MUC_BAI_BAO_QUAN_TRONG.md` (toàn bộ). `READING_LIST.md` §5–§7 (đếm mục, kỷ luật đọc, bốn bài quyết định). **Bắt đầu** bốn bài quyết định — lớp 1 (quét) |
| **Đọc ngoài** | Mẹo đọc bài báo — search semantics, từ khóa: *"how to read a systems paper"*, *"three-pass method reading a paper"* |
| **Bài tập** | (1) Đọc **lớp 1** của CSUR survey: tiêu đề, abstract, §1, §5.1, kết luận. (2) Đọc **lớp 1** của DLCR. (3) Viết **mẫu ghi chú một trang** cho cả hai (theo [§2.2](#22-mẫu-ghi-chú-một-trang-bắt-buộc)). (4) Trả lời bằng văn bản "Cái này có đe dọa dự án không?" cho mỗi bài. (5) Luyện lần 2: đọc lại một bài bạn đã đọc, lần này theo lớp 2 |
| **Artefact** | **Bốn** file ghi chú một trang trong `NOTES/papers/`: `CSUR.md`, `DLCR.md`, `ChenSingh2021.md`, `IFCA2023.md` — mỗi file có đầy đủ 8 mục của mẫu, **kể cả mục 6 (câu hỏi đe dọa)** |
| **Tự kiểm** | **Tôi có trả lời được câu hỏi "cái này có đe dọa dự án không" cho cả bốn bài không — và câu trả lời có cụ thể không?** |
| **Giờ** | 14 h đọc (lớp 1+2) · 8 h ghi chú · 8 h luyện tập đọc |

**Cổng chặn cuối tuần này (G1):** khung khái niệm và định nghĩa ngữ nghĩa **chốt**. Tức là
`PAPER/model.md` phải tồn tại với nội dung chốt, và `NOTES/papers/` phải có 4 file đầy đủ.

---

## 6.5. Tuần 5 — Ngữ nghĩa và chỉ mục đầu tiên

| Mục | Nội dung |
|---|---|
| **Đọc** | `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §4–§7 (thuật toán, `FRESH`). `05_NEN_TANG_TOAN_HOC.md` §... (đọc lại phần liên quan). `READING_LIST.md` Tier 2a mục 8 (GRAIL) — lớp 2 |
| **Đọc ngoài** | Tree-cover indexing: https://dl.acm.org/doi/10.14778/1920841.1920924 (GRAIL, PVLDB 2010) |
| **Bài tập** | (1) Cài đặt `src/apex/model.py`: lớp `LabelledDAG` với `insert_edge`, `labels_on_edge`. (2) Cài đặt `src/apex/semantics.py`: hàm `project` + `satisfies` cho họ **Singletons** và **Conjunctive**. (3) Cài đặt `src/apex/index.py`: chỉ mục đơn giản nhất — một tập bao phủ (covering set) — trả TRUE/FALSE/UNKNOWN. (4) Viết 5 bài test cho `satisfies`. (5) **Không** tối ưu — mục tiêu là **đúng** |
| **Artefact** | `src/apex/` chạy được; `pytest` xanh; `PAPER/semantics.md` có §Singletons và §Conjunctive với định nghĩa chính thức |
| **Tự kiểm** | **Khi nào chỉ mục của tôi được phép trả FALSE, và khi nào nó phải trả UNKNOWN?** Nếu bạn không trả lời được bằng một câu, hãy đọc lại `07` §3 |
| **Giờ** | 10 h đọc · 14 h code · 6 h viết `semantics.md` |

---

## 6.6. Tuần 6 — Oracle và kiểm thử vi sai

**Đây là tuần tạo ra nền tảng của toàn bộ đề tài.** `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` là tài
liệu bạn cần đọc song song.

| Mục | Nội dung |
|---|---|
| **Đọc** | `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` §1–§3 (oracle độc lập, giao thức vi sai, kiểm tra witness). `07` §9 (F-01/F-02/F-03). `READING_LIST.md` Tier 2a mục 12 (FMR / bounded-visit, PODS 2012) — lớp 2, vì đó là **tiền lệ** của ngữ nghĩa ba giá trị |
| **Đọc ngoài** | Hypothesis: https://hypothesis.readthedocs.io/ ; property-based testing — https://github.com/HypothesisWorks/hypothesis |
| **Bài tập** | (1) Cài đặt `src/apex/oracle.py` — brute-force DFS/BFS trên đồ thị có nhãn, **không** import bất kỳ thứ gì từ `apex.index`. (2) Cài đặt thêm **oracle thứ hai** theo kiểu khác (đi theo tập nhãn thay vì DFS) — đây là yêu cầu của `11` §1.3. (3) Cài đặt `src/harness/differential.py`: so sánh chỉ mục với oracle trên đồ thị ngẫu nhiên nhỏ. (4) Chạy và **ghi lại** mọi sai lệch. (5) Sửa chỉ mục cho tới khi **không** còn sai lệch nào |
| **Artefact** | `src/apex/oracle.py` (không import `apex.index` — kiểm bằng `grep`), `src/harness/differential.py`, và `NOTES/failures/` có **ít nhất một** log lỗi có cấu trúc |
| **Tự kiểm** | **Nếu tôi xoá toàn bộ `src/apex/index.py` và thay bằng oracle, hệ thống còn chạy không?** Nếu **không**, oracle của tôi không độc lập. Đây là phép thử tốt nhất |
| **Giờ** | 10 h đọc · 16 h code · 4 h ghi chú |

**Ghi chú:** nếu tuần này bạn **không** tìm thấy lỗi nào, đó là **dấu hiệu đáng lo** — hoặc
oracle quá yếu, hoặc chỉ mục quá đơn giản, hoặc bạn chưa test đủ hình dạng. Hãy thêm các
trường hợp biên (cạnh gắn nhãn rỗng, truy vấn với nhãn không tồn tại, đồ thị rỗng, một đỉnh).

---

## 6.7. Tuần 7 — Bốn họ nhãn và ngữ nghĩa ba giá trị

| Mục | Nội dung |
|---|---|
| **Đọc** | `02_BO_KHUNG_NGHIEN_CRU.md` §5 (phát biểu RQ1–RQ5 nguyên văn) và §6 (H1–H5). `07` §3 (bốn họ nhãn). `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §2.1 (ngưỡng RQ1). `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` §2 (fallback ladder) |
| **Đọc ngoài** | Labeled-graph reachability — tổng quan; và Chen & Singh §3–§4 (nếu bạn có quyền truy cập) |
| **Bài tập** | (1) Cài đặt `satisfies` cho **Monotone** và **Regular**. (2) Viết ma trận **4 họ × 4 trục** (theo `12` RQ1.4), mỗi ô ghi: đã chứng minh / đã đo / chưa biết + nguồn. (3) Chạy harness trên **từng họ** riêng, ≥ 10⁴ bản thể hiện/họ. (4) Viết `PAPER/semantics.md` hoàn chỉnh: định nghĩa `FRESH`, bốn họ, ma trận. (5) **Không** viết lời chứng minh |
| **Artefact** | `PAPER/semantics.md` với §FRESH và ma trận 4×4 đầy đủ; log harness cho 4 họ với `Soundness rate` |
| **Tự kiểm** | **Họ nhãn nào khó nhất cho tôi, và tại sao? Có phải họ đó là họ cuối cùng tôi sẽ rút gọn theo ladder không?** |
| **Giờ** | 10 h đọc · 16 h code · 4 h viết |

---

## 6.8. Tuần 8 — Bảo đảm an toàn và giám sát runtime

| Mục | Nội dung |
|---|---|
| **Đọc** | `06_NEN_TANG_AI_SECURITY.md` (đọc lại, sâu hơn). `01_TONG_QUAN_DE_TAI.md` §4.3 (S-1/S-2, tiền đề A6). `READING_LIST.md` Tier 3b (IFC nền tảng: Myers & Liskov 1997, Schneider 2000, Denning 1976) — lớp 1–2. `NOVELTY_VERIFICATION_REPORT.md` §6–§7 |
| **Đọc ngoài** | Myers & Liskov 1997: https://dl.acm.org/doi/10.1145/266026.266027 ; Schneider 2000: https://dl.acm.org/doi/10.1145/337180.337184 ; Denning 1976: https://dl.acm.org/doi/10.1145/360051.360056 |
| **Bài tập** | (1) Viết `PAPER/related_work.md`: bảng so sánh các bài đã đọc + mục "**nguyên nhân** khoảng trống". (2) Viết **một trang** về sự khác biệt giữa **soundness của chỉ mục** (S-1) và **độ trung thành mô hình** (S-2). (3) Viết mục "Giới hạn của phạm vi bảo đảm": chỉ luồng dữ liệu tường minh, không phải decision hijacking. (4) Đọc lại §7 của `12` (checklist reviewer) và tự chấm |
| **Artefact** | `PAPER/related_work.md` với bảng so sánh có cột "**cái nó không làm**"; `PAPER/limitations.md` có ít nhất 5 mục |
| **Tự kiểm** | **Tôi có phân biệt được "chỉ mục của tôi âm đúng đắn" với "hệ thống tác tử của tôi không rò rỉ dữ liệu" không?** Nếu không — hãy đọc lại `01` §4.3 |
| **Giờ** | 14 h đọc · 8 h viết · 8 h tự chấm checklist |

---

## 6.9. Tuần 9 — Tính động và cập nhật tăng dần

| Mục | Nội dung |
|---|---|
| **Đọc** | `07` §7 (`FRESH`) và §8. `READING_LIST.md` Tier 2b (DAGGER 2013, DBL 2021, Henzinger & Kaplan 2005) — lớp 2. `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` §2.4 (rủi ro thời gian) |
| **Đọc ngoài** | Henzinger & Kaplan 2005: https://doi.org/10.1016/j.tcs.2004.03.001 ; DAGGER: https://dl.acm.org/doi/10.1145/2534006.2534008 |
| **Bài tập** | (1) Cài đặt `insert_edge` cho chỉ mục và **cập nhật tăng dần**. (2) Kiểm tra **tính tươi** (freshness): sau mỗi lần chèn, chỉ mục có còn trả đúng không? (3) Cài đặt **chế độ chèn đối địch** (chèn cạnh phá vỡ thứ tự tôpông). (4) Chạy harness theo **cả hai** chế độ chèn. (5) Đo **chi phí chèn** và **chi phí xây dựng** (riêng). (6) Nếu phát hiện lỗi → `NOTES/failures/` + bài test hồi quy |
| **Artefact** | `NOTES/dynamics/freshness_report.md` — kết quả kiểm tra tươi trên cả hai chế độ chèn; một bài test hồi quy mới nếu có lỗi |
| **Tự kiểm** | **Chỉ mục của tôi còn âm đúng đắn sau một chèn "xấu" không, và tôi có bằng chứng hay chỉ có tin đoán?** |
| **Giờ** | 10 h đọc · 16 h code · 4 h viết báo cáo |

**Ghi chú:** tuần này bạn **rất có thể** tìm thấy lỗi tươi (freshness). Đó là **tin tốt** —
harness đang làm việc của nó. Ghi lại ngay và làm bài test hồi quy.

---

## 6.10. Tuần 10 — Thiết kế thực nghiệm và thống kê

| Mục | Nội dung |
|---|---|
| **Đọc** | `09_PHUONG_PHAP_NGHIEN_CRU.md` (toàn bộ — 10 quy tắc, thống kê, artefact). `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` (toàn bộ). `08_PHUONG_AN_DU_LIEU.md` §7–§8 (chỉ số fidelity) |
| **Đọc ngoài** | Bootstrap confidence intervals: https://www.jstor.org/stable/2342702 ; Cliff's delta: https://www.jstor.org/stable/2568176 |
| **Bài tập** | (1) Cài đặt **bộ sinh DAG có nhãn** với 5 họ đồ thị (`DATASET_FEASIBILITY.md` §6) và 2 chế độ gán nhãn (i.i.d. và tương quan). (2) Cài đặt `run_experiments.py` với hạt giống cố định và log đầy đủ. (3) Đo: kích thước byte, độ trễ p50/p95/p99, chi phí xây dựng, CAR, tỉ lệ `UNKNOWN`. (4) Viết `scripts/make_tables.py` sinh bảng từ dữ liệu thô. (5) Viết `NOTES/stats/plan.md` — kế hoạch thống kê: CI bootstrap, kiểm định nào, hiệu chỉnh Holm-Bonferroni |
| **Artefact** | Bộ sinh chạy được; `results/` có ít nhất 5 bản thể hiện × 2 cấu hình; `make tables` sinh ra `.md`; `configs/full.yaml` |
| **Tự kiểm** | **Tôi có thể tái lập đúng kết quả bằng cách chạy `make reproduce` lần thứ hai không?** Nếu **không** — chưa xong tuần này |
| **Giờ** | 12 h đọc · 14 h code · 4 h viết kế hoạch thống kê |

---

## 6.11. Tuần 11 — Bốn bài quyết định và tiêu chí giết

**Đây là tuần quyết định.** `12` §3 và `13` §3 là hai tài liệu bạn cần.

| Mục | Nội dung |
|---|---|
| **Đọc** | `_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` §2–§3 (ngưỡng pass + K1–K5). `16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` §3 (K1–K5 phân rã). `READING_LIST.md` §7. **Đọc TOÀN VĂN** (lớp 3) bốn bài quyết định: Chen & Singh, IFCA, TTP, CSUR §5.1. `DECISIVE_PAPERS_REPORT.md` §4.1 |
| **Đọc ngoài** | **Không có** — tuần này dành 100 % cho việc đọc và quyết định |
| **Bài tập** | (1) Điền bảng phán đoết **5 hàng × 9 cột** (`DECISIVE_PAPERS_REPORT.md` §4.1) cho **từng** bài trong bốn bài. (2) Trả lời **bằng văn bản**: "bài này có cung cấp cơ chế âm đúng đắn + một phần + động + ràng buộc nhãn không?" và "đã có chứng nhận vắng mặt cấp tác tử chưa?". (3) Quyết định: **K1 kích hoạt hay không? K2 kích hoạt hay không?** (4) Viết `REVISED_DECISION.md` — tài liệu mà `GO_NO_GO_DECISION.md` §8 yêu cầu. (5) Nếu pivot → làm theo `13` §4.2 (5 bước, 12 giờ) |
| **Artefact** | `REVISED_DECISION.md` với: kết luận K1/K2, bảng phán đoết 4 bài, **lựa chọn hạn tiêu chí giết** (xem `12` VĐ-3), và quyết định nhánh (D-A/D-B/D-C/D-D) |
| **Tự kiểm** | **Nếu reviewer hỏi "tại sao bạn nói chưa ai làm được việc này", tôi có **bốn** câu trả lời có trích dẫn số trang không?** |
| **Giờ** | **24 h đọc** · 8 h viết quyết định · (không code tuần này) |

**Ghi chú về phân bổ giờ:** tuần này **không code**. Đó là có chủ ý — đây là tuần quyết định
cả hướng đi, và code thêm sẽ **không** thay đổi được quyết định đó.

---

## 6.12. Tuần 12 — Viết và đóng gói artefact

| Mục | Nội dung |
|---|---|
| **Đọc** | `18_TIEU_CHI_DANH_GIA_TIEN_DO.md` §9 (thống kê) và §10 (artefact). `09` §9–§11. `_SUP_21_QUYET_DINH_READY.md` (checklist sẵn sàng). `JOURNAL_SELECTION.md` §5, §7 |
| **Đọc ngoài** | ACM artefact evaluation: https://www.acm.org/publications/policies/artifact-review ; Artifact Evaluation and Badging: https://arxiv.org/abs/1703.01300 |
| **Bài tập** | (1) Viết `PAPER/theory.md` — **chỉ phát biểu** T1–T5 với nhãn **PROPOSED**, **không** viết lời chứng minh. (2) Viết `PAPER/evaluation.md` — thiết kế thực nghiệm + kết quả hiện có. (3) Viết `PAPER/limitations.md` hoàn chỉnh. (4) Viết **ma trận truy vết** (`12` §6). (5) Đóng gói artefact: `README.md` với hướng dẫn cài đặt, `LICENSE`, `CITATION.cff`, và `make reproduce` chạy từ checkout sạch. (6) Chạy checklist `21` và tự chấm. (7) Viết `NOTES/LOG.md` tổng kết 12 tuần |
| **Artefact** | `PAPER/` có `model.md`, `semantics.md`, `theory.md`, `algorithm.md`, `evaluation.md`, `limitations.md`, `related_work.md`, `intro.md`; `README.md` của artefact; ma trận truy vết; **một** `NOTES/LOG.md` tổng kết |
| **Tự kiểm** | **Nếu tôi bị hỏi "đóng góp của bạn là gì", tôi có trả lời trong **một câu** không?** (xem `14` §6.3) |
| **Giờ** | 8 h đọc · 8 h viết `PAPER/` · 14 h đóng gói artefact |

---

# 7. Checklist "bạn đã sẵn sàng bắt đầu triển khai khi..."

Đây là danh sách kiểm tra **cuối cùng** trước khi bạn bắt đầu triển khai thật sự (theo lịch
`10_KE_HOACH_15_THANG.md`, giai đoạn P1/P2).

## 7.1. Mười bốn mục kiểm tra

| # | Mục | Đạt khi | ✓ |
|---|---|---|---|
| 1 | **Môi trường chạy được** | `make test` xanh trên máy sạch, `requirements.txt` đã commit | ☐ |
| 2 | **Hạt giống cố định** | Chạy `run_experiments.py` hai lần → **cùng** kết quả | ☐ |
| 3 | **Oracle độc lập** | `grep -r "import.*apex" src/apex/oracle.py` → **không** có kết quả | ☐ |
| 4 | **Hai oracle độc lập** | Có hai cài đặt, chạy cùng đầu vào → **cùng** kết quả | ☐ |
| 5 | **Ngữ nghĩa đặc tả** | `PAPER/semantics.md` có §FRESH + bốn họ nhãn + ma trận 4×4 đầy đủ | ☐ |
| 6 | **Harness chạy** | `Soundness rate` = 1,0 trên **tất cả** bản thể hiện đã thử | ☐ |
| 7 | **Log lỗi có cấu trúc** | `NOTES/failures/` có ít nhất một log theo mẫu `11` §7 | ☐ |
| 8 | **Bài test hồi quy** | Mỗi lỗi F-01/F-02/F-03 có **một** bài test riêng trong `tests/` | ☐ |
| 9 | **Bộ sinh chạy** | Sinh được DAG có nhãn, có ground truth độc lập, có 2 chế độ gán nhãn | ☐ |
| 10 | **Bốn bài quyết định đã đọc** | 4 file ghi chú đầy đủ 8 mục, có trích dẫn **số trang** | ☐ |
| 11 | **Quyết định K1/K2 đã ghi** | `REVISED_DECISION.md` tồn tại | ☐ |
| 12 | **Ma trận truy vết** | Tồn tại, và **mọi** tuyên bố định lượng trong bài báo có dòng tương ứng | ☐ |
| 13 | **T1–T5 ghi đúng trạng thái** | `PAPER/theory.md` ghi **PROPOSED**; **không** có lời chứng minh giả | ☐ |
| 14 | **Artefact tái lập được** | `git clone` → `make reproduce` → ra **cùng** bảng | ☐ |

## 7.2. Bốn câu hỏi tự kiểm cuối cùng

1. **Tôi có thể giải thích vì sao dự án này khác DLCR trong **một câu**, dựa trên **nguyên lý**
   chứ không phải dựa trên "tôi dùng bộ tiêu chí khác" không?** (Đây là điều kiện S-4 trong
   `13` §5.1.)
2. **Nếu T1 không bao giờ được chứng minh, bài báo của tôi còn đọc được không?** (Nếu không,
   hãy đọc `14` §5 và `14` §6.)
3. **Tôi có biết chính xác **tôi đã thử những gì** và **điều gì đã không hiệu quả** không?**
4. **Tôi có thể vẽ đồ thị nhân quả tác tử bằng tay, kèm nhãn và một truy vấn, trong 15
   phút không?**

## 7.3. Nếu một mục chưa đạt

**Đừng vội.** Dùng bảng này:

| Mục chưa đạt | Hậu quả | Việc cần làm | Ước tính giờ |
|---|---|---|---|
| 1, 2 (môi trường, hạt giống) | **Mọi** kết quả không đáng tin | Sửa ngay — không có gì khác làm được trước | 6 h |
| 3, 4 (oracle) | **Không thể** khẳng định soundness | Sửa ngay — đây là nền của mọi thứ | 12 h |
| 5 (ngữ nghĩa) | Mọi kết quả mơ hồ | Viết `semantics.md` | 8 h |
| 6, 7, 8 (harness, log, hồi quy) | Chưa có bằng chứng soundness | Sửa và chạy lại | 20 h |
| 9 (bộ sinh) | Chưa có dữ liệu | Làm bộ sinh | 15 h |
| 10, 11 (bài quyết định, quyết định) | **Chưa biết mình đang làm gì** | Đọc và quyết định | 30 h |
| 12 (ma trận) | Không kiểm soát được tuyên bố | Lập | 4 h |
| 13 (T1–T5) | — | Đọc lại `12` §5 và sửa | 2 h |
| 14 (artefact) | Chưa nộp được | Đóng gói | 10 h |

---

# 8. Bài tập (8 bài, kèm đáp án)

**Bài 16.1.** Bạn phải đọc bài DLCR (PVLDB 2022) trong 90 phút. Hãy viết **kế hoạch đọc** cụ
thể theo phương pháp ba lớp, nói rõ bạn sẽ dừng ở đâu và tìm gì.

<details><summary>Đáp án</summary>

**Kế hoạch đọc DLCR trong 90 phút:**

| Lớp | Thời gian | Đọc gì | Tìm gì | Dừng ở đâu |
|---|---|---|---|---|
| **1 — Quét** | 15 phút | Tiêu đề, abstract, §1 Introduction, §7/§8 (kết quả + kết luận), Hình 1, Bảng 1 | (a) Vấn đề họ giải quyết là gì. (b) Họ tuyên bố **gì** về chính xác (trích nguyên văn). (c) Có phần nào nói về **partial** không | Dừng ở cuối §1. Ghi 3 câu |
| **2 — Cấu trúc** | 40 phút | §2 (related work — chỉ mục bài có trích dẫn), §3 (phát biểu bài toán + định nghĩa), §4 (cơ chế — **đọc ví dụ chạy** nếu có), §6 (thiết kế thực nghiệm: bảng cấu hình + 2 đồ thị kết quả chính) | (a) **Bảng phán đoết 5 trục**: âm đúng đắn / một phần / động / ràng buộc nhãn / chứng nhận cấp tác tử. (b) Chi phí: không gian, truy vấn, cập nhật. (c) **"Cái nó không làm"** — tìm câu tự thừa nhận trong phần limitations | Dừng **trước** mọi lời chứng minh. Ghi bảng 5 trục |
| **3 — Kỹ thuật** | 30 phút | **Chỉ** §4.1.6 (đoạn nói về hạn chế của chỉ mục một phần) và đoạn định nghĩa không gian | (a) **Trích nguyên văn** 2–3 câu của §4.1.6 với **số trang**. (b) Chi phí không gian theo định nghĩa của họ | Dừng lại. Đây là phần bạn **cần** cho `PAPER/related_work.md` |
| **Ghi chú** | 5 phút | Điền mẫu một trang (8 mục) | Đủ để trả lời "cái này có đe dọa dự án không" | |

**Điều cần đặc biệt lưu ý:** với DLCR, **§4.1.6 là mục tiêu duy nhất** của lớp 3 — và đó là
chính vì `READING_LIST.md` nói: *"§4.1.6 is the passage that explains why partial indexes cannot
certify negatives"*. Đây là **nguồn gốc** của khung "âm đúng đắn" (sound-negative) của dự
án bạn. Đọc nó **cẩn thận**, có gạch chân và chép nguyên văn.

**Điều KHÔNG làm:** đọc tuần tự từ trang 1 đến hết. Với 90 phút, bạn sẽ đến trang 12 và
chưa đọc được kết luận.

</details>

**Bài 16.2.** Bạn viết hàm `satisfies` cho họ Conjunctive. Hãy viết nó, kèm **ba ví dụ tay**
và **hai bài test**.

<details><summary>Đáp án</summary>

**Định nghĩa (họ Conjunctive):** một đường đi \(P = (v_0, e_1, v_1, \dots, e_k, v_k)\) **thỏa
mãn** truy vấn nhãn \(S\) nếu và chỉ nếu hợp của các tập nhãn trên các cạnh của \(P\),
\(\mathcal{L}(P) = \bigcup_{i=1}^{k} \mathcal{L}(e_i)\), **chứa** \(S\):
\(\; S \subseteq \mathcal{L}(P)\).

```python
def satisfies_conjunctive(path_edges, query_labels):
    """Kiểm tra một đường đi có thỏa mãn truy vấn nhãn Conjunctive hay không.

    Conjunctive: hợp các tập nhãn trên cạnh của đường đi phải CHỨA query_labels.
    """
    accumulated = set()
    for e in path_edges:
        accumulated.update(e.labels)
    return query_labels.issubset(accumulated)
```

**Ba ví dụ tay** (cùng đồ thị):

```text
Đồ thị:  a --{x}--> b --{y,z}--> c --{x}--> d
Truy vấn: S = {x, y}

V1. Đường đi a→b→c→d:  nhãn = {x} ∪ {y,z} ∪ {x} = {x,y,z}
    → {x,y} ⊆ {x,y,z}?  CÓ  → thỏa mãn

V2. Đường đi a→b→c:    nhãn = {x} ∪ {y,z} = {x,y,z}
    → {x,y} ⊆ {x,y,z}?  CÓ  → thỏa mãn

V3. Đường đi a→b:      nhãn = {x}
    → {x,y} ⊆ {x}?      KHÔNG → không thỏa mãn
```

**Hai bài test:**

```python
def test_satisfies_conjunctive_full_path():
    e1 = Edge(src="a", dst="b", labels={"x"})
    e2 = Edge(src="b", dst="c", labels={"y", "z"})
    assert satisfies_conjunctive([e1, e2], {"x", "y"}) is True

def test_satisfies_conjunctive_single_edge_insufficient():
    e1 = Edge(src="a", dst="b", labels={"x"})
    assert satisfies_conjunctive([e1], {"x", "y"}) is False
```

**Ba điều cần chú ý trong câu trả lời này:**

1. **Hàm nhận `path_edges`, không nhận đường đi từ đỉnh.** Điều này **cố ý** — nó tách
   *kiểm tra thỏa mãn* (một hàm thuần túy về nhãn) khỏi *tìm đường đi* (thuộc về oracle và
   chỉ mục). Đây là ranh giới quan trọng: oracle và chỉ mục dùng **chung** hàm `satisfies`
   vì hàm này là **định nghĩa ngữ nghĩa**, không phải mã chỉ mục. Sự khác biệt nằm ở
   **cách tìm đường đi**, không ở cách kiểm tra nhãn.
2. **`issubset` chứ không phải `==`.** Đây là điểm dễ sai nhất: nhãn trên cạnh có thể
   **thừa**, và điều đó vẫn thỏa mãn.
3. **Không dùng `bool` trả về kiểu `numpy.bool_`.** Với `set.issubset` Python trả về `bool`
   thuần; nhưng nếu bạn viết bằng numpy, hãy ép `bool(...)`.

**Bài test thứ ba nên có (tự thêm):** truy vấn với nhãn **không tồn tại** trong đồ thị →
`False`, và đường đi **rỗng** với truy vấn rỗng → `True` (vì \(\emptyset \subseteq
\emptyset\)).

</details>

**Bài 16.3.** Viết `src/apex/oracle.py` sao cho nó **thật sự độc lập**. Bạn cần một phép thử
tự động chứng minh tính độc lập. Hãy viết phép thử đó.

<details><summary>Đáp án</summary>

**Phép thử 1 — kiểm tra tĩnh (static check), bằng AST:**

```python
# tests/test_oracle_independence.py
"""Kiểm tra oracle không phụ thuộc vào mã chỉ mục.

Đây là phép thử tự động quan trọng nhất của cả dự án: nếu oracle import mã chỉ mục,
mọi tuyên bố về "soundness đã kiểm chứng" trở nên vô nghĩa.
"""
import ast
from pathlib import Path

ORACLE = Path(__file__).parents[1] / "src" / "apex" / "oracle.py"


def _imported_modules(path: Path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    mods = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods.extend(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            mods.append(base)
            mods.extend(f"{base}.{a.name}" for a in node.names)
    return mods


def test_oracle_does_not_import_index():
    mods = _imported_modules(ORACLE)
    forbidden = [m for m in mods if "index" in m or m.endswith("apex")]
    assert not forbidden, (
        f"oracle.py import {forbidden} — oracle phải độc lập với chỉ mục."
    )


def test_oracle_does_not_import_semantics_from_apex_package():
    """Oracle được phép dùng định nghĩa ngữ nghĩa, nhưng KHÔNG được dùng
    mã của chỉ mục. Ở đây ta cho phép 'semantics' nhưng kiểm tra rõ ràng."""
    mods = _imported_modules(ORACLE)
    idx = [m for m in mods if m.endswith("index") or m.endswith("apex.index")]
    assert not idx, f"oracle.py import {idx}"
```

**Phép thử 2 — "thay thế chỉ mục bằng oracle" (thay thế thực):**

```python
def test_oracle_survives_replacing_index(monkeypatch):
    """Thay src/apex/index.py bằng một bản 'hỏng' và kiểm tra oracle vẫn đúng.

    Nếu oracle có import chỉ mục, thay đổi này sẽ làm oracle hỏng theo — và
    phép thử sẽ fail.
    """
    import apex.oracle as oracle_mod
    import apex.model as model_mod

    # Chỉ mục bị hỏng: trả FALSE cho mọi thứ
    import apex.index as index_mod
    monkeypatch.setattr(index_mod, "query", lambda *a, **k: "FALSE")

    g = model_mod.LabelledDAG()
    g.insert_edge("a", "b", {"x"})
    # Oracle phải VẪN đúng: không có đường đi thỏa mãn {y}
    assert oracle_mod.has_satisfying_path(g, "a", "b", {"y"}) is False
    assert oracle_mod.has_satisfying_path(g, "a", "b", {"x"}) is True
```

**Phép thử 3 — hai oracle phải cho cùng kết quả:**

```python
def test_two_oracles_agree():
    """Hai cài đặt oracle độc lập phải cho cùng kết quả trên mọi bản thể hiện."""
    from apex.oracle import has_satisfying_path as oracle1
    from oracle_alt import has_satisfying_path_alt as oracle2
    # ... sinh ngẫu nhiên N đồ thị nhỏ, so sánh
```

**Vì sao cần cả ba phép thử:**

| Phép thử | Bắt được lỗi gì | Hạn chế |
|---|---|---|
| 1 (AST) | Import trực tiếp | Không bắt được import **gián tiếp** qua `apex/__init__.py` |
| 2 (thay thế) | Import gián tiếp **và** hành vi phụ thuộc | Chậm hơn |
| 3 (hai oracle) | Trường hợp oracle **tự thống nhất nhưng sai** | Không bắt được lỗi logic chung |

**Và một lưu ý quan trọng về phép thử 1:** cấm `apex` hoàn toàn có thể là **quá chặt**, vì
oracle cần dùng **lớp đồ thị** (`model.py`) và **hàm ngữ nghĩa** (`semantics.py`) — đó là
**định nghĩa**, không phải **mã chỉ mục**. Cấm `apex.index` là cấm đúng; cấm mọi thứ thuộc
`apex` là cấm quá mức. Hãy **ghi rõ** trong docstring của oracle: nó được phép dùng
`model` và `semantics`, và **không** được dùng `index`.

</details>

**Bài 16.4.** Bạn viết `PAPER/semantics.md`. Hãy viết §`FRESH` (hàm tươi) — định nghĩa thô,
không có lời chứng minh — và giải thích tại sao nó là điều kiện cốt lõi.

<details><summary>Đáp án</summary>

**Bản nháp (định nghĩa thô, KHÔNG có lời chứng minh):**

```markdown
## FRESH — điều kiện tươi

**Định nghĩa (thô).** Với một chỉ mục `I` trên đồ thị có nhãn \(G\), một truy vấn
\((s, t, S)\) được trả lời đúng đắn (sound) nếu: nếu `I` trả FALSE cho \((s, t, S)\)
thì **không** tồn tại đường đi \(P\) từ \(s\) đến \(t\) trong \(G\) thỏa mãn \(S\).

**Điều kiện FRESH.** Chỉ mục `I` là *tươi* (fresh) tại thời điểm \(t\) đối với đồ thị
\(G_t\) nếu, với mọi truy vấn \((s, t', S)\), kết luận mà `I` đạt được về tập các đường
đi thỏa mãn \(S\) từ \(s\) đến \(t'\) **trong \(G_t\)** là chính xác — tức là không
bỏ sót đường đi thỏa mãn nào.

**Nhận xét (chưa chứng minh).** Điều kiện FRESH là **đủ** cho tính âm đúng đắn: nếu `I`
tươi và `I` trả FALSE thì không tồn tại đường đi thỏa mãn. **Chúng tôi chưa chứng minh
điều này một cách hình thức**; nó là điều kiện thiết kế mà chúng tôi dùng để định hướng
cài đặt và kiểm chứng thực nghiệm.
```

**Tại sao FRESH là điều kiện cốt lõi — ba lý do:**

1. **Nó là chỗ "âm tính giả" (false negative) sống.** Nếu chỉ mục **không tươi**, nó có
   thể trả FALSE cho một cặp đã có đường đi thỏa mãn — đó chính xác là âm tính giả mà
   `12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` săn tìm.
2. **Nó tách hai loại lỗi.** Lỗi "trả về kết quả sai về **sự tồn tại**" (đường đi có
   thật nhưng báo không có) là **lỗi đảm bảo**. Lỗi "trả về kết quả sai về **tập** đường đi"
   (bỏ sót đường đi nhưng vẫn trả UNKNOWN) là **lỗi chất lượng** — không nghiêm trọng bằng.
   FRESH là tiêu chí cho lỗi loại 1.
3. **Nó là cầu nối giữa tính đúng đắn và tính động.** Với chỉ-chèn, mỗi lần chèn đều có
   thể làm chỉ mục **mất tươi**. Nên "chỉ mục âm đúng đắn" và "chỉ mục động" là **hai yêu cầu
   riêng**, và phải nói rõ chỉ mục đạt cái nào.

**Điều phải tránh tuyệt đối:** đừng viết *"Lemma: FRESH suy ra soundness"* và **không** kèm
lời chứng minh. Đó là **tuyên bố vô căn cứ** — và `13` ghi rõ R-T-02/R-S-03. Hãy viết
*"Nhận xét (chưa chứng minh)"* như trên.

**Và một điểm về văn phong:** ghi rõ **(chưa chứng minh)** ngay trong định nghĩa, không để ở
cuối bài. `01` §0 mở đầu bằng câu: *"Nothing here is a proven result, a completed
contribution, or a validated implementation."* — Tài liệu này đã chọn phong cách đó có chủ
đích; hãy nhất quán.

</details>

**Bài 16.5.** Bạn cần trả lời reviewer: *"Chúng tôi đọc DLCR và thấy phần 'partial indexes
cannot certify negatives'. Vậy tại sao các bạn cần chỉ mục riêng?"* Viết câu trả lời 150 từ.

<details><summary>Đáp án</summary>

**Câu trả lời:**

> *"Đó là chính xác điều chúng tôi dựa vào, chứ không phải điều chúng tôi phản bác. DLCR
> thành công ở chỗ nó dùng một tập bao phủ (covering set) để **tìm** đường đi; khi tập đó
> không chứa một đường đi, việc không tìm thấy **không** kết luận được là không có đường đi.
> Chúng tôi giữ nguyên quan sát đó và hỏi câu hỏi mà DLCR không hỏi: **nếu ta muốn trả
> lời "không có" một cách đúng đắn, ta cần bổ sung điều gì, và điều đó có tốn bao nhiêu
> không gian?**
>
> Câu trả lời của chúng tôi là: một điều kiện thiết kế mà chúng tôi gọi là FRESH, cộng
> với một tóm tắt (summary) của các tập nhãn tích luỹ mà một chỉ mục âm đúng đắn buộc
> phải duy trì. Câu hỏi mà chúng tôi đặt ra — và chúng tôi **chưa** có lời chứng minh
> cho nó — là liệu phần tóm tắt đó có thể vừa đủ nhỏ để mà không gian ở dưới bậc hai hay
> không. Chúng tôi đã đo được rằng với các họ nhãn đơn và Conjunctive, nó là khả thi về
> mặt thực nghiệm, và chúng tôi **không** tuyên bố gì về Monotone hay Regular."*

**Vì sao câu này mạnh:**

1. Nó **đồng ý** với reviewer trước — và chỉ ra rằng họ đã đọc đúng.
2. Nó nói rõ DLCR **làm gì** (dùng covering set) và **vì sao** điều đó dẫn tới giới hạn.
3. Nó đặt **câu hỏi** của bạn — và nói rõ **chưa có lời chứng minh**.
4. Nó nêu **kết quả thực nghiệm cụ thể** (họ nhãn đơn + Conjunctive khả thi) và **giới hạn**
   rõ ràng (không nói gì về Monotone/Regular).
5. Nó cho thấy bạn **hiểu** prior art, không chỉ **trích dẫn** nó.

**Điều KHÔNG được làm:** nói "chúng tôi chứng minh rằng…" (bạn chưa chứng minh), hoặc hứa
"chúng tôi sẽ giải quyết được vấn đề của DLCR" (một lời hứa không có giá trị khoa học).

</details>

**Bài 16.6.** Viết quy trình kiểm tra để chắc chắn bạn **không** viết lời chứng minh giả cho
T1–T5. Bạn sẽ dùng quy trình này hằng tuần.

<details><summary>Đáp án</summary>

**Quy trình 5 bước, 10 phút, chạy mỗi tuần:**

**Bước 1 — Quét từ khóa (2 phút).**

```powershell
Select-String -Path "PAPER\*.md" -Pattern "we prove|chúng tôi chứng minh|we establish|đã chứng minh|ta chứng minh|(proved)|QED|∎"
```

Mỗi kết quả **phải được giải thích** — không phải xoá, mà **phải biết** tại sao nó ở đó.
(Một kết quả hợp lệ: trích dẫn một bài khác đã chứng minh điều đó.)

**Bước 2 — Kiểm tra nhãn trạng thái (2 phút).**

```powershell
Select-String -Path "PAPER\theory.md" -Pattern "T1|T2|T3|T4|T5" -Context 0,3
```

Với **mỗi** định lý T1–T5, phải thấy một trong: "PROPOSED", "chưa chứng minh", "đề xuất",
"unproved". Nếu một định lý xuất hiện mà **không** có nhãn → **lỗi**.

**Bước 3 — Kiểm tra mục tiêu (2 phút).** Mở `PAPER/theory.md` và tự hỏi: *"Có đoạn nào
đang **lập luận** về tính đúng đắn mà không có nhãn không?"* Đặc biệt chú ý các từ: "suy ra",
"do đó", "vì thế", "với mọi đồ thị", "nói chung".

**Bước 4 — Kiểm tra liên kết (2 phút).** Mỗi tuyên bố trong bài báo dùng T1 làm tiền đề —
tìm bằng:

```powershell
Select-String -Path "PAPER\*.md" -Pattern "by T1|theo T1|do T1"
```

Mỗi kết quả phải **không** là một lập luận đẳng như thật. Nếu là, phải đổi thành: *"với
điều kiện soundness đã đặc tả (§X), đã kiểm chứng thực nghiệm trên N bản thể hiện"*.

**Bước 5 — Kiểm tra ma trận truy vết (2 phút).** Mở ma trận (`12` §6). Dòng T-05 (T1) phải
có nhãn **KHÔNG ĐƯỢC HỖ TRỢ (PROPOSED)**. Nếu không → lỗi.

**Điểm quan trọng:** quy trình này **không** tự động bắt được lỗi. Nó bắt được lỗi **cẩu
thả** — những lỗi xảy ra vì bạn viết nhanh. Và đó là phần lớn lỗi.

**Và một quy tắc bổ sung, quan trọng hơn cả quy trình:** **không bao giờ** viết một lời
chứng minh T1 "để xem có đúng không" rồi xoá sau. Vì bạn sẽ **không** xoá — bạn sẽ "dọn
chữ" cho đẹp và rồi tin vào nó. Nếu bạn muốn thử một hướng lời chứng minh, hãy viết nó vào
`NOTES/proofs/` — **không** vào `PAPER/`.

</details>

**Bài 16.7.** Viết `Makefile` và `requirements.in` đầy đủ cho một dự án nghiên cứu như
này, kèm giải thích từng dòng.

<details><summary>Đáp án</summary>

**`requirements.in`:**

```text
# Ý muốn (không ghim phiên bản). Sinh requirements.txt bằng:
#   pip-compile requirements.in --output-file requirements.txt
# Kiểm tra: pip install -r requirements.txt && make test

numpy>=1.26,<2
pandas>=2.1,<3
networkx>=3.2,<4
scipy>=1.11,<2
matplotlib>=3.8,<4
pytest>=8.0,<9
hypothesis>=6.90,<7
pyyaml>=6.0,<7
```

**`pyproject.toml`:**

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "apex-sarc"
version = "0.1.0"
description = "Sound absence certificates for label-constrained reachability (research prototype)"
requires-python = ">=3.11,<3.13"
dynamic = ["dependencies"]

[tool.setuptools.dynamic]
dependencies = {file = ["requirements.in"]}

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-ra --strict-markers --strict-config"
markers = [
    "slow: chạy lâu (>30s), không chạy mặc định trong CI",
    "regression: bài test hồi quy cho một lỗi đã biết",
]
filterwarnings = ["error::DeprecationWarning"]
```

**Giải thích các lựa chọn đáng chú ý:**

| Lựa chọn | Vì sao |
|---|---|
| `requires-python = ">=3.11,<3.13"` | Chặn 3.13 (một số gói chưa có wheel) và 3.9 (cú pháp hiện đại) |
| `filterwarnings = ["error::DeprecationWarning"]` | Biến cảnh báo deprecation thành **lỗi** — bắt sớm thứ sẽ hỏng sau này. Đây là một mẹo nhỏ nhưng **rất** hiệu quả |
| `addopts = "--strict-markers --strict-config"` | Bắt lỗi cấu hình pytest sai — rẻ hơn nhiều so với lỗi âm thầm |
| Marker `slow` | Để bạn chạy nhanh trong lúc viết, và chạy đầy đủ trước khi nộp |
| `dynamic = ["dependencies"]` | Tránh phải liệt kê gói hai lần |

**`Makefile`:**

```makefile
.PHONY: install test test-fast experiments tables reproduce lint clean help

PY := python

help:
	@echo "make install     - cài đặt phụ thuộc"
	@echo "make test        - chạy toàn bộ kiểm thử"
	@echo "make test-fast   - bỏ qua kiểm thử chậm"
	@echo "make experiments - chạy thực nghiệm"
	@echo "make tables      - sinh bảng từ dữ liệu thô"
	@echo "make reproduce   - tất cả, từ đầu"

install:
	$(PY) -m pip install --upgrade pip
	$(PY) -m pip install -r requirements.txt
	$(PY) -m pip install -e .

test:
	$(PY) -m pytest tests/ -q --tb=short

test-fast:
	$(PY) -m pytest tests/ -q -m "not slow" --tb=short

experiments:
	$(PY) scripts/run_experiments.py --config configs/full.yaml --out results/

tables:
	$(PY) scripts/make_tables.py --results results/ --out PAPER/tables/

reproduce: install test experiments tables
	@echo "=== Hoàn tất. Kết quả: results/  Bảng: PAPER/tables/ ==="

lint:
	$(PY) -m compileall -q src scripts tests

clean:
	rm -rf results/ .pytest_cache/ **/__pycache__/
```

**Điểm quan trọng nhất:** target `reproduce` là **mục tiêu** mà reviewer sẽ chạy. Nó phải
chạy từ **checkout sạch** và tạo ra **cùng** kết quả. Và `install` phải cài `-e .` (editable)
để `import apex` hoạt động — nếu không, `make test` sẽ fail vì không tìm thấy package.

**Một lỗi thường gặp:** đặt `results/` trong `.gitignore`. **Đừng.** Dữ liệu thô phải được
commit — đó là bằng chứng. Chỉ gitignore `__pycache__/`, `.venv/`, `.pytest_cache/`,
`*.pyc`.

</details>

**Bài 16.8.** Bạn đã đọc xong 12 tuần. Hãy viết **một trang** tự đánh giá: bạn đã học được
gì, bạn **không** hiểu gì, và bước tiếp theo. Kèm **một câu hỏi** mà bạn chưa trả lời được.

<details><summary>Đáp án</summary>

**Mẫu tự đánh giá (một trang). Bạn thay bằng nội dung thật của bạn — điểm quan trọng là
**cấu trúc**, không phải nội dung:**

```markdown
# Tự đánh giá sau 12 tuần — <dd/mm/yyyy>

## 1. Tôi đã học được (có bằng chứng cụ thể)
- <Mỗi mục phải kèm artefact, không kèm cảm giác>
  Ví dụ: "Hiểu vì sao covering set không thể chứng nhận phủ định — vì khi tập bao phủ
  không chứa đường đi, điều đó không suy ra là không tồn tại đường đi. Bằng chứng:
  NOTES/papers/DLCR.md §5, có trích dẫn số trang."

## 2. Tôi KHÔNG hiểu (đây là phần quan trọng nhất)
- <Ghi rõ. Đừng giấu. Đừng viết "cần cải thiện thêm">
  Ví dụ: "Tôi không hiểu tại sao antichain trên các tập nhãn lại là tóm tắt đúng cho
  chế độ sound-partial. Tôi đọc §3 của DLCR hai lần và vẫn không thấy. Tôi sẽ hỏi
  người hướng dẫn, hoặc đọc FMR (PODS 2012) §4."

## 3. Artefact tôi đã tạo (liệt kê đường dẫn)
- <liệt kê file, với số dòng>

## 4. Câu hỏi tôi chưa trả lời được
- <một câu, cụ thể, có thể trả lời bằng tài liệu hoặc bằng thí nghiệm>
  Ví dụ: "Antichain có kích thước bậc hai trên đồ thị có nhãn thực tế không, hay chỉ
  trên đồ thị tổng hợp? Câu này quyết định liệu D-C có khả thi."

## 5. Kế hoạch 12 tuần tiếp theo — ba việc lớn
1. <...>
2. <...>
3. <...>

## 6. Trung thực về kỷ luật
- Số giờ đọc thực tế: ___ (so với kế hoạch ___)
- Số bài báo đọc **đầy đủ** (lớp 3): ___   (không tính lớc 1, 2)
- Số bài báo đọc lớp 2: ___
- Điều tôi đã **trì hoãn** và lý do: ___
- Câu hỏi nào trong checklist §7.1 của tài liệu này tôi vẫn chưa đạt: ___
```

**Vì sao mục 6 lại quan trọng nhất:** vì nó buộc bạn **thành thật** về những gì bạn **không**
làm. Và ở một dự án nghiên cứu dài hạn, **nhịp độ thực tế** là thứ quyết định thành bại
nhiều hơn **trí tuệ**.

**Và một lưu ý:** mục 4 ("câu hỏi tôi chưa trả lời được") nên có **đúng một** câu. Nếu bạn có
mười câu, bạn chưa biết câu nào quan trọng nhất — và đó chính là bài tập.

**Đối chiếu với lịch 15 tháng (`10_KE_HOACH_15_THANG.md`):** 12 tuần này chạy song song với
**P0–P1** của lịch đó. Kết quả của mục 4 sẽ là input cho cổng chặn G1 và cho quyết định
K1/K2.

</details>

---

# 9. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Các điểm dưới đây được ghi lại để tác giả quyết
định — tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Số bài quyết định: ba hay bốn?** `GO_NO_GO_DECISION.md` §5 K1 nói **ba** (TODS 2021, IFCA 2023, TTP). `READING_LIST.md` §7 nói **bốn** (thêm CSUR survey). | K1 là tiêu chí giết; bạn không nên bỏ sót bài nào có thể bác bỏ. | (a) Ba (đúng nguồn K1); (b) Bốn (đúng nguồn `READING_LIST`); (c) Bốn, ghi rõ trong `REVISED_DECISION.md` rằng bạn mở rộng. **Khuyến nghị:** (c) — CSUR là **bằng chứng** cho khoảng trống nghiên cứu, không chỉ là bối cảnh. |
| **VĐ-2** | **Phân bổ 40 % đọc / 40 % code / 20 % viết.** Tôi đề xuất tỷ lệ này cho mỗi tuần. | Tỷ lệ này **rất** ảnh hưởng tới tốc độ tiến bộ. Nếu bạn cần nhiều code hơn (vì bạn đã biết Python tốt), hãy dịch. | (a) 40/40/20 (khuyến nghị); (b) 30/50/20 — nhiều code hơn; (c) 50/30/20 — nhiều đọc hơn, phù hợp nếu toán của bạn còn yếu. **Khuyến nghị:** (a), và **rà lại sau tuần 4** — đây là một giả định cần kiểm chứng. |
| **VĐ-3** | **Tuần 11 không code.** Tôi đề xuất dành 24 h đọc + 8 h quyết định, không viết code. | Đây là tuần quyết định hướng đi; nhưng nếu bạn thấy code sẽ giúp bạn **hiểu** bài báo tốt hơn thì khác. | (a) Như đề xuất; (b) chia đều 12 h đọc + 12 h code + 8 h quyết định; (c) code nhiều hơn, quyết định sớm Tuần 10. **Khuyến nghị:** (a) — quyết định không cảm xúc đòi **thời gian yên tĩnh** để đọc. |
| **VĐ-4** | **12 tuần này song song với lịch 15 tháng, hay trước lịch 15 tháng?** | Nếu song song, cả 12 tuần tiêu tốn 360 h và **không** tính vào 1 950 h của lịch 15 tháng — tức là bạn cần thêm 360 h. | (a) Song song — lịch 15 tháng bắt đầu sau; (b) 12 tuần này **là** P0–P1 của lịch 15 tháng; (c) Lùi ngày bắt đầu lịch 15 tháng. **Khuyến nghị:** (b) — `10_KE_HOACH_15_THANG.md` bắt đầu 07/12/2026 và P0–P1 kéo dài ~16 tuần, nên 12 tuần học nằm **gọn** trong đó. Nếu bạn chọn (a), hãy **cập nhật** ngân sách giờ trong `17`. |
| **VĐ-5** | **Ngưỡng "10⁴ bản thể hiện/họ nhãn" ở Tuần 7.** Tôi đặt con số này cho giai đoạn học. `12` §2.1 yêu cầu 10⁵ (hoặc 10⁴/họ theo VĐ-5 của `12`). | Con số này ảnh hưởng tới thời gian chạy và tới tính đáng tin của kết quả. | (a) 10⁴/họ ở Tuần 7 (khuyến nghị — nhanh, đủ để phát hiện lỗi sơ bộ); (b) 10⁵/họ ngay; (c) 10³/họ ở Tuần 7 rồi tăng dần. **Khuyến nghị:** (a) — Tuần 7 là lúc **tìm lỗi**, không phải lúc báo cáo. |
| **VĐ-6** | **Có nên dùng `Hypothesis` ngay từ Tuần 6 không?** | Hypothesis mạnh hơn nhưng cần học cú pháp. | (a) Có, ngay Tuần 6; (b) Chỉ dùng kiểm thử thủ công tới Tuần 8 rồi thêm Hypothesis; (c) Dùng `pytest` + `parametrize` thay cho Hypothesis. **Khuyến nghị:** (b) — Tuần 6 đã dày đặc (oracle + harness). Thêm Hypothesis ngay sẽ làm bạn chậm. |
| **VĐ-7** | **Có nên yêu cầu người hướng dẫn duyệt `REVISED_DECISION.md`?** | Đây là tài liệu quyết định cả hướng đi. Một đôi mắt ngoài giảm rủi ro bác bỏ sai. | (a) Có — nếu bạn có người hướng dẫn; (b) Không — tự quyết định và ghi lại lập luận; (c) Ghi xong rồi hỏi ý kiến (không bắt buộc). **Khuyến nghị:** (c) — bạn **tự quyết** (đó là phần "đã ký" của quyết định), nhưng gửi bản nháp để người hướng dẫn đọc trước khi nộp. |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §0 (trạng thái khoa học), §4.3 (S-1/S-2, tiền đề A6), §5 (O1–O7)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §4 (O1–O7), §5 (phát biểu RQ1–RQ5 nguyên văn), §6 (H1–H5)
- `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md` — nền tảng toán học cho Tuần 2
- `14_RESEARCH_STANG_TOAN_HOC.md` → đường dẫn thực tế: `14_RESEARCH_STARTER_KIT_VI/05_NEN_TANG_TOAN_HOC.md` — nền tảng toán học cho Tuần 2
- `14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md` — nền tảng an toàn cho Tuần 3 và Tuần 8
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §3 (đặc tả ngữ nghĩa; bốn họ nhãn), §4–§7 (thuật toán, `FRESH`), §9 (F-01/F-02/F-03)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §1–§4 (mô hình dữ liệu), §7–§8 (chỉ số fidelity)
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §6 (mười quy tắc), §8 (thống kê), §9–§11 (artefact, harness, liêm chính học học)
- `14_RESEARCH_STARTER_KIT_VI/18_TIEU_CHI_DANH_GIA_TIEN_DO.md` — §9 (thống kê), §10 (artefact)
- `14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` — §1 (oracle độc lập), §2 (giao thức vi sai), §5 (property-based testing), §7 (log lỗi)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` — §2.1 (ngưỡng RQ1), §3 (K1–K5), §5 (bốn mức độ tuyên bố), §6 (ma trận truy vết), §7 (checklist reviewer)
- `14_RESEARCH_STARTER_KIT_VI/16_RUI_RO_VA_PHUONG_AN_DU_PHONG.md` — §2 (sổ rủi ro), §3 (K1–K5), §4 (chuyển nhánh), §5 (kịch bản bỏ APEX)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` — §2 (fallback ladder họ nhãn), §5 (D-1/D-2/D-3), §6.3 (quy tắc 5 phút)
- `14_RESEARCH_STARTER_KIT_VI/15_DANH_MUC_BAI_BAO_QUAN_TRONG.md` — danh mục bài báo quan trọng
- `14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md` — lịch 15 tháng, P0–P5, cổng chặn
- `14_RESEARCH_STARTER_KIT_VI/_SUP_21_QUYET_DINH_READY.md` — checklist sẵn sàng
- `14_RESEARCH_STARTER_KIT_VI/22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` — danh mục tài liệu tham khảo, DOI đã tra cứu
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — §2 (lịch trình), §10 (trích dẫn)

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh) — nguồn thẩm quyền

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md` — **§5 (đếm 87 mục, ước tính ~213 h)**, §6 (kỷ luật đọc — 4 câu), **§7 (bốn bài quyết định)**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §7 (RQ), §8 (H), §10 (T1–T5 PROPOSED), §12.1 (S-1/S-2), §13 (A1–A7)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — §2–§7 (P0–P5), §10 (mẫu checkpoint tuần), §11 (những điều không được làm)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — §5 (K1–K5), §8 (tài liệu quyết định tiếp theo)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §3 (cấu trúc nhánh), §7 (chọn venue)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — các nhánh Alt-1a…Alt-5b
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §4.1 (bảng phán đoết 5 hàng × 9 cột), §4.5 (đường hợp pháp để lấy toàn văn)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §6–§7
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (ba nút điều khiển, năm họ đồ thị)
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` — §4, §5, §6
- `07_PUBLICATION/JOURNAL_SELECTION.md` — §5, §7
- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` — §5.1 (nguồn chứng minh khoảng trống)
- `_tools/papers/DLCR_vldb2022.md` — §4.1.6 (nguồn gốc khung "âm đúng đắn")

## Nguồn ngoài (URL)

- Python venv: https://docs.python.org/3/tutorial/venv.html
- pip-tools / requirements pinning: https://pip.pypa.io/en/stable/tools/requirements/
- Hypothesis: https://hypothesis.readthedocs.io/ ; https://github.com/HypothesisWorks/hypothesis
- Complete lattice: https://en.wikipedia.org/wiki/Complete_lattice
- graspologic (labelled graphs): https://graspologic.org/stable/
- SNAP datasets: https://snap.stanford.edu/data/
- GRAIL (PVLDB 2010): https://dl.acm.org/doi/10.14778/1920841.1920924
- DAGGER: https://dl.acm.org/doi/10.1145/2534006.2534008
- Henzinger & Kaplan (2005): https://doi.org/10.1016/j.tcs.2004.03.001
- Myers & Liskov (1997): https://dl.acm.org/doi/10.1145/266026.266027
- Schneider (2000): https://dl.acm.org/doi/10.1145/337180.337184
- Denning (1976): https://dl.acm.org/doi/10.1145/360051.360056
- Bootstrap CI: https://www.jstor.org/stable/2342702
- Cliff's delta: https://www.jstor.org/stable/2568176
- ACM artefact review: https://www.acm.org/publications/policies/artifact-review
- Artifact Evaluation and Badging: https://arxiv.org/abs/1703.01300

## Ghi chú về trạng thái xác minh

- **87 mục / ~213 giờ đọc**: **ĐÃ XÁC MINH** (nguồn nội bộ, `READING_LIST.md` §5).
- **Bốn bài quyết định**: **ĐÃ XÁC MINH** (nguồn nội bộ, `READING_LIST.md` §7).
- **Thân phận TTP**: **ĐÃ XÁC MINH** — **Andre Byrd** (tác giả duy nhất), **Zenodo preprint 2026**,
  DOI `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847`.
  **Lưu ý:** `GO_NO_GO_DECISION.md` §5 K1 ghi *"Zou et al., TTP, VLDB 2025"* — thân phận đó
  **lệch**; dùng thân phận đã xác minh khi viết bài.
- **Phân bổ giờ, ngưỡng 10⁴/họ, cấu trúc tuần**: **ĐỀ XUẤT** của tài liệu này — xem
  [§9](#9-vấn-đề-cần-tác-giả-quyết-định).
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Tài liệu này không viết lời chứng minh.
