# Nhật ký tiến độ nghiên cứu — SARC / APEX

**Bắt đầu:** 2026-12-04 · **Trạng thái:** Đang thực hiện

Tệp này là bản ghi bền vững để công việc có thể tiếp tục mà không mất thông tin.
Cập nhật sau **mỗi** giai đoạn.

---

## 0. Quy ước báo cáo trạng thái bằng chứng

| Nhãn | Nghĩa |
|---|---|
| **ĐÃ CHỨNG MINH** | Có chứng minh toán học đầy đủ, hợp lý, và đã được kiểm tra độc lập trong audit |
| **ĐÃ KIỂM THỬ THỰC NGHIỆM** | Có kết quả chạy thực tế, có oracle hoặc kiểm chứng độc lập |
| **CHỈ MỚI CÓ ĐẶC TẢ** | Mới chỉ là mã giả / đặc tả, chưa có mã nguồn hay kết quả |
| **GIẢ THUYẾT** | Giả thuyết nghiên cứu cần kiểm chứng |
| **CHƯA XÁC MINH** | Chưa được kiểm tra bởi bất kỳ ai |
| **ĐÃ BỊ BÁC BỎ** | Đã có phản ví dụ hoặc lập luận bác bỏ |
| **CẦN SỬA ĐỔI** | Có vấn đề đã biết, chưa sửa |

**Luật bất di bất dịch:** Không đánh dấu "ĐÃ CHỨNG MINH" nếu chỉ có kết quả kiểm thử.
Không đánh dấu thuật toán "đã hoàn thành" nếu chỉ tồn tại mã giả.

---

## 1. Giai đoạn 1 — Kiểm kê và bảo toàn phiên bản gốc

**Trạng thái:** ✅ HOÀN THÀNH

| Việc | Kết quả | Bằng chứng |
|---|---|---|
| Git repo | Có, branch `main`, đồng bộ `origin/main` | `git status` sạch, SHA `ea0a86f` |
| Remote | `https://github.com/doansensei1503-maker/NCKH.git` | `git remote -v` |
| Kiểm kê tệp | 50 tài liệu nghiên cứu (~9.600 dòng) + 45 tệp `_tools/` | Bảng kê trên |
| Bảo toàn gốc | Baseline commit `ea0a86f` tồn tại, không rewrite | Không có `git commit --amend`, không force-push |
| Cột mốc cảnh báo | `13_FINAL_RESEARCH_VALIDATION/` sẽ tạo mới | Chưa tạo |

### Phát hiện giai đoạn 1

| # | Phát hiện | Mức độ | Xử lý |
|---|---|---|---|
| 1 | Repo GitHub đang ở chế độ **PUBLIC** trong khi đây là nghiên cứu chưa công bố | **CAO** | Đã báo cáo; **cần người dùng xác nhận** trước khi push kết quả mới (Mục XIV) |
| 2 | `INDEPENDENT_RESEARCH_AUDIT/` nằm bên trong `AI_SECURITY_RESEARCH_2027/` chứ không phải thư mục gốc như yêu cầu ban đầu | THẤP | Giữ nguyên vị trí để không phá vỡ đường dẫn đã công bố; ghi nhận trong bảng kiểm kê |

---

## 2. Giai đoạn 2 — Việt hóa và bảng thuật ngữ

**Trạng thái:** ⬜ CHƯA BẮT ĐẦU

---

## 3. Giai đoạn 3 — Kiểm tra tài liệu tham khảo và tính mới

**Trạng thái:** ✅ TÀI LIỆU THAM KHẢO ĐÃ ĐƯỢC XÂY LẠI — 0 TÁC GIẢ PLACEHOLDER
**Còn lại của Giai đoạn 3:** viết `05_XAC_MINH_NGUON_THAM_KHAO.md` trong `13_FINAL_RESEARCH_VALIDATION/` (báo cáo kiểm chứng nguồn trích dẫn) — dùng lại đúng số liệu đã đo ở trên.

### Số liệu thực đo trên phiên bản hiện tại

| Chỉ số | Giá trị đo được | So với báo cáo cũ |
|---|---|---|
| Tổng số mục `REFERENCES.bib` | **34** | Báo cáo cũ nói 37 — **sai** |
| Mục có `author = {Various authors}` | **21 (61.8 %)** | Báo cáo cũ nói 20 — tỉ lệ cao hơn nhiều |
| Mục có tác giả `... and others` | 1 | — |
| Mục có **tiêu đề KHÁC tiêu đề thật** (đã đối chiếu với kho) | **11 / 11 (100 %)** | Báo cáo cũ nói "ít nhất 12" — **thực tế là 100 %** |

### Kết quả XÂY LẠI (2026-12-04) — trạng thái sau khi sửa

`REFERENCES.bib` đã được **viết lại hoàn toàn** bằng `_tools/build_references.py`.

| Chỉ số | Trước | **Sau** |
|---|---|---|
| Tổng số mục | 34 | **47** (bổ sung 15 mục từ tìm kiếm độc lập; 3 mục bịa bị loại) |
| `author = {Various authors}` | 21 | **0** ✅ |
| Tác giả placeholder khác | — | **0** ✅ (không còn mục `UNVERIFIED` nào) |
| Tiêu đề sai (đã đối chiếu kho) | 11 | **0** ✅ |
| DOI/arXiv ID giả hoặc trỏ nhầm | **≥ 9** | **0** ✅ (kiểm chứng tự động qua doi.org + Crossref + arXiv API) |
| Mục tham khảo **hoàn toàn không tồn tại** | **3** (`p2h2020`, `grail2019`, `dbl2020`) | **0** ✅ |
| **Mục bị gắn nhãn sai** | — | **5** (2 mục thật bị nghi bịa; 3 mục bịa bị coi là thật) — đã sửa hết |
| Phân bố mức độ truy cập | không có | 23 `verified-metadata` · 20 `verified-fulltext` · 4 `metadata-verified` · **0 `UNVERIFIED`** |

**Kiểm tra kỹ thuật trên tệp sinh ra:** ngoặc cân bằng 466/466 · 0 key trùng · mọi mục đều có
`title`/`author`/`year`/`note`/`mucDoTruyCap` · UTF-8 · LF (không CRLF) · có phụ lục tóm tắt
mức độ truy cập ở cuối file.

**Hai lớp kiểm chứng, cả hai đều PASS:**
* `_tools/check_bib_structure.py` → `KET QUA: TAT CA PASS` (offline)
* `_tools/validate_identifiers.py` → `KHONG PHAI HIEN VAN DE NAO: tat ca DOI va arXiv ID
  ton tai, va tat ca tieu de deu khop.` (gọi mạng)

### Danh sách tác giả đã sửa (lấy từ bản lưu + arXiv API, không phải suy đoán)

| Mục | Tác giả **thật** (đã xác minh) |
|---|---|
| `cai2026neurotaint` | Yuandao Cai, Wensheng Tang, Cheng Wen, Shengchao Qin |
| `debenedetti2025camel` | Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr |
| `nguyen2026vepa` | Duy Nguyen, Lesly Miculicich, Bhavana Dalvi Mishra, Shuo Li, Krishnamurthy Dj Dvijotham, Mohit Bansal, Tomas Pfister, Long T. Le |
| `shi2025progent` | Tianneng Shi, Jingxuan He, Zhun Wang, Hongwei Li, Linyu Wu, Wenbo Guo, Dawn Song |
| `costa2025fides` | Manuel Costa, Boris Köpf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, Ahmed Salem, Shruti Tople, Lukas Wutschitz, Santiago Zanella-Béguelin |
| `palumbo2026pcas` | Nils Palumbo, Sarthak Choudhary, Jihye Choi, Prasad Chalasani, Mihai Christodorescu, Somesh Jha |
| `li2026pace` | Fengpeng Li, Qizhou Wang, Yuke Hu, Kemou Li, Jun Liu, Haiwei Wu, Jiantao Zhou, Di Wang |
| `miculicich2025veriguard` | Lesly Miculicich, Mihir Parmar, Hamid Palangi, Krishnamurthy Dj Dvijotham, Mirko Montanari, Tomas Pfister, Long T. Le |
| `wang2025agentarmor` | Peiran Wang, Yang Liu, Yunfei Lu, Yifeng Cai, Hongbo Chen, Qingyou Yang, Jie Zhang, Jue Hong, Ye Wu |
| `limitsifc2026` | Jonathan Gregory, Kyle Domico, Kunyang Li, Jean-Charles Noirot Ferrand, Patrick Drew McDaniel |
| `certrob2025position` | Andrew C. Cullen, Paul Montague, Sarah M. Erfani, Benjamin I. P. Rubinstein |
| `designpatterns2025` | Luca Beurer-Kellner, Beat Buesser, Ana-Maria Creţu, Edoardo Debenedetti, Daniel Dobos, Daniel Fabian, Marc Fischer, David Froelicher, Kathrin Grosse, Daniel Naeff, Ezinwanne Ozoani, Andrew Paverd, Florian Tramèr, Václav Volhejn |
| `johnson2025nnverification` | Taylor T. Johnson |
| `ksubmod2025` | Seonghun Park, Manish Bansal (DOI `10.1007/s10287-025-00541-6`, Comput. Mgmt. Sci.) |
| `flare2021context` | Qingkai Shi, Yongchao Wang, Charles Zhang (arXiv 2109.01321) |

### Mục nghi ngờ là **bịa** — CUỐI CÙNG: **KHÔNG CÒN MỤC NÀO**

> ⚠️ **Cập nhật cuối (2026-12-04):** toàn bộ danh sách dưới đây đã được xác minh lại bằng
> **tra cứu theo định danh** (arXiv `id_list`, Crossref theo DOI), không phải theo từ khóa.
> Kết quả: **không còn mục bịa nào**.

| Mục (từng nghi ngờ) | Kết quả cuối |
|---|---|
| `ttp2025crosssession` | **CÓ THẬT** — DOI Zenodo `10.5281/zenodo.20793383` trỏ tới "Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation", tác giả **Andre Byrd**. Bib ghi sai tiêu đề/tác giả → đã sửa. |
| `p2h2020` | **BỊA** — không tồn tại. Thay bằng P2H+ (Peng et al. 2020) → key mới `peng2020p2hplus`. |
| `grail2019` | **BỊA** — không tồn tại. Thay bằng GRAIL (Yıldırım et al. 2010) → key mới `yildirim2010grail`. |
| `dbl2020` | **BỊA** — "Dynamic Bloom Labeling" không tồn tại. Thay bằng DBL (Lyu et al. 2021) → key mới `lyu2021dbl`. |
| `budgetsubmod2025` | **CÓ THẬT** — arXiv:2507.12875, Chenhao Wang. Thiếu định danh → đã bổ sung. |
| `staticno2026` | **CÓ THẬT** — arXiv:2610.39504, Artur Zięba-Kozarzewski. Thiếu định danh → đã bổ sung. |

**Kết luận tổng quát:** trong quá trình kiểm chứng, **5 mục bị đặt nhãn sai** (2 mục thật bị
nghi là bịa, 3 mục bịa bị coi là thật). Sai lệch này xuất phát từ một nguyên nhân duy nhất:
**metadata chưa bao giờ được đối chiếu với bản ghi gốc của nhà xuất bản** — nó chỉ được
"ghi nhớ" rồi sao chép. Công cụ `validate_identifiers.py` và
`check_bib_structure.py` được viết chính là để chặn lớp lỗi này tái diễn.

### 📌 Lưu ý về giới hạn kiểm chứng

### 🔴 PHÁT HIỆN MỚI — 9 ĐỊNH DANH GIẢ ĐÃ ĐƯỢC PHÁT HIỆN VÀ SỬA

Công cụ mới: `_tools/validate_identifiers.py` — kiểm chứng **tự động** từng DOI và mã arXiv
trong `REFERENCES.bib` qua `doi.org` + `api.crossref.org` + `export.arxiv.org`, đồng thời so
tiêu đề trong bib với tiêu đề thật của bản ghi.

Lần chạy đầu tiên phát hiện **9 vấn đề**. Đây là loại lỗi nguy hiểm nhất trong danh mục
tham khảo: **không bị lộ ra khi kiểm tra số lượng mục**, nhưng làm mọi trích dẫn trỏ tới
một công trình sai.

| # | Mục | Lỗi | Bằng chứng | Đã sửa |
|---|---|---|---|---|
| 1 | `seufert2012sizelimit` | arXiv `1211.33761` **không tồn tại** | arXiv API: `1211.33761` → no entry | ✅ → `1211.3375` |
| 2 | `ksubmod2025` | arXiv `2503.09323` **không tồn tại** | arXiv API: no entry (3 lần thử) | ✅ → `2406.13023` |
| 3 | `chen2022dlcr` | arXiv `2109.02833` → **bài khác** | "Photonic toroidal vortex" (Wan et al.) | ✅ **loại bỏ** — DLCR không có preprint arXiv |
| 4 | `cousot1963abstract` | DOI `10.1145/432833.432846` **không tồn tại** | doi.org 404 + Crossref no hit | ✅ **loại bỏ** — POPL 1977 không có DOI |
| 5 | `bloom1970space` | DOI `10.1145/362268.362286` **không tồn tại** | doi.org 404 + Crossref no hit | ✅ → `10.1145/362686.362692` |
| 6 | `shi2025progent` | Tiêu đề sai | arXiv: "Progent: **Securing AI Agents with Privilege Control**" | ✅ sửa tiêu đề |
| 7 | `wang2025agentarmor` | Tiêu đề sai | arXiv: "**AgentArmor:** Enforcing Program Analysis on Agent Runtime Trace to Defend Against Prompt Injection" | ✅ sửa tiêu đề |
| 8 | `pcas2026policycompiler` | Tiêu đề sai | arXiv: "**Formal Policy Enforcement for Agentic Systems**" | ✅ sửa tiêu đề |
| 9 | `ttp2025crosssession` | Tiêu đề sai, tác giả placeholder | doi.org → "**Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation**", tác giả **Andre Byrd**, tệp `TTP-empirical-v0_1.pdf` | ✅ sửa tiêu đề + tác giả; nâng `second-hand` → `metadata-verified` |

**Kết quả sau khi sửa — lần chạy lại: 0 vấn đề.**
> `KHONG PHAI HIEN VAN DE NAO: tat ca DOI va arXiv ID ton tai, va tat ca tieu de deu khop.`

Tệp bằng chứng: `_tools/identifier_validation.json`.

### 🔎 Phát hiện thêm: `budgetsubmod2025` và `staticno2026` vẫn là mục nghi ngờ bịa

* `budgetsubmod2025` — truy vấn Crossref/OpenAlex/arXiv **không tìm thấy**. Công trình thật gần nhất:
  *Practical Budgeted Submodular Maximization* (Feldman, Nutov, Shoham, Algorithmica 2022,
  doi `10.1007/s00453-022-01071-2`) và *Budgeted Adaptive Submodular Maximization*
  (Yuan et al. 2026, doi `10.2139/ssrn.7598138`).
* `staticno2026` ("When Static Reachability Says No") — truy vấn toàn diện **không tìm thấy**.
  Mọi kết quả trả về thuộc lĩnh vực khác (false positive/negative của static code analyzer).

Cả hai được giữ lại nhưng gắn nhãn `UNVERIFIED` kèm lý do cụ thể.

### 🔴🔴 PHÁT HIỆN MỚI — 3 MỤC THAM KHẢO HOÀN TOÀN BỊA

Khi tra cứu **danh mục tham khảo gốc của bài khảo sát ACM CSUR** (tệp
`_tools/papers/CSUR2026_Reachability_Survey.md`, danh sách tài liệu tham khảo),
phát hiện 3 mục trong bib **không hề tồn tại** — cả tên, tác giả, lẫn năm:

| Mục cũ trong bib | Thực tế (theo CSUR) | Trạng thái |
|---|---|---|
| `p2h2020` — "P2H: Answering Label-Constrained Reachability Queries on Large Graphs", Ferragina & Bonifati, 2020 | **P2H+** (Peng, Zhang, Lin, Qin, Zhang, 2020, PVLDB 13(6):812–825, doi `10.14778/3380750.3380753`) | ✅ sửa + **đổi key** → `peng2020p2hplus` |
| `grail2019` — "GRAIL: A Fast and Scalable Index for Reachability Queries", Ferragina, Bonifati & Curdin, 2019 | **GRAIL** (Yıldırım, Chaoji, Zaki, 2010, PVLDB 3(1–2):650–661, doi `10.14778/1920841.1920879`) | ✅ sửa + **đổi key** → `yildirim2010grail` |
| `dbl2020` — "Dynamic Bloom Labeling", Barati & Bressan, 2020 | **DBL: Efficient Reachability Queries on Dynamic Graphs** (Lyu, Li, He, Gong, 2021, DBSAA:761–777, doi `10.1007/978-3-030-73197-7_52`) | ✅ sửa + **đổi key** → `lyu2021dbl` |

> **Bài học:** ba mục này **không phải** lỗi gõ — chúng là **trích dẫn sai hoàn toàn**,
> được sinh ra bởi một tài liệu trung gian nào đó rồi lan truyền tiếp. Đặc biệt
> `grail2019` gán sai cả **họ tác giả** (Ferragina/Bonifati thay vì Yıldırım/Chaoji/Zaki)
> và gán GRAIL cho **năm 2019** thay vì 2010.
>
> ⚠️ Tên "GRAIL" và "DBL" trong bản thảo hiện tại **không còn dùng để chỉ công trình sai nữa** —
> nhưng mọi câu trích dẫn trong `07_PUBLICATION/` và `NOVELTY_REPORT.md` cần được
> rà soát lại.

### 🆕 MỤC MỚI BỔ SUNG — hai chỉ mục 2-hop một phần then chốt

Khi đọc phần phân loại của CSUR, phát hiện hai công trình **trực tiếp cạnh tranh** với APEX
mà trước đây **hoàn toàn vắng mặt** trong thư viện tham khảo:

| Mục | Vì sao quan trọng |
|---|---|
| **O'Reach** (Hanauer, Schulz, Trummer, 2022, doi `10.1145/3556540`) | CSUR [46]: chi mục 2-hop **một phần** (có false positive, **không** có false negative). Đây là **đúng** loại cơ chế mà APEX phải tách khỏi. |
| **P2H+** (Peng et al., 2020) | CSUR [70]: chi mục 2-hop **đầy đủ** cho alternation-based queries. Cần đối chiếu với mô hình nhãn của APEX. |

Cùng với **DBL** (chi mục 2-hop một phần, hỗn hợp, trên đồ thị tổng quát, **chỉ hỗ trợ chèn**)
và **Seufert et al. 2012** (đánh đổi space/coverage), bốn công trình này tạo thành **bức tranh
đối chiếu** mà tuyên bố tính mới của APEX buộc phải đối mặt.

### 🔴🔴🔴 KẾT LUẬN LỚN — KHÔNG CÒN MỤC BỊA NÀO TRONG DANH MỤC

Hai mục cuối cùng bị gắn nhãn "nghi ngờ bịa" (`budgetsubmod2025`, `staticno2026`) hóa ra
**đều là công trình thật** — chúng chỉ thiếu **định danh** trong bib, và các lần tìm kiếm
trước đó đã **bỏ sót** chúng vì lý do rất đặc thù:

| Mục | Định danh thật | Tác giả | Vì sao tìm kiếm trước đó trượt |
|---|---|---|---|
| `budgetsubmod2025` | **arXiv:2507.12875** | **Chenghao Wang** | Chỉ có preprint, **chưa công bố** → không có trên Crossref/OpenAlex. Tên có ký tự `$k$` nên cụm từ khóa đơn giản không khớp. |
| `staticno2026` | **arXiv:2610.39504** | **Artur Zięba-Kozarzewski** | Cùng lý do: preprint 29/10/2026, chưa có DOI. |

> **Bài học phương pháp (quan trọng):** khi tra cứu bằng **từ khóa tự nhiên**, rất dễ trượt
> khỏi công trình thật vì (a) tiêu đề có ký hiệu toán học, (b) công trình chưa lập chỉ mục.
> Phải **tra theo định danh** (`id_list` của arXiv) chứ không chỉ theo tên.
> Vì vậy `VERIFIED_PAPERS.md` vốn đã ghi đúng `arXiv:2610.39504` cho P-STATICNO — thông tin
> đúng đã **tồn tại trong workspace nhưng chưa được truyền sang `REFERENCES.bib`**.

### 📊 Trạng thái cuối cùng của `REFERENCES.bib` — 2026-12-04

| Chỉ số | Giá trị |
|---|---|
| Tổng số mục | **47** |
| `verified-fulltext` (đã đọc toàn văn) | 20 |
| `verified-metadata` (metadata từ API chính thức) | 23 |
| `metadata-verified` (chỉ metadata/abstract) | 4 |
| **`UNVERIFIED` (nghi ngờ bịa)** | **0** ✅ |
| Tác giả placeholder | **0** ✅ |
| DOI/arXiv ID giả hoặc trỏ nhầm | **0** ✅ |
| Công trình không tồn tại | **0** ✅ |

**Hai lớp kiểm chứng đều PASS:**
* `_tools/check_bib_structure.py` → `KET QUA: TAT CA PASS` (offline)
* `_tools/validate_identifiers.py` → `KHONG PHAI HIEN VAN DE NAO: tat ca DOI va arXiv ID
  ton tai, va tat ca tieu de deu khop.` (gọi mạng)

### 🔧 Tài liệu khác đã được sửa theo

`01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` cũng chứa nhiều mục sai, đã sửa:

| Mục | Lỗi đã sửa |
|---|---|
| P-CSUR | Tác giả "Renjie Zhang, Francesco Bonifati, Meral Özsu" → **Chao Zhang, Angela Bonifati, M. Tamer Özsu** |
| P-DLCR | Tác giả "Alessio Comin, Otfried Cheong" (2019) → **Xin Chen, You Peng, Sibo Wang, Jeffrey Xu Yu** (2022). Trang `1946–1958` → **`1645–1657`** (theo Crossref). Tác giả "Peng, You Xian" → **"Peng, You"** |
| P-LANDMARK | Tác giả "Meelis Valkema" và DOI `10.1145/3093983.3094043` (**không tồn tại**) → **Valstar, Fletcher, Yoshida**, DOI `10.1145/3035918.3035955` |
| P-P2H | "Distance-Adaptive Sketching…" (không tồn tại) → **P2H+**, Peng et al. 2020 |
| P-GRAIL | "Graph reachability with two-hop labels" (không tồn tại) → **GRAIL**, Yıldırım et al. 2010 |
| P-DBL | "Dynamic Bloom Labeling" (không tồn tại) → **DBL**, Lyu et al. 2021 |
| — | **Bổ sung mục mới P-OREACH** (Hanauer et al. 2022) |

### 🔍 KIỂM CHỨNG TOÀN DỰ ÁN — công cụ `_tools/validate_project_identifiers.py`

Bước trên chỉ kiểm tra `REFERENCES.bib`. Nhưng **nguy hiểm nhất** không phải mục trong `.bib` —
mà là **những trích dẫn sai rải rác trong 30+ tài liệu khác** (bản thảo, ma trận tài liệu tham khảo,
kế hoạch thí nghiệm, tuyên bố tính mới, kế hoạch học tập).

Công cụ mới quét **toàn bộ** file `.md` / `.bib` / `.csv` (trừ `_tools/papers/` — bản lưu nguyên bản),
trích mọi DOI và mã arXiv, rồi kiểm chứng từng cái:

```
Tong: 67 | OK: 62 | Ghi chu sua loi: 5 | Van de thu su: 0
```

**5 định danh "ghi chú sửa lỗi"** là các định danh giả *đã bị loại bỏ* nhưng vẫn được nhắc
trong tài liệu để giải thích lịch sử phát hiện. Công cụ tự phân biệt "đang dùng như trích dẫn
sống" với "chỉ nằm trong ghi chú sửa lỗi" — và báo `Van de thu su: 0`.

**Từ 26 vấn đề (lần quét đầu) → 0 vấn đề thật.**

### 🔧 Những gì đã sửa trong đợt này (ngoài `.bib`)

| Tệp | Lỗi đã sửa |
|---|---|
| `01_LITERATURE_REVIEW/LITERATURE_MATRIX.csv` | **27/28 dòng** có metadata sai (tác giả `"Various"`, tiêu đề bịa, DOI không tồn tại) → viết lại từ `.bib` đã xác minh. Thêm dòng **P-OREACH**. |
| `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` | 6 mục sai (P-CSUR, P-DLCR, P-LANDMARK, P-P2H, P-GRAIL, P-DBL) + bổ sung P-OREACH |
| `INDEPENDENT_RESEARCH_AUDIT/07_NOVELTY_AND_LITERATURE_AUDIT.md` | Bảng A1–A6 sai; **và mục §0.3 tự mâu thuẫn** — khẳng định *"No DOI was invented"* bằng chính một DOI không tồn tại → đã ghi đè bằng sự thật đã kiểm chứng |
| `04_MATHEMATICAL_MODEL/THEOREM_CANDIDATES.md` | Bảng L1–L10: nguồn sai + **L2 mô tả sai ý nghĩa** (P2H+ *có* ràng buộc nhãn, không phải "không") |
| `05_ALGORITHM/BASELINE_ALGORITHMS.md` | B4/B5/B6: tác giả, tiêu đề, trang, DOI sai |
| `08_LEARNING_ROADMAP/LEARNING_RESOURCES.md` | Dòng 3 và 14: DOI không tồn tại |
| `04_MATHEMATICAL_MODEL/PROBLEM_FORMULATION.md`, `COUNTEREXAMPLES.md`, `01_LITERATURE_REVIEW/DEEP_PAPER_ANALYSIS.md`, `07_PUBLICATION/NOVELTY_STATEMENT.md`, `06_EXPERIMENTS/BASELINE_PLAN.md`, `INDEPENDENT_RESEARCH_AUDIT/01_TECHNICAL_AUDIT.md` | Quy chiếu DLCR sai tác giả (Comin → Chen, Peng, Wang, Yu) |
| `RESEARCH_PROGRESS.md` | Ghi nhận toàn bộ phát hiện |

> **Bài học lớn nhất của đợt này:** lỗi trích dẫn không nằm ở một tệp — nó **nhân bản**.
> Một mục sai trong `.bib` sẽ được sao chép vào ma trận tài liệu tham khảo, vào kế hoạch thí nghiệm,
> vào tuyên bố tính mới. Vì vậy **quét phải bao phủ toàn dự án**, không chỉ tệp danh mục.

### 📌 Lưu ý về giới hạn kiểm chứng

`validate_identifiers.py` chỉ kiểm chứng **ĐỊNH DANH** (DOI/arXiv) và **tiêu đề**. Nó **KHÔNG**
chứng minh rằng nội dung trích dẫn trong bản thảo là đúng — điều đó cần đọc toàn văn và
đối chiếu thủ công (xem `05_XAC_MINH_NGUON_THAM_KHAO.md`).

Các mục **không có** DOI cũng **không** được validator kiểm tra — nhưng sau đợt sửa này,
**mọi mục đều có định danh đã kiểm chứng** (DOI hoặc arXiv), trừ các mục sách giáo khoa
không có DOI về bản chất (`graham1980graph`, `diestel2017graph`, `barvinok2021`,
`baier2008principles`, `cousot1963abstract`, `bloom1970space`) — với các mục này, tiêu đề và
tác giả đã được đối chiếu thủ công với bản in.

### Sửa lỗi quy trình trong `_tools/extract_paper_metadata.py`
Bộ trích xuất tự động trước đây tạo ra **mã arXiv giả** vì quét cả phần "Full text" của bài
khảo sát (nơi trích dán hàng loạt công trình khác):

* `CSUR2026_Reachability_Survey*.md` → trả về `2311.03542` **và** `1407.8373`.
  Đã kiểm chứng bằng arXiv API: `2311.03542` **đúng** là bài khảo sát (cùng tác giả),
  còn `1407.8373` là *"Optimal Hub Labeling is NP-complete"* (Weller) — bài khác.
* `Johnson_NNVerification_Allerton2025.md` → trả về `2109.00498` (mã của bài khác).
* Năm xuất bản lấy từ năm trích dẫn trong nội dung (ví dụ NeuroTaint ra `2023` thay vì `2026`).

Đã sửa: (1) chỉ quét **header 40 dòng** đầu tìm arXiv ID; (2) ưu tiên mẫu `Published:`;
(3) thêm bảng `OVERRIDE_META` ghi đè có chú thích lý do cho các mục không thể suy ra tự động;
(4) thêm bảng `OVERRIDES` cho **tác giả** đã xác minh thủ công.

### Bằng chứng

`_tools/extract_paper_metadata.py` (trích metadata từ kho) + `_tools/crosscheck_bib.py` +
`_tools/verify_remaining_refs.py` (mới — truy vấn 4 nguồn cho 5 mục còn placeholder).

| Bib key | Tiêu đề trong bib | Tiêu đề **thật** trong kho | Tác giả thật |
|---|---|---|---|
| `neurotaint2026` | NeuroTaint: Tracing Taint in LLM Agents via a Dynamic Context Provenance Graph | **Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents** | Yuandao Cai, Cheng Wen, … |
| `pace2026` | Provenance-Based Accountability for AI Agents | **PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents** | Fengpeng Li, … |
| `pcas2026` | PCAS: Policy-Constrained Agent Security via Declarative Reasoning | **Policy Compiler for Secure Agentic Systems** | (cần trích thêm) |
| `camel2025` | CaMeL: Designing and Auditing LLM Agents for Capability Minimization | **Defeating Prompt Injections by Design** | Edoardo Debenedetti, … |
| `actgov2026` | ActGov: Governance of Agent Behaviour under Evolving Policies | **ActGov: Governing LLM Agent Actions via Policy-Constrained Validation** | Kaiyuan Zhang, Yuke Peng, Ke Jiang, Yinqian Zhang |
| `vepa2026` | VEPA: Verifiable Policy-Enforced Agent Execution | **VEPA: Verified Evolving Formal Policy for Lifelong LLM Agent Guardrails** | Duy Nguyen, Lesly Miculicich, … |
| `progent2025` | Progent: Policy-Grounded Agent Runtime | **Progent: Programmable Privilege Control for LLM Agents** | Tianneng Shi, … |
| `agentarmor2025` | AgentArmor: Runtime Protection for Tool-Using Agents | **Securing Large Language Model Agents via Structured Graph Abstraction** | Peiran Wang, … |
| `agentguard2025` | AgentGuard: Guard Mechanisms for Agent Tool Calls | **AgentGuard: Runtime Verification of AI Agents** | Roham Koohestani |
| `veriguard2025` | VeriGuard: Verification and Guarding of Agent Actions | **VeriGuard: Enhancing LLM Agent Safety via Verified Code Generation** | Lesly Miculicich, … |
| `roma2025` | RoMA: Statistical Runtime Monitoring of Neural Networks | **Statistical Runtime Verification for LLMs via Robustness Estimation** | Natan Levy, Adiel Ashrov, Guy Katz |
| `chen2022dlcr` | Dynamic Labeling of Reachability in a DAG | **DLCR: Efficient Indexing for Label-Constrained Reachability Queries on Large Dynamic Graphs** | Chen, Peng, Wang, Yu |
| `designpatterns2025` | Design Patterns for Secure LLM Agents | **Design Patterns for Securing LLM Agents against Prompt Injections** | (cần trích thêm) |

### Mục **không** có trong kho (không thể đối chiếu tự động)

`ttp2025`, `budgetsubmod2025`, `staticno2026`, `valstar2017landmark`,
`ferragina2019grail`, `ferragina2020p2h`, `barati2020dbl`, `bloom1970space`.

> **Cập nhật sau khi xây lại:** `flare2021context` đã **không còn** nằm trong nhóm này — đã xác minh
> qua arXiv API là *"Indexing Context-Sensitive Reachability"* (Qingkai Shi, Yongchao Wang,
> Charles Zhang, arXiv 2109.01321); `ksubmod2025` cũng đã xác minh qua Crossref.
> Còn lại 8 mục: `ttp2025`, `budgetsubmod2025`, `staticno2026` là **nghi ngờ bịa** (đã truy vấn
> độc lập, không tìm thấy); `valstar2017landmark`, `ferragina2019grail`, `ferragina2020p2h`,
> `barati2020dbl`, `bloom1970space` là **tài liệu nền tảng** chưa có bản lưu để đối chiếu.
>
> **Lưu ý phân loại:** việc các tài liệu nền tảng không có bản lưu trong kho *AI-security* là
> hợp lý, không phải khiếm khuyết tự thân. Vấn đề thật là: chúng đang được trích dẫn **mà không
> có bản lưu để đối chiếu**, và `bloom1970space`/`staticno2026` có dấu hiệu là **mục bịa**.

---

## 4. Giai đoạn 4 — Kiểm tra tương đương toán học / nguy cơ trùng lặp

**Trạng thái:** 🟡 ĐÃ CHẠY TÌM KIẾM ĐỘC LẬP — đang phân tích

### Tình trạng truy cập các nguồn (đo thực tế, 2026-12-04)

| Nguồn | Trạng thái | Ghi chú |
|---|---|---|
| **OpenAlex** | ✔ **200 OK** | Rất lớn, không cần khóa API |
| **Crossref** | ✔ **200 OK** | DOI chuẩn, phân biệt HOA/thường |
| **arXiv** | ✔ **200 OK** | Preprint CS |
| **DBLP** | ✘ **202 + Anubis bot-protection** | Trả về trang "Making sure you're not a bot!" — **KHÔNG dùng được** |
| **Semantic Scholar** | ✘ **429** | Bị giới hạn tần suất từ IP này |
| **Google Scholar** | ✘ | Chặn bot |
| IEEE Xplore / SpringerLink / ScienceDirect / USENIX / VLDB / ACM DL | ✘ | Cần đăng nhập hoặc có bot-protection; **không truy cập được** |

> **Giới hạn được ghi nhận trung thực:** khảo sát tự động chỉ bao phủ **OpenAlex + Crossref + arXiv**.
> Phần "không tìm thấy công trình nào" trong báo cáo này phải được đọc với giới hạn này.

### Kết quả tìm kiếm

* 36 truy vấn × 3 nguồn → **514 công trình** duy nhất.
* Công cụ: `_tools/lit_search.py` → `_tools/lit_search_results.json`.

### Phát hiện quan trọng: 6 công trình có liên quan **trực tiếp** mà **không** có trong thư viện tham khảo

| # | Công trình | Tác giả | Năm | Mã | Vì sao quan trọng |
|---|---|---|---|---|---|
| 1 | **High-Performance Reachability Query Processing under Index Size Restrictions** | Seufert, Anand, Bedathur | 2012 | arXiv 1211.3375 | **Trực tiếp về đánh đổi kích thước chỉ mục / độ phủ** — trùng thẳng với tuyên bố R2 của dự án |
| 2 | **Approximate Evaluation of Label-Constrained Reachability Queries** | Dumbrava, Bonifati, Ruiz Diaz | 2018 | arXiv 1811.11561 | Label-constrained + **xấp xỉ** — gần cơ chế nhất với APEX |
| 3 | **A Reachability Index for Recursive Label-Concatenated Graph Queries** | Zhang, Bonifati, Kapp | 2022 | arXiv 2203.08606 | Nhãn **nối tiếp** (tập nhãn dùng đúng một lần) — khác LCR, nhưng phải đối chiếu |
| 4 | **Fast Answering Pattern-Constrained Reachability Queries with Two-Dimensional Reachability Index** | Yang, Yuan | 2025 | arXiv 2511.01025 | Pattern-constrained + chỉ mục 2 chiều |
| 5 | **Grammar-Constrained (CFL) Reachability: Subcubic Preprocessing, Indexing...** | Alpay, Sarioglu | 2026 | arXiv 2602.23401 | CFL-reachability — siêu lớp của ràng buộc nhãn |
| 6 | **BitPath — Label Order Constrained Reachability Queries over Large Graphs** | Atre, Chaoji, Zaki | 2012 | arXiv 1203.2886 | Ràng buộc **thứ tự nhãn** — biến thể khác của LCR |

> **Đây là phát hiện nghiêm trọng nhất về tính mới.** Công trình #1 (Seufert et al. 2012) nghiên
> cứu **đúng** bài toán đánh đổi space/coverage mà R2 của dự án tuyên bố là **chưa ai làm**.
> Nó **không** có trong `REFERENCES.bib`, **không** có trong `OVERLAP_MATRIX.csv`, và **không**
> được nhắc tới trong `NOVELTY_REPORT.md`. Đây là khoảng trống trong khảo sát tài liệu tham khảo.

### Phát hiện: `sea2025incremental` — tiêu đề sai, tác giả placeholder (DOI và venue ĐÚNG)

Đã xác minh bằng **trang LIPIcs/Dagstuhl chính thức** (`drops.dagstuhl.de`):

| Trường | Trong `REFERENCES.bib` | **Thực tế** |
|---|---|---|
| title | Incremental Reachability Index **for Append-Only Graphs** | **Incremental Reachability Index** |
| author | **Various authors** | **Laurent Bulteau, Pierre-Yves David, Florian Horn, Euxane Tran-Girard** |
| venue | SEA 2025, LIPIcs 372 | ✔ Đúng |
| doi | 10.4230/LIPIcs.SEA.2025.9 | ✔ **Đúng** (LIPIcs xác nhận) |

> **Kết luận điều chỉnh so với giả định ban đầu của tôi:** mục này **KHÔNG** bịa DOI hay
> venue — nó chỉ **bịa tiêu đề** (thêm cụm "for Append-Only Graphs") và **bỏ trống tác giả**.
> Đây là loại lỗi ít nghiêm trọng hơn `neurotaint2026`/`pace2026`/… nhưng vẫn **phải sửa**.

### Phát hiện: mã arXiv trong tệp lưu trữ **sai**

Tệp `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` trỏ tới **arXiv 1301.0977**.
Đã tra cứu trực tiếp qua API arXiv:

> **arXiv 1301.0977 = "DAGGER: A Scalable Index for Reachability Queries in Large Dynamic Graphs"**
> — Hilmi Yıldırım, Vineet Chaoji, Mohammed J. Zaki — **2013** (VLDB 2013)

Tức là tệp lưu trữ **gộp hai công trình khác nhau**: nội dung là SEA 2025 (Bulteau et al.),
nhưng mã arXiv lại là của DAGGER (2013). **Công trình DAGGER không có trong `REFERENCES.bib`
dưới tên riêng** — nó chỉ xuất hiện "tình cờ" qua mã arXiv bị gán nhầm.

> **Bài học quy trình:** nhãn "SEA 2025" trong tên tệp là **do con người đặt**, không phải do
> dữ liệu sinh ra. Việc dùng tên tệp làm nguồn danh tính là **một lỗi quy trình**, và nó
> đã tạo ra một mục tham khảo sai.

### Các công trình rủi ro cao — metadata đã xác minh qua OpenAlex

Tệp: `_tools/overlap_metadata.json`. Tất cả dưới đây là **metadata đã kiểm chứng**, tác giả
thật, venue thật, DOI thật.

| Công trình | Tác giả | Venue | Năm | DOI | Mức rủi ro |
|---|---|---|---|---|---|
| **DLQ: A System for LCR Queries on Dynamic Graphs** | Peng, Zhao, Zhang, Lin, Zhang | **CIKM** | 2021 | 10.1145/3459637.3481978 | **CAO** — động + LCR; dùng 2-hop labeling |
| **I/O Efficient LCR Queries in Large Graphs** | Yuan, Li, Chen, Lin, Zhao, Zhang | **PVLDB** | 2024 | 10.14778/3675034.3675049 | **CAO** — LCR gần đây, I/O hiệu quả |
| **Label Constrained Reachability on Time Dependent Graphs** | Wang, Chu, Yuan, Gu, Ji, Zhang | **ICDE** | 2024 | 10.1109/icde60146.2024.00251 | TB — có thêm ràng buộc thời gian |
| **Graph Indexing for LCR Queries** | Chen, Singh | **ACM TODS** | 2021 | 10.1145/3451159 | **CAO** — nén transitive closure thành interval |
| **Landmark Indexing for LCR** | Valstar, Fletcher, Yoshida | **SIGMOD** | 2017 | 10.1145/3035918.3035955 | TB — CSUR gọi là "partial without false positives" |
| **High-Performance Reachability under Index Size Restrictions** | Seufert, Anand, Bedathur, Weikum | (preprint / ICDE) | 2012 | arXiv 1211.3375 | **RẤT CAO** — đánh đổi space/coverage |
| **DLCR** | Chen, Peng, Wang, Yu | **PVLDB** | 2022 | 10.14778/3529337.3529348 | TB — chỉ mục đầy đủ cho LCR động |
| **Incremental Reachability Index** | Bulteau, David, Horn, Tran-Girard | **LIPIcs SEA 2025** | 2025 | 10.4230/lipics.sea.2025.9 | TB — append-only, không nhãn |
| **A Reachability Index for Recursive Label-Concatenated** | Zhang, Bonifati, Kapp, Haprian, Lozi | **ICDE** | 2023 | 10.1109/icde55515.2023.00013 | TB — nhãn nối tiếp (khác LCR) |
| **Subcubic certificates for CFL reachability** | Chistikov, Majumdar, Schepper | **PACMPL (POPL)** | 2022 | 10.1145/3498702 | TB — **chứng nhận cho phi-hợp lệ** |
| **DAGGER** | Yıldırım, Chaoji, Zaki | VLDB | 2013 | arXiv 1301.0977 | TB — chỉ mục động coi |
| **Hybrid Indexing for LCR on Temporal Property Graphs** | Chen, Yang, Yang | CCIS | 2025 | 10.1007/978-981-96-4506-0_11 | TB — LCR động lai |

### Điểm mấu chốt về DLQ (CIKM 2021)

Trích tóm tắt (đã đọc qua OpenAlex):
> *"Our Dynamic LCR Query (DLQ) system also supports dynamic updates with the 2-hop labeling
> method."*

**Đánh giá trùng lặp:**
* DLQ dùng **2-hop labeling** — đây là chỉ mục **đầy đủ**, không phải một phần.
* DLQ **không** hướng tới âm tính giả **có chứng nhận**; nó trả lời chính xác.
* **NHƯNG**: DLQ là **động + LCR** ⇒ nằm **đúng** trong giao của bài toán của dự án, và
  **không** có trong `REFERENCES.bib`.
* ⇒ Đây là **ứng viên mới** phải đưa vào ma trận trùng lặp và đối chiếu cơ chế.

### Điểm mấu chốt về Seufert et al. 2012 (rủi ro cao nhất)

Trích tóm tắt:
> *"We impose an explicit bound on the size of the index and flexibly assign approximate
> reachability ranges to nodes of the graph such that the number of index probes to answer a
> query is minimized. The resulting tunable index structure generates a better range labeling if
> the space budget is increased, thus providing a direct control over the trade off between index
> size and the query processing performance."*

**Đánh giá:**
* Đây là **đánh đổi space/coverage với ngân sách bộ nhớ tường minh** — gần như **đúng** cái
  mà **R2** của dự án tuyên bố là chưa ai làm.
* Khác biệt: Seufert dùng **interval labeling xấp xỉ** (approximate, có thể **âm tính giả**),
  còn APEX dùng **bão hòa tập đóng** (sound). Và Seufert là **reachability thuần**, **không**
  ràng buộc nhãn, **không** động.
* **Kết luận:** R2 **vẫn còn khả thi** nhưng **phải được đặt cạnh** công trình này, và tuyên bố
  phải nói rõ *"cho label-constrained động"* chứ không phải *"space/coverage trade-off"*
  nói chung.

---

## 5. Giai đoạn 5 — Kiểm tra và sửa lỗi APEX (bao gồm CE-10)

**Trạng thái:** 🟡 ĐÃ XÁC MINH CE-10 — CHƯA SỬA

### Kết quả kiểm tra độc lập

| Hạng mục | Kết quả |
|---|---|
| CE-10 (Stale Frontier Resume) | **XÁC NHẬN LÀ LỖI THẬT** — tái hiện bằng máy |
| CE-11 (V1 chỉ đúng sau giao dịch) | Xác nhận — vấn đề tuyên bố, không phải hành vi |
| CE-12 (đánh dấu stale dựa trên frontier cũ) | Xác nhận — lỗi hiệu năng, không phải lỗi đúng đắn |
| CE-1…CE-9 | Xác minh lại: 8/9 đã sửa đúng; CE-1 **chưa sửa trọn vẹn** (vì CE-10) |
| F-01…F-14 | Xác minh lại: đúng ở mức đặc tả; **F-09 (bibliography) mới được đo đạc chính xác** |

### Phát hiện trọng yếu về CE-10

Bằng chứng máy (`_tools/ce10_stale_frontier_resume.py`):

```
Frontier sau khi resume : ['x']      (t bị thiếu)
Sự thật (oracle BFS)    : t reachable = True
Thuật toán trả lời FALSE: True      ==> CHỨNG NHẬN FALSE SAI
```

**Biến thể phân định:** cùng đồ thị, cùng chính sách — *dựng lại từ đầu* thì **đúng**,
chỉ *resume* thì **sai**. Cơ chế gây lỗi được cô lập chính xác.

**Lỗ hổng chứng minh:** `04_FORMAL_SOUNDNESS_PROOF.md` Lemma 2 (~dòng 325) khẳng định
*"the worklist re-scans the newly affected region"* — **mã giả không có cơ chế này**.

| Hệ quả | Trạng thái trước | Trạng thái sau |
|---|---|---|
| Theorem S (đúng đắn toàn cục) | ĐÃ CHỨNG MINH | **CHƯA CHỨNG MINH** |
| Lemma 2 / V2′-a / V2′-b | PROVED | **CHƯA CHỨNG MINH** |
| Corollary S4, Proposition 6.3 | PROVED | **CHƯA CHỨNG MINH** |
| "Mỗi đỉnh vào F một lần mỗi epoch" | ĐÃ CHỨNG MINH | **SAI** |


---

## 6. Giai đoạn 6 — Đánh giá giữ/thu hẹp/đổi hướng

**Trạng thái:** ⬜ CHƯA BẮT ĐẦU

---

## 7. Giai đoạn 7 — Mô hình toán học và kế hoạch kiểm chứng

**Trạng thái:** ⬜ CHƯA BẮT ĐẦU

---

## 8. Giai đoạn 8 — Lộ trình 52 tuần và giáo trình nền

**Trạng thái:** ⬜ CHƯA BẮT ĐẦU

---

## 9. Giai đoạn 9 — Báo cáo tổng hợp và đồng bộ GitHub

**Trạng thái:** ⬜ CHƯA BẮT ĐẦU

---

## Nhật ký quyết định

| # | Ngày | Quyết định | Lý do |
|---|---|---|---|
| D-1 | 2026-12-04 | Không push kết quả nghiên cứu mới lên GitHub cho đến khi người dùng xác nhận public/private | Repo đang public, nghiên cứu chưa công bố — Mục XIV yêu cầu xin phép |
| D-2 | 2026-12-04 | **Viết lại `REFERENCES.bib` từ đầu** bằng `_tools/build_references.py` thay vì vá lẻ từng dòng | 21/34 mục có tác giả placeholder và 11/11 tiêu đề sai — vá lẻ không bảo đảm không còn sót |
| D-3 | 2026-12-04 | **Giữ lại** 3 mục nghi ngờ bịa (`budgetsubmod2025`, `staticno2026`, `ttp2025crosssession`) nhưng gắn nhãn `UNVERIFIED` + ghi rõ kết quả truy vấn | Xóa khỏi bib sẽ phá vỡ trích dẫn trong tài liệu cũ; ẩn giấu bằng cách xóa là vi phạm trung thực khoa học |
| D-4 | 2026-12-04 | Thêm bảng **ánh xạ key cũ → key mới** trong header `REFERENCES.bib` | Tài liệu trong `INDEPENDENT_RESEARCH_AUDIT/` vẫn trỏ key cũ; cần giữ khả năng tra ngược |
| D-5 | 2026-12-04 | Bổ sung `OVERRIDES` (tác giả) + `OVERRIDE_META` (arXiv/năm/tiêu đề) vào `extract_paper_metadata.py` | Bộ trích xuất tự động tạo ra **arXiv ID giả** khi quét phần "Full text" của bài khảo sát (CSUR → `1407.8373` là của bài khác) |
| D-6 | 2026-12-04 | Viết `_tools/validate_identifiers.py` — kiểm chứng tự động mọi DOI/arXiv ID qua doi.org + Crossref + arXiv API, kèm so khớp tiêu đề | Phát hiện **9 định danh giả** mà kiểm tra thủ công bằng mắt không thể phát hiện hết. Sau khi sửa: **0 vấn đề** |
| D-7 | 2026-12-04 | `ttp2025crosssession` **không phải** mục bịa — DOI Zenodo là thật, nhưng bib ghi sai tiêu đề/tác giả | doi.org trả về "Transitive Taint Propagation for Shared Agent State", tác giả Andre Byrd. Kết luận "nghi ngờ bịa" trước đó là **sai** — phải sửa lại, không xóa |
| D-8 | 2026-12-04 | `chen2022dlcr` **loại bỏ** mã arXiv; `cousot1963abstract` **loại bỏ** DOI | arXiv `2109.02833` trỏ tới bài "Photonic toroidal vortex"; DOI `10.1145/432833.432846` không tồn tại. Cả hai mục vẫn giữ nguyên với DOI chuẩn (DLCR) hoặc không DOI (POPL 1977) |
| D-9 | 2026-12-04 | **Thay thế 3 mục bịa** (`p2h2020`, `grail2019`, `dbl2020`) bằng bản xác minh, kèm **đổi key** | Tra cứu danh mục tham khảo gốc của CSUR chỉ ra 3 mục này **không tồn tại** cả tên/tác giả/năm. Giữ nguyên key cũ sẽ khiến tài liệu cũ trỏ nhầm sang một công trình khác |
| D-10 | 2026-12-04 | Thêm `mucDoTruyCap` vào **mọi mục** + phụ lục tóm tắt cuối file | Trước đó trường `access` chỉ tồn tại trong builder, **không được ghi ra `.bib`** — người đọc không phân biệt được mục đã xác minh với mục chưa |
| D-11 | 2026-12-04 | Thêm `_tools/check_bib_structure.py` — kiểm tra cấu trúc không cần mạng | Tách bạch "lỗi cấu trúc" (nhanh, offline) với "lỗi nội dung" (cần gọi API) |
| D-12 | 2026-12-04 | **Gỡ nhãn `UNVERIFIED` cho `budgetsubmod2025` và `staticno2026`** — cả hai đều là công trình thật, chỉ thiếu định danh | Tra cứu theo **định danh** (arXiv `id_list`) thay vì theo từ khóa tự nhiên tìm ra cả hai. Cả hai đều là preprint chưa lập chỉ mục nên không xuất hiện trên Crossref/OpenAlex. → Danh mục hiện có **0 mục `UNVERIFIED`** |
| D-13 | 2026-12-04 | Sửa 6 mục sai trong `01_LITERATURE_REVIEW/VERIFIED_PAPERS.md` | P-CSUR (tác giả), P-DLCR (tác giả), P-LANDMARK (tác giả + DOI không tồn tại), P-P2H, P-GRAIL, P-DBL; bổ sung P-OREACH. Tài liệu này chứa metadata sai tương tự `.bib` → cần kiểm tra cùng tiêu chuẩn |
| D-14 | 2026-12-04 | Viết `_tools/validate_project_identifiers.py` — kiểm chứng **mọi** định danh trong toàn dự án, không chỉ `.bib` | Lỗi trích dẫn **nhân bản** sang ma trận tài liệu tham khảo, kế hoạch thí nghiệm, tuyên bố tính mới. Quét chỉ `.bib` không đủ. Kết quả: 67 định danh, **0 vấn đề thật** |
| D-15 | 2026-12-04 | Viết `_tools/fix_literature_matrix.py` — viết lại 27/28 dòng của `LITERATURE_MATRIX.csv` từ `.bib` đã xác minh, giữ nguyên các cột phân tích | Ma trận tài liệu tham khảo là **xương sống** của so sánh tính mới; nó có tác giả `"Various"` và DOI không tồn tại. Cột phân tích là công sức của người viết → không được đụng vào |
| D-16 | 2026-12-04 | Ghi đè mục §0.3 của `07_NOVELTY_AND_LITERATURE_AUDIT.md` — bản gốc **tự mâu thuẫn** | Bản gốc khẳng định *"No DOI was invented"* và dẫn chứng bằng chính DOI `10.1007/978-3-030-39357-3_29` **không tồn tại**. Ghi "chuyên nghiệp" mà không kiểm chứng là tệ hơn thừa nhận sai |
| D-17 | 2026-12-04 | **Sửa quy chiếu DLCR toàn dự án** — "Comin & Cheong" / "Comin & Petri" → "Chen, Peng, Wang, Yu" | Trong bản gốc, DLCR bị quy cho **hai công trình không liên quan** (một bài ICALP 2019 về *Dynamic Labeling of Reachability in a DAG*, và một bài ICALP 2019 khác). Bản ghi Crossref cho DOI `10.14778/3529337.3529348`: tác giả **Xin Chen, You Peng, Sibo Wang, Jeffrey Xu Yu**, *Proceedings of the VLDB Endowment* 15(8), 2022, trang **1645–1657**. Cả hai tên "Comin" và "Cheong"/"Petri" **không xuất hiện** trong bản ghi. Sửa bằng `_tools/fix_dlcr_attribution.py` (7 tệp, 14 vị trí) |
| D-18 | 2026-12-04 | Sửa trang DLCR `1946–1958` → **`1645–1657`**; tác giả "Peng, You Xian" → **"Peng, You"** | Crossref là nguồn chuẩn cho số trang. Sai lệch 300 trang là lỗi tra cứu, không phải sai số thứ tự |
| D-19 | 2026-12-04 | Viết `_tools/check_diff_integrity.py` + `_tools/fix_line_endings.py` | Phát hiện **ký tự kết dòng hỏng** (`\r\r\n` thay vì `\r\n`) trong 5 tệp do một lần chạy script inline qua heredoc trước đó. Nội dung vẫn đúng nhưng công cụ so khớp văn bản sẽ báo "số dòng tăng gấp đôi". Sửa xong: **0 lone CR** trong toàn dự án |
| D-20 | 2026-12-04 | Xóa 2 DOI giả còn sót trong **trích dẫn sống** của `LEARNING_RESOURCES.md` | `10.1145/3093983.3094043` (landmark) và `10.1007/978-3-030-39357-3_29` (P2H+) đã được ghi chú là sai ở nơi khác, nhưng vẫn nằm trong bảng "tài nguyên học tập" như trích dẫn thật. → Đã thay bằng DOI thật. Kiểm chứng lại: **67/67 định danh hợp lệ**; 5 DOI giả chỉ còn trong ghi chú sửa lỗi (đúng thiết kế) |
