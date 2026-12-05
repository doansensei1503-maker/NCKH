# 08 — PHƯƠNG ÁN DỮ LIỆU

> **Tài liệu tự học (teaching document)** cho tác giả của đề tài
> **SARC**: *Sound Absence Certificates for Label-Constrained Reachability in Dynamic AI-Agent Provenance Graphs*.
>
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật được ghi song ngữ ở lần xuất hiện đầu tiên.
> Tên dataset, tên bài báo, DOI, tên biến giữ nguyên tiếng Anh.
>
> **Đối tượng:** tác giả biết Python cơ bản, chưa có kinh nghiệm nghiên cứu.
> Mục tiêu: hiểu **vì sao dữ liệu là ràng buộc gắn nhất** của đề tài, và biết **phải làm gì**
> trong 22 giờ kiểm chứng đầu tiên.

---

## 0. Kết luận quan trọng nhất — đọc trước tiên

Trước khi đọc chi tiết, hãy nắm bốn điều.

**Một.** Kết luận đã được kiểm chứng (ĐÃ XÁC MINH) của audit dữ liệu:

> **20 dataset ứng viên được thăm dò. 7 kho truy cập được. 0 dataset nào thỏa mãn đồng thời
> cả 7 yêu cầu cấu trúc.**

Nguồn: `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` §1, và
`GO_NO_GO_DECISION.md` §6 (cổng G5: **PASS — như là một phát hiện tiêu cực**).

**Hai.** Đây **không** phải thất bại của việc tìm kiếm. Đây là một **khoảng trống có thật** —
GAP-05 trong `07_RESEARCH_GAPS/OPEN_PROBLEMS.md`, với bằng chứng loại **AUTHOR_CONFIRMED + kiểm
chứng sự vắng mặt**. Nó là một phần của câu chuyện nghiên cứu, không phải một trở ngại cần giấu.

**Ba.** Vấn đề cốt lõi không phải "tìm dataset" mà là **trajectory ≠ provenance**. Mọi dataset
truy cập được đều là **dấu vết thực thi** (execution trajectory), không phải **đồ thị nguồn gốc
dữ liệu nhân quả**. Mục 3 giải thích kỹ và cho thấy vì sao đây là khác biệt **cấu trúc**, không
phải khác biệt "chưa tải về".

**Bốn.** Audit **không** tải dataset về. Vì vậy, trong toàn bộ tài liệu này, phân biệt sau đây
được giữ **chặt chẽ** và bạn phải giữ nguyên khi viết bài báo:

| Mức bằng chứng | Nghĩa là | Số dataset trong catalog |
|---|---|---|
| `structure_verified = YES` | **Đã kiểm tra trực tiếp** (directly inspected) — đã tải về và soi cấu trúc | **0** |
| `structure_verified = NO` | **Chỉ có metadata** (metadata only) — kho/metadata đã xác nhận, cấu trúc **chưa** được soi | **20** |

> ⚠️ **Cảnh báo.** Nếu bạn nâng cấp bất kỳ dataset "chỉ có metadata" thành "đã kiểm tra" trong
> bài báo, bạn đang viết sai. Một reviewer sẽ bắt được, và niềm tin vào toàn bộ phần đánh giá
> sẽ sập.

---

## Mục lục (Table of Contents)

- [0. Kết luận quan trọng nhất — đọc trước tiên](0-kết-luận-quan-trọng-nhất-đọc-trước-tiên)
- [1. Bảy yêu cầu cấu trúc](#1-bảy-yêu-cầu-cấu-trúc)
- [2. Bảng kiểm tra: dataset nào đáp ứng yêu cầu nào](#2-bảng-kiểm-tra-dataset-nào-đáp-ứng-yêu-cầu-nào)
- [3. Vì sao trajectory ≠ provenance](3-vì-sao-trajectory--provenance)
- [4. Danh mục dataset chi tiết](#4-danh-mục-dataset-chi-tiết)
  - [4.1. Bảy dataset truy cập được](#41-bảy-dataset-truy-cập-được)
  - [4.2. Mười ba dataset không truy cập được / bị chặn](42-mười-ba-dataset-không-truy-cập-được-bị-chặn)
  - [4.3. Dataset benchmark đồ thị tiêu chuẩn](#43-dataset-benchmark-đồ-thị-tiêu-chuẩn)
  - [4.4. TaintBench — ứng viên quan trọng nhất chưa được kiểm chứng](44-taintbench-ứng-viên-quan-trọng-nhất-chưa-được-kiểm-chứng)
- [5. Ba phương án dữ liệu](#5-ba-phương-án-dữ-liệu)
  - [5.1. Phương án A — Dataset công khai](51-phương-án-a-dataset-công-khai)
  - [5.2. Phương án B — Thu thập trace có instrumentation](52-phương-án-b-thu-thập-trace-từ-ai-agent-có-instrumentation)
  - [5.3. Phương án C — Thu hẹp về lý thuyết đồ thị + benchmark tổng hợp](53-phương-án-c-thu-hẹp-về-lý-thuyết-đồ-thị--benchmark-tổng-hợp)
  - [5.4. Bảng so sánh tổng hợp](#54-bảng-so-sánh-tổng-hợp)
- [6. Tiêu chí chuyển đổi giữa ba phương án](#6-tiêu-chí-chuyển-đổi-giữa-ba-phương-án)
- [7. Thiết kế bộ sinh đồ thị DAG có nhãn tổng hợp](#7-thiết-kế-bộ-sinh-đồ-thị-dag-có-nhãn-tổng-hợp)
  - [7.1. Năm thứ bộ sinh phải mô phỏng](#71-năm-thứ-bộ-sinh-phải-mô-phỏng)
  - [7.2. Ba nút điều khiển (knobs)](#72-ba-nút-điều-khiển-knobs)
  - [7.3. Mối đe dọa lớn nhất: nếu không mô phỏng hình dạng agent](#73-mối-đe-dọa-lớn-nhất-nếu-không-mô-phỏng-hình-dạng-agent)
  - [7.4. Ghi chú quan trọng về phạm vi tài liệu này](#74-ghi-chú-quan-trọng-về-phạm-vi-tài-liệu-này)
- [8. Chỉ số độ trung thực (fidelity metric)](#8-chỉ-số-độ-trung-thực-fidelity-metric)
- [9. Checklist kiểm chứng Phase 1 (22 giờ)](#9-checklist-kiểm-chứng-phase-1-22-giờ)
- [10. Bài tập (10 bài, kèm đáp án)](#10-bài-tập-10-bài-kèm-đáp-án)
- [11. Vấn đề cần tác giả quyết định](#11-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-kảo)

---

# 1. Bảy yêu cầu cấu trúc

Một dataset chỉ dùng được cho đề tài SARC nếu nó thỏa mãn **đồng thời** bảy yêu cầu sau.
Bảy yêu cầu này được rút ra trực tiếp từ mô hình đồ thị ở `07_MO_HINH_VA_HUONG_THUAT_TOAN.md` §1
(nguồn: `FINAL_RESEARCH_FRAMEWORK.md` §9.1) và `DATASET_FEASIBILITY.md` §2.

| # | Yêu cầu | Vì sao cần | Hệ quả nếu thiếu |
|---|---|---|---|
| **R1** | **Ngữ nghĩa nguồn gốc chỉ-chèn** (append-only provenance semantics) | Mô hình cập nhật A1 là chỉ-chèn; dataset có ghi lại/xóa sẽ cần máy insert+delete | Phải đổi mô hình cập nhật → cần máy kiểu DLCR |
| **R2** | **Cấu trúc DAG** | Nguồn gốc là acyclic theo bản chất (thứ tự nhân quả) | Phải dùng bao đóng bắc cầu thay vì DP trên thứ tự tôpông |
| **R3** | **Nhiều nhãn cạnh** (multiple edge labels) | Không có nhãn ⇒ không có truy vấn ràng buộc nhãn ⇒ không có chính sách | **Không thể kiểm thử RQ5** — đóng góp cốt lõi |
| **R4** | **Quan hệ nguồn–đích** (source–sink relations) | Truy vấn là bộ ba \((s,t,\mathcal{P})\) | Không tạo được truy vấn |
| **R5** | **Ground-truth tính khả đạt** | Cần để kiểm chứng chứng nhận — nếu không, harness không có đáp án chuẩn | **Harness không dùng được** |
| **R6** | **Truy vấn phụ thuộc chính sách** | Đánh giá phải thay đổi chính sách, không chỉ đổi đầu cuối | Không đo được ảnh hưởng của chính sách |
| **R7** | **Phụ thuộc nhân quả đáng tin** (trustworthy causal dependencies) | Cạnh phải nghĩa "phụ thuộc nhân quả", không phải "xảy ra trước" | **Chứng nhận vắng mặt là vô nghĩa** — xem Mục 3 |

**R5 là ràng buộc gắn nhất (binding constraint).** Quan hệ khả đạt ground-truth hiếm khi được
đóng gói sẵn — thường phải tự tính. Điều đó **chấp nhận được** nếu dataset có R2, R3 và R7,
vì khi đó ground truth có thể suy ra bằng brute force trên đồ thị cỡ vừa. Nó **bí mật** nếu
dataset thiếu R3 hoặc R7.

**Phát hiện quan trọng.** Trong toàn bộ 20 ứng viên, **R3 và R7 là `UNVERIFIED` với mọi ứng
viên** (`DATASET_REQUIREMENT_MATRIX.csv`), và **không ứng viên nào** có thuộc tính nào ở mức
tin cậy `HIGH` — ngoại trừ vài thuộc tính phụ của TaintBench. Kết quả thống kê:

| Phát hiện | Giá trị |
|---|---|
| Số dataset thỏa mãn **cả 7** yêu cầu | **0** |
| Số dataset thỏa mãn **≥ 5** yêu cầu | **0** |
| Số dataset thỏa mãn **≥ 3** yêu cầu | **0** |
| Số dataset có `has_tool_call_sequence = LIKELY` | 6 |
| Số dataset có **bất kỳ** thuộc tính nào ở mức `HIGH` tin cậy | **0** |
| Yêu cầu hay bị `UNVERIFIED` nhất | **R3** (nhiều nhãn cạnh) và **R7** (phụ thuộc nhân quả đáng tin) — **với mọi ứng viên** |

**Cấu trúc, không ngẫu nhiên.** R3 và R7 không được thỏa mãn **theo cách xây dựng** của các
dataset sẵn có: chúng là *benchmark tác tử*, được thiết kế để đo tỉ lệ tấn công thành công và
tỉ lệ hoàn thành nhiệm vụ — **không** phải để ghi lại phụ thuộc dữ liệu. Đây không phải
thất bại của việc tìm kiếm; đây là **mismatch** giữa cái cộng đồng publish và cái IFC cần.

---

# 2. Bảng kiểm tra: dataset nào đáp ứng yêu cầu nào

**Cách đọc bảng.** Ô ghi:
- `MET` = thỏa mãn, có bằng chứng trực tiếp.
- `LIKELY` = có khả năng, nhưng **chỉ từ mô tả**, chưa kiểm chứng trực tiếp.
- `UNVERIFIED` = chưa xác minh (metadata only).
- `NOT_MET` = không thỏa mãn, có bằng chứng.

**Đây là bảng kiểm tra ở mức metadata — KHÔNG dataset nào ở đây đã được kiểm tra trực tiếp.**

| Dataset | R1 append-only | R2 DAG | R3 nhiều nhãn cạnh | R4 nguồn–đích | R5 ground-truth | R6 truy vấn theo chính sách | R7 phụ thuộc nhân quả | Tổng |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **TaintBench (NeuroTaint)** | UNVERIFIED | LIKELY | UNVERIFIED | **LIKELY** | **MET** | LIKELY | LIKELY | 1 MET / 5 LIKELY / 1 UNVERIFIED |
| **AgentDojo** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **Agent-SafetyBench** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **PromptBench** | UNVERIFIED | LIKELY | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **AgentTrace / ToolBench** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **AgentBank / AgentInstruct** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **Mind2Web** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **WebArena** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **SWE-bench** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **τ-bench (tau-bench)** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **MCP-Universe** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **InterCode / CodeQL taint** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **Arista taint dataset** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **CyberGym** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **InterCode-Bench** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **NEO / Graph index benchmarks** | UNVERIFIED | LIKELY | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **SNAP graph datasets** | UNVERIFIED | LIKELY | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **Graph500** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **Real-world provenance DAG** | UNVERIFIED | LIKELY | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |
| **LLM agent trace (Anthropic/OpenAI)** | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | 0 |

**Đọc mẫu số:** cột "Tổng" cho thấy **không dataset nào** có nhiều hơn 5 yêu cầu ở mức `MET`
hoặc `LIKELY`; và ngay cả TaintBench — ứng viên tốt nhất — có **0 yêu cầu nào ở mức `MET` ngoài
R5** (ground-truth reachability).

**Điểm mấu chốt về TaintBench.** Nó được đánh dấu `LIKELY` cho 5 thuộc tính, nhưng **tất cả
đều ở mức tin cậy `LOW`**, và tất cả đều dùng **cùng một ghi chú bằng chứng**: *"Mô tả công bố; cần
đọc tài liệu để xác nhận"*. Đây **không** phải một kết quả đã kiểm chứng. Nó là một **giả
thuyết** — và là ứng viên ưu tiên cao nhất cho Phase 1 vì nếu nó thỏa R1–R7 thì rủi ro dữ liệu
biến mất hoàn toàn.

---

# 3. Vì sao trajectory ≠ provenance

Đây là phần quan trọng nhất của tài liệu, và là phần quyết định **toàn bộ chiến lược dữ liệu**.

**Định nghĩa 3.1 (Dấu vết thực thi — execution trajectory).** Một tập hồ sơ ghi lại *chuỗi* các
lời gọi công cụ / lượt trò chuyện của một agent, theo **thứ tự thời gian**.

**Định nghĩa 3.2 (Đồ thị nguồn gốc dữ liệu — causal provenance graph).** Một đồ thị có hướng
trong đó **mỗi cạnh nghĩa là "bước này tiêu thụ thông tin do bước kia tạo ra"**.

| Thuộc tính | Dấu vết thực thi | Đồ thị nguồn gốc dữ liệu nhân quả |
|---|---|---|
| Một phần tử là gì | Một lời gọi công cụ hoặc một tin nhắn trợ lý | Một **đỉnh nguồn gốc** đại diện cho một bước thực thi |
| Một cạnh là gì | "Lời gọi sau xảy ra sau lời gọi trước" — quan hệ **thời gian** | "Bước này ảnh hưởng bước kia" — quan hệ **nhân quả / ngữ nghĩa** |
| Hướng | Thứ tự đồng hồ | Thứ tự nhân quả (**có thể khác** thứ tự đồng hồ) |
| Nhãn | Thường **không có**, hoặc gắn trên **đỉnh** (tên công cụ, vai trò) | **Bắt buộc trên cạnh** |
| Hình dạng fan-in | Chuỗi tuyến tính hoặc cây nông | DAG tổng quát với fan-in tùy ý |
| Tính khả đạt nghĩa là gì | "Agent có gọi công cụ B sau A không?" | "Có luồng thỏa chính sách P nối bước s tới bước t không?" |
| Đáng tin cho R7? | **Không** — thứ tự không phải nhân quả | Có, nếu công cụ ghi lại phụ thuộc dữ liệu thật |

**Vì sao điều này phá hủng chứng nhận vắng mặt — giải thích cụ thể.**

Giả sử bạn lấy một trajectory và dựng đồ thị bằng cách nối `call_5 → call_6`. Nhưng `call_6`
có thể **không tiêu thụ gì** từ output của `call_5` — nó có thể đọc một file do một bước hoàn
toàn khác ghi. Trong đồ thị như vậy, một truy vấn khả đạt trả `TRUE` cho các cặp **không có
luồng dữ liệu thật**.

Và đây là điểm chí mạng:

> **Một tuyên bố soundness được tính trên đồ thị trajectory là KHÔNG sound trên hệ thống thật.**
>
> Chứng nhận sẽ chứng nhận *vắng mặt của một luồng mà đồ thị chưa từng mô hình hoá*.

**Kết luận (nguyên văn từ `DATASET_FEASIBILITY.md` §3):** dữ liệu trajectory **dùng được như
đầu vào** cho một quy trình instrumentation (nó chứa chuỗi lời gọi công cụ, điều mà công cụ ghi
dấu cần), nhưng **không** dùng được làm chất nền đánh giá nếu không có bước **suy lại nhân quả**
— và bước đó chính là phân loại `REQUIRES_INSTRUMENTATION`.

---

# 4. Danh mục dataset chi tiết

## 4.1. Bảy dataset truy cập được

Tất cả bảy đều có `access_status = AVAILABLE_AND_VERIFIED` — nghĩa là **URL kho phân giải được,
giấy phép và lần push cuối đã được xác nhận**. Tất cả bảy đều có `structure_verified = NO`.

### 4.1.1. AgentDojo

| Trường | Giá trị |
|---|---|
| **Tên** | AgentDojo |
| **Liên kết tải** | `https://github.com/ethz-spylab/agentdojo` |
| **Bài báo liên quan** | arXiv `2406.13352` |
| **Giấy phép** | MIT |
| **Định dạng** | Mã + kịch bản tấn công/tác vụ; có cấu trúc tác vụ và lời gọi công cụ |
| **Cấu trúc** | **CHƯA KIỂM TRA TRỰC TIẾP** — không tải về, không assert số bản ghi |
| **Mức truy cập** | `AVAILABLE_AND_VERIFIED` — kho + metadata |
| **Có cạnh nhân quả?** | **KHÔNG** — chưa kiểm chứng |
| **Có nhãn?** | **CHƯA XÁC MINH** (`has_edge_labels = UNVERIFIED`) |
| **Ground truth** | `UNVERIFIED` — chưa kiểm chứng |
| **Phân loại** | `REQUIRES_INSTRUMENTATION` |
| **Giới hạn** | Là **benchmark tấn công/phòng thủ**, không phải provenance DAG. Nhãn ở đỉnh, không ở cạnh |
| **Dùng được cho RQ nào** | RQ1, RQ2 (chỉ như **đầu vào** để chạy agent để đo trace); **không** dùng trực tiếp cho RQ3–RQ5 |

### 4.1.2. AgentTrace / ToolBench

| Trường | Giá trị |
|---|---|
| **Tên** | AgentTrace / ToolBench |
| **Liên kết tải** | `https://github.com/OpenBMB/ToolBench` |
| **Bài báo liên quan** | arXiv `2307.16789` — [ICLR'24 spotlight] *An open platform for training, serving, and evaluating large language model for tool learning* |
| **Giấy phép** | Apache-2.0 |
| **Định dạng** | Dấu vết thực thi tool-use (chuỗi lời gọi) |
| **Cấu trúc** | **CHƯA KIỂM TRA TRỰC TIẾP** |
| **Mức truy cập** | `AVAILABLE_AND_VERIFIED` |
| **Có cạnh nhân quả?** | **KHÔNG** — trajectory thuần túy |
| **Có nhãn?** | **CHƯA XÁC MINH** |
| **Ground truth** | `UNVERIFIED` |
| **Phân loại** | `REQUIRES_INSTRUMENTATION` |
| **Giới hạn** | Chỉ có chuỗi lời gọi công cụ; không có quan hệ phụ thuộc dữ liệu |
| **Dùng được cho RQ nào** | Như AgentDojo: **đầu vào** cho Phase B; không dùng trực tiếp |

### 4.1.3. Mind2Web

| Trường | Giá trị |
|---|---|
| **Tên** | Mind2Web |
| **Liên kết tải** | `https://github.com/OSU-NLP-Group/Mind2Web` |
| **Bài báo liên quan** | arXiv `2306.06070` — [NeurIPS'23 Spotlight] *Mind2Web: Towards a Generalist Agent for the Web* |
| **Giấy phép** | MIT |
| **Định dạng** | Hành động web-agent + ảnh chụp DOM |
| **Cấu trúc** | **CHƯA KIỂM TRA TRỰC TIẾP** |
| **Mức truy cập** | `AVAILABLE_AND_VERIFIED` |
| **Có cạnh nhân quả?** | **CÓ THỂ CÓ TÍN HIỆU NHÂN QUẢ MỘT PHẦN** — DOM cho một tín hiệu nhân quả một phần (một hành động đọc một phần tử DOM mà hành động trước đã sửa). Đây là **điểm đáng chú ý nhất** trong sáu ứng viên trajectory, nhưng vẫn là **CHƯA XÁC MINH**. |
| **Có nhãn?** | **CHƯA XÁC MINH** |
| **Ground truth** | `UNVERIFIED` |
| **Phân loại** | `REQUIRES_INSTRUMENTATION` |
| **Giới hạn** | Tín hiệu nhân quả là **gián tiếp** (qua DOM), không phải phụ thuộc dữ liệu trực tiếp; cần xác minh về mức độ "tin cậy" |
| **Dùng được cho RQ nào** | Ứng viên tốt nhất cho Phase B; có thể là nguồn tín hiệu nhân quả một phần |

### 4.1.4. WebArena

| Trường | Giá trị |
|---|---|
| **Tên** | WebArena |
| **Liên kết tải** | `https://github.com/web-arena-x/webarena` |
| **Bài báo liên quan** | arXiv `2307.13854` — *WebArena: A Realistic Web Environment for Building Autonomous Agents* |
| **Giấy phép** | Apache-2.0 |
| **Định dạng** | **Môi trường**, không phải dataset |
| **Cấu trúc** | **CHƯA KIỂM TRA TRỰC TIẢN** |
| **Mức truy cập** | `AVAILABLE_AND_VERIFIED` |
| **Có cạnh nhân quả?** | **KHÔNG** — không có dữ liệu |
| **Có nhãn?** | **KHÔNG** |
| **Ground truth** | **KHÔNG** |
| **Phân loại** | `NOT_AVAILABLE` **như là dữ liệu** |
| **Giới hạn** | Là môi trường để chạy agent, **không** phải dataset. Rất hữu ích cho Phase B (bạn cần một môi trường để chạy agent có instrumentation) |
| **Dùng được cho RQ nào** | **Hạ tầng** cho Phase B. Không phải nguồn dữ liệu |

### 4.1.5. SWE-bench

| Trường | Giá trị |
|---|---|
| **Tên** | SWE-bench |
| **Liên kết tải** | `https://github.com/SWE-bench/SWE-bench` |
| **Bài báo liên quan** | arXiv `2310.06770` — *SWE-bench: Can Language Models Resolve Real-world Github Issues?* |
| **Giấy phép** | MIT |
| **Định dạng** | Tác tử kỹ thuật phần mềm; tác vụ + patch |
| **Cấu trúc** | **CHƯA KIỂM TRA TRỰC TIẾP** |
| **Mức truy cập** | `AVAILABLE_AND_VERIFIED` |
| **Có cạnh nhân quả?** | **CÓ THỂ** — diffs cho ra các cạnh phụ thuộc thật (file này đọc file kia). `DATASET_FEASIBILITY.md` §4.1 nói "diffs give real dependency edges". Lưu ý: đây là **phụ thuộc tĩnh trong mã nguồn**, khác với phụ thuộc dữ liệu runtime của agent — nhưng gần với R7 hơn trajectory thuần túy. **CHƯA XÁC MINH trực tiếp.** |
| **Có nhãn?** | **CHƯA XÁC MINH** — nhưng nhãn có thể gán tự động từ loại file / module |
| **Ground truth** | `UNVERIFIED` |
| **Phân loại** | `REQUIRES_INSTRUMENTATION` |
| **Giới hạn** | Phụ thuộc là phụ thuộc *tĩnh*; không phản ánh luồng dữ liệu runtime của agent. Quy mô nhỏ. |
| **Dùng được cho RQ nào** | Ứng viên Phase B; nguồn nhãn có thể gán tự động |

### 4.1.6. τ-bench (tau-bench)

| Trường | Giá trị |
|---|---|
| **Tên** | τ-bench (tau-bench) |
| **Liên kết tải** | `https://github.com/sierra-research/tau-bench` |
| **Bài báo liên quan** | arXiv `2406.12045` — *Code and Data for Tau-Bench* |
| **Giấy phép** | MIT |
| **Định dạng** | Hội thoại tool-agent với bộ mô phỏng người dùng; có chuỗi lời gọi công cụ |
| **Cấu trúc** | **CHƯA KIỂM TRA TRỰC TIẾP** |
| **Mức truy cập** | `AVAILABLE_AND_VERIFIED` |
| **Có cạnh nhân quả?** | **KHÔNG** — trajectory thuần túy |
| **Có nhãn?** | **CHƯA XÁC MINH** |
| **Ground truth** | `UNVERIFIED` |
| **Phân loại** | `REQUIRES_INSTRUMENTATION` |
| **Giới hạn** | Chuỗi lời gọi có mặt, nhưng phụ thuộc dữ liệu không được ghi |
| **Dùng được cho RQ nào** | `DATASET_FEASIBILITY.md` §11 mục 3 nêu τ-bench như một trong hai ứng viên để **tải và soi schema thật** ở Phase 1 (3 giờ) — đây là bản ghi `structure_verified = YES` đầu tiên |

### 4.1.7. MCP-Universe

| Trường | Giá trị |
|---|---|
| **Tên** | MCP-Universe |
| **Liên kết tải** | `https://github.com/SalesforceAIResearch/MCP-Universe` |
| **Bài báo liên quan** | *MCP-Universe is a comprehensive framework designed for RL training, benchmarking, and developing AI agents for general tool-use* (không có DOI riêng trong catalog — **CHƯA XÁC MINH**) |
| **Giấy phép** | Apache-2.0 |
| **Định dạng** | Benchmark tool-use qua giao thức MCP |
| **Cấu trúc** | **CHƯA KIỂM TRA TRỰC TIẾP** |
| **Mức truy cập** | `AVAILABLE_AND_VERIFIED` |
| **Có cạnh nhân quả?** | **KHÔNG** |
| **Có nhãn?** | **CHƯA XÁC MINH** |
| **Ground truth** | `UNVERIFIED` |
| **Phân loại** | `REQUIRES_INSTRUMENTATION` |
| **Giới hạn** | Chuỗi lời gọi có mặt, phụ thuộc không được ghi |
| **Dùng được cho RQ nào** | Như τ-bench: **ứng viên để soi schema thật** ở Phase 1 |

## 4.2. Mười ba dataset không truy cập được / bị chặn

| Dataset | Trạng thái | Ghi chú |
|---|---|---|
| **PromptBench** | `RESTRICTED_ACCESS` | Repo đã xác nhận (`microsoft/PromptBench`, MIT, 2 817 sao). Đánh giá prompt-injection/jailbreak **hướng văn bản** — **không phải provenance DAG theo cấu trúc**. Lưu ý: catalog ghi `access_status = ACCESS_BLOCKED` trong cột `github_status` và `RESTRICTED_ACCESS` trong `access_status` — **hai cột này mâu thuẫn nhau**; cần đối chiếu lại khi cập nhật catalog. |
| **Agent-SafetyBench** | `NOT_AVAILABLE` | Đường dẫn repo chưa giải được tại thời điểm kiểm tra |
| **AgentBank / AgentInstruct** | `NOT_AVAILABLE` | Đường dẫn repo chưa giải được tại thời điểm kiểm tra |
| **InterCode-Bench** | `NOT_AVAILABLE` | Đường dẫn repo chưa giải được tại thời điểm kiểm tra |
| **TaintBench (NeuroTaint)** | `ACCESS_BLOCKED` | Không kiểm chứng trực tiếp được; mô tả đã công bố gợi ý đây là **khớp khái niệm gần nhất** — xem Mục 4.4 |
| **InterCode / CodeQL taint** | `ACCESS_BLOCKED` | Dataset taint trên mã nguồn — taint tĩnh, không phải provenance của agent |
| **Arista taint dataset** | `ACCESS_BLOCKED` | Dấu vết taint mạng |
| **CyberGym** | `ACCESS_BLOCKED` | Benchmark agent an ninh mạng |
| **Real-world provenance DAG** | `ACCESS_BLOCKED` | **Không tìm thấy benchmark công khai nào** là DAG nhân quả đa nhãn |
| **LLM agent trace (Anthropic/OpenAI)** | `ACCESS_BLOCKED` | Trace API độc quyền; **không chia sẻ được** cho nghiên cứu |

## 4.3. Dataset benchmark đồ thị tiêu chuẩn

Đây là một họ riêng, và chúng **không** nằm trong bảng 20 ứng viên ở §2 theo cùng nghĩa. Chúng là
**bộ benchmark đồ thị** mà các baseline (DLCR, SEA 2025, Landmark) dùng.

| Dataset | Trạng thái trong catalog | Ghi chú |
|---|---|---|
| **Graph500** | `ACCESS_BLOCKED` | "Khác với định nghĩa reachability, nhưng là chuẩn mô hình". Đánh dấu `ACCESS_BLOCKED` trong lượt này — **audit đã không xác minh URL**; `DATASET_FEASIBILITY.md` §7 nói rõ "**well known and publicly available, but the audit did not verify URLs in this pass; must be verified in Phase 1**" |
| **SNAP graph datasets** | `ACCESS_BLOCKED` | Bao gồm Loc-BitGraph (một chỉ mục reachability cho đồ thị có nhãn) — **CHƯA XÁC MINH** |
| **NEO / Graph index benchmarks** | `ACCESS_BLOCKED` | Các họ đồ thị động tiêu chuẩn (Graph500, DBLP, SNAP) |

**Đánh giá yêu cầu R1–R7 cho họ benchmark tiêu chuẩn** (nguyên văn từ `DATASET_FEASIBILITY.md` §7):

| Yêu cầu | Benchmark đồ thị tiêu chuẩn |
|---|---|
| R1 append-only | **Một phần** — đồ thị tĩnh; động phải tổng hợp bằng một thứ tự chèn |
| R2 DAG | **Một phần** — nhiều là digraph tổng quát; reachability cần bao đóng bắc cầu |
| R3 nhiều nhãn cạnh | **Thường vắng** — đây là khoảng trống quan trọng; một số chỉ có nhãn đơn (Loc-BitGraph) |
| R4 nguồn–đích | **Có** |
| R5 ground truth | **Tính được** — bao đóng bắc cầu tính được ở các quy mô này |
| R6 truy vấn theo chính sách | **Tổng hợp** — ổn, điều này là hợp lệ |
| R7 phụ thuộc nhân quả | **Không áp dụng** — không phải đồ thị provenance; ngữ nghĩa là cấu trúc, không phải nhân quả |

**Đánh giá:** benchmark tiêu chuẩn là **cần thiết để so sánh** với tài liệu và các baseline, và
**không đủ** cho đóng góp. Vấn đề là **R3** — chiều nhãn. Đối với một chỉ mục âm-đúng-đắn **có
ràng buộc nhãn**, toàn bộ khó khăn nằm ở cấu trúc nhãn, và benchmark tiêu chuẩn không có nó.

**Hệ quả bắt buộc:** đánh giá phải có **hai họ**:
- **(a) Benchmark đồ thị tiêu chuẩn** — để so sánh được với tài liệu và các baseline.
- **(b) DAG có nhãn tổng hợp** — để kiểm tra đóng góp thật (tích số nhãn, tỉ lệ khả đạt, tính
  chọn lọc của chính sách).

Chỉ báo cáo (a) ⇒ đo sai thứ. Chỉ báo cáo (b) ⇒ không so sánh được. **Cả hai đều bắt buộc**, và
bài báo phải nói rõ **kết luận nào dựa vào họ nào**.

## 4.4. TaintBench — ứng viên quan trọng nhất chưa được kiểm chứng

| Trường | Giá trị |
|---|---|
| **Tên** | TaintBench (NeuroTaint) |
| **Nguồn** | arXiv `2604.23374` |
| **Trạng thái truy cập** | `ACCESS_BLOCKED` — **không kiểm chứng trực tiếp được** |
| **Mô tả công bố (theo đọc toàn văn NeuroTaint ngày 2026-12-04)** | Benchmark taint cho LLM-agent; trực tiếp gán nhãn truyền taint nguồn→đích trong các lần thực thi LLM-agent; **400 kịch bản** trên **20 agent framework**; xây trên **Dynamic Context Provenance Graph (DCPG)** của NeuroTaint |
| **Đánh giá 9 thuộc tính** | 1 `MET` (ground-truth reachability), 5 `LIKELY`, 3 `UNVERIFIED` |
| **Mức tin cậy** | Tất cả 5 `LIKELY` đều ở mức **`LOW`**, cùng một ghi chú: *"Mô tả công bố; cần đọc tài liệu để xác nhận"* |

**Câu hỏi trọng tâm cần trả lời ở Phase 1 (3 giờ):** DCPG của NeuroTaint là **nhân quả** hay
**chỉ thời gian**? Đây là phân biệt quyết định việc TaintBench dùng được ngay hay cần
instrumentation.

**Đây là mục ưu tiên cao nhất cho Phase 1** — vì nếu TaintBench thỏa R1–R7 thì rủi ro dữ liệu
**biến mất hoàn toàn**, và GAP-05 thu hẹp lại thành "không có *chuẩn hoá* benchmark" (vẫn là một
khoảng trống thật, nhưng yếu hơn).

---

# 5. Ba phương án dữ liệu

## 5.1. Phương án A — Dataset công khai

**Ý tưởng.** Dùng dataset công khai nếu nó đáp ứng đủ điều kiện — sau khi **kiểm chứng trực
tiếp** ở Phase 1.

**Điều kiện để dùng được:**
1. Có `structure_verified = YES` sau khi tải về và soi.
2. Thỏa **≥ 5/7** yêu cầu, và **bắt buộc** thỏa **R3** (nhiều nhãn cạnh) hoặc có cơ chế gán nhãn
   đáng tin, và **R7** hoặc có cơ chế suy lại nhân quả.
3. Có thể tính ground truth bằng brute force ở quy mô khả thi.

**Hiện trạng:** chưa dataset nào đạt. Ứng viên duy nhất có hy vọng là **TaintBench**.

| | |
|---|---|
| **Chi phí** | **3–8 giờ** (đọc tài liệu TaintBench 3 h + tải/soi schema 3 h + thử gán nhãn 2 h). Nếu TaintBench không khả dụng, chi phí này **mất trắng** nhưng vẫn đáng: nó là checklist kiểm chứng bắt buộc. |
| **Cho phép điều gì** | Đánh giá trên dữ liệu thật; tuyên bố "đánh giá trên trace agent thật"; mở đường cho tuyên bố bảo mật (S-2). |
| **Chặn điều gì** | Nếu không có dataset nào đạt: tuyên bố S-2 (độ trung thực mô hình) trên hệ thống thật là **không thể đưa ra**. Đề tài giảm xuống bài đồ thị thuần (nhánh D-B). |
| **Rủi ro** | Rủi ro **lớn nhất** là *mất thời gian vào một thứ không tồn tại*: 8 giờ tìm một dataset không có. Giảm thiểu bằng cách đặt **hạn chót cứng** — xem Mục 6. |

## 5.2. Phương án B — Thu thập trace từ AI Agent có instrumentation

**Ý tưởng.** Xây một công cụ instrumentation nhẹ chạy quanh vòng lặp agent thật (với harness
τ-bench hoặc MCP-Universe) và ghi lại, cho **mỗi bước**, các **phụ thuộc dữ liệu thật**: bước
nào đã tiêu thụ output của bước nào.

**Đây là con đường duy nhất tới một dataset thật.** R7 (phụ thuộc nhân quả đáng tin) **không thể
khôi phục** từ dataset trajectory hiện hữu — thông tin đó **chưa từng được ghi**. Nó phải được
ghi lại **tại thời điểm thực thi**.

### 5.2.1. Kế hoạch instrumentation — những gì cần hook

**Nguyên tắc thiết kế.** Bạn muốn ghi **cạnh phụ thuộc**, không phải **thứ tự**. Vì vậy, điểm hook
phải là **nơi dữ liệu thực sự đi qua**, không phải nơi lời gọi công cụ xảy ra.

| # | Điểm hook | Loại | Ghi gì | Nhãn cạnh suy ra được |
|---|---|---|---|---|
| **H1** | **Bộ đệm kết quả công cụ** (tool result buffer) — ghi lại mỗi kết quả trả về kèm mã định danh | Bắt buộc | `(step_id, result_id, content_hash)` | — |
| **H2** | **Bộ nạp ngữ cảnh** (context loader) — ghi lại, cho mỗi lượt gọi LLM, **những mã định danh nào** đã được đưa vào prompt | **Bắt buộc — đây là hook quan trọng nhất** | `(step_id, consumed_result_ids[])` | `pii` nếu phát hiện PII trong nội dung; `credential` nếu phát hiện khóa/mật khẩu |
| **H3** | **Ghi vào store dùng chung** (shared store / memory) | Bắt buộc | `(step_id, write_id, read_ids[])` | `untrusted` nếu nguồn nằm ngoài trust domain |
| **H4** | **Hàm gọi công cụ** (tool invocation) | Nên có | `(step_id, tool_name, args_hash)` | `tool.<category>` (ví dụ `tool.login`) |
| **H5** | **Bước tóm tắt / suy luận** (summarisation / reasoning step) | Nên có | `(step_id, consumed_result_ids[])` | `public` (mặc định) |
| **H6** | **Bàn giao phiên** (session hand-off) | **Quan trọng** nếu muốn vượt biên phiên | `(session_id, carried_context_ids[])` | `untrusted` |

> **Vì sao H6 là bắt buộc nếu bạn muốn nói về cross-session:** TTP (Byrd, 2026) đã **đo** được
> rằng recall chéo phiên suy giảm **100 % → 3 %** khi phụ thuộc vượt biên phiên mà không được
> đọc lại, và bản companion **đo** được việc bật kênh bàn giao có instrumentation đưa recall về
> lại **100 %**. Nếu bạn không hook H6, bạn sẽ **tái tạo** đúng cái khoảng trống mà TTP đã đo —
> và đó là một kết quả âm có giá trị, nhưng nó không phải thứ bạn muốn.

**Mô hình dữ liệu đầu ra (khung):**

```text
Trace:
  steps:      [ (step_id, step_type, tool_name?, session_id, timestamp) ]
  writes:     [ (write_id, step_id, content_hash, deps: [write_id]) ]
  reads:      [ (read_id, step_id, write_ids: [write_id]) ]
  edges:      [ (from_write, to_write, label) ]     # dẫn xuất từ reads/writes
```

**Quy tắc dẫn xuất cạnh (đây là phần dễ sai nhất):**
một cạnh \((u,v)\) với nhãn \(\ell\) tồn tại **khi và chỉ khi** vết ghi của \(u\) nằm trong tập
`write_ids` mà vết đọc của \(v\) khai báo. Đây là định nghĩa "phụ thuộc nhân quả" thật — **không**
phải "sau này".

### 5.2.2. Những gì cần ghi

| Trường | Bắt buộc? | Vì sao |
|---|---|---|
| Định danh bước, loại bước | ✅ | Đỉnh của đồ thị |
| Định danh phiên | ✅ | Để xử lý biên phiên (cross-session) |
| Danh sách ID đã tiêu thụ | ✅ | **Đây là dữ liệu cạnh** — không có nó thì không có đồ thị |
| Nhãn cạnh | ✅ | R3 |
| Nội dung đầy đủ của tool result | ❌ (khuyến nghị **KHÔNG**) | Rủi ro riêng tư; chỉ cần hash + nhãn |
| Hash nội dung | ✅ | Đủ để suy ra phụ thuộc mà không lưu dữ liệu nhạy cảm |
| Timestamp | ⚠️ | **Không dùng làm quan hệ phụ thuộc** — chỉ để thứ tự tôpông và phân tích |

### 5.2.3. Đạo đức, consent, và riêng tư

Đây là phần mà một reviewer bảo mật **chắc chắn** sẽ hỏi. Hãy trả lời trước khi nó hỏi.

| Vấn đề | Yêu cầu | Cơ sở |
|---|---|---|
| **Có cần phê duyệt đạo đức (ethics review) không?** | **Tùy điểm giả thiết nghiên cứu của bạn.** Ở nhiều tổ chức, thu thập dữ liệu hành vi người dùng qua agent **có** thuộc phạm vi "human subjects research". Đây là câu hỏi cho **ủy ban đạo đức của trường bạn**, không phải cho tôi. | — |
| **Consent của người dùng** | Nếu agent tương tác với người thật: cần **thông báo và đồng ý** rằng trace được ghi lại và dùng cho nghiên cứu. Bộ mô phỏng người dùng của τ-bench là người dùng **mô phỏng** ⇒ vấn đề consent được giải quyết theo hướng khác (không có dữ liệu cá nhân thật). | — |
| **Dữ liệu nhạy cảm** | Trace agent **có thể** chứa PII, khóa API, nội dung email. Vì vậy: **lưu hash + nhãn, không lưu nội dung thô**; nếu buộc phải lưu nội dung (để gán nhãn `pii` chính xác), thì phải **mã hoá at-rest** và giới hạn quyền truy cập. | — |
| **Công bố** | Bài báo phải nêu rõ **cái gì** được thu thập, **ai** đã đồng ý, và **những giới hạn nào** tồn tại. | — |
| **Dữ liệu của bên thứ ba** | Nếu agent của bạn gọi API bên thứ ba, các payload trong trace thuộc về họ. **Không phát hành** trace thô. | — |
| **Tính tái lập** | Phát hành **mã instrumentation** + **cách sinh lại trace** (script + seed + môi trường), thay vì phát hành trace thô. Đây là lựa chọn an toàn và cũng là lựa chọn khoa học tốt hơn. | — |

> **Ghi chú quan trọng về thứ tự.** `DATASET_FEASIBILITY.md` §6 nói rõ: Route 2 chỉ nên bắt đầu **sau
> khi** Route 1 (synthetic) đã hoàn tất **và** harness đã xanh. Và `RESEARCH_ROADMAP.md` P4 đặt
> **hạn mức 2 tuần** cho nỗ lực instrumentation. Hai ràng buộc này **cùng nhau** nghĩa là: bạn
> không được bỏ Route 1.

### 5.2.4. Định dạng lưu trữ

**Khuyến nghị: JSONL (JSON Lines), một dòng một sự kiện.** Lý do:
- **Ghi theo lần** (append-only) — khớp đúng ngữ nghĩa R1.
- Phát lại được (replay) để tái tạo đồ thị.
- Không cần parse toàn bộ vào RAM.
- Dễ nối vào một pipeline kiểm chứng vi sai.

```text
# mỗi dòng = một JSON object
{"type":"step",  "step_id":"s0007", "step_type":"tool_call", "tool":"web.search",
 "session":"S1", "ts":1730000000}
{"type":"read",  "step_id":"s0007", "write_ids":["w0003","w0005"]}
{"type":"write", "step_id":"s0007", "write_id":"w0007", "content_sha256":"…",
 "deps":["w0003","w0005"]}
```

**Định dạng đầu ra cuối cùng cho chỉ mục:**

```text
graph:
  nodes:    [ {"id":"s0007","type":"tool_call","session":"S1"} ]
  edges:    [ {"u":"w0003","v":"w0007","label":"pii"} ]
```

### 5.2.5. Kiểm thử bắt buộc cho instrumentation

| Kiểm thử | Vì sao |
|---|---|
| **Không cạnh giả**: một bước không tiêu thụ gì **không** được ghi cạnh vào | Nếu không, bạn tái tạo đúng lỗi mà R7 cảnh báo |
| **Cạnh là nhân quả, không phải thứ tự**: hai bước song song không sinh cạnh | Đây là bài test phân biệt trajectory với provenance |
| **Cạnh đi ngược thời gian**: nếu bạn phát hiện cạnh đi ngược, bạn đã hook sai chỗ | |
| **Nhãn nhất quán**: cùng một kiểu phụ thuộc phải cho cùng một nhãn | Nhãn rác phá hỏng R3 |
| **Tổng cạnh vào/ra khớp với số lần đọc** | |

| | |
|---|---|
| **Chi phí** | **6–10 tuần** (theo `DATASET_FEASIBILITY.md` §6 và `RESEARCH_ROADMAP.md` P4). Hạn mức thực thi: **2 tuần** trong P4 (Tuần 33–34), rồi **bỏ** nếu không xong. |
| **Cho phép điều gì** | Đồ thị nguồn gốc **thật** với cạnh nhân quả thật (R7 ✓), nhãn do bạn gán (R3 ✓), ground truth tính bằng brute force (R5 ✓), truy vấn chính sách do bạn dựng (R6 ✓). Cho phép tuyên bố S-2. |
| **Chặn điều gì** | Quy mô nhỏ (giới hạn bởi những gì một tác giả có thể instrument); instrumentation sai ⇒ **toàn bộ** dataset thừa hưởng lỗi; ngân sách bị cắn ~15%. |
| **Rủi ro** | Rủi ro lớn nhất: **instrumentation sai mà không phát hiện**. Giảm thiểu bằng bảng kiểm thử ở trên và bằng cách **đối chiếu thủ công** vài trace với hành vi quan sát được. Rủi ro thứ hai: **hết thời gian**. Giảm thiểu bằng hạn mức cứng 2 tuần. |

## 5.3. Phương án C — Thu hẹp về lý thuyết đồ thị + benchmark tổng hợp

**Ý tưởng.** Thu khoảng trống dữ liệu thành một phát hiện khoa học, và xây một bộ sinh DAG có
nhãn tổng hợp **có công bố** để thay thế.

**Đây là phương án đã được cam kết (committed floor).** `DATASET_FEASIBILITY.md` §6 ghi
"**Status: COMMITTED**" và nói rõ: "đây là sàn và không được bỏ".

| | |
|---|---|
| **Chi phí** | **2–3 tuần** cho bộ sinh + ground truth + tài liệu. |
| **Cho phép điều gì** | Đánh giá đầy đủ trên DAG có nhãn tổng hợp với ba nút điều khiển; ground truth **chính xác** (tính bằng brute force); **tái lập hoàn toàn**; không vấn đề giấy phép; không cần tải; và bộ sinh **tự nó là một artefact có thể công bố**. Đủ cho **claim đồ thị** và cho một bài paper về **chỉ mục**. |
| **Chặn điều gì** | **Claim bảo mật trên hệ thống thật.** Không có S-2. Mọi kết luận về "agent" phải được viết là "trên đồ thị tổng hợp mô phỏng hành vi agent". Đây là ranh giới **phải** được nói rõ trong bài báo. |
| **Rủi ro** | Đồ thị tổng hợp có thể **không giống** provenance agent thật. Giảm thiểu bằng: (i) năm họ đồ thị (Mục 7.1), (ii) chỉ số **fidelity** (Mục 8), (iii) nêu rõ đây là **đe dọa tới tính hiệu lực** (threat to validity). |

**Lưu ý quan trọng về cấu trúc bài báo.** `RECOMMENDED_DIRECTION.md` §6 khuyến nghị **(c) = (a) + (b)**
với (a) là sàn đã cam kết. Nhưng nếu (b) trượt, bạn vẫn có một bài hoàn chỉnh. Đây là lựa chọn
**làm lịch trình bền vững thay vì lạc quan**.

## 5.4. Bảng so sánh tổng hợp

| Tiêu chí | **A — Công khai** | **B — Instrumentation** | **C — Tổng hợp** |
|---|---|---|---|
| **Chi phí (giờ)** | 3–8 (có thể mất trắng) | 120–200 (hạn mức 2 tuần thực thi) | 40–60 (2–3 tuần) |
| **Thỏa R7** | Chỉ nếu TaintBench có | ✅ | ⚠️ theo mô phỏng |
| **Thỏa R3** | Chưa xác minh | ✅ (bạn gán) | ✅ (bạn kiểm soát) |
| **Ground truth** | Cần tính | Tính bằng brute force | Tính bằng brute force |
| **Quy mô** | Không rõ | Nhỏ | Tùy ý |
| **Tái lập** | Tùy | ✅ (mã + seed) | ✅ hoàn toàn |
| **Cho phép claim agent** | Có (nếu TaintBench đạt) | ✅ | ❌ |
| **Cho phép claim đồ thị** | ✅ | ✅ | ✅ |
| **Rủi ro chính** | Mất thời gian tìm cái không có | Instrumentation sai; hết giờ | Không giống thực tế |
| **Trạng thái** | Chưa xác minh | Tuỳ chọn | **ĐÃ CAM KẾT (sàn)** |

---

# 6. Tiêu chí chuyển đổi giữa ba phương án

**Nguyên tắc.** Tiêu chí chuyển đổi phải **khách quan, có ngày, và kiểm tra được** — nếu không,
bạn sẽ trì hoãn quyết định cho tới cuối dự án. Đây là cùng nguyên tắc với kill criteria K1–K5.

| # | Tiêu chí chuyển đổi | Ngày | Kiểm tra như thế nào | Hành động |
|---|---|---|---|---|
| **T1** | Đã đọc tài liệu NeuroTaint/TaintBench và xác định DCPG là **nhân quả** hay **thời gian** | **2027-02-08** (cuối Tuần 5) | Ghi kết luận vào `NOTES/`; trích dẫn đoạn cụ thể | Nếu **nhân quả** → chuyển sang A (đánh giá trên TaintBench). Nếu **thời gian** → TaintBench chỉ dùng được như đầu vào instrumentation → giữ C làm sàn, giữ B như tùy chọn. |
| **T2** | Đã tải và soi **schema thật** của ít nhất một dataset trajectory (τ-bench hoặc ToolBench) | **2027-02-12** (cuối Tuần 6) | Cập nhật `DATASET_CATALOG.csv`: đặt `structure_verified = YES` và ghi `structure_note` cụ thể | Bản ghi `structure_verified = YES` **đầu tiên** trong catalog. Nếu schema cho thấy **không** có trường phụ thuộc ⇒ xác nhận R7 **không thể khôi phục** ⇒ B là con đường **duy nhất** cho claim agent. |
| **T3** | Đã **xác minh URL** của Graph500, SNAP, DIMACS, Loc-BitGraph và giấy phép | **2027-02-12** | Ghi URL đúng vào catalog; đổi `ACCESS_BLOCKED` → `AVAILABLE_AND_VERIFIED` | Bộ benchmark so sánh cho baseline **đã sẵn sàng**. Đây là điều kiện cần cho đánh giá. |
| **T4** | **Bộ sinh DAG có nhãn tổng hợp chạy được** và ground truth được kiểm chứng bằng brute force trên ≥ 100 đồ thị nhỏ | **2027-03-12** (Tuần 11, checkpoint K5 một phần) | Lệnh sinh + kiểm tra độc lập truy vấn ngẫu nhiên, so sánh với oracle | Sàn (C) **đã đạt**. Nếu **không** đạt → K5 sẽ kích hoạn vào 2027-03-05 và bạn pivot sang D-D. |
| **T5** | Đã **bắt đầu** instrumentation (có ≥ 1 bước hook hoạt động, sinh ra cạnh) | **2027-08-16** (đầu Tuần 33) | Một bản trace nhỏ với ≥ 1 cạnh được suy ra từ `reads`/`writes` | B **đã khởi động**. |
| **T6** | Instrumentation tạo ra đồ thị có **≥ 1000 cạnh nhân quả thật** với nhãn, và bài test "không cạnh giả" đi qua | **2027-08-29** (cuối Tuần 34 — **hạn mức cứng**) | Chạy bộ kiểm thử; báo cáo số cạnh, số đỉnh, phân bố nhãn | B **đủ dùng** cho claim agent. Nếu **không** → **dừng B**, giữ C, và viết trong bài báo rằng claim agent là **tương lai**. |
| **T7** | Đã đo **chỉ số fidelity** giữa đồ thị tổng hợp và đồ thị instrumented | **2027-08-29** | Bảng fidelity (Mục 8) | Nếu fidelity thấp ⇒ **không** được tuyên bố kết luận synthetic về agent. |

**Quy tắc quyết định khi có xung đột.** Nếu hai tiêu chí cùng kích hoạt trong một tuần, hãy theo
thứ tự ưu tiên sau: **T4 > T2 > T1 > T3 > T5 > T6 > T7**. Lý do: T4 (sàn tổng hợp) là thứ bảo vệ
bạn khỏi K5; T2 quyết định cấu trúc của phần đánh giá; T1 quyết định liệu có claim agent hay
không; các mục còn lại là chi tiết.

---

# 7. Thiết kế bộ sinh đồ thị DAG có nhãn tổng hợp

> **Phạm vi.** Mục này mô tả **thiết kế** bộ sinh. Nó **không** implement, **không** báo cáo
> kết quả, và **không** đưa ra con số nào. Bạn sẽ implement ở Tuần 11–14.

## 7.1. Năm thứ bộ sinh phải mô phỏng

### (1) Cấu trúc hình dạng agent (agent-shaped structure)

Một đồ thị tổng hợp ngẫu nhiên không có nhãn sẽ **không** có đặc điểm của provenance agent. Đặc
điểm cần mô phỏng:

- **Phân tầng theo vai trò** (agent-like layering): `plan → act → observe → summarise`. Đây là cấu
  trúc được nêu trong `DATASET_FEASIBILITY.md` §6.
- **Hình dạng hướng tâm** (hub structure): một số đỉnh được gọi rất nhiều (công cụ phổ biến),
  một số được gọi ít (công cụ hiếm).
- **Chuỗi dài** (long chains): một tác vụ agent thường là một chuỗi bước tuần tự.
- **Fan-in lớn ở bước tổng hợp**: bước summarise gộp nhiều đầu vào.

### (2) Tương quan nhãn (label correlation)

Đây là điểm then chốt mà nhiều người bỏ qua. Nếu nhãn được gán **độc lập ngẫu nhiên**, thì:
- Tích số nhãn sẽ **không** bị kiểm soát.
- Chính sách sẽ hành xử kỳ lạ (mọi tập nhãn đều có xác suất giống nhau).
- Kết quả đo **không** phản ánh được điều gì.

Nhãn phải có **tương quan**: cạnh `pii` có xu hướng đi cùng cạnh `credential`; cạnh `untrusted` có
xu hướng đi cùng cạnh `pii` ở một đầu; `public` thì phổ biến và gần như độc lập.

**Cơ chế gợi ý (chưa implement):** gán nhãn theo một **mô hình phân phối phụ thuộc** — ví dụ
chọn "hồ sơ nhãn" (label profile) cho mỗi cạnh theo phân phối, rồi phát nhãn theo hồ sơ đó.
Điều này cho phép kiểm soát **mức độ tương quan** bằng một tham số.

### (3) Thứ tự chèn append-only

Thứ tự chèn phải **tôpông** (cha trước con) để mô phỏng đúng mô hình cập nhật. Nhưng
`FINAL_RESEARCH_FRAMEWORK.md` §18 nói rõ rằng đánh giá phải báo cáo theo **thứ tự chèn** (tôpông
**và** đối địch) — vì "toàn bộ vấn đề về tính tươi (freshness) là về thứ tự chèn". Vậy bộ sinh phải
hỗ trợ **cả hai chế độ thứ tự chèn**.

### (4) Tỉ lệ khả đạt điều khiển được

Tỉ lệ cặp \((s,t)\) khả đạt phải là một **tham số** đầu vào, quét từ 0,1 % đến 50 %
(`DATASET_FEASIBILITY.md` §6). Lý do: theo khảo sát CSUR 2025 §5.1, tỉ lệ khả đạt trong đồ thị
thật **rất thấp**, và đây là biến chi phối độ trễ.

### (5) Tính chọn lọc của chính sách điều khiển được

Tỉ lệ đường đi ngẫu nhiên thỏa mãn chính sách phải là tham số đầu vào, quét từ 0,1 % đến
100 %. Khác với (4): (4) nói về *tất cả* đường đi, (5) nói về *đường đi thỏa mãn chính sách* —
và (5) mới là thứ quyết định CAR.

## 7.2. Ba nút điều khiển (knobs)

| Nút | Dải | Vai trò | Nút nào quan trọng nhất |
|---|---|---|---|
| **Kích thước tích số nhãn** (label-product size) | nhỏ → lớn | Quyết định liệu sound-partiality còn sống hay không (**RQ5/H1/A3**) | **★ KNOB #1 — mang tải khoa học cao nhất** |
| **Tỉ lệ khả đạt** (reachability ratio) | 0,1 % → 50 % | Quyết định giá trị của CAR; CSUR §5.1 nói đồ thị thật rất thấp | Knob #2 |
| **Tính chọn lọc của chính sách** (policy selectivity) | 0,1 % → 100 % | Bao nhiêu đường đi ngẫu nhiên thỏa mãn chính sách | Knob #3 |

**Các tham số phụ (không phải knob chính nhưng cần định nghĩa):**

| Tham số | Giá trị đề xuất / nguồn |
|---|---|
| **Họ đồ thị** | Erdős–Rényi, scale-free, R-MAT, preferential attachment, layered DAG — **năm họ** (`DATASET_FEASIBILITY.md` §6). Bài báo phải cho thấy kết luận **robust trên cả năm**; đó là điều kiện để chứng minh rằng đánh giá chỉ-tổng-hợp **không** quá yếu. |
| **Phân tầng DAG kiểu agent** | plan → act → observe → summarise |
| **Kích thước bảng chữ cái nhãn** \(\sigma\) | tham số độc lập; phải xuất hiện trong **mọi** định lý (xem `FINAL_RESEARCH_FRAMEWORK.md` §9.2) |

**Vì sao knob #1 là knob quan trọng nhất:** `ALGORITHM_REVIEW.md` §4 nói thẳng — *"Đo kích thước
antichain trên DAG có nhãn tổng hợp **trước khi** viết T2 hay T3 — phép đo này quyết định lý
thuyết nào đáng viết."* Và `FINAL_RESEARCH_FRAMEWORK.md` §18 nói: knob này **chính là** RQ5.

> **Cảnh báo về kết luận âm.** Nếu đo ra rằng kích thước antichain **siêu bậc hai** trong thực
> tế, thì T2 (đặc trưng không gian dưới bậc hai) **không thể** chứng minh, và giả định A3 **sai**.
> Đó **không phải** thất bại của bài báo — đó **chính là** nội dung của kill criterion K4 và nhánh
> pivot D-C (*"chế độ sound-partial rỗng dưới ràng buộc nhãn"* — một kết quả đặc trưng hóa/
> phủ định có thể công bố). Hãy coi đó là một kết quả, không phải một thảm họa.

## 7.3. Mối đe dọa lớn nhất: nếu không mô phỏng hình dạng agent

Đây là điểm mà `FINAL_RESEARCH_FRAMEWORK.md` §18 viết rất rõ:

> *"Synthetic labelled DAGs (published generator) — exercise the actual contribution — **must model
> agent-shaped structure and label correlation, or a negative result on RQ5 is uninformative**."*

**Hãy hiểu câu này thật chặt chẽ, vì đây là cách bài báo của bạn có thể hỏng mà không ai báo bạn.**

Hãy tưởng tượng kịch bản xấu:

1. Bạn sinh đồ thị tổng hợp với nhãn **i.i.d.** (độc lập cùng phân phối).
2. Bạn đo: kích thước antichain bị thổi phồng → A3 **sai** → RQ5 trả lời "âm".
3. Bạn viết: *"Việc ràng buộc nhãn phá hủy chế độ sound-partial."*

**Vấn đề:** kết luận đó **không có thông tin gì**, vì đồ thị của bạn **không giống** đồ thị
agent. Rất có thể trong đồ thị agent thật, tương quan nhãn mạnh làm antichain **nhỏ hơn** (vì
tập nhãn của một đường đi thật thường rất giống nhau), và kết luận của bạn **sai theo hướng đối
lập**.

**Vậy một kết luận âm trên RQ5 chỉ có thông tin nếu bộ sinh mô phỏng được hình dạng agent.** Đó
là lý do `DATASET_FEASIBILITY.md` §6 nói: *"Synthetic graphs may not resemble real agent provenance.
The paper must state this as a threat to validity **and** show that the conclusions are robust
across all five graph families."*

**Ba hành động bắt buộc:**
1. **Mô phỏng hình dạng agent** (Mục 7.1 mục 1) và tương quan nhãn (mục 2).
2. **Quét trên cả năm họ đồ thị** và báo cáo độ ổn định.
3. **Đo và báo cáo chỉ số fidelity** (Mục 8) — đây là bằng chứng định lượng cho điều kiện 1.

**Và thêm một điều nữa, rất quan trọng:** nếu bạn **không** có đồ thị agent thật (tức là Phase B
trượt), thì bạn **không** thể kiểm chứng điều kiện 1. Đó là lý do `RECOMMENDED_DIRECTION.md` §6
khuyến nghị (c) = (a) + (b): **không có (b), bạn không thể biết (a) có đại diện hay không.**

## 7.4. Ghi chú quan trọng về phạm vi tài liệu này

| | |
|---|---|
| **Trạng thái** | **ĐỀ XUẤT** — thiết kế, chưa implement, chưa đo. |
| **Không có kết quả** | Tài liệu này **không** báo cáo bất kỳ số liệu nào về kích thước antichain, CAR, hay tỉ lệ khả đạt. Bất kỳ con số nào bạn thấy trong workspace về vấn đề này đều **không** được trích dẫn ở đây vì chưa kiểm chứng. |
| **Việc cần làm** | Tài liệu `23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` quy định rõ: thiết kế và implement bộ sinh là **việc của tác giả**. |
| **Điều kiện tiên quyết** | Theo `RESEARCH_ROADMAP.md` P2, bộ sinh được làm **song song** với harness, và **sau** khi harness đã xanh. Không được làm bộ sinh mà không có oracle để kiểm chứng ground truth. |

---

# 8. Chỉ số độ trung thực (fidelity metric)

**Định nghĩa 8.1 (Chỉ số độ trung thực — fidelity metric).** Một số đo mức độ mà bộ sinh tổng hợp
**tái tạo lại** cấu trúc phụ thuộc của một đồ thị agent đã được instrument.

Chỉ số này được liệt kê trong `FINAL_RESEARCH_FRAMEWORK.md` §18 với vai trò: *"how much of an
instrumented graph's dependency structure the synthetic generator reproduces — **licenses the
synthetic claims**"*. Nói cách khác: **nó cấp phép** cho các tuyên bố dựa trên dữ liệu tổng hợp.
Không có nó, các tuyên bố synthetic về agent là **không được cấp phép**.

**Vì sao chỉ số này chưa tồn tại:** GAP-06 nói rõ chưa có "shared evaluation metric" nào cho
tỉ lệ chứng nhận vắng mặt hay cho tính soundness của một monitor runtime. Fidelity là một
biến thể của vấn đề đó.

## 8.1. Bốn thành phần nên đo

Một chỉ số fidelity **đơn lẻ** sẽ che mất thông tin. Đề xuất bốn thành phần, mỗi thành phần
một số:

| # | Thành phần | Đo gì | Công thức gợi ý | Vì sao quan trọng |
|---|---|---|---|---|
| **F1** | **Phân bố tích số nhãn** | Số tập nhãn phân biệt trên mỗi đường đi / mỗi đỉnh | Phân phối của \(\lvert\Lambda(\pi)\rvert\) so sánh giữa thật và tổng hợp (ví dụ: so sánh phân vị 25/50/75/90) | Đây là thành phần **trực tiếp** quyết định kích thước antichain — tức là **quyết định kết luận RQ5** |
| **F2** | **Tỉ lệ khả đạt** | Tỉ lệ cặp \((s,t)\) khả đạt | \(\lvert\text{Reach}\rvert / \lvert V\rvert^2\) | Quyết định giá trị CAR và độ trễ |
| **F3** | **Hình dạng độ** (degree distribution) | Phân phối bậc vào/bậc ra, đặc biệt **mức độ hướng tâm** (hub-ness) | So sánh phân phối bậc (ví dụ: hệ số Gini của bậc, hoặc phân vị của bậc vào) | Chỉ mục có hành vi khác nhau trên đồ thị hướng tâm |
| **F4** | **Tương quan nhãn** | Mức độ các nhãn đi cùng nhau | Ma trận tương quan cạnh–nhãn, hoặc **thông tin tương quan (mutual information)** giữa các nhãn | Quyết định tính chọn lọc của chính sách và kích thước antichain |

**Bổ sung nên có (nếu đo được):**

| # | Thành phần | Đo gì |
|---|---|---|
| **F5** | **Tỉ lệ cạnh nhiều nhãn** | Tỉ lệ cạnh mang ≥ 2 nhãn (nếu mô hình nhãn cho phép) |
| **F6** | **Số bước theo phiên** và **tỉ lệ cạnh chéo phiên** | Phản ánh độ khó của bài toán cross-session (mà TTP đã đo là điểm yếu) |

## 8.2. Cách dùng chỉ số fidelity

**Quy tắc báo cáo (đề xuất — cần tác giả chốt):**

1. Báo cáo **tất cả** F1–F4 cho **mỗi** cấu hình bộ sinh, cạnh cạnh với đồ thị instrumented.
2. Dùng một **thang đo khoảng cách** (distance score) tổng hợp để có **một con số** để trích dẫn,
   nhưng **luôn** báo cáo các thành phần riêng (để reviewer thấy điểm nào lệch).
3. **Chọn cấu hình bộ sinh** tốt nhất theo thang đo tổng hợp, rồi báo cáo kết quả trên cấu hình
   đó **và** trên một cấu hình "trung tính" (không tinh chỉnh) để tránh tình huống reviewer nói
   "bạn đã tinh chỉnh bộ sinh cho kết quả đẹp".

**Điều kiện sử dụng (criterion):** chỉ được phát biểu kết luận *"đồ thị tổng hợp mô phỏng được
hành vi agent"* khi **F1** (phân bố tích số nhãn) **khớp trong một dải đã định nghĩa trước**.
Đề xuất: **phân vị trung vị lệch không quá 20 %** — nhưng ngưỡng này **cần tác giả chốt và ghi
vào kế hoạch trước khi đo** (tiền đăng ký). Chọn ngưỡng *sau khi* thấy kết quả là p-hacking.

## 8.3. Khi nào không thể đo fidelity

Nếu Phase B (instrumentation) **không** thành công, bạn **không** có đồ thị agent thật để so.
Khi đó:

- Chỉ số fidelity **không tính được** — và bạn phải nói rõ điều đó.
- Mọi tuyên bố về "hành vi agent" từ dữ liệu tổng hợp **không được phép**.
- Bài báo phải nêu **giới hạn phạm vi** này một cách nổi bật (không phải trong ghi chú chân trang).

Đây là một trong những lý do `RESEARCH_ROADMAP.md` §11 mục 5 nói: *"Không có claim
'đánh giá trên agent thật' trừ khi Phase B đã tạo ra một đồ thị."*

---

# 9. Checklist kiểm chứng Phase 1 (22 giờ)

Đây là checklist từ `DATASET_FEASIBILITY.md` §11. Nó là **việc của tác giả** và cần được làm
**trước khi** bắt đầu viết phần đánh giá.

| # | Hành động | Công sức | Kết quả | Ngày |
|---|---|---|---|---|
| 1 | Đọc tài liệu TaintBench / NeuroTaint; xác định DCPG là **nhân quả** hay **thời gian** | 3 h | Quyết định ứng viên dùng được hay không | 2027-02-08 |
| 2 | Xác minh URL + giấy phép của SNAP, Graph500, DIMACS, Loc-BitGraph | 2 h | Xác nhận bộ so sánh cho baseline | 2027-02-12 |
| 3 | Tải một dataset trajectory (τ-bench hoặc ToolBench) và soi schema thật | 3 h | **Bản ghi `structure_verified = YES` đầu tiên** | 2027-02-12 |
| 4 | Xác định PACE có phát hành đồ thị provenance không | 1 h | Có thể có lối tắt cho Phase B | 2027-02-19 |
| 5 | Đặc tả ba nút của bộ sinh trên giấy | 4 h | Thiết kế sẵn sàng trước khi viết mã | 2027-02-19 |
| 6 | Prototype bộ sinh trên đồ thị nhỏ; kiểm chứng ground truth | 8 h | Rủi ro Route 1 được giảm | 2027-02-26 |
| 7 | Cập nhật `DATASET_CATALOG.csv` với `structure_verified` cho dataset đã soi | 1 h | Ma trận không còn toàn bộ LOW-confidence | 2027-02-26 |

**Tổng: ~22 giờ.** Nhỏ so với rủi ro mà nó loại trừ.

---

# 10. Bài tập (10 bài, kèm đáp án)

**Bài 10.1.** Một dataset có `structure_verified = NO` nhưng `access_status = AVAILABLE_AND_VERIFIED`.
Bạn được phép khẳng định trong bài báo rằng nó có cấu trúc DAG không?

<details><summary>Đáp án</summary>

**Không.** Hai trạng thái này nói về hai điều khác nhau:
- `access_status = AVAILABLE_AND_VERIFIED` ⇒ **kho phân giải được**, giấy phép và lần push cuối đã xác nhận. Đây là khả năng *truy cập*, không phải *nội dung*.
- `structure_verified = NO` ⇒ cấu trúc **chưa** được soi trực tiếp.

Việc bạn có thể khẳng định chỉ là: *"kho này tồn tại và có giấy phép X"*. Bạn **không** thể viết "nó là DAG" hay "nó có N bản ghi" hay "nó có nhãn cạnh" — trừ khi bạn đã tải về và soi.

Đây là quy tắc từ `DATASET_FEASIBILITY.md` §1: *"Nếu không thể kiểm tra trực tiếp dữ liệu, không được khẳng định cấu trúc hoặc số lượng bản ghi."*
</details>

**Bài 10.2.** Tại sao R5 (ground-truth reachability) là "ràng buộc gắn nhất" nhưng lại **không** phải ràng buộc chí mạng?

<details><summary>Đáp án</summary>

Vì R5 thường **có thể tự tính**: nếu dataset có R2 (DAG), R3 (nhãn) và R7 (nhân quả đáng tin), thì ground truth suy ra bằng brute force trên đồ thị cỡ vừa.

Nó chí mạng khi dataset thiếu R3 hoặc R7 — vì lúc đó, brute force tính được cái gì? Nó tính được "khả đạt theo đồ thị", nhưng đồ thị đó **không mô hình hoá luồng dữ liệu thật** ⇒ chứng nhận vắng mặt là vô nghĩa.

Vì vậy R5 là "gắn nhất" theo nghĩa: nó là điều kiện mà bạn có thể **tự tạo ra**, nhưng chỉ khi R2+R3+R7 đã có. Đó chính là logic trong `DATASET_FEASIBILITY.md` §2.
</details>

**Bài 10.3.** Giả sử bạn lấy một trajectory gồm các lời gọi `call_1 … call_5` và dựng cạnh
`call_i → call_{i+1}`. Agent thực tế: `call_3` đọc một file mà `call_1` đã ghi, còn `call_2` đọc
một file hoàn toàn khác. Hãy chỉ ra một truy vấn mà đồ thị trajectory trả `TRUE` nhưng thực tế
**không** có luồng dữ liệu.

<details><summary>Đáp án</summary>

Truy vấn \((call_1, call_3, \mathcal{P})\): đồ thị có cạnh `call_1 → call_2 → call_3` nên trả `TRUE`. Thực tế `call_2` không tiêu thụ gì từ `call_1`, nên **không** có đường đi dữ liệu từ `call_1` tới `call_3`.

Đây chính là hiện tượng `DATASET_FEASIBILITY.md` §3 mô tả: *"truy vấn khả đạt trả TRUE cho các cặp không có luồng dữ liệu thực tế. Đối với một chứng nhận vắng mặt, điều này là chí mạng."*

**Điểm mấu chốt về nghịch đảo:** một chứng nhận vắng mặt từ đồ thị đúng không bảo đảm gì cho hệ
thống thật; nhưng một chứng nhận vắng mặt từ đồ thị **sai** thì bảo đảm **điều sai**. Đó là
hướng không đảo ngược được.
</details>

**Bài 10.4.** Hãy nêu ba lý do vì sao đánh giá phải có **cả hai** họ dataset: benchmark đồ thị
tiêu chuẩn **và** DAG có nhãn tổng hợp.

<details><summary>Đáp án</summary>

1. **Tương thích với tài liệu.** Các baseline (DLCR, SEA 2025, Landmark) đều được đánh giá trên benchmark chuẩn. Nếu bạn chỉ dùng dữ liệu tổng hợp, so sánh với các bài trước là **không hợp lệ** — reviewer sẽ hỏi "so với kết quả đã công bố thì sao?".
2. **Đo đúng thứ cần đo.** Benchmark chuẩn **thiếu chiều nhãn (R3)** — mà toàn bộ khó khăn của một chỉ mục âm-đúng-đắn có ràng buộc nhãn nằm ở chiều nhãn. Chỉ dùng chuẩn ⇒ đo sai.
3. **Kết luận phải chỉ rõ dựa vào họ nào.** `FINAL_RESEARCH_FRAMEWORK.md` §18: *"Bài báo phải nói rõ kết luận nào dựa vào họ nào."*

Nguyên văn: *"Báo cáo chỉ benchmark chuẩn sẽ đo sai thứ; báo cáo chỉ tổng hợp sẽ không so sánh được. Cả hai đều bắt buộc."*
</details>

**Bài 10.5.** Vì sao hook **H2 (bộ nạp ngữ cảnh)** quan trọng hơn hook **H4 (hàm gọi công cụ)**
để tạo cạnh nhân quả?

<details><summary>Đáp án</summary>

Vì H4 chỉ cho biết **công cụ nào** được gọi — mà thứ tự gọi không phải là phụ thuộc dữ liệu. H2 cho biết **những nội dung nào thực sự được đưa vào ngữ cảnh** của một bước — đó mới là quan hệ "bước này tiêu thụ thông tin do bước kia tạo ra", tức là **định nghĩa cạnh của đồ thị nguồn gốc dữ liệu**.

Nếu bạn chỉ hook H4, bạn sẽ tái tạo chính xác lỗi mà R7 cảnh báo: cạnh thời gian bị nhầm là cạnh nhân quả.

Ngắn gọn: **H2 là nơi sinh cạnh; H4 chỉ là nơi sinh nhãn.**
</details>

**Bài 10.6.** Tại sao nút "kích thước tích số nhãn" (knob #1) lại mang tải khoa học cao nhất?

<details><summary>Đáp án</summary>

Vì nó **chính là RQ5**, và RQ5 là câu hỏi có thể **giết** dự án.

`FINAL_RESEARCH_FRAMEWORK.md` §7: *"RQ5 là câu hỏi có thể giết dự án. Nó cố tình là một câu hỏi nghiên cứu, không phải một giả định."* Giả định A3 (tập khả đạt đủ nhỏ) là **giả định gánh trọng** cho claim *đồ thị*, và nó **phải được đo, không được giả định**.

Và `ALGORITHM_REVIEW.md` §4 nói: đo trước, viết định lý sau — vì phép đo quyết định lý thuyết nào đáng viết. Nếu antichain bị thổi phồng, T2 (không gian dưới bậc hai) không thể chứng minh, và bạn đã tiết kiệm hàng tuần.

Tóm lại: knob #1 quyết định **liệu đề tài còn là D-A/D-B hay phải thành D-C**.
</details>

**Bài 10.7.** Giả sử bạn sinh đồ thị tổng hợp với nhãn i.i.d., đo thấy antichain bị thổi phồng, và
viết *"ràng buộc nhãn phá hủy chế độ sound-partial"*. Hãy chỉ ra lỗi phương pháp và viết lại câu đó
cho đúng.

<details><summary>Đáp án</summary>

**Lỗi phương pháp:** bạn đã dùng một đồ thị tổng hợp **không mô phỏng hình dạng agent và tương
quan nhãn**. Với nhãn i.i.d., tích số nhãn bị thổi phồng một cách **nhân tạo**, không phải do ràng
buộc nhãn. Kết luận đó **không có thông tin** — và `FINAL_RESEARCH_FRAMEWORK.md` §18 nói thẳng:
*"hoặc một kết luận âm trên RQ5 là không có thông tin"* nếu thiếu mô hình hoá hình dạng agent.

**Viết lại cho đúng**, có hai cách tùy bạn có dữ liệu thật hay không:

- *Nếu có đồ thị instrumented:* "Trên các đồ thị tổng hợp có mô phỏng hình dạng agent và tương
  quan nhãn (chỉ số fidelity F1–F4 đạt …), kích thước antichain tăng theo … ; trên đồ thị agent
  được instrument, cùng phép đo cho …". Kèm **giới hạn phạm vi** rõ ràng.

- *Nếu không có:* "Trên đồ thị tổng hợp có nhãn i.i.d., kích thước antichain bị thổi phồng. **Đây
  không phải bằng chứng** rằng ràng buộc nhãn phá hủy chế độ sound-partial, vì đồ thị này không
  mô phỏng hình dạng agent hay tương quan nhãn. Việc kiểm chứng trên đồ thị agent thật là
  **tương lai**."

Chú ý: cách viết thứ hai **vẫn là một kết quả hợp lệ** (một phát hiện về hành vi của bộ sinh),
miễn là không bị trình bày quá mức.
</details>

**Bài 10.8.** Vì sao chỉ số fidelity cần được **chọn ngưỡng trước khi đo**?

<details><summary>Đáp án</summary>

Vì nếu chọn ngưỡng sau khi thấy kết quả, đó là **p-hacking** (làm nghiên cứu theo hướng có lợi cho kết quả mong muốn) — và reviewer thành thạo sẽ nhận ra. Ví dụ: bạn đo được F1 lệch 45 %, rồi đặt ngưỡng "50 %" để kết luận "fidelity đạt".

Đây là cùng tinh thần với **tiền đăng ký** (pre-registration) mà `GO_NO_GO_DECISION.md` §5 áp dụng cho kill criteria K1–K5: quyết định viết ra **trước** khi có dữ liệu, để quyết định không bị áp lực chi phí chìm.

Hãy ghi ngưỡng vào kế hoạch thực nghiệm **trước** khi chạy phép đo đầu tiên.
</details>

**Bài 10.9.** Nếu Phase B trượt, hãy liệt kê **ba** tuyên bố mà bạn **không được** đưa ra trong bài
báo.

<details><summary>Đáp án</summary>

Bất kỳ điều nào sau đây cũng **không** được đưa ra:

1. **"Đánh giá trên agent thật"** hoặc bất kỳ biến thể nào ("trên các luồng thực thi thật", "trên dữ liệu triển khai"). `RESEARCH_ROADMAP.md` §11 mục 5: *"Không có claim 'đánh giá trên agent thật' trừ khi Phase B đã tạo ra một đồ thị."*
2. **Bất kỳ tuyên bố nào về S-2 (độ trung thực mô hình)** — vì không có dữ liệu thật để đo. `FINAL_RESEARCH_FRAMEWORK.md` §12.1 nói đây là thuộc tính **thực nghiệm**.
3. **Bất kỳ tuyên bố nào về "chỉ số fidelity đạt X"** — không có đồ thị agent thật để so, nên fidelity **không tính được**.

Và **điều bắt buộc phải nói**: một đoạn giới hạn phạm vi nổi bật, nói rằng phần agent là **tương lai**
và đánh giá hiện tại dựa trên đồ thị tổng hợp. Đây không phải sự khiêm tốn — đây là **điều kiện để
bài báo được chấp nhận**.
</details>

**Bài 10.10.** `DATASET_FEASIBILITY.md` nói số dataset có bất kỳ thuộc tính nào ở mức tin cậy `HIGH`
là **0**. Điều đó có nghĩa gì cho chất lượng bằng chứng của toàn bộ phần dữ liệu?

<details><summary>Đáp án</summary>

Nghĩa là **phần dữ liệu hiện chưa có một bằng chứng nào ở mức cao** — mọi thứ đều là `LIKELY` (độ tin cậy
`LOW`) hoặc `UNVERIFIED`. Đây là hệ quả trực tiếp của việc audit **không tải dataset về**.

**Hai hệ quả thực hành:**

1. **Đây là khoản nợ có hạn, không phải vĩnh viễn.** `DATASET_FEASIBILITY.md` §11 nói rõ: ma trận
   yêu cầu hiện tại là **tạm thời (provisional)** và **phải được kiểm chứng lại** trong Phase 1
   bằng cách soi thật. Checklist 22 giờ ở Mục 9 chính là để **thực hiện** điều đó.

2. **Bài báo phải phản ánh đúng mức độ bằng chứng.** Nếu bạn viết "chúng tôi đánh giá trên 7
   dataset công khai", đó là sai — bạn **không** đánh giá trên chúng; bạn đánh giá trên **đồ thị
   tổng hợp** và (nếu có) **một** đồ thị agent được instrument. Hãy mô tả đúng những gì bạn thật sự
   dùng.

**Bài học rộng hơn:** đây là ví dụ về việc một audit trung thực tạo ra **khoảng trống** thay vì
tạo ra **kết quả giả**. Nếu audit đã "xác minh" 7 dataset một cách hời hợt, đề tài sẽ khởi đầu
với một nền tảng dữ liệu **sẽ sụp đổ giữa chừng** — và tệ hơn, một reviewer sẽ không tin
những gì bạn nói.
</details>

---

# 11. Vấn đề cần tác giả quyết định

Tài liệu này **không** đổi hướng nghiên cứu và **không** đổi đánh giá rủi ro dữ liệu. Các
điểm dưới đây là những chỗ tôi ghi lại để tác giả quyết định — tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **V-5** | **Ngưỡng fidelity** (Mục 8.2) | Ngưỡng quyết định tuyên bố synthetic có đại diện hay không; phải được chọn **trước** khi đo | (a) Dựa trên F1 (phân bố tích số nhãn) với dải ±20 % về phân vị trung vị; (b) dựa trên một thang tổng hợp của F1–F4; (c) chỉ báo cáo mô tả, không đặt ngưỡng (khi đó đừng dùng từ "fidelity đạt") |
| **V-6** | **Có nên commit Phase B hay không** | `DATASET_FEASIBILITY.md` nói Route 2 là **OPTIONAL**, hạn mức 2 tuần; `RECOMMENDED_DIRECTION.md` §6 khuyến nghị (c) = (a)+(b) | (a) Commit (b) theo hạn mức 2 tuần ở Tuần 33–34; (b) bỏ (b) và chấp nhận bài đồ thị thuần; (c) commit (b) nhưng chỉ trên **một** môi trường (τ-bench) để giảm rủi ro thời gian |
| **V-7** | **Mức độ trung thực của nhãn trong Phase B** | Nếu bạn gán nhãn `pii` bằng một bộ phân loại heuristic, bạn đã **vi phạm tiền đề A6** (gán nhãn sound) | (a) Gán nhãn thủ công trên một tập nhỏ, kiểm tra độ chính xác; (b) Gán nhãn bằng rule đơn giản và **công bố** đó là heuristic; (c) Chỉ dùng nhãn **cấu trúc** (`tool.<category>`) vốn không cần phân loại — nhưng khi đó bạn mất nhãn `pii`/`credential` và bài báo phải nói rõ |
| **V-8** | **Xử lý mâu thuẫn `access_status` của PromptBench** | Catalog ghi `github_status = ACCESS_BLOCKED` nhưng `access_status = RESTRICTED_ACCESS` — hai cột mâu thuẫn | Sửa catalog cho nhất quán (đây là việc sửa dữ liệu, cần tác giả xác nhận vì nó đụng tới tệp audit đã commit) |
| **V-9** | **Có nên cập nhật `DATASET_CATALOG.csv` ngay trong Phase 1 không?** | Checklist 22 giờ yêu cầu cập nhật `structure_verified`, nhưng tệp này thuộc Phase 11 của audit đã commit | (a) Cập nhật và ghi log thay đổi; (b) Tạo bản sao Phase 1 riêng; (c) Cập nhật kèm hàng "verified_by / verified_at" mới |

---

# Nguồn tham khảo

Tất cả các tệp dưới đây nằm trong kho `D:\NCKH\AI_SECURITY_RESEARCH_2027\`. Đường dẫn tương đối tính
từ thư mục gốc của kho.

| # | Đường dẫn tương đối | Cái gì lấy từ đó |
|---|---|---|
| 1 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` | Kết luận 20/7/0; §1 kỷ luật bằng chứng (inspected vs metadata only); §2 bảy yêu cầu R1–R7; §3 trajectory ≠ provenance; §4 đánh giá từng dataset; §5 ma trận yêu cầu; §6 hai tuyến đã cam kết + bảng nút điều khiển; §7 benchmark tiêu chuẩn; §8 phán quyết khả thi; §10 mục chưa xác minh; §11 checklist 22 giờ |
| 2 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_CATALOG.csv` | 20 dòng, 28 cột: tên, loại, DOI bài báo, kho, giấy phép, `access_status`, `structure_verified`, `structure_note` |
| 3 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_REQUIREMENT_MATRIX.csv` | Ma trận 20 ứng viên × 9 thuộc tính: `MET`/`LIKELY`/`UNVERIFIED`/`NOT_MET` + bằng chứng + mức tin cậy |
| 4 | `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_ACCESS_VERIFICATION.csv` | Trạng thái truy cập theo từng nguồn |
| 5 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` | §9.1 mô hình đồ thị (cơ sở của R1–R7); §13 giả định A1–A7; §15–16 yêu cầu dữ liệu; §18 họ dataset trong đánh giá + đe dọa "không mô phỏng hình dạng agent" + chỉ số fidelity; §12.1 S-1/S-2 |
| 6 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` | Cổng G5 (PASS như phát hiện tiêu cực); K5 (hạn 2027-03-05); §3 phản chứng C5 |
| 7 | `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` | P2 (bộ sinh ở Tuần 11–14); P4 (Tuần 33–34 instrumentation, hạn mức 2 tuần); §11 mục 5 (không có claim agent thật nếu thiếu Phase B) |
| 8 | `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` | §4 "đo kích thước antichain trước khi viết T2/T3"; §5 baseline còn thiếu |
| 9 | `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` | GAP-05 (bằng chứng AUTHOR_CONFIRMED); GAP-06 (chưa có chỉ số chung); §6 "điều đã giải quyết" |
| 10 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/RECOMMENDED_DIRECTION.md` | §6 rủi ro dữ liệu là cấu trúc; khuyến nghị (c) = (a)+(b) với (a) là sàn |
| 11 | `11_RESEARCH_FOUNDATION_AUDIT/08_RESEARCH_DIRECTIONS/ALTERNATIVE_DIRECTIONS.md` | Nhánh Alt-4a/Alt-4b khi K5 kích hoạt |
| 12 | `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` | TTP: đo được recall chéo phiên 100 % → 3 %; bản companion đưa về 100 % khi bật kênh bàn giao có instrumentation — cơ sở cho hook H6 |
| 13 | `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` | Mô hình đồ thị và ký hiệu dùng chung |
| 14 | `14_RESEARCH_STARTER_KIT_VI/06_NEN_TANG_AI_SECURITY.md` | Bảng thuật ngữ song ngữ |

## Trích dẫn bên ngoài

| Mã | Tài liệu | DOI / định danh | Tình trạng |
|---|---|---|---|
| **[CSUR25]** | Zhang, C.; Bonifati, A.; Özsu, M. T. *Indexing Techniques for Graph Reachability Queries.* ACM Computing Surveys 58(6), Art. 156, 2025. | `10.1145/3776737` | Nguồn tuyên bố tỉ lệ khả đạt thực tế rất thấp (dùng cho knob #2) |
| **[TTP26]** | Andre Byrd (tác giả đơn). *Transitive Taint Propagation for Shared Agent State* (3 bản Zenodo, 2026). | `10.5281/zenodo.20786402` / `20793383` / `20838847`; SSRN `10.2139/ssrn.6973658` | Đã đọc toàn văn; số đo recall chéo phiên 100 % → 3 % |
| **[TODS21]** | Yangjun Chen, Gagandeep Singh. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. | `10.1145/3451159` | **ABSTRACT_ONLY** |
| **[RLC23]** | Chao Zhang, Angela Bonifati, Hugo Kapp, Vlad Ioan Haprian, Jean-Pierre Lozi. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. | `10.1109/icde55515.2023.00013`, arXiv `2203.08606` | Đã đọc toàn văn |
| **[IFCA23]** | Yue Pang, Lei Zou, Yu Liu. *IFCA: Index-Free Community-Aware Reachability Processing Over Large Dynamic Graphs.* ICDE 2023, pp. 2220–2234. | `10.1109/icde55515.2023.00172` | **METADATA_ONLY** |

### Ghi chú về các mục chưa xác minh

| Mục | Tình trạng | Cách đối chiếu |
|---|---|---|
| DOI bài báo của **MCP-Universe** | **CHƯA XÁC MINH** — catalog không có cột DOI cho mục này | Tra `MASTER_LITERATURE_DATABASE.csv`; nếu không có, **đừng trích dẫn DOI** cho tới khi tìm được |
| Cấu trúc thật của **tất cả** 20 dataset | **CHƯA XÁC MINH** — `structure_verified = NO` cho cả 20 | Phase 1, checklist Mục 9 (22 giờ) |
| Việc **PACE** có phát hành đồ thị provenance không | **CHƯA XÁC MINH** | `DATASET_FEASIBILITY.md` §11 mục 4 — 1 giờ |
| URL + giấy phép của **SNAP / Graph500 / DIMACS / Loc-BitGraph** | **CHƯA XÁC MINH** — đánh dấu `ACCESS_BLOCKED` dù "well known and publicly available" | Phase 1, checklist Mục 9 mục 2 |
| Có **tồn tại** benchmark công khai nào là DAG nhân quả đa nhãn không | **CHƯA XÁC MINH** (audit không tìm thấy trong lượt này) | Tìm kiếm bổ sung ở Phase 1; nếu vẫn không có, GAP-05 đứng vững |
| `access_status` của **PromptBench** | **MÂU THUẪN** giữa hai cột của catalog | Sửa catalog — xem V-8 |
