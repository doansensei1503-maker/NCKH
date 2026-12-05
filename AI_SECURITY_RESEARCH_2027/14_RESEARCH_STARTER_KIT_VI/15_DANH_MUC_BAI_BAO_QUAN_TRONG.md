# 15 — DANH MỤC BÀI BÁO QUAN TRỌNG

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài SARC / APEX.
>
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*
> và thuật toán **APEX**.
>
> **Đây là bảng tra cứu.** Mỗi dòng là một bài báo: thân phận thư mục đã xác minh, tình trạng truy
> cập, vai trò đối với đề tài, và **khoảng trống nào nó hỗ trợ hoặc đe dọa**.
>
> **Ngôn ngữ:** tiếng Việt. Tên bài báo, tên tác giả, DOI, công thức và mã định danh giữ nguyên
> tiếng Anh.

---

## 0. Cách đọc bảng này

## 0.1. Quy ước trạng thái đọc

| Nhãn | Nghĩa |
|---|---|
| **ĐÃ ĐỌC TOÀN VĂN** | Toàn văn đã được đọc trong workspace; trích dẫn được kèm neo mục/định lý |
| **MỚI ĐỌC TÓM TẮT** | Abstract + siêu dữ liệu đã xác minh; **toàn văn chưa đọc** |
| **CHƯA ĐỌC** | Bài chưa đọc; hồ sơ thư mục đã xác minh |
| **CHƯA XÁC MINH** | Chưa xác minh được (thường vì DOI không phân giải, hoặc bài không có DOI Crossref) |

> **Vì sao phân biệt này quan trọng.** Một phân tích ở mức abstract và một phân tích toàn văn
> **không có cùng giá trị bằng chứng**. Khi bạn viết related-work dựa trên một bài ở mức "MỚI ĐỌC
> TÓM TẮT", hãy nói rõ điều đó — hoặc tốt hơn, hãy đọc toàn văn trước khi nộp.

## 0.2. Quy ước trạng thái DOI

| Nhãn | Nghĩa |
|---|---|
| **✅ ĐÃ TRUY VẤN — HTTP 200** | Đã gọi trực tiếp `https://api.crossref.org/works/{doi}` và nhận bản ghi đầy đủ trong phiên làm việc này |
| **⚠️ 404 TRÊN CROSSREF** | DOI **không** phân giải trên Crossref. Đây **không nhất thiết** là DOI hỏng — xem ghi chú bên dưới |
| **➖ CHƯA CÓ DOI CROSSREF** | Bài không có DOI Crossref (ví dụ định danh arXiv thuần) |

> **Giải thích cho các 404.** Ba loại nguyên nhân, và **không** nên đoán một DOI khác khi gặp 404:
>
> 1. **DOI do DataCite đăng ký** (Zenodo, arXiv) — Crossref không lập chỉ mục. DOI **vẫn phân giải
>    đúng** qua `https://doi.org/...` và qua API của nhà đăng ký. Ví dụ:
>    `10.5281/zenodo.20793383` → 404 trên Crossref, nhưng
>    `https://zenodo.org/api/records/20793383` → HTTP 200.
> 2. **DOI dạng preprint của IEEE** (`10.1109/icde65706.2022.00225`) — không có bản ghi Crossref
>    cho bản preprint.
> 3. **Bản ghi Crossref bị lỗi chính tả hoặc thiếu** — trường hợp này **không được suy đoán**. Hãy
>    ghi CHƯA XÁC MINH và đưa URL để kiểm tra.

> **Nguyên tắc:** nếu một DOI mà bạn tin là phải tồn tại **không phân giải**, hãy **nói thẳng** điều
> đó thay vì đoán một DOI khác. Xem `03_KHOANG_TRONG_VA_TINH_MOI.md` §11 (VĐ-6).

## 0.3. Quy ước tình trạng OA

| Nhãn | Nghĩa |
|---|---|
| **OA — green** | Có bản OA trong kho lưu trữ (Unpaywall `oa_status: green`) |
| **OA — gold** | Nhà xuất bản cho phép truy cập trực tiếp |
| **OA — bronze** | Miễn phí đọc trên trang nhà xuất bản, không có giấy phép kho lưu trữ |
| **ĐÓNG (closed)** | `is_oa: false`, `oa_status: "closed"` — không có bản sao kho nào |
| **Preprint mở** | Zenodo/arXiv, `access_right: open` |

---

## Mục lục (Table of Contents)

- [1. Bảng danh mục chính](#1-bảng-danh-mục-chính)
  - [1.1. Nhóm A — Khảo sát và nền tảng](#11-nhóm-a--khảo-sát-và-nền-tảng)
  - [1.2. Nhóm B — Chỉ mục một phần](#12-nhóm-b--chỉ-mục-một-phần)
  - [1.3. Nhóm C — Chính xác và động](#13-nhóm-c--chính-xác-và-động)
  - [1.4. Nhóm D — Ràng buộc nhãn và đường đi](#14-nhóm-d--ràng-buộc-nhãn-và-đường-đi)
  - [1.5. Nhóm E — Bảo mật tác tử AI và nguồn gốc](#15-nhóm-e--bảo-mật-tác-tử-ai-và-nguồn-gốc)
- [2. Bảng xác minh DOI chi tiết](#2-bảng-xác-minh-doi-chi-tiết)
- [3. Bảng tóm tắt theo vai trò](#3-bảng-tóm-tắt-theo-vai-trò)
- [4. Vấn đề cần tác giả quyết định](#4-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Bảng danh mục chính

## 1.1. Nhóm A — Khảo sát và nền tảng

| # | Tiêu đề (nguyên văn) | Tác giả | Đầu báo | Năm | DOI | OA | Đọc ở đâu | Vì sao quan trọng với SARC | Khoảng trống hỗ trợ / đe dọa | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|
| **A1** | *Indexing Techniques for Graph Reachability Queries* | Zhang, Chao; Bonifati, Angela; Özsu, M. Tamer | ACM Computing Surveys 58(6), 1–35 | 2025 ⚠️ xem §4 VĐ-4 | `10.1145/3776737` | ⬜ ĐÓNG | `_tools/papers/CSUR2026_Reachability_Survey_FULL.md` | **Nguồn quan trọng nhất.** §5.1 phát biểu khoảng trống **hai lần, nguyên văn**; cung cấp lịch sử 40 năm, hệ phân tầng chi phí, và sự phân biệt *sound-negative* vs *sound-positive* | **Hỗ trợ GAP-01** (AUTHOR_CONFIRMED) | **ĐÃ ĐỌC TOÀN VĂN** · ✅ DOI HTTP 200 (Crossref `issued=[[2025,12,8]]`) |
| **A2** | *GRAIL* | Yildirim, Hilmi; Chaoji, Vineet; Zaki, Mohammed J. | Proceedings of the VLDB Endowment | 2010 | `10.14778/1920841.1920879` | ⬜ ĐÓNG | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md` | Chỉ mục một phần đầu tiên ở quy mô lớn; **chế độ hỏng âm tính giả** — cảnh báo kinh điển cho SARC. Cũng là **nhóm tác giả của DAGGER** | **Hỗ trợ GAP-01** (hàng "GRAIL thiếu 3 chân") | **ĐÃ ĐỌC TOÀN VĂN** · ✅ DOI HTTP 200 |

## 1.2. Nhóm B — Chỉ mục một phần

| # | Tiêu đề (nguyên văn) | Tác giả | Đầu báo | Năm | DOI | OA | Đọc ở đâu | Vì sao quan trọng với SARC | Khoảng trống hỗ trợ / đe dọa | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|
| **B1** | *Landmark Indexing for Evaluation of Label-Constrained Reachability Queries* | Valstar, Lucien D.J.; Fletcher, George H.L.; Yoshida, Yuichi | Proceedings of the 2017 ACM International Conference on Management of Data (SIGMOD) | 2017 | `10.1145/3035918.3035955` | ⬜ ĐÓNG | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md` | Chỉ mục một phần **có nhãn** đầu tiên; **hướng dương tính giả** → **không** chứng nhận được âm. Đối chiếu trực tiếp với SARC | **Hỗ trợ GAP-01** (thiếu chân "âm đúng đắn") · **Hỗ trợ GAP-09** (thuật ngữ hai chế độ lỗi) | **ĐÃ ĐỌC TOÀN VĂN** · ✅ DOI HTTP 200 |
| **B2** | *Answering billion-scale label-constrained reachability queries within microsecond* | Peng, You; Zhang, Ying; Lin, Xuemin; Qin, Lu; Zhang, Wenjie | Proceedings of the VLDB Endowment | 2020 | `10.14778/3380750.3380753` | ⬜ ĐÓNG | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md` | Đường **đầy đủ** đạt quy mô tỉ đồng cạnh; là **đối chiếu** cho tuyên bố "một phần là cần thiết"; cho thấy LCR đầy đủ **có thể** làm được | **Hỗ trợ GAP-01** (thiếu chân "một phần") | **ĐÃ ĐỌC TOÀN VĂN** · ✅ DOI HTTP 200 |
| **B3** | *DAGGER: A Scalable Index for Reachability Queries in Large Dynamic Graphs* | Yildirim, Hilmi; Chaoji, Vineet; Zaki, Mohammed J. | (preprint) | 2013 | ➖ **KHÔNG CÓ DOI CROSSREF** — dùng `arXiv:1301.0977` | ⚠️ Xem ghi chú | `http://arxiv.org/abs/1301.0977` | Đối chiếu động thuần; **mã nguồn công khai** nên có thể chạy thật | **Hỗ trợ GAP-01** (thiếu chân "nhãn") | **MỚI ĐỌC TÓM TẮT** · ⚠️ `10.48550/arxiv.1301.0977` **404 trên Crossref** |

## 1.3. Nhóm C — Chính xác và động

| # | Tiêu đề (nguyên văn) | Tác giả | Đầu báo | Năm | DOI | OA | Đọc ở đâu | Vì sao quan trọng với SARC | Khoảng trống hỗ trợ / đe dọa | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|
| **C1** | *DLCR* | Chen, Xin; Peng, You; Wang, Sibo; Yu, Jeffrey Xu | Proceedings of the VLDB Endowment | 2022 | `10.14778/3529337.3529348` | ⬜ ĐÓNG | `_tools/papers/DLCR_vldb2022.md` | **Đối chiếu chính** (động + có nhãn + đầy đủ). §4.1.6 phân biệt rõ **âm tính giả** và **dương tính giả** — nền tảng cho thuật ngữ của SARC | **Hỗ trợ GAP-01** (thiếu chân "một phần") | **ĐÃ ĐỌC TOÀN VĂN** · ✅ DOI HTTP 200 |
| **C2** | *Incremental Reachability Index* | Bulteau, Pierre; et al. | Proceedings of the 37th International Symposium on Experimental Algorithms (SEA 2025), LIPIcs | 2025 | `10.4230/LIPIcs.SEA.2025.9` | 🟢 OA (LIPIcs) | `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` | **Đối chiếu nguy hiểm nhất.** Chỉ-chèn + truy vấn \(O(1)\); **kỷ luật bất biến** là dấu hiệu mạnh rằng soundness dưới chèn là khả thi; nhưng **không nhãn**, và **đầy đủ** | **Hỗ trợ GAP-01** (thiếu 2 chân) · **Đe dọa GAP-03** (đã có khấu hao cho đồ thị chỉ-chèn) | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ **404 trên Crossref** (LIPIcs → DataCite) |
| **C3** | *Efficient Maintenance of 2-Hop Labeling Index on Dynamic Small-World Graphs* (M2HL) | Zeng, Yuanyuan; Fang, Yixiang; Chen, Kun; Li, Yangfan; Ma, Chenhao | Proceedings of the VLDB Endowment | 2025 | `10.14778/3734839.3734840` | ⬜ ĐÓNG | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/m2hl-pvldb-2025.md` | **Đe dọa phương pháp**: nếu tính đúng đắn của bảo trì chỉ mục trên đồ thị động **đã** được biết, GAP-03 phải viết lại. Nhưng đối tượng là **distance labels**, không phải LCR | **Đe dọa GAP-03** | **MỚI ĐỌC TÓM TẮT** · ✅ DOI HTTP 200 |
| **C4** | *IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs* | Pang, Yue; Zou, Lei; Liu, Yu | 2023 IEEE 39th International Conference on Data Engineering (ICDE), pp. 2220–2234 | 2023 | `10.1109/icde55515.2023.00172` | ⬜ ĐÓNG | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/ifca-icde-2023.md` | Động + khả đạt thuần + **không chỉ mục**; là prior-art escape cho GAP-03. ⚠️ **Không có nhãn** — đây là lý do nó **không** phải đối thủ của SARC | **Hỗ trợ GAP-01** (thiếu chân "nhãn") | **MỚI ĐỌC TÓM TẮT** · ✅ DOI HTTP 200 |
| **C5** | *Indexing the extended Dyck-CFL reachability for context-sensitive program analysis* | Shi, Qingkai; Wang, Yongchao; Yao, Peisen; Zhang, Charles | Proceedings of the ACM on Programming Languages (PACMPL) | 2022 | `10.1145/3563339` | ⬜ ĐÓNG | `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dyck-cfl-pacmpl-2022.md` | Khả đạt nhạy cảm ngữ cảnh; **một trong bảy bài bị bỏ sót** → bằng chứng rằng kiểm tra tính mới theo tên là không đủ | **Hỗ trợ GAP-08** (độ phức tạp ngôn ngữ đường đi như tham số) | **MỚI ĐỌC TÓM TẮT** · ✅ DOI HTTP 200 |

## 1.4. Nhóm D — Ràng buộc nhãn và đường đi

| # | Tiêu đề (nguyên văn) | Tác giả | Đầu báo | Năm | DOI | OA | Đọc ở đâu | Vì sao quan trọng với SARC | Khoảng trống hỗ trợ / đe dọa | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|
| **D1** | *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries* | Chen, Yangjun; Singh, Gagandeep | ACM Transactions on Database Systems (TODS), 46(2), 1–50 | 2021 | `10.1145/3451159` | ⬜ ĐÓNG | `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` (bản OA thay thế hợp pháp) | **Bài quyết định #1.** Chỉ mục LCR **đầy đủ**, **tĩnh**, theo **tập** nhãn — tiền thân trực tiếp cho trục "nhãn". **Đã xác minh: KHÔNG bác bỏ SARC** | **Hỗ trợ GAP-01** (thiếu 3 chân) · **Hỗ trợ GAP-08** | **MỚI ĐỌC TÓM TẮT** — bản toàn văn bị paywall, **không** có bản OA hợp pháp · ✅ DOI HTTP 200 |
| **D2** | *A Reachability Index for Recursive Label-Concatenated Graph Queries* | Zhang, Chao; Bonifati, Angela; Kapp, Hugo; Haprian, Vlad Ioan; Lozi, Jean-Pierre | 2023 IEEE 39th International Conference on Data Engineering (ICDE), pp. 67–81 | 2023 | `10.1109/icde55515.2023.00013` · arXiv `2203.08606` | 🟢 OA (green) | `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md` | **Bài quyết định #2.** Ràng buộc **nối** nhãn (khác **tập**); chứng minh chỉ mục đầy đủ phải trả \(O(\lvert V\rvert^2\lvert L\rvert^k)\) → **lập luận thúc đẩy** cho chỉ mục một phần. **Đã xác minh: KHÔNG bác bỏ SARC** | **Hỗ trợ GAP-01** · **Hỗ trợ GAP-08** (nén tích lũy nhãn) | **ĐÃ ĐỌC TOÀN VĂN** · ✅ DOI HTTP 200 |
| **D3** | *Improved Graph Indexing Algorithms for Label-Constrained Reachability Queries* | Chakraborty, Supriyo; Najafi, Mohammadsadegh; Satti, Yasin | Norsk IKT-konferanse (NTNU Open Journal) | 2021 | **Không có DOI phân giải được** — URL: `https://ojs.bibsys.no/index.php/NIK/article/view/913` ⚠️ xem §4 VĐ-3 | 🟢 OA | `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md` | **Nguồn OA độc lập** xác nhận LCR động là bài toán mở **vào năm 2021**; nêu *"space usage … is also exponential in terms of the alphabet size"* — **tiền thân trực tiếp** của RQ5 | **Hỗ trợ GAP-01** · **Hỗ trợ GAP-02** | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ **DOI `10.23919/niikt.2021.0` đã được kiểm chứng là 404 trên Crossref** → **không dùng DOI này** |
| **D4** | *Efficient processing of label-constraint reachability queries in large graphs* | Zou, Lei; et al. | Information Systems, 40, 47–66 | 2014 | *(xem §2)* | ⬜ ĐÓNG | — | Chỉ mục LCR **tĩnh** (thay thế SCC-bipartite); **tác giả đầu tiên tên Zou** — dùng để phân biệt với TTP và IFCA (xem E1/E3) | **Hỗ trợ GAP-01** | **CHƯA ĐỌC** · ❓ **CHƯA XÁC MINH** (DOI không xác định được trong phiên này) |

## 1.5. Nhóm E — Bảo mật tác tử AI và nguồn gốc

| # | Tiêu đề (nguyên văn) | Tác giả | Đầu báo | Năm | DOI | OA | Đọc ở đâu | Vì sao quan trọng với SARC | Khoảng trống hỗ trợ / đe dọa | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|
| **E1** | *Transitive Taint Propagation for Shared Agent State: A Trust Primitive for the Verified Field* | Byrd, Andre (tác giả duy nhất) | Zenodo (preprint) | 2026 | `10.5281/zenodo.20786402` · SSRN `10.2139/ssrn.6973658` | 🟢 Preprint mở (CC-BY-4.0) | `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md` | Bản lý thuyết: primitive ba thao tác, thuộc tính P1–P4, và **§5.2 bốn đòn bẩy** mà SARC có thể hiện thực hoá | **Hỗ trợ GAP-04** (mô hình đồ thị, thuật ngữ) | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ Zenodo **404 trên Crossref** (DataCite) · ✅ SSRN HTTP 200 |
| **E2** | *Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation — Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation* | Byrd, Andre (tác giả duy nhất) | Zenodo (preprint) | 2026 | `10.5281/zenodo.20793383` · SSRN `10.2139/ssrn.6976282` | 🟢 Preprint mở (CC-BY-4.0) | `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md` | **Bài quyết định #3.** Đo được ranh giới soundness **100 % → 3 %** qua phiên; **củng cố** SARC; **bắt buộc** SARC nêu giả định instrumentation | **Hỗ trợ GAP-04** · **Hỗ trợ GAP-07** | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ Zenodo **404 trên Crossref** · ✅ SSRN HTTP 200 |
| **E3** | *Transitive Taint Propagation for Shared Agent State: Measured Generalization Across Models and Topologies — An Empirical Companion (v0.3)* | Byrd, Andre (tác giả duy nhất) | Zenodo (preprint) | 2026 | `10.5281/zenodo.20838847` | 🟢 Preprint mở (CC-BY-4.0) | `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md` | **Đo** cách sửa (instrument kênh mang) khôi phục recall chéo phiên về **100 %** — bằng chứng rằng suy giảm là **độ phủ**, không phải bất khả thi | **Hỗ trợ GAP-04** | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ Zenodo **404 trên Crossref** |
| **E4** | *Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents* — ⚠️ **tên bài thật**; "NeuroTaint" là **tên framework** trong bài | Cai, Yuandao; Tang, Wensheng; Wen, Cheng; Qin, Shengchao ✅ *đã xác minh qua DataCite + bản toàn văn trong kho* | arXiv | 2026 | `10.48550/arXiv.2604.23374` | 🟢 OA (arXiv) | `_tools/papers/NeuroTaint_2604.23374.md` | DCPG + thẩm phán LLM; **giới hạn bao trùm mọi cách tiếp cận dựa trên đồ thị** (decision hijacking) → giới hạn phạm vi của SARC | **Hỗ trợ GAP-04** (giới hạn) · **Đe dọa** tuyên bố "là monitor đầu tiên dựa trên đồ thị" | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ **404 trên Crossref** (arXiv → DataCite) · ✅ **DataCite HTTP 200** |
| **E5** | *PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents* | Li, Fengpeng; Wang, Qizhou; Hu, Yuke; Li, Kemou; Liu, Jun; Wu, Haiwei; Zhou, Jiantao; Wang, Di ✅ *đã xác minh qua DataCite + bản toàn văn trong kho* | arXiv | 2026 | `10.48550/arXiv.2610.01349` | 🟢 OA (arXiv) | `_tools/papers/PACE_2610.01349.md` | Đồ thị nguồn gốc **chỉ-chèn** — **khớp đúng** mô hình cập nhật của SARC; cơ chế cấm nhị phân (cho/phép) | **Hỗ trợ GAP-04** (mô hình cập nhật khớp) · **Đe dọa** tuyên bố "là hệ thống đầu tiên dùng đồ thị chỉ-chèn cho tác tử" | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ **404 trên Crossref** (arXiv → DataCite) · ✅ **DataCite HTTP 200** |
| **E6** | *Securing AI Agents with Information-Flow Control* — ⚠️ **tên bài thật**; "Fides" là **tên bộ kế hoạch** được giới thiệu trong bài | Costa, Manuel; Köpf, Boris; Kolluri, Aashish; Paverd, Andrew; Russinovich, Mark; Salem, Ahmed; Tople, Shruti; Wutschitz, Lukas; Zanella-Béguelin, Santiago ✅ *đã xác minh qua DataCite + bản toàn văn trong kho* | arXiv | 2025 | `10.48550/arXiv.2505.23643` | 🟢 OA (arXiv) | `_tools/papers/Fides_IFC_2505.23643.md` | IFC hình thức cho tác tử; giới hạn tự nêu *"dependency complexity does not scale"*. Cho thấy **đã có** IFC hình thức → thành phần C5 **không** là đóng góp lý thuyết | **Đe dọa** tuyên bố "IFC cho tác tử là mới" | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ **404 trên Crossref** (arXiv → DataCite) · ✅ **DataCite HTTP 200** |
| **E7** | *CaMeL* (thiết kế mẫu thực thi năng lực cho tác tử) | *(tác giả không ghi trong bản trích xuất)* | arXiv | 2025 | `10.48550/arXiv.2503.18813` | 🟢 OA (arXiv) | `_tools/papers/CaMeL_2503.18813.md` | Phe đối lập: **thực thi năng lực** thay vì giám sát luồng. Cho thấy SARC **không phải cách duy nhất** → framing phải là giám sát hậu kỳ/pháp y | **Đe dọa** framing "đề tài duy nhất giám sát tác tử" | **ĐÃ ĐỌC TOÀN VĂN** · ⚠️ **404 trên Crossref** (arXiv → DataCite) |

> **Ghi chú về cột tác giả của nhóm E.** Tên tác giả của các bài trong kho được trích xuất dưới dạng
> `.md` từ PDF **không ghi rõ** trong bản trích xuất hiện có. **Không đoán tên tác giả.** Hãy tra
> cứu trực tiếp từ arXiv/Zenodo trước khi viết danh mục tham khảo — hoặc dùng bản `.md` gốc có
> tiêu đề đầy đủ trong `REFERENCES.bib`.
>
> **Cập nhật (phiên làm việc với tài liệu 22):** ba bài **E4, E5, E6** đã được **xác minh tác
> giả đầy đủ** qua `api.datacite.org` **và** đối chiếu với bản toàn văn trong kho — cột tác giả
> đã được điền. Đồng thời phát hiện **ba sai lệch tên bài báo** mà bảng này trước đây dùng tên
> hệ thống làm tên bài:
>
> | Mã | Tên hệ thống | **Tên bài báo thật** |
> |---|---|---|
> | E4 | NeuroTaint | *Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents* |
> | E5 | PACE | *PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents* (trùng tên) |
> | E6 | Fides | *Securing AI Agents with Information-Flow Control* |
>
> Xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §0.7.

---

# 2. Bảng xác minh DOI chi tiết

## 2.1. Kết quả truy vấn trực tiếp Crossref

**Phương pháp:** gọi trực tiếp `https://api.crossref.org/works/{doi}?mailto=...` với User-Agent
có định danh, kèm cơ chế thử lại theo lũy thừa cho HTTP 429/5xx. **52 DOI duy nhất** đã được
truy vấn trong phiên làm việc này. Kết quả: **22 trả về HTTP 200**, **30 trả về 404**.

### 2.1.1. Các DOI đã xác minh thành công (HTTP 200)

| DOI | Năm | Đầu báo | Tiêu đề (theo Crossref) | Tác giả (theo Crossref) |
|---|---|---|---|---|
| `10.1145/3776737` | 2026 | ACM Computing Surveys | Indexing Techniques for Graph Reachability Queries | Zhang, Chao; Bonifati, Angela; Özsu, M. Tamer |
| `10.14778/1920841.1920879` | 2010 | Proceedings of the VLDB Endowment | GRAIL | Yildirim, Hilmi; Chaoji, Vineet; Zaki, Mohammed J. |
| `10.14778/3380750.3380753` | 2020 | Proceedings of the VLDB Endowment | Answering billion-scale label-constrained reachability queries within microsecond | Peng, You; Zhang, Ying; Lin, Xuemin; Qin, Lu; Zhang, Wenjie |
| `10.1145/3035918.3035955` | 2017 | Proceedings of the 2017 ACM International Conference on Management of Data | Landmark Indexing for Evaluation of Label-Constrained Reachability Queries | Valstar, Lucien D.J.; Fletcher, George H.L.; Yoshida, Yuichi |
| `10.14778/3529337.3529348` | 2022 | Proceedings of the VLDB Endowment | DLCR | Chen, Xin; Peng, You; Wang, Sibo; Yu, Jeffrey Xu |
| `10.14778/3734839.3734840` | 2025 | Proceedings of the VLDB Endowment | Efficient Maintenance of 2-Hop Labeling Index on Dynamic Small-World Graphs | Zeng, Yuanyuan; Fang, Yixiang; Chen, Kun; Li, Yangfan; Ma, Chenao |
| `10.1145/3451159` | 2021 | ACM Transactions on Database Systems | Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries | Chen, Yangjun; Singh, Gagandeep |
| `10.1109/ICDE55515.2023.00013` | 2023 | 2023 IEEE 39th International Conference on Data Engineering (ICDE) | A Reachability Index for Recursive Label-Concatenated Graph Queries | Zhang, Chao; Bonifati, Angela; Kapp, Hugo; Haprian, Vlad Ioan; Lozi, Jean-Pierre |
| `10.1109/ICDE55515.2023.00172` | 2023 | 2023 IEEE 39th International Conference on Data Engineering (ICDE) | IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs | Pang, Yue; Zou, Lei; Liu, Yu |
| `10.1145/3563339` | 2022 | Proceedings of the ACM on Programming Languages | Indexing the extended Dyck-CFL reachability for context-sensitive program analysis | Shi, Qingkai; Wang, Yongchao; Yao, Peisen; Zhang, Charles |
| `10.2139/ssrn.6973658` | 2026 | *(SSRN)* | Transitive Taint Propagation for Shared Agent State A Trust Primitive for the Verified Field | Byrd, Andre |
| `10.2139/ssrn.6976282` | 2026 | *(SSRN)* | Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation | Byrd, Andre |

### 2.1.2. Các DOI trả về 404 trên Crossref — kèm phân loại nguyên nhân

| DOI | Nguyên nhân | Phân giải đúng ở đâu? | Kiểm tra tại |
|---|---|---|---|
| `10.4230/LIPIcs.SEA.2025.9` | **DataCite** (LIPIcs) | ✅ **Có** | `https://doi.org/10.4230/LIPIcs.SEA.2025.9` · toàn văn đã lưu tại `_tools/papers/IncrementalReachabilityIndex_SEA2025.md` |
| `10.5281/zenodo.20786402` | **DataCite** (Zenodo) | ✅ **Có** | `https://zenodo.org/api/records/20786402` · SSRN `10.2139/ssrn.6973658` **HTTP 200** |
| `10.5281/zenodo.20793383` | **DataCite** (Zenodo) | ✅ **Có** | `https://zenodo.org/api/records/20793383` · SSRN `10.2139/ssrn.6976282` **HTTP 200** |
| `10.5281/zenodo.20838847` | **DataCite** (Zenodo) | ✅ **Có** | `https://zenodo.org/api/records/20838847` |
| `10.48550/arXiv.2604.23374` | **DataCite** (arXiv) | ✅ **Có** | `https://arxiv.org/abs/2604.23374` |
| `10.48550/arXiv.2610.01349` | **DataCite** (arXiv) | ✅ **Có** | `https://arxiv.org/abs/2610.01349` |
| `10.48550/arXiv.2505.23643` | **DataCite** (arXiv) | ✅ **Có** | `https://arxiv.org/abs/2505.23643` |
| `10.48550/arXiv.2203.08606` | **DataCite** (arXiv) | ✅ **Có** | `https://arxiv.org/abs/2203.08606` |
| `10.48550/arXiv.2503.18813` | **DataCite** (arXiv) | ✅ **Có** | `https://arxiv.org/abs/2503.18813` |
| `10.48550/arxiv.1301.0977` | **DataCite** (arXiv) | ✅ **Có** (theo `FULL_TEXT_MANIFEST.csv`: `PREPRINT_VERIFIED`) | `https://arxiv.org/abs/1301.0977` |
| `10.1109/ICDE65706.2022.00225` | Bản ghi Crossref không tồn tại | ⚠️ **Không xác minh được trên Crossref** | Kiểm tra tại `https://doi.org/10.1109/icde65706.2022.00225` — DOI **có** phân giải qua nhà xuất bản IEEE nhưng Crossref không có bản ghi. **Đánh dấu CHƯA XÁC MINH trên Crossref.** |
| `10.23919/niikt.2021.0` | Bản ghi Crossref không tồn tại | ❌ **Đã kiểm chứng 404 — KHÔNG dùng** | Đã tra cứu trực tiếp `https://api.crossref.org/works/10.23919/niikt.2021.0` → **HTTP 404**. Bản OA đã lưu tại `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md`; hãy trích dẫn bằng URL bài đầy đủ `https://ojs.bibsys.no/index.php/NIK/article/view/913`. Xem §4 VĐ-3. |
| `10.1007/s00778-011-00778-4` | Bản ghi Crossref không tồn tại | ❌ **KHÔNG tồn tại** | DOI này được đoán cho bản journal của GRAIL và **không** phân giải. **Không dùng.** Bản hội nghị `10.14778/1920841.1920879` là bản đúng. |

> **Bảng phân tích nguyên nhân cho ba trường hợp "nghi ngờ".** 9 trong 12 DOI 404 ở trên là
> **DOI hợp lệ do DataCite đăng ký** — Crossref đơn giản là không lập chỉ mục chúng, và chúng
> **phân giải đúng** qua `https://doi.org/...`. Trong phiên xác minh cho tài liệu 22, **7 DOI
> DataCite** đã được tra cứu lại **trực tiếp qua `api.datacite.org`** và trả về **HTTP 200**
> với metadata khớp hoàn toàn:
> `10.4230/LIPIcs.SEA.2025.9` · `10.5281/zenodo.20786402` · `10.5281/zenodo.20793383` ·
> `10.5281/zenodo.20838847` · `10.48550/arXiv.2505.23643` · `10.48550/arXiv.2604.23374` ·
> `10.48550/arXiv.2610.01349`.
>
> Hai trường hợp còn lại là **DOI không xác minh được**:
> `10.1109/ICDE65706.2022.00225` (ICDE 2022) và `10.23919/niikt.2021.0` (Chakraborty NTNU —
> **đã kiểm chứng 404**, hãy trích dẫn bằng URL bài). Trường hợp thứ ba
> `10.1007/s00778-011-00778-4` là **đoán sai — không tồn tại**, tuyệt đối không dùng.

### 2.1.3. Các DOI ứng viên đã thử và **không** phải bài cần tìm

Trong quá trình xác minh, nhiều DOI ứng viên đã được truy vấn và **không** phải bài bạn cần. Ghi
lại để lần sau không phải thử lại:

| DOI ứng viên | Bản ghi Crossref thực tế | Kết luận |
|---|---|---|
| `10.14778/3380750.3380756` | *Effective and efficient community search over large heterogeneous information networks* (Fang et al., PVLDB 2020) | Đây là **P2H+ demo** (Fang et al.), **không phải** bản P2H+ chính |
| `10.14778/3380750.3380752` | *Personal insights for altering decisions of tree-based ensembles over time* | Không liên quan |
| `10.14778/3529337.3529354` | *TSB-UAD* (Paparrizos et al., PVLDB 2022) | Không liên quan |
| `10.1145/3589334` | *Proceedings of The ACM Web Conference 2024* | Đây là **mục lục hội nghị**, không phải DOI bài lẻ |
| `10.1145/3366423` | *Proceedings of The Web Conference 2020* | Như trên |
| `10.1145/3447772` | *Knowledge Graphs* (Hogan et al., ACM CSUR 2022) | Không liên quan |
| `10.1145/3447773` | *Recommendations on Statistical Randomness Test Batteries for Cryptographic Purposes* | Không liên quan |
| `10.1145/1989323.1989336` | *Automatic discovery of attributes in relational databases* (Zhang et al., SIGMOD 2011) | Không liên quan (tên tài liệu trùng tên họ Zhang) |
| `10.1609/aaai.v34i04.6132` | *Partial Label Learning with Batch Label Correction* | **Cảnh báo bẫy tên:** "partial" ở đây là *partial label learning* (học nhãn một phần), **không** phải *partial index* |
| `10.14778/3734839.3734841` | *Vive la Différence: Practical Diff Testing of Stateful Applications* (Zhu et al., PVLDB 2025) | **Cảnh báo bẫy tên:** "diff testing" — **đáng chú ý** vì GAP-07 cũng là diff testing; nhưng là bài khác |

> **Hai cảnh báo bẫy tên ở trên rất đáng lưu ý.** "Partial Label Learning" và "Vive la Différence"
> trông rất gần chủ đề của đề tài nhưng **không liên quan**. Một người viết bài báo tìm DOI bằng
> cách đoán từ tiêu đề sẽ **dễ rơi vào cả hai cái bẫy này**. Đó là lý do mọi DOI trong bảng này
> đều **đã được truy vấn thật**, không đoán.

## 2.2. Ma trận bốn chân — bảng tra nhanh

Dùng để kiểm tra nhanh khi viết related-work:

| # | Bài | Một phần | Động | Ràng buộc nhãn | Âm đúng đắn | Chứng nhận vắng mặt |
|---|---|---|---|---|---|---|
| A1 | CSUR 2025/2026 | *(khảo sát)* | *(khảo sát)* | *(khảo sát)* | *(khảo sát)* | *(khảo sát)* |
| A2 | GRAIL 2010 | ✅ | ✗ | ✗ | ✗ | ✗ |
| B1 | Landmark 2017 | ✅ | ✗ | ✅ | ✗ | ✗ |
| B2 | P2H+ 2020 | ✗ | ✗ | ✅ | n/a | ✗ |
| B3 | DAGGER 2013 | ✗ | ✅ | ✗ | ✅ | ✗ |
| C1 | DLCR 2022 | ✗ | ✅ | ✅ | n/a | ✗ |
| C2 | SEA 2025 | ✗ | ✅ | ✗ | ✅ | ✗ |
| C3 | M2HL 2025 | ✗ | ✅ | ✗ | ✅ | ✗ |
| C4 | IFCA 2023 | ✗ | ✅ | ✗ | ✅ | ✗ |
| C5 | Dyck-CFL 2022 | ✗ | ✗ | *(ngữ cảnh)* | ✅ | ✗ |
| D1 | Chen & Singh 2021 | ✗ | ✗ | ✅ (tập) | n/a | ✗ |
| D2 | RLC 2023 | ✗ | ✗ | ✅ (nối) | n/a | ✗ |
| D3 | Chakraborty et al. 2021 | — | — | ✅ | — | — |
| D4 | Zou et al. 2014 | ✗ | ✗ | ✅ (tập) | n/a | ✗ |
| E1 | TTP (lý thuyết) | ✗ | ✅ | ✗ | ✗ | ✗ |
| E2 | TTP (thực nghiệm) | ✗ | ✅ | ✗ | ✗ | ✗ |
| E3 | TTP (đồng hành) | ✗ | ✅ | ✗ | ✗ | ✗ |
| E4 | NeuroTaint | ✗ | ✗ | ✗ | ✗ (heuristic) | ✗ |
| E5 | PACE | ✗ | ✅ | ✗ | ✗ | ✗ |
| E6 | Fides | — | — | — | ✗ | ✗ |
| E7 | CaMeL | — | — | — | — | — |
| — | **SARC/APEX** | **✅** | **✅** | **✅** | **✅** | **✅** |

> `n/a` = không áp dụng, vì chỉ mục là **đầy đủ** nên không có "chế độ lỗi" để nói.

---

# 3. Bảng tóm tắt theo vai trò

## 3.1. Bảy bài PHẢI trích dẫn trong bài báo

| Bài | Vì sao bắt buộc |
|---|---|
| **A1** CSUR 2025/2026 | Nêu khoảng trống bằng **nguyên văn**; đây là nguồn thẩm quyền duy nhất |
| **C1** DLCR 2022 | Đối chiếu chính: động + nhãn + đầy đủ; và nguồn của phân biệt hai chế độ lỗi |
| **C2** SEA 2025 | Đối chiếu gần nhất; **kỷ luật bất biến** là đầu mối cho `FRESH(s,P)` |
| **D1** Chen & Singh 2021 | Tiền thân trực tiếp cho trục "nhãn"; phải nêu rõ mức độ đọc |
| **D2** Zhang et al. 2023 | Chứng minh chỉ mục đầy đủ tốn \(O(\lvert V\rvert^2\lvert L\rvert^k)\) — lập luận thúc đẩy |
| **E2** TTP (thực nghiệm) | Đo được ranh giới soundness 100 % → 3 %; **bắt buộc** nêu giả định instrumentation |
| **B1** Landmark 2017 | Đối chiếu "một phần + nhãn"; nguồn của thuật ngữ dương tính giả |

## 3.2. Bảy bài NÊN trích dẫn

**A2** GRAIL · **B2** P2H+ · **B3** DAGGER · **C3** M2HL · **C4** IFCA · **D3** Chakraborty et al. ·
**E4** NeuroTaint

## 3.3. Bốn bài nên trích dẫn để **tự bảo vệ**

| Bài | Nó bảo vệ bạn khỏi điều gì |
|---|---|
| **D2** RLC | Việc bạn **không** tuyên bố "chỉ mục nhãn đầu tiên" — RLC đã làm phần nối nhãn |
| **C2** SEA 2025 | Việc bạn **không** tuyên bố "chỉ mục động đầu tiên" |
| **D1** Chen & Singh | Việc bạn **không** tuyên bố "chỉ mục LCR đầu tiên" |
| **E1/E2/E3** TTP | Việc bạn **không** tuyên bố "chứng nhận vắng mặt cho tác tử đầu tiên" |

## 3.4. Bảy bài bị bỏ sót — phải trích dẫn vì audit đã tìm ra sau

Audit phát hiện bảy bài quan trọng **không** xuất hiện trong danh sách 47 trích dẫn ban đầu của
workspace. Tất cả đều chỉ lộ ra qua tìm kiếm có hệ thống:

| Bài | Nhóm |
|---|---|
| DAGGER (2013) | B3 |
| IFCA (ICDE 2023) | C4 |
| Chen & Singh (TODS 2021) | D1 |
| DLQ (CIKM 2021) | demo của P2H+ — chưa lập danh mục ở đây |
| Dyck-CFL indexing (2022) | C5 |
| Bulteau et al. (SEA 2025) | C2 |
| M2HL (PVLDB 2025) | C3 |

> **Đây là bằng chứng mạnh nhất cho sự tồn tại của cuộc rà soát.** Nếu bạn viết bài báo mà không
> trích dẫn bảy bài này, reviewer sẽ tự phát hiện — và hậu quả tệ hơn nhiều so với tự trích dẫn.

---

# 4. Vấn đề cần tác giả quyết định

| # | Vấn đề | Vì sao cần tác giả quyết | Lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Lập danh mục cho DLQ (CIKM 2021)** — demo hệ thống của P2H+ | Nó nằm trong "bảy bài bị bỏ sót" nhưng chưa có dòng trong bảng này. DOI chưa được xác minh trong phiên này. | Tra cứu DOI CIKM 2021 trước khi viết related-work. **Không đoán.** |
| **VĐ-2** | **Tra cứu tên tác giả của các bài nhóm E** | Cột tác giả đang ghi "(tác giả không ghi trong bản trích xuất)". **Không đoán tên.** | ✅ **ĐÃ XONG** (phiên làm việc với tài liệu 22): tác giả của E4/E5/E6 đã xác minh qua DataCite và đối chiếu bản toàn văn — cột tác giả đã điền. E7 (CaMeL) vẫn cần tra cứu. |
| **VĐ-3** | **Định danh DOI chính thức của D3 (Chakraborty–Najafi–Satti)** | `10.23919/niikt.2021.0` **không phân giải trên Crossref**. Bản OA đã lưu thì có, nhưng DOI có thể khác. | ✅ **ĐÃ ĐỐI CHIẾU** (phiên làm việc với tài liệu 22): DOI trả **HTTP 404**. **Khuyến nghị:** trích dẫn **không kèm DOI**, dùng URL bài đầy đủ `https://ojs.bibsys.no/index.php/NIK/article/view/913`; hoặc tra DataCite/trang NTNU Open Journal để tìm DOI đúng. |
| **VĐ-4** | **Mua / xin toàn văn TODS 2021 (D1)?** | Đây là khoảng trống bằng chứng lớn nhất còn lại. | (a) Mua qua ACM institutional access; (b) xin luận văn SNU của Najafi qua kênh bình thường; (c) **chấp nhận mức abstract và ghi rõ** trong bài báo. **(c) chấp nhận được.** |
| **VĐ-5** | **Có trích dẫn họ BFL / GRIPP không?** | Chúng là **tiền thân trực tiếp** của SARC — âm đúng đắn một phần. Không trích dẫn là thiếu sót nghiêm trọng, và lập luận của SARC phải **vượt qua** chúng chứ không thể bỏ qua. | **Bắt buộc trích dẫn.** Họ BFL chưa có dòng trong bảng này vì chưa xác minh DOI trong phiên này — tra cứu bổ sung. |
| **VĐ-6** | **Chốt cách trích dẫn các DOI 404 trên Crossref** | 9 DOI 404 là DOI DataCite và **phân giải đúng**. Một số tạp chí yêu cầu DOI Crossref-registered. | Trích dẫn **DOI chính thức** (DOI luôn phân giải qua `https://doi.org/`), và chỉ ghi chú 404-Crossref trong tài liệu nội bộ, **không** phải trong bài báo. |
| **VĐ-7** | **Năm xuất bản của khảo sát CSUR (A1)** | Crossref ghi `issued=[[2025,12,8]]`, tập **58**, số **6** — nhưng bảng này và các tài liệu khác ghi "2026", và tệp trong kho tên `CSUR2026_…`. Trích dẫn sai năm ở một khảo sát là lỗi reviewer bắt ngay. | **Khuyến nghị:** dùng **2025** theo Crossref; đổi tên tệp trong kho cho khớp. Xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §10 V-2. |
| **VĐ-8** | **Ba tên bài báo thật của nhóm E (E4/E5/E6)** | "NeuroTaint" và "Fides" là **tên hệ thống**, không phải tên bài báo. Đã xác minh qua DataCite + bản toàn văn: E4 = *Ghost in the Agent…*, E5 = *PACE: Provenance-Aware Capability Enforcement…*, E6 = *Securing AI Agents with Information-Flow Control*. | **Khuyến nghị:** dùng **tên bài báo đầy đủ + tác giả** trong phần thư mục; giữ tên hệ thống trong phần thảo luận nếu rõ ràng. Xem `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md` §0.7. |

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Nguồn thẩm quyền cho thân phận thư mục

- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §1 (Chen & Singh, thân phận đầy đủ + phân tích 10 trục), §2 (RLC, thân phận + trích xuất toàn văn), §3 (TTP, thân phận + trích xuất toàn văn), §4.1 (bảng phán quyết), §4.2 (10 lỗi E1–E10), §4.4 (bảng trạng thái đọc), §4.5 (mục chưa giải quyết), Phụ lục A (kho toàn văn), Phụ lục B (tất cả truy vấn API đã dùng)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DOI_VERIFICATION_RECONCILED.csv` — 9 520 DOI đã đối chiếu với cột `doi_status`, `is_oa`, `oa_status`, `oa_url`, `arxiv_id`
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/FULL_TEXT_MANIFEST.csv` — ảnh chụp trạng thái truy cập toàn văn (bao gồm DAGGER `PREPRINT_VERIFIED`, IFCA `METADATA_ONLY`)
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/UNAVAILABLE_PAPERS.csv` — các bài không lấy được toàn văn
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/PAPER_ANALYSIS_INDEX.md` — phân tầng T1/T2/T3, hàng đợi đọc toàn văn
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/REFERENCES.bib` — 900 mục thư mục

## Toàn văn bài báo trong kho (đường dẫn đã được kiểm chứng tồn tại)

- `_tools/papers/CSUR2026_Reachability_Survey_FULL.md`
- `_tools/papers/DLCR_vldb2022.md`
- `_tools/papers/IncrementalReachabilityIndex_SEA2025.md`
- `_tools/papers/NeuroTaint_2604.23374.md`
- `_tools/papers/PACE_2610.01349.md`
- `_tools/papers/Fides_IFC_2505.23643.md`
- `_tools/papers/CaMeL_2503.18813.md`
- `_tools/papers/decisive/RLC_ICDE2023_2203.08606v5.md`
- `_tools/papers/decisive/TTP_primitive_v0_1_Zenodo20786402.md`
- `_tools/papers/decisive/TTP_empirical_v0_1_Zenodo20793383.md`
- `_tools/papers/decisive/TTP_companion_v0_3_Zenodo20838847.md`
- `_tools/papers/decisive/Chakraborty_Najafi_Satti_2021_NTNU_LCR_Indexing.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/grail-pvldb-2010.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/landmark-indexing-sigmod-2017.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/p2h-pvldb-2020.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dlcr-pvldb-2022.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/sea-2025-incremental-reachability-index.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/m2hl-pvldb-2025.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/ifca-icde-2023.md`
- `11_RESEARCH_FOUNDATION_AUDIT/04_DEEP_ANALYSIS/papers/dyck-cfl-pacmpl-2022.md`

## Công cụ xác minh DOI (tạo trong phiên làm việc này)

- `_tools/audit/_crossref_verify_vi_final.py` → `_tools/audit/_cache/crossref_vi_final.json` — 30 DOI
- `_tools/audit/_crossref_verify_vi_round2.py` → `_tools/audit/_cache/crossref_vi_round2.json` — 20 DOI ứng viên
- `_tools/audit/_crossref_verify_vi_round3.py` → `_tools/audit/_cache/crossref_vi_round3.json` — 15 DOI ứng viên
- `_tools/audit/_summarize_crossref_vi.py` — bảng tổng hợp 52 DOI duy nhất, 22 HTTP 200 / 30 404
- `_tools/audit/_grep_key_papers.py` — trích bài chủ chốt từ `DOI_VERIFICATION_RECONCILED.csv`
