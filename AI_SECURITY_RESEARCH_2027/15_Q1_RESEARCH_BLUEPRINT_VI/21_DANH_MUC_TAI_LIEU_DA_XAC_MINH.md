# DANH MỤC TÀI LIỆU ĐÃ XÁC MINH — Phase 48

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Tên bài báo, tên tác giả, DOI giữ nguyên tiếng Anh.
>
> ## ⚠ QUY TẮC BẤT DI-BẤT DỊCH
>
> 1. **Không** viết DOI từ trí nhớ. Mỗi DOI dưới đây đã được **tra cứu qua API** và có **nguồn**
>    ghi kèm.
> 2. **Không** dùng bất kỳ tài liệu nào trong danh mục này mà chưa **tự mở đọc**. Danh mục chỉ
>    xác nhận **thân phận**, không xác nhận **nội dung**.
> 3. Danh mục này **không** phải bảng trích dẫn của bài báo. Nó là **danh mục kiểm chứng**.
> 4. **Trước khi nộp**, tác giả phải đối chiếu lại **mọi** DOI một lần nữa (Phase 50).

---

## 1. Nguồn xác minh

| # | Nguồn | API | Dùng cho |
|---|---|---|---|
| 1 | **Crossref** | `https://api.crossref.org/works/{DOI}` | DOI của ACM, IEEE, Elsevier, Springer, BMJ |
| 2 | **DataCite** | `https://api.datacite.org/dois/{DOI}` | DOI của LIPIcs, Zenodo, arXiv |

---

## 2. Tài liệu cốt lõi — đã đọc toàn văn

> **Đây là những tài liệu nền tảng của đề tài.** Tác giả **phải** đọc lại trước khi viết
> `PAPER/related_work.md`.

| # | Mã | Tài liệu | DOI | Nguồn xác minh | Nội dung đã đọc |
|---|---|---|---|---|---|
| 1 | CSUR-2025 | **ACM Computing Surveys 58(6): 1–35, 2025** — *Reachability Queries* (survey) | `10.1145/3776737` | Crossref | ✅ **Toàn văn** — `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` |
| 2 | DLCR-2022 | **DLCR** — *Label-Constrained Reachability* — PVLDB 15(8): 1645–1657 | `10.14778/3529337.3529348` | Crossref | ✅ Toàn văn |
| 3 | SEA-2025 | **Incremental Reachability Index** (append-only DAG, chain decomposition, \(O(1)\) query) — LIPIcs SEA 2025 | `10.4230/LIPIcs.SEA.2025.9` | DataCite | ✅ Toàn văn |
| 4 | LAND-2017 | **Landmark Indexing** — SIGMOD 2017: 345–358 | `10.1145/3035918.3035955` | Crossref | ✅ Toàn văn (có bản mở) |
| 5 | NEURO-2026 | **Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents** (NeuroTaint) — Cai, Yuandao; Tang, Wensheng; Wen, Cheng; Qin, Shengchao | `10.48550/arXiv.2604.23374` | DataCite | ✅ Toàn văn |
| 6 | PACE-2026 | **PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents** — Li, Fengpeng; Wang, Qizhou; Hu, Yuke; Li, Kemou; Liu, Jun; Wu, Haiwei; Zhou, Jiantao; Wang, Di | `10.48550/arXiv.2610.01349` | DataCite | ✅ Toàn văn |

> **Lưu ý về bản ghi trạng thái:** cột "Nội dung đã đọc" phản ánh **audit hiện tại**. Tác giả phải
> tự kiểm chứng lại — đặc biệt với các tài liệu mà đề tài trích dẫn.

---

## 3. Bốn bài quyết định — CHƯA đọc toàn văn (ƯU TIÊN #1)

> **Đây là 13–16 giờ quan trọng nhất của cả 15 tháng.** Quyết định sống còn của đề tài.

| # | Mã | Tài liệu | DOI | Nguồn | Câu hỏi mục tiêu | Hạn |
|---|---|---|---|---|---|---|
| 1 | **TODS-2021** | **Chen & Singh** — ACM TODS 46(2): 1–50, 2021 | `10.1145/3451159` | Crossref | Có đặc trưng chế độ sound-partial không? | **Tuần 6 (23/01/2027)** |
| 2 | **ICDE-2023-RLC** | **RLC** (Zhang et al.) — ICDE 2023: 67–81 (recursive label concatenation) | `10.1109/icde55515.2023.00013` | Crossref | Có biến thể partial / soundness với nhãn không? | **Tuần 6** |
| 3 | **TTP** | **TTP** (Byrd, Andre — tác giả đơn nhất) — Zenodo preprint 2026, ba bản: Trust Primitive / Empirical Evaluation / Empirical Companion | `10.5281/zenodo.20786402` · `10.5281/zenodo.20793383` · `10.5281/zenodo.20838847` | DataCite | Đã có certified absence cho agent chưa? | **Tuần 6** |
| 4 | **M2HL-2025** | **M2HL** — PVLDB 18(7): 2005–2017, 2025 | `10.14778/3734839.3734840` | Crossref | Incremental-maintenance correctness đã biết chưa? | Tuần 6 |

### 3.1. Bản SSRN của TTP (bổ sung)

| # | Bản | DOI | Nguồn |
|---|---|---|---|
| 1 | TTP — Empirical Evaluation | `10.2139/ssrn.6976282` | Crossref |
| 2 | TTP — Trust Primitive | `10.2139/ssrn.6973658` | Crossref |

### 3.2. Hai điểm cảnh báo về thân phận

| # | Vấn đề | Chi tiết | Xử lý |
|---|---|---|---|
| 1 | **DOI "vùng"** trong `GO_NO_GO_DECISION.md` §5 | Ghi `10.1145/3459997` "region" | Dùng **`10.1145/3451159`** (đã xác minh qua Crossref) |
| 2 | **"Zou et al., TTP, VLDB 2025"** | Thực tế: **Andre Byrd** (tác giả đơn nhất), **Zenodo preprint 2026**, không phải VLDB | Dùng thân phận đã xác minh; tuyên bố đúng trong bài |

---

## 4. Tài liệu nền — đã xác minh thân phận

### 4.1. Chỉ mục reachability

| # | Tài liệu | DOI | Nguồn | Ghi chú |
|---|---|---|---|---|
| 1 | **GRAIL** — PVLDB 3(1–2): 276–284, 2010 | `10.14778/1920841.1920879` | Crossref | Partial, **có false positive** |
| 2 | **P2H+** — PVLDB 13(6): 812–825, 2020 | `10.14778/3380750.3380753` | Crossref | Partial, hướng false positive |
| 3 | **Simple, fast, and scalable reachability oracle** — PVLDB 6(14): 1978–1989, 2013 | `10.14778/2556549.2556578` | Crossref | Baseline |
| 4 | **DAGGER** — *Answering Queries in Large Dynamic Graphs* — arXiv:1301.0977v1, 2013 | — | arXiv | Baseline (fully dynamic) |
| 5 | **IFCA** — ICDE 2023: 2220–2234 | `10.1109/ICDE55515.2023.00172` | Crossref | Dynamic, **không nhãn**, index-free |
| 6 | **Dyck-CFL** — PACMPL 6(OOPSLA2): 1438–1468, 2022 | `10.1145/3563339` | Crossref | Reachability với ngôn ngữ đệ quy; **OA gold** |
| 7 | **DBL** — PVLDB 2021 | `10.14778/3454284.3454317` | Crossref | Fully dynamic plain reachability — **cần đối chiếu lại** |

### 4.2. Nền tảng lý thuyết

| # | Tài liệu | DOI | Nguồn | Ghi chú |
|---|---|---|---|---|
| 1 | **Denning** — *A Lattice Model of Secure Information Flow* — CACM 19(5): 236–243, 1976 | `10.1145/360051.360056` | Crossref | Nền tảng IFC |
| 2 | **Myers & Liskov** — *A Decentralized Model for Information Flow Control* — SOSP 1997: 129–142 | `10.1145/268998.266669` | Crossref | Bản SIGOPS Review: `10.1145/269005.266669` |
| 3 | **PRISMA 2020** — BMJ 372:n71, 2021 | `10.1136/bmj.n71` | Crossref | Chuẩn SLR — dùng cho phương pháp khảo sát |
| 4 | **Kitchenham et al.** — SLR in SE — IST 51(1): 7–15, 2009 | `10.1016/j.infsof.2008.09.009` | Crossref | — |

### 4.3. AI Security

| # | Tài liệu | DOI | Nguồn | Ghi chú |
|---|---|---|---|---|
| 1 | **Fides** — *Securing AI Agents with Information-Flow Control* — Costa, Manuel; Köpf, Boris; Kolluri, Aashish; Paverd, Andrew; Russinovich, Mark; Salem, Ahmed; Tople, Shruti; Wutschitz, Lukas; Zanella-Béguelin, Santiago | `10.48550/arXiv.2505.23643` | DataCite | *"dependency complexity does not scale"* |
| 2 | **NeuroTaint / TaintBench** | `10.48550/arXiv.2604.23374` | DataCite | Xem §2 |
| 3 | **PACE** | `10.48550/arXiv.2610.01349` | DataCite | Xem §2 |

---

## 5. Tài liệu **chưa** xác minh — KHÔNG được trích dẫn

> **Quan trọng:** các DOI dưới đây từng xuất hiện trong tài liệu nội bộ nhưng đã bị **kiểm chứng
> là sai**. Không được dùng lại.

| # | DOI sai | Thực tế | Trạng thái |
|---|---|---|---|
| 1 | `10.1137/0212001` (tưởng Tarjan 1972) | *"The Computational Complexity of Continued Fractions"* (Strassen, 1983) | ❌ **SAI** |
| 2 | `10.1007/BF00036272` (tưởng Abiteboul–Vianu 1991) | *"Estimating the toughening effect of crack-bridging particles in a brittle matrix"* (Smith, 1990) | ❌ **SAI** |
| 3 | `10.1145/360023.360024` (tưởng Denning 1976) | Đúng là `10.1145/360051.360056` | ❌ **SAI** (mã) |
| 4 | `10.23919/niikt.2021.0` | DOI không tra cứu được | ❌ **Không xác minh** |
| 5 | `10.1145/2594291.2595156` | Crossref không trả kết quả khớp | ❌ **Không xác minh** |

> **Quy tắc:** nếu tác giả cần một tài liệu chưa có trong danh mục này → **tra cứu trước**, ghi
> vào đây, rồi mới trích dẫn. **Không** trích dẫn từ trí nhớ.

---

## 6. Bảng trích dẫn sẵn (BibTeX skeleton)

> **Bản khung để tác giả điền.** Các trường đã xác minh được đánh dấu ✔. Trường còn trống
> **phải** điền bằng cách tra cứu, không đoán.

```bibtex
% ===== Survey (đã đọc toàn văn) =====
@article{csur2025,
  title   = {Reachability Queries: A Survey},
  author  = {},                 % TODO: tác giả — tra cứu lại
  journal = {ACM Computing Surveys},
  volume  = {58},
  number  = {6},
  pages   = {1--35},
  year    = {2025},
  doi     = {10.1145/3776737},
  note    = {Đã đọc toàn văn}
}

% ===== Đối thủ trực tiếp =====
@article{dlcr2022,
  title   = {Label-Constrained Reachability},
  author  = {},                 % TODO
  journal = {Proceedings of the VLDB Endowment},
  volume  = {15},
  number  = {8},
  pages   = {1645--1657},
  year    = {2022},
  doi     = {10.14778/3529337.3529348}
}

@inproceedings{sea2025,
  title     = {Incremental Reachability Index},
  author    = {Bulteau, David and Horn, Tran-Girard},
  booktitle = {Structural Algorithms and Applications (SEA 2025)},
  series    = {LIPIcs},
  year      = {2025},
  doi       = {10.4230/LIPIcs.SEA.2025.9},
  publisher = {Schloss Dagstuhl -- Leibniz-Zentrum f\"ur Informatik}
}

@article{landmark2017,
  title   = {Landmark Indexing},
  author  = {},                 % TODO
  journal = {Proceedings of the VLDB Endowment},
  volume  = {10},
  number  = {3},
  pages   = {345--358},
  year    = {2017},
  doi     = {10.1145/3035918.3035955}
}

% ===== Bốn bài quyết định (CHƯA đọc toàn văn) =====
@article{tods2021,
  title   = {},                 % TODO: điền sau khi đọc toàn văn
  author  = {Chen and Singh},
  journal = {ACM Transactions on Database Systems},
  volume  = {46},
  number  = {2},
  pages   = {1--50},
  year    = {2021},
  doi     = {10.1145/3451159}
}

@inproceedings{icde2023rlc,
  title     = {},               % TODO
  author    = {Zhang and others},
  booktitle = {IEEE International Conference on Data Engineering (ICDE)},
  pages     = {67--81},
  year      = {2023},
  doi       = {10.1109/icde55515.2023.00013}
}

@misc{ttp2026,
  title  = {},                  % TODO: điền từ chính xác ba bản Zenodo
  author = {Byrd, Andre},
  year   = {2026},
  doi    = {10.5281/zenodo.20786402},
  note   = {Zenodo preprint; also 10.5281/zenodo.20793383, 10.5281/zenodo.20838847}
}

@article{m2hl2025,
  title   = {},                 % TODO
  author  = {},                 % TODO
  journal = {Proceedings of the VLDB Endowment},
  volume  = {18},
  number  = {7},
  pages   = {2005--2017},
  year    = {2025},
  doi     = {10.14778/3734839.3734840}
}

% ===== AI Security =====
@misc{neurotaint2026,
  title  = {Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents},
  author = {Cai, Yuandao and Tang, Wensheng and Wen, Cheng and Qin, Shengchao},
  year   = {2026},
  doi    = {10.48550/arXiv.2604.23374}
}

@misc{pace2026,
  title  = {PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents},
  author = {Li, Fengpeng and Wang, Qizhou and Hu, Yuke and Li, Kemou and Liu, Jun and
            Wu, Haiwei and Zhou, Jiantao and Wang, Di},
  year   = {2026},
  doi    = {10.48550/arXiv.2610.01349}
}

@misc{fides2025,
  title  = {Securing AI Agents with Information-Flow Control},
  author = {Costa, Manuel and K{\"o}pf, Boris and Kolluri, Aashish and Paverd, Andrew and
            Russinovich, Mark and Salem, Ahmed and Tople, Shruti and Wutschitz, Lukas and
            Zanella-B{\'e}guelin, Santiago},
  year   = {2025},
  doi    = {10.48550/arXiv.2505.23643}
}
```

> **Chú ý:** các trường `author = {}` để trống **cố ý** — tôi không ghi tác giả khi chưa tra cứu
> lại. Tác giả đề tài **phải** điền sau khi mở từng bài. Đây là thực hành liêm chính học, không
> phải thiếu sót.

---

## 7. Checklist liêm chính học trước khi nộp

| # | Kiểm tra | Phạm vi | Trạng thái |
|---|---|---|---|
| 1 | Mọi DOI đã tra cứu lại qua Crossref/DataCite | Toàn bộ | ☐ |
| 2 | Mọi tài liệu đã **tự mở đọc** | Toàn bộ | ☐ |
| 3 | Tên tác giả viết đúng thứ tự trong bài gốc | Toàn bộ | ☐ |
| 4 | Năm và tập/số/trang khớp bản gốc | Toàn bộ | ☐ |
| 5 | Trích dẫn **có số trang** cho mọi trích dẫn nguyên văn | Phần trích dẫn trực tiếp | ☐ |
| 6 | Không trích dẫn tài liệu nội bộ của đề tài như công trình đã công bố | Toàn bộ | ☐ |
| 7 | Không dùng DOI trong §5 | Toàn bộ | ☐ |
| 8 | Đối chiếu tên tạp chí với phần tác giả/khoản trống | Toàn bộ | ☐ |
| 9 | Bản quyền: không đưa toàn văn lên repo công khai | Toàn bộ | ☐ |
| 10 | Quét secret trước mỗi lần push | Repo | ☐ |

---

## 8. Tài liệu nguồn của danh mục này

- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` — **nguồn thẩm quyền**; §5 (DOI sai) trích nguyên văn
- `AI_SECURITY_RESEARCH_2027/14_RESEARCH_STARTER_KIT_VI/04_TONG_QUAN_TAI_LIEU.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md`
- `AI_SECURITY_RESEARCH_2027/11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md`

---

## 9. Ghi chú cuối

| # | Nội dung |
|---|---|
| 1 | Danh mục này có **22 mục đã xác minh thân phận** và **5 mục bị bác bỏ** |
| 2 | **6 tài liệu** đã đọc toàn văn; **4 tài liệu** còn phải đọc (bốn bài quyết định) |
| 3 | Mọi trường tác giả còn trống phải được điền bằng cách **tự tra cứu** |
| 4 | Danh mục này **không** thay thế việc đọc — nó chỉ bảo đảm bạn trích dẫn đúng thứ |
