# 13 — SỔ RỦI RO VÀ TIÊU CHÍ GIẾT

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

## 0. Cách dùng tài liệu này

Một sổ rủi ro chỉ có giá trị nếu nó **thay đổi hành vi**. Vì vậy:

1. **Mỗi rủi ro phải có một "tín hiệu cảnh báo sớm"** — một dấu hiệu quan sát được **trước** khi
   rủi ro xảy ra. Rủi ro không có tín hiệu cảnh báo sớm là một mối lo lắng, không phải rủi ro.
2. **Mỗi rủi ro phải có một chủ sở hữu** — trong dự án một-người, đó là bạn, nhưng viết rõ
   "tác giả" vẫn có tác dụng: nó biến "chúng ta sẽ xem" thành "tôi sẽ làm, vào thời điểm này".
3. **Mỗi rủi ro phải có một hành động giảm thiểu cụ thể** — không phải "cẩn thận hơn".
4. **Tiêu chí giết K1–K5 được trích nguyên văn** từ
   `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §5.

> **Trạng thái các định lý:** **T1** (soundness), **T2** (đặc trưng không gian), **T3** (cận
> dưới), **T4** (chi phí khấu hao), **T5** (tính cực đại của ngữ nghĩa ba giá trị) đều là
> **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH NÀO TỒN TẠI**. Tài liệu này **không** viết lời chứng
> minh cho chúng, và không coi bất kỳ định lý nào là cơ sở đã xác lập.

---

## Mục lục (Table of Contents)

- [0. Cách dùng tài liệu này](#0-cách-dùng-tài-liệu-này)
- [1. Cách ghi một rủi ro](#1-cách-ghi-một-rủi-ro)
- [2. Sổ rủi ro đầy đủ](#2-sổ-rủi-ro-đầy-đủ)
  - [2.1. Rủi ro kỹ thuật (technical risk)](#21-rủi-ro-kỹ-thuật-technical-risk)
  - [2.2. Rủi ro dữ liệu (data risk)](#22-rủi-ro-dữ-liệu-data-risk)
  - [2.3. Rủi ro phạm vi (scope risk)](#23-rủi-ro-phạm-vi-scope-risk)
  - [2.4. Rủi ro thời gian (time risk)](#24-rủi-ro-thời-gian-time-risk)
  - [2.5. Rủi ro giá trị (validity risk)](#25-rủi-ro-giá-trị-validity-risk)
  - [2.6. Rủi ro liêm chính học học (academic-integrity risk)](#26-rủi-ro-liêm-chính-học-học-academic-integrity-risk)
- ](#3-tiêu-chí-giết-k1k5-điều-kiện-phép-đo-quy-tắc-quyết-định)
  - [3.1. Văn bản gốc](#31-văn-bản-gốc)
  - ](#32-bảng-điều-kiện-phép-đo-quy-tắc-quyết-định)
  - [3.3. Hạn: hai bảng, và cách xử lý](#33-hạn-hai-bảng-và-cách-xử-lý)
- [4. Kế hoạch dự phòng theo nhánh và điều kiện chuyển](#4-kế-hoạch-dự-phòng-theo-nhánh-và-điều-kiện-chuyển)
- [5. Kịch bản "bỏ APEX hoàn toàn"](#5-kịch-bản-bỏ-apex-hoàn-toàn)
- [6. Mẫu rà soát rủi ro hằng tuần](#6-mẫu-rà-soát-rủi-ro-hằng-tuần)
- [7. Bài tập (8 bài, kèm đáp án)](#7-bài-tập-8-bài-kèm-đáp-án)
- [8. Vấn đề cần tác giả quyết định](#8-vấn-đề-cần-tác-giả-quyết-định)
- [Nguồn tham khảo](#nguồn-tham-khảo)

---

# 1. Cách ghi một rủi ro

**Định nghĩa 1.1 (Rủi ro).** Một **sự kiện chưa xảy ra** có xác suất đủ lớn để thay đổi kế hoạch,
kèm **hậu quả** đo được được.

Ba điều kiện:

1. **Sự kiện chưa xảy ra.** Nếu nó đã xảy ra, nó không phải rủi ro — nó là một sự kiện trong quá
   khứ, và bạn cần một *kế hoạch ứng phó*, không phải một *kế hoạch giảm thiểu*.
2. **Xác suất đủ lớn.** Một rủi ro có xác suất 2 % trong 15 tháng gần như không đáng ghi. Ngưỡng
   thực tế: **≥ 10 %** trong toàn bộ giai đoạn.
3. **Hậu quả đo được.** "Không tốt" không phải hậu quả. "Mất 4 tuần và phải đổi tiêu đề bài"
   là hậu quả.

**Bảy trường bắt buộc:**

| Trường | Ý nghĩa | Ví dụ |
|---|---|---|
| **Mã** | Định danh ngắn để tra cứu nhanh | `R-T-03` |
| **Mô tả** | Sự kiện, một câu | "Định nghĩa ngữ nghĩa ba giá trị không khớp với triển khai" |
| **Xác suất** | Cao / Trung bình / Thấp / Rất thấp | "Trung bình" |
| **Tác động** | Mức độ thiệt hại nếu xảy ra | "Cao — phải viết lại §3, mất ~2 tuần" |
| **Giảm thiểu** | Hành động cụ thể, đã lên lịch | "§3 của `07` sẽ đóng vai trò đặc tả chuẩn; mọi đổi ngữ nghĩa phải sửa cả đặc tả lẫn mã" |
| **Tín hiệu cảnh báo sớm** | Dấu hiệu quan sát được **trước** | "Harness báo `UNKNOWN` ở > 30 % truy vấn trên cả 4 họ ngôn ngữ" |
| **Chủ sở hữu** | Ai hành động | "Tác giả" |

**Về xác suất:** tôi dùng **bốn mức**, không phải phần trăm. Phần trăm tạo cảm giác giả
khoa học. Định nghĩa của từng mức:

| Mức | Định nghĩa |
|---|---|
| **Rất thấp** | < 5 % trong toàn bộ dự án |
| **Thấp** | 5–15 % |
| **Trung bình** | 15–40 % |
| **Cao** | > 40 % |

**Một lỗi thường gặp:** ghi rủi ro là "việc làm hơn dự kiến". Đó không phải rủi ro — đó là **hiện
tượng bình thường**. Rủi ro là những thứ **gây ra tổn thất cấu trúc**: mất định hướng, mất
kết quả, mất uy tín.

---

# 2. Sổ rủi ro đầy đủ

## 2.1. Rủi ro kỹ thuật (technical risk)

| Mã | Mô tả | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| **R-T-01** | **T1 không chứng minh được** — lập luận soundness không thể làm nghiêm ngặt cho họ nhãn mạnh nhất | Trung bình | **Rất cao** — mất đóng góp kiến tạo chính; bài báo chỉ còn là mô tả thiết kế | (a) Thiết kế soundness như **điều kiện kiểm tra được** (điều kiện thiết kế + bất biến), không như định lý cần chứng minh ngay; (b) giới hạn T1 theo họ nhãn, dùng fallback ladder của `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` §2; (c) giữ T1 ở dạng **PROPOSED** trong mọi văn bản | Bản nháp lời chứng minh vướng ở một bước quá **hai tuần** liên tiếp mà không rõ hướng giải | Tác giả |
| **R-T-02** | **Âm tính giả** — chỉ mục trả `FALSE` khi thực ra có đường đi thỏa mãn | Thấp (đã giảm) | **Rất cao** — mất toàn bộ ý nghĩa của CAR và mọi metric khác | (a) Oracle **độc lập** (brute-force DFS, không dùng lại mã APEX); (b) **hai** cài đặt oracle độc lập; (c) mỗi `FALSE` phải có **witness** tái lập được; (d) `Soundness rate` phải = 1,0 trước khi báo cáo bất kỳ metric nào | Bất kỳ một lần `Soundness rate` < 1,0 trong bất kỳ lần chạy nào | Tác giả |
| **R-T-03** | **Ngữ nghĩa ba giá trị không khớp triển khai** — đặc tả trong `07` và hành vi mã khác nhau | Trung bình | Cao — mọi kết luận soundness mất hiệu lực | (a) `07` §3 là **đặc tả chuẩn duy nhất**; (b) mọi đổi ngữ nghĩa phải sửa **cả** đặc tả **lẫn** mã **lẫn** test; (c) `property-based testing` với Hypothesis như `11` §5 | Test đặc tả và test mã cho kết quả khác nhau trên cùng một đầu vào | Tác giả |
| **R-T-04** | **Chi phí chèn bùng nổ** dưới chế độ chèn đối địch | Trung bình | Trung bình — có thể chuyển từ "đóng góp" sang "kết quả âm có điều kiện" | (a) Đo **cả hai** chế độ chèn từ sớm; (b) nếu bùng nổ → báo cáo thành phát hiện, kèm ngưỡng bùng nổ | Độ trễ chèn p99 vượt 10× trung vị ở chế độ đối địch | Tác giả |
| **R-T-05** | **Chi phí xây dựng quá lớn** so với lợi ích ở kích thước thực tế | Trung bình | Trung bình | Đo chi phí xây dựng **riêng**; báo cáo điểm hòa vốn so với brute-force DFS | Chi phí xây dựng > chi phí brute-force trên 10 bản thể hiện liên tiếp ở cấu hình trung | Tác giả |
| **R-T-06** | **Lỗi hiện có tái phát** — F-01 (frontier cũ), F-02 (gộp lớp thiếu xấp xỉ), F-03 (closure cũ) quay lại sau khi sửa lỗi khác | Trung bình | Cao | (a) Bài test **hồi quy** cho mỗi lỗi; (b) `changelog` ghi lỗi + nguyên nhân + bài test tương ứng | Một bài test hồi quy bị xoá/sửa khi tái cấu trúc | Tác giả |
| **R-T-07** | **Baseline không tái lập được** — không thể chạy lại DLCR/SEA/Landmark/GRAIL/DAGGER/DBL đúng như bản gốc | Cao | Cao — mất cơ sở so sánh | (a) Chấp nhận **cài lại (re-implementation)** có ghi rõ; (b) ưu tiên baseline có mã nguồn mở; (c) nếu không tái lập được → báo cáo rõ và **giảm** tuyên bố so sánh | Một baseline chạy > 30 phút không có kết quả, hoặc kết quả không khớp bản gốc | Tác giả |
| **R-T-08** | **Chỉ số fidelity thấp** — bộ sinh tổng hợp không giống đồ thị tác tử thật | Cao | Cao — làm suy yếu mọi kết luận thực nghiệm về đồ thị tác tử | (a) Đo fidelity **luôn**, kể cả khi kết quả xấu; (b) nếu không có đồ thị tác tử thật → nêu rõ **đe dọa độ tin cậy** (the threat to validity) | Không có đồ thị tác tử thật nào để so sánh trước Tuần 26 | Tác giả |

## 2.2. Rủi ro dữ liệu (data risk)

| Mã | Mô tả | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| **R-D-01** | **Không có tập dữ liệu công khai nào phù hợp** — không tập nào có đồ thị nhân quả tác tử **có nhãn cạnh** | Cao | **Rất cao** — mất mục O7 và toàn bộ framing tác tử | (a) `DATASET_FEASIBILITY.md` §6 đã khảo sát; (b) **ba nút điều khiển**: bộ sinh tổng hợp (2–3 tuần), instrumentation (6–10 tuần), hoặc pivot D-B; (c) **K5** là tiêu chí giết ở Tuần 10 | Tuần 10: không có pipeline tổng hợp chạy được **và** không có prototype instrumentation | Tác giả |
| **R-D-02** | **Instrumentation không khả thi** — không thu được DAG nhân quả có nhãn từ phiên tác tử thật | Trung bình | Cao | (a) Đặt giới hạn cứng cho prototype (Tuần 20: chạy được trên 1 hệ thống thật); (b) nếu vượt giới hạn → dừng, chuyển D-B | Prototype vẫn chưa chạy được trên hệ thống thật vào cuối Tuần 20 | Tác giả |
| **R-D-03** | **Bộ sinh tổng hợp không đủ thuyết phục** — reviewer nói "đồ thị nhân tạo, kết quả không đáng tin" | Cao | Trung bình — không chặn, nhưng làm giảm giá trị | (a) Bộ sinh **có tham chiếu** (ground truth công bố, độc lập với oracle); (b) chỉ số fidelity; (c) chạy baseline **trên cùng bộ sinh** — reviewer có thể tự làm lại | Không có chỉ số fidelity nào trong artefact | Tác giả |
| **R-D-04** | **Phân phối nhãn không đại diện** — kết luận về "tích số nhãn" phụ thuộc vào cách gán nhãn | Trung bình | Cao — nếu không đo cả hai chế độ, kết quả âm **không có thông tin** (`08` §7.3) | (a) Đo **cả** i.i.d. **và** tương quan; (b) nêu điều kiện giới hạn | Bài báo chỉ đo một chế độ gán nhãn | Tác giả |
| **R-D-05** | **Truy cập toàn văn bị chặn** — TODS 2021 (paywall) không đọc được toàn văn | Trung bình | Cao — **K1** không thể kết luận chắc chắn, đây là tiêu chí giết | (a) `DECISIVE_PAPERS_REPORT.md` §4.5 liệt kê đường hợp pháp; (b) xin qua thư viện trường; (c) nếu không được, dùng mức **CONDITIONAL** và nêu rõ | Không có quyền truy cập ACM vào đầu Tuần 4 | Tác giả |
| **R-D-06** | **Bản quyền / cấp phép** khi công bố ground truth từ đồ thị tác tử thật | Thấp | Trung bình | Chỉ công bố dữ liệu tổng hợp; với dữ liệu thật, chỉ công bố **đặc trưng đã tổng hợp** hoặc truy cập có kiểm soát | Yêu cầu pháp lý từ chủ sở hữu dữ liệu | Tác giả |

## 2.3. Rủi ro phạm vi (scope risk)

| Mã | Mô tả | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| **R-S-01** | **Phạm vi quá rộng** — cố làm cả 4 họ nhãn × 4 trục × động × một phần × âm đúng đắn cùng lúc | Rất cao | Cao | (a) **Ưu tiên theo điều kiện K1–K5**: nếu K1/K2 kích hoạt → thu hẹp ngay; (b) `07` §3 giữ **một** họ nhãn làm họ chính; (c) phần còn lại là **kết quả phụ** | Cuối Tuần 12, vẫn đang sửa 4 họ nhãn cùng lúc | Tác giả |
| **R-S-02** | **Framing bảo mật quá mờ** — "chứng nhận vắng mặt" bị hiểu là "chứng minh không rò rỉ" | Trung bình | Cao — reviewer bắt lỗi phạm vi | (a) `01` §4.3 tách rõ **S-1** (soundness chỉ mục) vs **S-2** (độ trung thành mô hình); (b) mục riêng nói rõ tiền đề **A6**; (c) nêu rõ phạm vi chỉ là **luồng dữ liệu tường minh**, không phải decision hijacking | Abstract có câu nào dễ bị hiểu sai là đảm bảo không tấn công | Tác giả |
| **R-S-03** | **Tuyên bố novelty quá mạnh** — "chúng tôi là người đầu tiên" | Thấp | **Rất cao** — mất uy tín nếu sai | (a) `NOVELTY_VERIFICATION_REPORT.md` §7 có **công thức tuyên bố được khuyến nghị**; (b) tuyên bố novelty phải có **phạm vi** ("trong kho 900 bài đã khảo sát, trong 4 trục") | Bản thảo chứa "first to" / "đầu tiên" / "chưa ai" | Tác giả |
| **R-S-04** | **Dùng AI tạo sinh nội dung không khai báo** | Trung bình | Rất cao — có thể bị từ chối hoặc thu hồi | (a) Công bố theo chính sách venue; (b) dùng AI **chỉ** để sửa ngữ pháp, không để tạo số liệu hay trích dẫn; (c) mọi trích dẫn **do người tra cứu** | Bản thảo có đoạn văn không ai viết được và không có nguồn | Tác giả |
| **R-S-05** | **Nhiều người cùng làm tác giả** mà phân bổ không rõ | Thấp | Cao — vi phạm quyền tác giả | Chốt trước khi nộp: từng người đóng góp phần nào, theo thứ tự | Bản thảo ghi "tác giả" chung mà không phân định | Tác giả |

## 2.4. Rủi ro thời gian (time risk)

| Mã | Mô tả | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| **R-TM-01** | **Viết lời chứng minh T1 tiêu tốn quá nhiều giờ** | Trung bình | Cao — nuốt mất giai đoạn đánh giá | (a) **Đặt trần giờ**: T1 có ngân sách **60 giờ** (xem `10_KE_HOACH_15_THANG.md`); hết ngân sách → kích hoạt fallback ladder; (b) luôn có "bản nháp T1" để viết bài | Đã dùng 40 giờ mà bản nháp vẫn chưa qua một mục | Tác giả |
| **R-TM-02** | **Baseline chiếm quá nhiều thời gian** (cài đặt lại DLCR/SEA/Landmark/GRAIL/DAGGER/DBL) | Cao | Cao | (a) **Thứ tự ưu tiên**: DLCR và SEA 2025 trước (chúng là đối thủ trực tiếp); sau đó Landmark; GRAIL/DAGGER/DBL chỉ nếu còn thời gian; (b) nếu không đủ, **giảm số baseline** và **ghi rõ** | Cuối Tuần 24 mới tái lập được 2 baseline | Tác giả |
| **R-TM-03** | **Trì hoãn viết bài báo** cho tới cuối | Rất cao | Cao — không kịp sửa sau phản hồi | (a) Mỗi tuần có **mục bài báo** đã viết; (b) `NOTES/` có **đoạn trích** (excerpt) của mỗi §; (c) viết §3 (mô hình) sớm vì nó ổn định nhất | Cuối Tuần 36 mà thư mục bài báo vẫn rỗng | Tác giả |
| **R-TM-04** | **Phụ thuộc vào người khác** — chờ dữ liệu, chờ phản hồi, chờ quyền truy cập | Cao | Cao | (a) **Không bao giờ** để một việc chờ > 5 ngày mà không có kế hoạch B; (b) đặt hạn cụ thể cho mọi yêu cầu bên ngoài | Có yêu cầu bên ngoài đang chờ > 5 ngày | Tác giả |
| **R-TM-05** | **Hết giờ trước khi đạt ngưỡng** — chưa đạt ngưỡng RQ nào ở mốc 36 tháng | Trung bình | **Rất cao** | (a) **Cổng chặn** tại Tuần 36: nếu chưa có ít nhất **một** RQ ở mức PASS → kích hoạt D-D; (b) dự trữ 10 % giờ cho việc này | Cuối Tuần 24 mà chưa có RQ nào đạt 50 % ngưỡng | Tác giả |

## 2.5. Rủi ro giá trị (validity risk)

| Mã | Mô tả | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| **R-V-01** | **Kết luận không khái quát hoá** — đo trên phạm vi hẹp nhưng kết luận rộng | Trung bình | Cao | (a) Mỗi kết luận phải kèm **điều kiện**; (b) dùng ba mẫu kết luận của `10` §8.5.1; (c) mục "Giới hạn đã biết" | Có câu kết luận không chứa từ "trên", "với", "trong phạm vi" | Tác giả |
| **R-V-02** | **Tương quan thay vì nhân quả** — suy ra cơ chế từ tương quan đo được | Trung bình | Cao | Chỉ tuyên bố **tương quan** trừ khi có cơ chế được kiểm chứng bằng ablation | Có câu "do" / "gây ra" cho một hiện tượng chỉ đo tương quan | Tác giả |
| **R-V-03** | **Chọn lọc kết quả (cherry-picking)** — chỉ báo cáo cấu hình thuận lợi | Trung bình | Cao | (a) Báo cáo **toàn bộ** cấu hình, kể cả thua; (b) công bố **điểm hòa vốn**; (c) dữ liệu thô theo từng bản thể hiện trong artefact | Bảng kết quả có hàng bị trống không giải thích | Tác giả |
| **R-V-04** | **Lỗi thống kê** — cỡ mẫu 10, không có kiểm định, nhưng vẫn dùng từ "significant" | Cao | Cao | (a) Cỡ mẫu ≥ 5/cấu hình như mức **tối thiểu**; (b) CI bootstrap cho mọi trung bình; (c) nêu rõ **có** dùng kiểm định hay không và **vì sao**; (d) hiệu chỉnh Holm-Bonferroni khi nhiều so sánh | Trong bảng có cột p-value nhưng không nói có hiệu chỉnh | Tác giả |
| **R-V-05** | **Đe dọa độ nội tại (construct validity)** — `CAR` đo cái khác với cái được tuyên bố | Trung bình | Cao | (a) Định nghĩa CAR một lần, rõ, và **đo nó đúng như định nghĩa**; (b) `08` §7 — CAR là **chỉ số cơ chế**, không phải chỉ số chính | Định nghĩa CAR trong bài khác với định nghĩa trong `10` | Tác giả |
| **R-V-06** | **Đe dọa độ ngoại tại (external validity)** — kết luận về tác tử AI nhưng đo trên đồ thị tổng hợp | Cao | Cao | (a) Nêu rõ **giới hạn**; (b) không gắn kết luận tác tử vào phép đo tổng hợp; (c) framing tác tử là **ứng dụng tiềm năng** nếu không có đồ thị thật | Bản thảo dùng từ "trong thực tế" mà không có đồ thị thật | Tác giả |

## 2.6. Rủi ro liêm chính học học (academic-integrity risk)

Đây là nhóm rủi ro mà tác giả mới **ít nghĩ đến nhất** và **hậu quả nặng nhất**.

| Mã | Mô tả | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| **R-I-01** | **Trích dẫn sai** — DOI hoặc thân phận bài báo không đúng | Trung bình | Cao | (a) Mọi DOI **phải tra cứu lại** trước khi nộp, không sao chép từ tài liệu nội bộ; (b) đối chiếu với `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md`; (c) lưu URL tra cứu cạnh mỗi DOI | Thấy một DOI mà không nhớ đã tra cứu ở đâu | Tác giả |
| **R-I-02** | **Trích dẫn tài liệu nội bộ như bài đã công bố** | Trung bình | Rất cao | Phân biệt rõ: bài **đã công bố** vs bản thảo/preprint/đề tài nội bộ. Bản thảo của tác giả không phải nguồn độc lập | Thấy "chúng tôi đã chứng minh" dẫn tới tài liệu nội bộ | Tác giả |
| **R-I-03** | **Ghi đè lịch sử quyết định** — sửa `GO_NO_GO_DECISION.md` để làm cho quyết định cũ trông đúng | Thấp | Cao | Giữ tài liệu quyết định là **bản ghi lịch sử**; mọi hiệu chỉnh ghi ở tài liệu mới kèm ngày | Muốn sửa một mục trong `GO_NO_GO_DECISION.md` | Tác giả |
| **R-I-04** | **Báo cáo số liệu chưa đo** — viết con số trước khi chạy thực nghiệm | Trung bình | **Rất cao** | (a) **Không** viết con số vào bản thảo cho tới khi nó nằm trong file kết quả; (b) mọi con số phải có dòng trong ma trận truy vết (`12` §6); (c) script sinh bảng từ dữ liệu thô | Có con số trong bản thảo không tìm được trong `results/` | Tác giả |
| **R-I-05** | **Trích dẫn nội dung do AI sinh ra** như nguồn | Thấp | Cao | Mọi nguồn trích phải **do người mở và đọc**; AI có thể gợi ý, không thể là nguồn | Có trích dẫn mà người viết chưa mở file | Tác giả |
| **R-I-06** | **Không công bố giới hạn** — giấu những gì đã biết là chưa đạt | Trung bình | Cao | Mục "Giới hạn đã biết" bắt buộc; mỗi giới hạn kèm "cần gì để khắc phục" | Bản thảo không có mục giới hạn | Tác giả |

### Bảng tổng hợp — 8 rủi ro ưu tiên cao nhất

Nếu chỉ có thể theo dõi 8 rủi ro, hãy theo dõi 8 cái này:

| # | Mã | Rủi ro | Vì sao ưu tiên |
|---|---|---|---|
| 1 | **R-T-01** | T1 không chứng minh được | Quyết định cả đóng góp kiến tạo |
| 2 | **R-D-01** | Không có tập dữ liệu công khai phù hợp | K5, và quyết định framing tác tử |
| 3 | **R-T-02** | Âm tính giả | Làm mất nghĩa của mọi metric |
| 4 | **R-TM-01** | T1 tốn quá nhiều giờ | Nuốt giai đoạn đánh giá |
| 5 | **R-TM-02** | Baseline tốn quá nhiều thời gian | Mất cơ sở so sánh |
| 6 | **R-TM-03** | Trì hoãn viết bài | Không kịp sửa |
| 7 | **R-S-03** | Tuyên bố novelty quá mạnh | Mất uy tín |
| 8 | **R-I-04** | Số liệu chưa đo | Sai lệch khoa học |

---

# 3. Tiêu chí giết K1–K5 — điều kiện, phép đo, quy tắc quyết định

## 3.1. Văn bản gốc

Nguồn: `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` §5
*"Dated kill criteria"* (quyết định ngày 2026-12-04). **Trích nguyên văn, không diễn giải.**

> ### K1 — Prior-art collision (by **end of Week 4**, i.e. 2027-01-01)
>
> **Check:** Read, in full, the three decisive papers:
> - Chen & Singh, *ACM TODS* 2021 (doi `10.1145/3459997` region — verify exact
>   DOI from the corpus) — target: does it characterise the sound-partial regime?
> - Pang et al., *ICDE* 2023 (IFCA) — target: does it support partial variants?
> - Zou et al., TTP, *VLDB* 2025 — target: does it already give certified
>   absence for agents?
>
> **Fire if:** any of the three provides a *sound-negative, partial, dynamic,
> label-constrained* mechanism, or certified agent-level absence.
>
> **Pivot:** D-B (pure graph algorithms — the theory survives as characterisation
> work) or D-C (characterisation of the sound-partial regime, including negative
> results).

> ### K2 — Security-framing redundancy (by **end of Week 4**)
>
> **Fire if:** TTP, Fides, PACE, or another paper in the 900-paper corpus already
> provides certified absence / sound non-leakage for AI-agent flows across
> sessions, at a comparable level of rigour.
>
> **Pivot:** D-B or D-C, with the agent framing deferred to a second paper that
> applies the graph contribution.

> ### K3 — Theoretical infeasibility (by **end of Week 12**, i.e. 2027-03-19)
>
> **Check:** Attempt the soundness proof (T1) and get a *complete* first draft of
> the space characterisation (T2) plus a serious attempt at the lower bound (T3).
>
> **Fire if:** after 12 weeks, the soundness argument cannot even be made
> rigorous, or the lower-bound attempt reveals that the sound-partial regime is
> trivially empty or trivially equivalent to a complete index.
>
> **Pivot:** D-C (pure characterisation, which needs fewer heavy proofs and
> admits negative results as contributions) or D-D (the certification harness and
> tooling — the *unconditional* contribution).

> ### K4 — Label-product emptiness (by **end of Week 12**)
>
> **Check:** Measure the antichain sizes on labelled DAGs. Does the
> label-set lattice stay small?
>
> **Fire if:** measured antichain sizes are super-quadratic in practice — i.e.
> the label product destroys A3.
>
> **Pivot:** D-C, and re-frame the contribution as *"the sound-partial regime is
> empty under label constraints"* — a publishable characterisation/negative
> result, and an honest one.

> ### K5 — Dataset blocker (by **end of Week 10**, i.e. 2027-03-05)
>
> **Check:** Commit to and deliver the synthetic labelled-DAG generator with
> published ground truth (2–3 weeks) **and** make a good-faith attempt at the
> instrumentation route (6–10 weeks).
>
> **Fire if:** by Week 10 neither a working synthetic pipeline nor a credible
> instrumentation prototype exists.
>
> **Pivot:** D-D (harness + generator + specification as the contribution),
> because the synthetic generator *is* the dataset contribution in that branch.

## 3.2. Bảng điều kiện — phép đo — quy tắc quyết định

| # | **Điều kiện kích hoạt** (Fire if — nguyên văn) | **Phép đo** (làm gì, bằng cái gì) | **Quy tắc quyết định** | **Hạn** |
|---|---|---|---|---|
| **K1** | "any of the three provides a *sound-negative, partial, dynamic, label-constrained* mechanism, or certified agent-level absence" | (a) Đọc **toàn văn** từng bài trong ba bài quyết định; (b) điền bảng phán đoết **5 hàng × 9 cột** của `DECISIVE_PAPERS_REPORT.md` §4.1 cho **từng** bài — 5 hàng là: sound-negative / partial / dynamic / label-constrained / certified agent-level absence; (c) trả lời **bằng văn bản** câu hỏi mục tiêu của từng bài ("does it characterise the sound-partial regime?", "does it support partial variants?", "does it already give certified absence for agents?"); (d) lưu trích dẫn **có số trang** | Nếu **có** bất kỳ bài nào khớp ≥ 1 hàng bắt buộc → **K1 kích hoạt** → pivot **D-B hoặc D-C**. Nếu **không** bài nào khớp → K1 **không** kích hoạt, tiếp tục D-A | **Cuối Tuần 4** (nguồn: 2027-01-01) |
| **K2** | "TTP, Fides, PACE, or another paper in the 900-paper corpus already provides certified absence / sound non-leakage for AI-agent flows across sessions, at a comparable level of rigour" | (a) Bộ tiêu chí như K1, **cộng** một hàng đánh giá **"sound non-leakage across sessions"** cho từng bài; (b) rà **toàn bộ** kho 900 bài bằng bộ lọc theo từ khóa: *certified absence*, *sound non-leakage*, *non-interference across sessions*, *agent flow*; (c) đọc bài ứng viên ở mức **abstract + §đóng góp** | Nếu **có** bài nào cung cấp ở mức tương đương → **K2 kích hoạt** → pivot **D-B hoặc D-C**, framing tác tử **hoãn** sang bài thứ hai. Nếu không → framing bảo mật **sống sót** | **Cuối Tuần 4** |
| **K3** | "after 12 weeks, the soundness argument cannot even be made rigorous, **or** the lower-bound attempt reveals that the sound-partial regime is trivially empty or trivially equivalent to a complete index" | (a) Bản nháp **hoàn chỉnh** của lời chứng minh T1; (b) bản nháp **đầy đủ** của T2; (c) nỗ lực **nghiêm túc** cho T3 (không phải ghi chú "khó chứng minh"); (d) nếu có thể: đưa cho **một người đọc khác** đánh giá — đây là phép đo mạnh nhất | Nếu **đáp án vâng** là không cho cả (a) lẫn (c) → **K3 kích hoạt** → pivot **D-C hoặc D-D**. Nếu (a) đã cho một bản nháp hoàn chỉnh **và** (c) cho thấy chế độ **không** rỗng/tương đương → K3 **không** kích hoạt | **Cuối Tuần 12** (nguồn: 2027-03-19) |
| **K4** | "measured antichain sizes are super-quadratic in practice — i.e. the label product destroys A3" | (a) Đo **kích thước antichain** trên DAG có nhãn; (b) trên **5 họ đồ thị** (`DATASET_FEASIBILITY.md` §6); (c) quét dải \(\sigma\) (kích thước bảng chữ cái nhãn), ít nhất **4 giá trị**; (d) **cả hai** chế độ gán nhãn (i.i.d. và tương quan) và **cả hai** chế độ chèn (tôpông và đối địch); (e) vẽ đường cong kích thước so với \(n\) và kiểm tra **mức tăng bậc hai** | Nếu kích thước đo được **siêu bậc hai một cách nhất quán** trên cả 5 họ **và** cả 2 chế độ gán nhãn → **K4 kích hoạt** → pivot **D-C**, định khung lại đóng góp là *"the sound-partial regime is empty under label constraints"*. Nếu kết quả **phụ thuộc** họ đồ thị → **KHÔNG** kích hoạt, nhưng kết luận RQ5 phải theo **mẫu thứ ba** (phụ thuộc) | **Cuối Tuần 12** |
| **K5** | "by Week 10 neither a working synthetic pipeline nor a credible instrumentation prototype exists" | Kiểm tra artefact theo hai mục: (i) **bộ sinh DAG có nhãn** chạy được, có **ground truth công bố**, có thể sinh đồ thị tác tử-hình dạng; (ii) **prototype instrumentation** thu thập được DAG nhân quả có nhãn từ **một** phiên tác tử thật. Cả hai phải **chạy được**, không chỉ "có mã" | Nếu **cả hai** đều không → **K5 kích hoạt** → pivot **D-D** (bộ sinh tổng hợp *là* đóng góp dữ liệu của nhánh đó). Nếu **một** trong hai đạt → K5 **không** kích hoạt | **Cuối Tuần 10** (nguồn: 2027-03-05) |

### Năm điều cần nói thẳng về bảng này

1. **K1 và K2 dùng cùng một hoạt động** — đọc bài. Đừng làm chúng tuần này rồi tuần sau.
2. **K3 có hai con đường kích hoạt.** "Không thể làm nghiêm ngặt" **hoặc** "chế độ rỗng tầm thường /
   tương đương chỉ mục đầy đủ". Đừng đợi con đường thứ hai.
3. **K4 dựa trên ĐO, K3 dựa trên CHỨNG MINH.** Vì vậy K4 **có thể** làm sớm hơn và kết quả K4
   là **đầu vào** cho việc ước lượng K3.
4. **Thân phận bài báo trong bản trích nguyên văn có điểm lệch.** `GO_NO_GO_DECISION.md` §5 K1
   ghi *"Chen & Singh, ACM TODS 2021 (doi `10.1145/3459997` region — verify exact DOI from the
   corpus)"* và *"Zou et al., TTP, VLDB 2025"*. Các tài liệu đã xác minh sau đó cho thấy: DOI
   đúng của Chen & Singh là **`10.1145/3451159`** (`04_TONG_QUAN_TAI_LIEU.md` §6.5 dòng 10;
   `22_DANH_MUC_TAI_LIEU_THAM_KHAO.md`), và TTP là **Andre Byrd (tác giả duy nhất)**,
   **Zenodo preprint 2026**, DOI `10.5281/zenodo.20786402` / `10.5281/zenodo.20793383` /
   `10.5281/zenodo.20838847` — không phải "Zou et al., VLDB 2025".
   → **Thực thi K1 bằng thân phận đã xác minh.** Xem VĐ-3.
5. **K1 nói "ba bài", `RECOMMENDED_DIRECTION.md` §3 nói "bốn bài"** (thêm M2HL, DOI
   `10.14778/3734839.3734840`). Khuyến nghị: đọc **bốn** — chi phí thêm ~3 giờ, và M2HL là
   "người hàng xóm gần nhất" theo CSUR §5.1. Xem VĐ-2.

## 3.3. Hạn: hai bảng, và cách xử lý

| Tiêu chí | `GO_NO_GO_DECISION.md` §5 | `RECOMMENDED_DIRECTION.md` §4 | Ghi chú |
|---|---|---|---|
| **K1** | Cuối Tuần 4 (2027-01-01) | Cuối Tuần 4 | **Khớp** |
| **K2** | Cuối Tuần 4 | Cuối Tuần 4 | **Khớp** |
| **K3** | Cuối Tuần 12 (2027-03-19) | **Cuối Tuần 16** | ⚠️ Khác |
| **K4** | Cuối Tuần 12 | **Cuối Tuần 26** | ⚠️ Khác |
| **K5** | Cuối Tuần 10 (2027-03-05) | **Cuối Tuần 34** | ⚠️ Khác |

**Quy tắc xử lý (đã được khuyến nghị trong `09_PHUONG_PHAP_NGHIEN_CRU.md` VĐ-11):**

1. **Giữ hạn sớm của `GO_NO_GO_DECISION.md`** vì đó là quyết định **đã ký** ngày 2026-12-04 và
   nó **ràng buộc** bạn.
2. **Ghi rõ** lựa chọn này trong `REVISED_DECISION.md` (Tuần 4) — tài liệu kế tiếp được
   `GO_NO_GO_DECISION.md` §8 chỉ định.
3. **Phân biệt K3 và K4 theo bản chất**: K4 = ĐO (làm sớm được), K3 = CHỨNG MINH (cần lâu
   hơn). Nên lấy Tuần 12 làm **điểm kiểm tra sớm** cho K3, còn quyết định chính thức ở Tuần 16.

**Ánh xạ sang lịch 15 tháng** (`10_KE_HOACH_15_THANG.md`): lịch bắt đầu **07/12/2026**, chạy 65
tuần. Lộ trình gốc (`RESEARCH_ROADMAP.md`) bắt đầu 04/01/2027, chạy 52 tuần. Do đó:

| Tiêu chí | Tuần của lộ trình gốc | Ngày mốc của lộ trình gốc | Tuần của lịch 15 tháng | Ngày mốc thực tế (đặt hạn nộp) |
|---|---|---|---|---|
| **K1, K2** | Tuần 4 | 2027-01-01 (Thứ Sáu) | Tuần 5–6 | **23/01/2027** (Thứ Sáu, Tuần 6) |
| **K5** | Tuần 10 | 2027-03-05 (Thứ Sáu) | Tuần 14–15 | **26/03/2027** (Thứ Sáu, Tuần 15) |
| **K3, K4** | Tuần 12 | 2027-03-19 (Thứ Sáu) | Tuần 16–17 | **02/04/2027** (Thứ Sáu, Tuần 17) |

**Đặt hạn vào Thứ Sáu của tuần tương ứng, không phải Chủ nhật** — để có thời gian viết
`REVISED_DECISION.md` vào cuối tuần.

---

# 4. Kế hoạch dự phòng theo nhánh và điều kiện chuyển

Bốn nhánh từ `RECOMMENDED_DIRECTION.md` §3 và `ALTERNATIVE_DIRECTIONS.md`. Chi tiết về **nội
dung** của mỗi nhánh (đóng góp còn lại, tuyên bố phải bỏ, thay đổi tiêu đề/abstract, reviewer
nào chấp nhận) nằm ở `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md`. Ở đây là **cơ chế chuyển**.

## 4.1. Bảng điều kiện chuyển

| Từ | Sang | **Điều kiện chuyển (trigger)** | Phải hoàn tất trước khi chuyển | Việc bị bỏ |
|---|---|---|---|---|
| **D-A** | **D-B** | (K2 kích hoạt) **hoặc** (K5 một phần: có bộ sinh tổng hợp nhưng không có instrumentation thật) | Viết lại tiêu đề, abstract, phần ứng dụng; xoá mọi tuyên bố về an toàn hệ thống thật; giữ O1–O6 nguyên vẹn | O7, framing tác tử, mọi tuyên bố "trong thực tế" |
| **D-A / D-B** | **D-C** | (K1 kích hoạt) **hoặc** (K3 kích hoạt) **hoặc** (K4 kích hoạt) | Viết lại tiêu đề, abstract; phát biểu H3; **hoàn thành đủ N-1…N-7** trong `12` §4.2 | Tuyên bố "tồn tại chỉ mục sound-partial" (phần kiến tạo) |
| **D-A / D-B / D-C** | **D-D** | (K3 kích hoạt **và** H3 không đo được) **hoặc** (K5 kích hoạt) | Viết lại tiêu đề, abstract; **đóng gói artefact** thành sản phẩm chính; viết mục "Giới hạn đã biết" | Mọi tuyên bố về sự tồn tại của chỉ mục APEX |

## 4.2. Quy trình chuyển nhánh — 5 bước, 1 tuần

Đây là quy trình để bạn **không** lãng phí 3 tuần để "chuyển hướng" (đây là cách phổ biến
nhất để một dự án chết âm thầm).

| Bước | Việc | Thời gian | Artefact |
|---|---|---|---|
| **1** | Ghi **một trang** "Vì sao chuyển": trích nguyên văn điều kiện kích hoạt, trích dẫn nguồn | 1 giờ | `NOTES/PIVOT_YYYY-MM-DD.md` |
| **2** | **Xoá trước, viết sau.** Lập danh sách "tuyên bố phải bỏ" và "tuyên bố phải giữ" — dán lên tường | 2 giờ | Bảng 2 cột |
| **3** | Viết lại **tiêu đề + abstract** (giữ trong ≤ 200 từ) | 3 giờ | Bản thảo mới |
| **4** | Điều chỉnh **cấu trúc** bài báo theo nhánh mới (bảng mục lục ở `14`) | 4 giờ | Bản thảo |
| **5** | Cập nhật **ma trận truy vết** (`12` §6) — các dòng không còn liên quan bị đánh dấu "không dùng" | 2 giờ | Ma trận |
| | **Tổng** | **~12 giờ** | |

**Quy tắc:** bạn **không** chuyển nhánh giữa chừng mà không làm đủ 5 bước. Một nhánh chuyển
dở dang tệ hơn cả không chuyển — vì nó giữ **cả hai** các loại tuyên bố, và reviewer sẽ chỉ ra
điều đó.

## 4.3. Ngân sách chuyển nhánh

| Nhánh | Ngân sách giờ chuyển | Nguồn | Ghi chú |
|---|---|---|---|
| D-A → D-B | 12 giờ | Dự trữ 10 % của `10_KE_HOACH_15_THANG.md` | Rẻ nhất — chỉ bỏ framing |
| D-A/B → D-C | 20 giờ | Dự trữ + giờ của giai đoạn đánh giá bị giảm | Cần đo thêm để đủ N-1…N-7 |
| * → D-D | 30 giờ | Dự trữ + giai đoạn đánh giá | Tốn nhất — phải đóng gói artefact |

**Điều kiện:** ngân sách chuyển nhánh **chỉ được dùng sau khi** tiêu chí giết đã kích hoạt
và quyết định đã được **ghi** vào `NOTES/PIVOT_*.md`. Không dùng để "tinh chỉnh" khi chưa
quyết định.

---

# 5. Kịch bản "bỏ APEX hoàn toàn"

Đây là phần mà ít tài liệu nào dám viết, nhưng nó **bắt buộc** phải có — vì nếu bạn không có
kịch bản này, bạn sẽ **không bao giờ** bỏ APEX, dù bằng chứng đã nói rõ phải bỏ.

## 5.1. Bốn dấu hiệu cho thấy nên bỏ APEX hoàn toàn

Đây là **cảnh báo sớm**, không phải tiêu chí giết chính thức. Nếu **hai** trong bốn dấu hiệu
này đồng thời xảy ra và vẫn còn sau Tuần 26, bạn nên kích hoạt D-D **vĩnh viễn**.

| # | Dấu hiệu | Tại sao đó là dấu hiệu bỏ |
|---|---|---|
| **S-1** | **Không một lần nào** APEX trả `FALSE` một cách **đúng** trên một bản thể hiện thực tế — tức `Soundness rate` = 1,0 nhưng tỉ lệ `FALSE` **≈ 0** trên mọi cấu hình | Nếu chỉ mục **không bao giờ** nói "không", nó không cung cấp giá trị gì so với brute-force. Đây là trường hợp tệ nhất: sound nhưng vô dụng. Nó **không** phải "kết quả âm" — nó là **một thứ không có ý nghĩa** |
| **S-2** | Chi phí **xây dựng + bảo trì** của APEX **luôn** lớn hơn brute-force DFS ở mọi cấu hình đã khảo sát | Điểm hòa vốn không tồn tại → chỉ mục không có lợi thế thực nghiệm |
| **S-3** | Mọi lời chứng minh T1 đều dừng ở **cùng một bước** suốt 6 tuần liên tiếp, dù đã thử nhiều hướng | Đây là dấu hiệu của một bài toán **không đúng** cho cách tiếp cận hiện tại, không phải của một người chưa đủ sức |
| **S-4** | Đọc xong tài liệu định hướng, bạn **không thể** phát biểu vì sao APEX khác DLCR ở mặt lý thuyết ngoài "tôi dùng bộ tiêu chí khác" | Khi bạn không nói được sự khác biệt về nguyên lý, đóng góp kiến tạo không tồn tại — và đó là sự thật, không phải cảm xúc |

## 5.2. Bỏ APEX hoàn toàn nghĩa là gì

| Giữ | Bỏ |
|---|---|
| **O1** — ngữ nghĩa ba giá trị, đặc tả thực thi được | Chỉ mục APEX |
| **O5** — bộ chứng nhận vi sai (differential harness), **vô điều kiện** | Mọi tuyên bố về không gian, khấu hao, hiệu quả của APEX |
| **Bộ sinh DAG có nhãn** với ground truth công bố | T1–T5 (giữ ở dạng **đề xuất trong phụ lục**, hoặc xoá) |
| **Thư viện baseline** tái lập được (DLCR, SEA 2025, Landmark, …) | Framing tác tử khỏi tiêu đề (giữ ở §"ứng dụng tiềm năng") |
| **Kết quả đo kích thước antichain** (O6) nếu đủ N-1…N-7 | O7 (thể hiện trên tác tử) |

## 5.3. Vì sao đây không phải thất bại

`GO_NO_GO_DECISION.md` §7 nói rõ:

> *"If K1–K5 all fire, the project does **not** end. The fallback is D-D — the differential
> certification harness plus the published reference semantics plus the synthetic generator.
> That branch is *unconditional*: it does not depend on the index existing, only on the
> semantics being specified and the harness detecting real defects (F-01/F-02/F-03). And it has
> detected them already."*

**Và một điểm cần nhấn mạnh:** D-D là **giá trị thực, có người dùng thật**. Một harness chứng
nhận vi sai cho monitor runtime là thứ mà người khác — nghiên cứu viên hệ thống, kỹ sư an
toàn — **dùng được ngay**. Và trong lịch sử nghiên cứu, nhiều bài báo hệ thống được trích dẫn
nhiều nhất **không phải** vì thuật toán mới, mà vì **công cụ đo** mới.

**Câu hỏi tự kiểm tra:** *"Nếu tôi bỏ APEX, còn lại gì trong repo mà người khác muốn dùng?"*
— Nếu câu trả lời là "một harness và một bộ sinh", bạn **đã có** một bài báo.

---

# 6. Mẫu rà soát rủi ro hằng tuần

**Thời lượng: 45 phút, mỗi Chủ nhật.** Ghi vào `NOTES/RISK_REVIEW_YYYY-Www.md`.
Nếu tuần nào bỏ qua, đó là tín hiệu sớm của R-TM-03 (trì hoãn).

## 6.1. Mẫu

```markdown
# Rà soát rủi ro — Tuần NN (dd/mm – dd/mm/yyyy)

Người rà soát: Tác giả
Tổng giờ dự kiến trong tuần: 30 h
Còn lại từ ngân sách dự trữ: ___ / 180 h

## 1. Trạng thái tiêu chí giết
| Tiêu chí | Hạn (lộ trình gốc) | Hạn thực tế | Trạng thái | Ghi chú |
|---|---|---|---|---|
| K1 | Cuối Tuần 4 | 23/01/2027 | ☐ Chưa đến hạn / ☐ Đang thực hiện / ☐ Kích hoạt / ☐ Không kích hoạt | |
| K2 | Cuối Tuần 4 | 23/01/2027 | | |
| K3 | Cuối Tuần 12 | 02/04/2027 | | |
| K4 | Cuối Tuần 12 | 02/04/2027 | | |
| K5 | Cuối Tuần 10 | 26/03/2027 | | |

## 2. Rủi ro trong sổ — trạng thái tuần này
| Mã | Tín hiệu cảnh báo sớm có xuất hiện? | Mức thay đổi (↑/=/↓) | Việc phải làm tuần này |
|---|---|---|---|
| R-T-01 | | | |
| R-T-02 | | | |
| R-T-03 | | | |
| R-T-04 | | | |
| R-T-05 | | | |
| R-T-06 | | | |
| R-T-07 | | | |
| R-T-08 | | | |
| R-D-01..R-D-06 | | | |
| R-S-01..R-S-05 | | | |
| R-TM-01..R-TM-05 | | | |
| R-V-01..R-V-06 | | | |
| R-I-01..R-I-06 | | | |

## 3. Cổng chặn giai đoạn
- Cổng chặn tuần này: ___
- Đã đạt chưa: ☐ Có  ☐ Không
- Nếu không: hành động khắc phục + hạn: ___

## 4. Ba việc lớn tuần tới
1.
2.
3.

## 5. Câu hỏi bắt buộc (trả lời bằng văn bản)
- Có tín hiệu cảnh báo sớm nào mới xuất hiện không? Nêu tên mã.
- Có rủi ro nào đã **chuyển từ "Trung bình" sang "Cao"** không? Vì sao?
- Tuần này tôi đã **không** làm gì để giảm rủi ro nào? (Câu này thường trả lời "không" — đó
  là lúc cần thay đổi thói quen.)
- Nếu phải bỏ một việc tuần tới để cứu một việc khác, tôi bỏ việc nào? Tại sao?

## 6. Số liệu tuần này
- Giờ thực tế dùng: ___ h (so với kế hoạch 30 h)
- Bài báo: mục nào đã viết xong? ___
- Kiểm thử: số bản thể hiện chạy: ___; `Soundness rate`: ___
```

## 6.2. Bốn câu hỏi bắt buộc — vì sao chúng hiệu quả

| Câu hỏi | Vì sao hiệu quả |
|---|---|
| **"Có tín hiệu cảnh báo sớm nào mới xuất hiện không?"** | Buộc bạn nhìn vào **tín hiệu**, không vào cảm xúc. Cảm xúc ("tôi lo") không dự đoán được; tín hiệu ("`UNKNOWN` > 30 %") thì có. |
| **"Có rủi ro nào chuyển từ Trung bình sang Cao không?"** | Buộc bạn **cập nhật xác suất** mỗi tuần. Một sổ rủi ro không được cập nhật là một sổ rủi ro chết. |
| **"Tuần này tôi đã không làm gì để giảm rủi ro nào?"** | Đây là câu hỏi **hiệu quả nhất** trong bốn câu. Nếu bạn trả lời "không" — và bạn sẽ trả lời "không" — bạn đang lãng phí toàn bộ sổ rủi ro. |
| **"Nếu phải bỏ một việc để cứu việc khác, bỏ việc nào?"** | Buộc bạn **nói thẳng** thứ tự ưu tiên. Đây là câu hỏi dẫn tới quyết định pivot trước khi nó trở thành khủng hoảng. |

---

# 7. Bài tập (8 bài, kèm đáp án)

**Bài 13.1.** Viết lại rủi ro "T1 khó chứng minh" theo bảy trường ở [§1](#1-cách-ghi-một-rủi-ro),
với xác suất và mức tác động được bảo vệ bằng lập luận.

<details><summary>Đáp án</summary>

```markdown
| Mã | Mô tả | XS | Tác động | Giảm thiểu | Tín hiệu cảnh báo sớm | Chủ sở hữu |
|---|---|---|---|---|---|---|
| R-T-01 | T1 (soundness) không thể chứng minh cho họ nhãn mạnh nhất — lập luận
  không đóng được | Trung bình | Rất cao — mất đóng góp kiến tạo chính;
  bài báo chỉ còn là mô tả thiết kế + kiểm chứng thực nghiệm | (a) Thiết kế
  soundness như ĐIỀU KIỆN kiểm tra được (điều kiện thiết kế + bất biến kiểm tra
  được), không như định lý cần chứng minh ngay; (b) giới hạn phạm vi T1 theo
  họ nhãn, dùng fallback ladder Monotone → Conjunctive → Singletons của
  _SUP_14_PHUONG_AN_DU_PHONG_LABEL.md §2; (c) giữ T1 ở dạng PROPOSED trong MỌI văn bản,
  kể cả khi trình bày miệng | Bản nháp lời chứng minh vướng ở MỘT bước quá
  hai tuần liên tiếp mà không rõ hướng giải — hoặc đã dùng 40/60 giờ ngân
  sách mà vẫn chưa qua được một mục | Tác giả |
```

**Bảo vệ xác suất "Trung bình" (15–40 %):**

- **Không phải "Cao"** (> 40 %) vì: `FINAL_RESEARCH_FRAMEWORK.md` §10 ghi T1 là **PROPOSED**
  với một điều kiện soundness đã được đặc tả; và có **bằng chứng thực nghiệm** (2 314 077 bản
  thể hiện, `Soundness rate` = 1,0 trên các bản thể hiện đã thử). Tức là hướng tiếp cận
  **có dấu hiệu khả thi** — nếu hoàn toàn không có dấu hiệu, xác suất sẽ cao hơn.
- **Không phải "Thấp"** (5–15 %) vì: lời chứng minh soundness cho chỉ mục một phần có nhãn là
  bài toán **khó**, và dự án này đã cấp phạm vi rất hẹp (`10_` và `11_` đều ghi rõ đây là
  đề xuất, chưa chứng minh). Tác giả duy nhất, yếu toán, chưa có kinh nghiệm nghiên cứu — đó là
  ba yếu tố làm tăng xác suất thất bại.

**Bảo vệ tác động "Rất cao":** vì T1 là **điều kiện cần** cho tuyên bố âm đúng đắn, và âm đúng
đắn là **tên của đề tài** ("Sound Absence Certificates"). Nếu mất nó, đóng góp kiến tạo rỗng
→ chỉ còn lại thiết kế + kiểm chứng thực nghiệm, và nhánh chuyển là D-C hoặc D-D.

**Điểm then chốt của bản ghi này:** giảm thiểu (a) là **thay đổi thiết kế**, không phải "cố
gắng hơn". Và giảm thiểu (c) — "giữ T1 ở dạng PROPOSED trong mọi văn bản" — là biện pháp
**rẻ nhất và hiệu quả nhất** trong toàn bộ sổ rủi ro này.

</details>

**Bài 13.2.** Bạn đang ở Tuần 8. Đọc xong hai bài quyết định: Chen & Singh (TODS 2021) và IFCA
(2023). Cả hai đều là **tĩnh**, **đầy đủ**, và (TODS 2021) ràng buộc theo **tập nhãn**. Bạn chưa
đọc TTP. K1 có kích hoạt không? Lý do?

<details><summary>Đáp án</summary>

**K1 KHÔNG kích hoạt (chưa), nhưng bạn đang ở vùng nguy hiểm.** Lý do:

**Phân tích theo điều kiện kích hoạt của K1** (nguyên văn): *"any of the three provides a
**sound-negative, partial, dynamic, label-constrained** mechanism, or certified agent-level
absence."*

| Bài | sound-negative | partial | dynamic | label-constrained | Kết luận |
|---|---|---|---|---|---|
| Chen & Singh, TODS 2021 | ❌ (đầy đủ) | ❌ | ❌ (tĩnh) | ✅ (tập nhãn) | Không khớp |
| IFCA (Pang et al., ICDE 2023) | ❌ (không nhãn, index-free) | ❌ | ✅ | ❌ | Không khớp |
| TTP (Andre Byrd) | **Chưa đọc** | | | | **Chưa biết** |

**Lý do K1 chưa kích hoạt:** điều kiện là "**any of the three**" — và hai bài đã đọc đều
**không** khớp bất kỳ hàng bắt buộc nào. Đặc biệt:

- **Chen & Singh** là **đầy đủ** (complete) — không "partial". Nó là **tĩnh** — không "dynamic".
  Nó ràng buộc theo tập nhãn — nhưng thiếu "partial" và "dynamic" nên **không** khớp điều
  kiện (điều kiện đòi *cả* bốn thuộc tính trong cùng một cơ chế, không phải từng thuộc tính
  riêng lẻ).
- **IFCA** là **dynamic** nhưng **index-free** và **không có nhãn**.

**Nhưng — đây là phần quan trọng của câu trả lời:** TTP là bài có khả năng cao nhất là
**"certified agent-level absence"** — đúng mục tiêu câu hỏi thứ ba của K1. Nếu TTP **đã** cung
cấp certified absence cho agent, K1 **có thể** kích hoạt qua nhánh thứ hai.

**Vậy bạn phải làm gì ở Tuần 8?**

1. **Đẩy TTP lên đầu tiên.** Không phải đọc nó "sau nữa". Nó là **một** trong ba bài quyết
   định, và nó là ứng viên mạnh nhất.
2. **Điền bảng 5 hàng × 9 cột** (`DECISIVE_PAPERS_REPORT.md` §4.1) cho TTP **ngay khi đọc
   xong**, với trích dẫn **có số trang**.
3. **Trả lời bằng văn bản**: *"does it already give certified absence for agents?"* — không phải
   chỉ đánh dấu ☐/☒.
4. **Ghi tiến độ vào `NOTES/CHECKPOINT_*.md`** để Tuần 12 còn biết bạn đã làm gì.
5. **Không** trì hoãn: hạn thực tế cho K1/K2 là **23/01/2027**.

**Cảnh báo thêm:** còn **bốn dấu hiệu** trong bảng trên mà bạn phải ghi rõ vì có thể bị
reviewer chất vấn:

- TODS 2021 ràng buộc theo **tập nhãn** (label-SET-constrained) — đây là **họ nhãn mạnh hơn**
  `Conjunctive` của bạn. Nếu TODS 2021 có thêm một lớp "partial + dynamic" mà bạn chưa thấy
  trong abstract, K1 có thể kích hoạt. → **Phải đọc toàn văn**, không chỉ abstract.
- TODS 2021 **bị paywall** → nếu bạn không đọc được toàn văn, bạn **không** thể kết luận K1
  không kích hoạt một cách chắc chắn. Ghi rõ giới hạn này vào `REVISED_DECISION.md`.

**Bài học:** K1 không kích hoạt **một phần** không phải "K1 không kích hoạt". Hãy ghi
"chưa đủ căn cứ" chứ không ghi "không kích hoạt", cho tới khi cả ba bài đã đọc.

</details>

**Bài 13.3.** Bạn viết trong bản thảo: *"Trên toàn bộ bộ dữ liệu, APEX nhanh hơn DLCR 3,2×."*
Hãy chỉ ra rủi ro nào trong sổ này mà câu đó vi phạm, và viết lại câu cho đúng.

<details><summary>Đáp án</summary>

**Vi phạm ít nhất 3 rủi ro:**

| Rủi ro | Vì sao vi phạm |
|---|---|
| **R-V-01** (kết luận không khái quát hoá) | "toàn bộ bộ dữ liệu" — bộ dữ liệu nào? Nếu là bộ sinh tổng hợp trên 5 họ đồ thị, thì đó là **phạm vi hẹp** và phải nói rõ. |
| **R-V-03** (chọn lọc kết quả) | "toàn bộ bộ dữ liệu" đòi hỏi bạn đã đo **mọi** cấu hình và báo cáo cả những cấu hình thua. Nếu có cấu hình DLCR thắng, câu này sai. |
| **R-V-04** (lỗi thống kê) | "3,2×" mà không có CI, không nói cỡ mẫu, không nói có kiểm định hay không. |
| **R-I-04** (số liệu chưa đo) | Nếu con số "3,2×" chưa nằm trong `results/`, đây là **sai lệch khoa học** — không phải rủi ro, mà là lỗi nghiêm trọng. |
| **R-V-06** (đe dọa độ ngoại tại) | Nếu "bộ dữ liệu" là tổng hợp, không được gắn kết luận "nhanh hơn" vào tác tử AI thật. |

**Viết lại đúng:**

> *"Under the low-reachability, low-selectivity configurations on our synthetic
> `layered_agent` family, APEX had lower total cost than DLCR in 9 of 10 random instances
> (median speedup 3,2×; 95 % bootstrap CI on the median: [2,6×, 4,0×]). This effect was
> consistent across 7 of 10 configurations; in 2 configurations DLCR was cheaper in 10/10
> instances. All measurements are on synthetic graphs, not on real agent provenance graphs;
> we make no claim about real deployments."*

**Phần nào là bắt buộc:**
1. **Phạm vi** ("trên cấu hình X, họ đồ thị Y").
2. **Cỡ mẫu và tính nhất quán** ("9/10 bản thể hiện", "7/10 cấu hình").
3. **Các trường hợp thua** ("2 cấu hình DLCR rẻ hơn 10/10").
4. **CI** và **cỡ hiệu ứng**.
5. **Giới hạn ngoại tại** ("trên đồ thị tổng hợp, không phải đồ thị tác tử thật").

**Và theo `12` §5, nhãn mức độ bằng chứng cho câu này là: CÓ BẰNG CHỨNG MỘT PHẦN** — không
phải "ĐÃ XÁC MINH", vì có điều kiện và cỡ mẫu hạn chế.

**Điểm bài học:** câu gốc nghe **mạnh** hơn câu viết lại. Đó là điều làm cho nó **nguy hiểm**.
Một tuyên bố không kiểm tra được là một tuyên bố yếu — và ở đây, câu gốc còn **sai**.

</details>

**Bài 13.4.** Bạn đã ở Tuần 22, hết ngân sách 60 giờ cho T1 mà bản nháp vẫn chưa đóng được mục
nào. Hãy viết quyết định của bạn, gồm: trạng thái K3, và hành động cụ thể.

<details><summary>Đáp án</summary>

**Đánh giá K3:** Chưa **chính thức** kích hoạt — vì hạn K3 là Tuần 12 của lộ trình gốc (đã
qua) nhưng bạn đang trên lịch 15 tháng (Tuần 22 tương ứng lộ trình gốc khoảng Tuần 19).
Tuy nhiên, về mặt **thực chất**, bạn đang ở trạng thái mà K3 được thiết kế để bắt: *"the
soundness argument cannot even be made rigorous"*.

**Đây là điểm phải nói rõ:** nếu hạn K3 đã qua mà bạn chưa quyết định, đó là **vi phạm
tiêu chí giết** — chính `RESEARCH_ROADMAP.md` §11 mục 5 nói: *"Continue past a fired kill
criterion without writing the pivot decision. The cost of pivoting late is the whole project."*

**Vậy quyết định:**

```markdown
QUYẾT ĐỊNH — Tuần 22 (lịch 15 tháng)

1. TRẠNG THÁI K3: K3 được coi là KÍCH HOẠT (sớm).
   Lý do: điều kiện "soundness argument cannot even be made rigorous" đã đúng
   sau 60 giờ. Không kích hoạt vì hạn lịch — mà vì điều kiện nội dung.

2. NHÁNH MỚI: D-C (đặc trưng hóa / kết quả âm), với D-D làm sàn.
   Bỏ: tuyên bố "tồn tại chỉ mục sound-partial" (phần kiến tạo).
   Giữ: O1 (ngữ nghĩa ba giá trị), O3 (đặc trưng + cận dưới), O5 (harness),
        O6 (đánh giá kích thước antichain).

3. HÀNH ĐỘNG CỤ THỂ (thứ tự):
   a. Hôm nay: viết `NOTES/PIVOT_2027-XX-XX.md` (1 trang, theo 5 bước §4.2).
   b. Trong 2 ngày: lập bảng "tuyên bố phải bỏ / phải giữ" (2 cột).
   c. Trong 3 ngày: viết lại tiêu đề + abstract theo D-C.
   d. Trong 4 ngày: điều chỉnh cấu trúc bài báo theo `_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md`.
   e. Trong 2 ngày: cập nhật ma trận truy vết.
   Tổng: ~12 giờ (ngân sách chuyển D-A→D-C = 20 giờ).

4. T1: giữ ở dạng PROPOSED. Chuyển sang phụ lục "Các đề xuất lý thuyết chưa chứng minh",
   nêu rõ điều kiện soundness ĐÃ ĐƯỢC ĐẶC TẢ và ĐÃ ĐƯỢC KIỂM CHỨNG THỰC NGHIỆM.
   KHÔNG viết lời chứng minh giả.

5. ĐIỀU KIỆN KỸ THUẬT ĐỂ D-C SỐNG: phải đạt đủ N-1…N-7 trong `12` §4.2
   (5 họ đồ thị, 2 chế độ gán nhãn, 2 chế độ chèn, dải σ rộng, điều kiện giới hạn,
   chỉ số fidelity hoặc đe dọa độ tin cậy). Nếu không đủ → chuyển D-D.

6. ĐIỀU KIỆN HỒI: nếu sau khi pivot sang D-C, một lời chứng minh T1 hoàn chỉnh
   xuất hiện trong ≤ 40 giờ tiếp theo → có thể quay lại D-A, nhưng KHÔNG được
   quay lại nếu điều đó làm chậm việc đo antichain (đó là điều kiện sống của D-C).
```

**Vì sao đây là câu trả lời tốt:**
- Nó **không né** — nó nói rõ K3 kích hoạt **sớm** vì điều kiện nội dung đã đúng.
- Nó **ghi** quyết định (điều mà `RESEARCH_ROADMAP.md` §11 yêu cầu).
- Nó có **hành động cụ thể, có ngày**.
- Nó có **điều kiện hồi** (nhưng có ràng buộc chống việc quay lại để trì hoãn).
- Nó **không** viết lời chứng minh giả cho T1.

</details>

**Bài 13.5.** Viết "kịch bản bỏ APEX hoàn toàn" theo [§5](#5-kịch-bản-bỏ-apex-hoàn-toàn): nêu bốn
dấu hiệu, và nói rõ bạn sẽ giữ gì, bỏ gì, và vì sao đó không phải thất bại.

<details><summary>Đáp án</summary>

**Bốn dấu hiệu (như đã liệt kê, kèm phép đo cụ thể):**

| # | Dấu hiệu | Phép đo cụ thể |
|---|---|---|
| **S-1** | APEX **không bao giờ** trả `FALSE` đúng một cách hữu ích | Tỉ lệ `FALSE` đúng (tức `FALSE` mà oracle xác nhận) trên tổng số truy vấn: nếu ≈ 0 ở mọi cấu hình → S-1. Đo ở **tất cả** 5 họ đồ thị và **cả** 4 họ ngôn ngữ |
| **S-2** | Chi phí xây dựng + bảo trì **luôn** > brute-force DFS | So sánh tổng chi phí trên 10 bản thể hiện liên tiếp mỗi cấu hình; nếu thua **mọi** cấu hình → S-2 |
| **S-3** | Mọi lời chứng minh dừng ở cùng một bước | Nhật ký giải pháp: 6 tuần liên tiếp, cùng một bước vướng |
| **S-4** | Không nói được sự khác biệt về nguyên lý so với DLCR | Tự trả lời bằng văn bản: "APEX khác DLCR ở đâu, về nguyên lý?" — nếu câu trả lời chỉ là "dùng bộ tiêu chí khác" → S-4 |

**Giữ / bỏ:**

| Giữ | Bỏ |
|---|---|
| O1 — ngữ nghĩa ba giá trị, đặc tả thực thi được | Chỉ mục APEX |
| O5 — bộ chứng nhận vi sai (differential harness) | Mọi tuyên bố về không gian / khấu hao / hiệu quả của APEX |
| Bộ sinh DAG có nhãn + ground truth công bố | T1–T5 (giữ ở dạng đề xuất trong phụ lục, hoặc xoá) |
| Thư viện baseline tái lập được | Framing tác tử khỏi tiêu đề (giữ ở §"ứng dụng tiềm năng") |
| Kết quả đo kích thước antichain (nếu đủ N-1…N-7) | O7 — thể hiện trên tác tử thật |

**Vì sao không phải thất bại — lập luận ba tầng:**

1. **Tầng kỹ thuật:** `GO_NO_GO_DECISION.md` §7 nói rõ nhánh D-D là **vô điều kiện** — nó không
   phụ thuộc vào việc chỉ mục có tồn tại, chỉ cần ngữ nghĩa được đặc tả và harness phát hiện
   lỗi thật. Và **F-01/F-02/F-03 đã được phát hiện rồi** — đó là bằng chứng rằng harness có
   giá trị, không phải một ý tưởng trên giấy.
2. **Tầng cộng đồng:** một harness chứng nhận vi sai cho monitor runtime là thứ **dùng được
   ngay** bởi nghiên cứu viên hệ thống và kỹ sư an toàn. Trong lịch sử nghiên cứu, nhiều bài
   báo hệ thống được trích dẫn nhiều nhất **không phải** vì thuật toán mới mà vì **công cụ đo**
   mới.
3. **Tầng cá nhân:** bạn vẫn **có** một sản phẩm có giá trị, và bạn đã học được rất nhiều về
   viết lời chứng minh, về thiết kế thực nghiệm, về kiểm chứng vi sai. Đó không phải thời gian
   lãng phí.

**Và điều kiện quan trọng nhất:** bạn chỉ **thực sự** có thể nói "không phải thất bại" nếu
D-D đã được **đóng gói** đủ để người khác dùng: artefact tái lập được từ checkout sạch, log
lỗi có cấu trúc, "Giới hạn đã biết" được ghi rõ.

</details>

**Bài 13.6.** Viết mẫu rà soát rủi ro hằng tuần cho tuần đầu tiên của giai đoạn P1 (Tuần 9
của lịch 15 tháng). Điền sẵn các mục, nhưng **không** điền kết quả — bạn chưa có dữ liệu.

<details><summary>Đáp án</summary>

**Mẫu điền sẵn (đã bỏ các mục có thể điền ngay: ngày, giờ, cổng chặn):**

```markdown
# Rà soát rủi ro — Tuần 09 (07/12/2026 – 13/12/2026)

Người rà soát: Tác giả
Tổng giờ dự kiến trong tuần: 30 h
Còn lại từ ngân sách dự trữ: 180 / 180 h

## 1. Trạng thái tiêu chí giết
| Tiêu chí | Hạn (lộ trình gốc) | Hạn thực tế | Trạng thái | Ghi chú |
|---|---|---|---|---|
| K1 | Cuối Tuần 4 | 23/01/2027 | ☐ Chưa đến hạn | Khởi động đọc 4 bài quyết định từ Tuần 5 |
| K2 | Cuối Tuần 4 | 23/01/2027 | ☐ Chưa đến hạn | Cùng hoạt động đọc với K1 |
| K3 | Cuối Tuần 12 | 02/04/2027 | ☐ Chưa đến hạn | |
| K4 | Cuối Tuần 12 | 02/04/2027 | ☐ Chưa đến hạn | Phép đo có thể làm sớm từ Tuần 20 |
| K5 | Cuối Tuần 10 | 26/03/2027 | ☐ Chưa đến hạn | Bộ sinh tổng hợp: Tuần 13–15 |

## 2. Rủi ro trong sổ — trạng thái tuần này
(Bải 30 dòng R-T-*, R-D-*, R-S-*, R-TM-*, R-V-*, R-I-* — cột "Tín hiệu cảnh báo sớm có
xuất hiện?" để trống ☐ Có / ☐ Không; cột "Việc phải làm tuần này" để trống.)

## 3. Cổng chặn giai đoạn
- Cổng chặn tuần này: Cổng G1 — khung khái niệm và định nghĩa ngữ nghĩa chốt
- Đã đạt chưa: ☐ Có  ☐ Không
- Nếu không: hành động khắc phục + hạn: ___

## 4. Ba việc lớn tuần tới
1.
2.
3.

## 5. Câu hỏi bắt buộc
- Có tín hiệu cảnh báo sớm nào mới xuất hiện không? Nêu tên mã.
- Có rủi ro nào đã chuyển từ "Trung bình" sang "Cao" không? Vì sao?
- Tuần này tôi đã không làm gì để giảm rủi ro nào?
- Nếu phải bỏ một việc tuần tới để cứu một việc khác, tôi bỏ việc nào? Tại sao?

## 6. Số liệu tuần này
- Giờ thực tế dùng: ___ h (so với kế hoạch 30 h)
- Bài báo: mục nào đã viết xong? ___
- Kiểm thử: số bản thể hiện chạy: ___; `Soundness rate`: ___
```

**Điểm quan trọng:** tuần này (Tuần 9 lịch 15 tháng = Tuần 1 của lộ trình gốc) là tuần
**khởi động**, nên:
- **Không rủi ro nào kích hoạt** được kỳ vọng — nhưng bạn **phải** điền cột "Tín hiệu cảnh
  báo sớm" với ☐ Có/☐ Không, kể cả khi không có gì.
- **Cổng G1** là cổng phải đạt: khung khái niệm và định nghĩa ngữ nghĩa chốt. Từ
  `RESEARCH_ROADMAP.md` §6.
- "Ba việc lớn tuần tới" là nơi bạn **cam kết** trước — và đây là nơi ngăn việc trì hoãn
  (R-TM-03).

</details>

**Bài 13.7.** Bạn vừa phát hiện một **âm tính giả** mới trong harness (F-04 chưa từng được ghi
nhận). Hãy viết: (a) đây là loại rủi ro nào, (b) mức tác động, (c) hành động trong 24 giờ tới,
(d) điều này ảnh hưởng thế nào tới K3.

<details><summary>Đáp án</summary>

**(a) Loại rủi ro:** **R-T-02** (âm tính giả). Đây là loại rủi ro kỹ thuật, mức xác suất
"Thấp" (đã giảm nhờ oracle độc lập + bất biến kiểm tra được), nhưng **tác động Rất cao**.

**Một điểm quan trọng:** đây **không** phải "rủi ro mới" theo nghĩa đã xảy ra — đây là rủi ro
đã **hiện thực hoá**. Nó chuyển từ "có thể xảy ra" sang "**đang xảy ra**". Trong sổ rủi ro,
một rủi ro hiện thực hoá phải được nâng lên **mức tác động hiện thực**, và xử lý là ưu tiên
số 1 của tuần.

**(b) Mức tác động:** **Rất cao**, cụ thể:
- `Soundness rate` < 1,0 → theo `12` §2.4, **RQ4 FAIL tuyệt đối**, và mọi metric khác
  (CAR, chi phí chứng nhận, điểm hòa vốn) **mất nghĩa**.
- Mọi tuyên bố "APEX âm đúng đắn" trong bài báo trở thành **không có bằng chứng**.
- Nếu lỗi này ở dạng **âm tính giả cấu trúc** (không phải lỗi cập nhật cục bộ), nó có thể
  phủ nhận luôn **T1** — nghĩa là nó không chỉ là lỗi mã, mà là bằng chứng ngược lại với
  điều kiện soundness.

**(c) Hành động trong 24 giờ tới** (theo thứ tự, **không** làm ngược):

| # | Việc | Giờ | Vì sao thứ tự này |
|---|---|---|---|
| 1 | **Tạo bài test hồi quy tối thiểu** tái hiện đúng âm tính giả (bằng seed + chuỗi thao tác) | 2 h | Trước khi sửa, bạn phải **tái hiện được**. Không tái hiện được = không sửa được |
| 2 | **Thu nhỏ** thành ví dụ tối thiểu (minimal reproducer) | 1 h | Ví dụ tối thiểu đi trong artefact và là tài liệu |
| 3 | Ghi log lỗi **có cấu trúc** (theo `11` §7) | 0,5 h | Đây là artefact cho D-D nếu bạn pivot |
| 4 | **Phân loại nguyên nhân**: thuộc F-01/F-02/F-03 hay một lớp lỗi mới? | 2 h | Quyết định có cần sửa kiến trúc hay chỉ sửa cục bộ |
| 5 | **Sửa** | 4–8 h | |
| 6 | **Chạy lại harness TỪ ĐẦU** | 3 h | Chạy lại toàn bộ, không chạy lại từ điểm hỏng |
| 7 | Cập nhật `changelog`, ma trận truy vết, và bản nháp bài báo | 1 h | |

**Tổng: ~14–18 giờ.**

**Điều KHÔNG được làm trong 24 giờ tới:**
- **Không** sửa nhanh rồi chạy tiếp (bỏ qua việc tái hiện).
- **Không** gỡ bài test đã fail để "làm xanh" CI.
- **Không** đưa kết quả vào bài báo cho tới khi harness chạy lại sạch từ đầu.
- **Không** báo cáo "sửa xong" mà chưa chạy lại toàn bộ.

**(d) Ảnh hưởng tới K3:** Đây là mối liên hệ **quan trọng nhất** của câu này.

K3 nói: *"Fire if: after 12 weeks, the soundness argument cannot even be made rigorous, **or**
the lower-bound attempt reveals that the sound-partial regime is trivially empty..."*

**Ảnh hưởng trực tiếp:**
1. Một âm tính giả là **bằng chứng** rằng lập luận soundness hiện tại **chưa** nghiêm ngặt —
   đó là **điều kiện đầu tiên** của K3. Bạn phải coi K3 là **đang bị đe dọa**.
2. Nhưng **chưa** kích hoạt K3, vì: một âm tính giả **đơn lẻ** có thể là lỗi triển khai (mã sai),
   không phải lỗi thiết kế (đặc tả sai). K3 nói về **lập luận** không nghiêm ngặt, tức là về
   **đặc tả**, không phải về mã.
3. **Phép đo quyết định:** sau khi sửa, hãy hỏi — *"âm tính giả này cho thấy đặc tả sai, hay chỉ
   mã sai?"*
   - Nếu **mã sai**, đặc tả vẫn đúng, K3 **không** bị kích hoạt, và âm tính giả này thành
     **tài liệu chứng minh giá trị của harness** — nên đưa vào bài báo như một ví dụ minh hoạ.
   - Nếu **đặc tả sai**, thì lập luận soundness **chưa** nghiêm ngặt → **K3 kích hoạt** theo
     điều kiện đầu tiên, và bạn phải sửa `07` §3 rồi chứng minh lại từ đầu.
4. **Bổ sung vào `REVISED_DECISION.md`:** ghi lại F-04, nguyên nhên, bài test hồi quy, và
   câu trả lời cho câu hỏi "mã hay đặc tả".

**Điểm bài học:** một âm tính giả **không** phải tin xấu. Nó là thông tin **rẻ nhất** mà bạn có
thể có về tính đúng đắn của thiết kế — và việc bạn **tìm ra nó** chính là bằng chứng rằng
harness hoạt động.

</details>

**Bài 13.8.** Bạn đang ở Tuần 30 của lịch 15 tháng. Tổng giờ đã dùng: 900 h. Ngân sách dự
trữ: 180 h. Bạn **chưa** đạt ngưỡng nào của RQ1–RQ5 đầy đủ, và R-T-01 vẫn ở mức "Trung
bình". Hãy nêu quyết định của bạn với các con số này.

<details><summary>Đáp án</summary>

**Nhận diện tình huống:** bạn đang ở **R-TM-05** — "Hết giờ trước khi đạt ngưỡng". Tín hiệu cảnh
báo sớm của R-TM-05 là *"cuối Tuần 24 mà chưa có RQ nào đạt 50 % ngưỡng"*. Bạn đã vượt qua
tín hiệu đó mà không hành động — đây là dấu hiệu của một sổ rủi ro không được cập nhật.

**Tính toán với các con số:**

| Đại lượng | Giá trị | Nghĩa là gì |
|---|---|---|
| Giờ đã dùng | 900 h | Còn 1 050 h trong tổng 1 950 h (nếu giữ nguyên kế hoạch) |
| Ngân sách dự trữ | 180 h | 30 tuần × 30 h = 900 h còn lại, **trong đó** 180 h là dự trữ |
| Thời gian thực tế còn lại | Tuần 30 → 65 = **35 tuần = 1 050 h** | |
| Cổng chặn | Tuần 36 (theo `10_KE_HOACH_15_THANG.md`) | Còn **6 tuần** để đạt ít nhất một RQ ở mức PASS |

**Quyết định — theo thứ tự ưu tiên:**

**Bước 1: Chấp nhận rằng D-A đã không còn khả thi.** Không có một định lý nào được chứng minh
(T1 chưa xong), và không RQ nào đạt ngưỡng. Giữ D-A là tiêu tốn 900 giờ còn lại cho một
kết quả sẽ không đạt.

**Bước 2: Chọn nhánh theo tiêu chí RQ nào gần đạt nhất.** Đây là quyết định quan trọng
nhất, và nó dựa trên **số liệu**, không cảm xúc:

| Nếu RQ nào gần đạt nhất | Nhánh | Vì sao |
|---|---|---|
| **RQ5** (đo kích thước antichain) | **D-C** | RQ5 chỉ cần **đo** + đủ N-1…N-7; không cần chứng minh. Đo được trong ~120 giờ |
| **RQ2/RQ4** (đo byte, chi phí) | **D-B** | Cần mã ổn định + baseline chạy được; không cần chứng minh |
| **RQ1** (đặc tả + harness) | **D-D** | Đã có sẵn O1 và O5; đóng gói artefact là việc kỹ thuật, không cần nghiên cứu mới |

**Bước 3: Viết quyết định bằng văn bản, ngay hôm nay.** (`NOTES/PIVOT_*.md`, 5 bước §4.2)

**Bước 4: Phân bổ 1 050 giờ còn lại:**

| Mục | Giờ | Ghi chú |
|---|---|---|
| Đo RQ5 (antichain, 5 họ × 2 chế độ nhãn × 2 chế độ chèn) | 120 | Đủ N-1…N-4 |
| Chỉ số fidelity + đe dọa độ tin cậy | 40 | N-5, N-6 |
| Viết bài báo theo nhánh đã chọn | 300 | 6 mục × ~50 h |
| Chạy lại toàn bộ artefact + đóng gói | 90 | |
| Dự trữ còn lại | 180 | **Không** dùng sớm |
| **Còn lại cho sửa sau phản hồi / bổ sung** | **320** | |

**Bước 5: Xác định điều kiện dừng cứng.**

```text
DỪNG CỨNG:
- Hạn nộp: Tuần 61 (theo 10_KE_HOACH_15_THANG.md).
- Từ Tuần 57, KHÔNG nhận thêm thay đổi lớn vào phần kết quả.
- Từ Tuần 58, chỉ sửa lỗi và kiểm tra.
- Nếu đến Tuần 36 (cổng chặn) chưa đạt ít nhất một RQ ở mức PASS:
  chuyển sang D-D (nhánh an toàn, đóng gói artefact).
```

**Bước 6: Cập nhật sổ rủi ro** — nâng R-TM-05 lên mức "Cao" và ghi rõ đã kích hoạt tín hiệu
cảnh báo sớm.

**Điểm quan trọng nhất của câu trả lời này:** với 900 giờ đã dùng và 180 h dự trữ, bạn **không**
thiếu thời gian — bạn thiếu **một quyết định**. 1 050 giờ là **rất nhiều** để viết một bài
đặc trưng hóa hoặc đóng gói một harness. Việc cần sửa không phải lịch, mà là **ghi quyết định
pivot xuống giấy**.

**Và một bài học về sổ rủi ro:** tín hiệu cảnh báo sớm của R-TM-05 đã bật từ Tuần 24. Bạn đã
bỏ qua nó. Đó là **bằng chứng** cho câu hỏi bắt buộc số 3 trong mẫu rà soat: *"Tuần này tôi đã
không làm gì để giảm rủi ro nào?"*. Sổ rủi ro chỉ có giá trị nếu nó **được đọc** — và việc
đọc nó phải là **một việc có lịch**, không phải một ý định tốt.

</details>

---

# 8. Vấn đề cần tác giả quyết định

Tài liệu này **không đổi hướng nghiên cứu**. Những điểm dưới đây được ghi lại để tác giả
quyết định — tôi **không** tự quyết.

| # | Vấn đề | Vì sao cần tác giả quyết định | Các lựa chọn |
|---|---|---|---|
| **VĐ-1** | **Xác suất của R-T-01 (T1 không chứng minh được).** Tôi đặt "Trung bình" (15–40 %). Người đọc có thể thấy đây là lạc quan với một người mới nghiên cứu. | Xác suất ảnh hưởng trực tiếp tới việc bạn có nên kích hoạt fallback ladder (`14` §2) **sớm** hay muộn. | (a) Giữ "Trung bình"; (b) nâng lên "Cao" (> 40 %), tức coi như K3 **gần** kích hoạt và dùng fallback ladder ngay; (c) hạ xuống "Thấp" vì có bằng chứng thực nghiệm mạnh. **Khuyến nghị:** (a), nhưng **ghi trong `NOTES/`** rằng nếu Tuần 30 vẫn không có bản nháp T1 hoàn chỉnh thì nâng lên "Cao" — tức áp dụng mốc bất biến theo thời gian, không theo cảm xúc. |
| **VĐ-2** | **Ai chịu trách nhiệm?** Trong sổ này, "chủ sở hữu" của mọi rủi ro là "Tác giả". Nếu bạn có người hướng dẫn, hãy đổi. | Có người hướng dẫn thì việc rà soát hằng tuần **bắt buộc** hơn, và người hướng dẫn có thể đọc nguyên văn bản thảo — một loại kiểm chứng mà bạn thiếu. | (a) Tác giả tự rà soát; (b) người hướng dẫn rà soát hằng tuần; (c) chia đôi: tác giả ghi, người hướng dẫn đọc. **Khuyến nghị:** (c) nếu có. |
| **VĐ-3** | **Ngân sách giờ cho T1: 60 giờ.** Tôi đặt con số này. Nó phải lớn hơn đủ để có một nỗ lực thật, và nhỏ hơn đủ để bảo vệ giai đoạn đánh giá. | Con số này là **quyết định** và mang tính ràng buộc. | (a) 60 h (đề xuất); (b) 40 h — chặt hơn, bảo vệ đánh giá, nhưng có thể dừng quá sớm; (c) 100 h — rộng hơn, nhưng nuốt mất giai đoạn đánh giá. **Khuyến nghị:** (a), **có** điều kiện dừng cứng và **có** điều kiện hồi. |
| **VĐ-4** | **Hạn thực tế cho K3: Tuần 17 của lịch 15 tháng (02/04/2027) — trong khi hạn chính thức của lộ trình gốc là Tuần 12.** | Hạn thực tế phải **sớm hơn** hạn chính thức để còn thời gian pivot, nhưng **không** sớm hơn quá nhiều. | (a) 02/04/2027 (khuyến nghị); (b) bám sát hạn chính thức — dễ tính nhưng để lại ít buffer; (c) đặt thêm một **điểm kiểm tra sớm** ở Tuần 13 để xem có nên bỏ dời. **Khuyến nghị:** (a) + (c) — một điểm kiểm tra sớm không tốn kém gì nhưng phát hiện vấn đề sớm. |
| **VĐ-5** | **Ngân sách chuyển nhánh (12 / 20 / 30 giờ).** Tôi đặt số này. | Nếu quá nhỏ, bạn sẽ bỏ dở dang; nếu quá lớn, bạn sẽ dùng nó để trì hoãn quyết định. | (a) Giữ 12/20/30; (b) tăng D-D lên 40 h vì đóng gói artefact tốn hơn dự kiến; (c) gắn ngân sách chuyển nhánh vào ngân sách dự trữ 10 %. **Khuyến nghị:** (c) — nó làm cho tổng vẫn đúng 1 950 h, vì `10_KE_HOACH_15_THANG.md` đã tính sẵn 180 h dự trữ. |
| **VĐ-6** | **Ngưỡng "giữ APEX" trong §5.1 (S-1: tỉ lệ `FALSE` đúng ≈ 0).** Đây là một điều kiện **rất** nghiêm. Nếu tỉ lệ `FALSE` đúng thấp nhưng khác 0, APEX vẫn có giá trị (nó **tiết kiệm** việc truy vấn). | Có thể bạn muốn một ngưỡng mềm hơn, ví dụ "tỉ lệ `FALSE` đúng ≥ 5 %". | (a) Giữ nghiêm (≈ 0) — công bằng nhưng có thể quá sớm; (b) mềm thành "≥ 5 % ở ít nhất một cấu hình"; (c) bỏ điều kiện này, chỉ giữ S-2…S-4. **Khuyến nghị:** (b) — nó giữ được ý nghĩa của tín hiệu mà không bị kích hoạt oan bởi một cấu hình đặc biệt. |

</details>

---

# Nguồn tham khảo

Tất cả đường dẫn tương đối so với thư mục gốc `AI_SECURITY_RESEARCH_2027/`.

## Tài liệu trong bộ khởi động (tiếng Việt)

- `14_RESEARCH_STARTER_KIT_VI/01_TONG_QUAN_DE_TAI.md` — §4.3 (S-1/S-2, tiền đề A6), §5 (O1–O7; O5 vô điều kiện)
- `14_RESEARCH_STARTER_KIT_VI/02_BO_KHUNG_NGHIEN_CRU.md` — §4 (O1–O7), §5 (phát biểu RQ1–RQ5 nguyên văn), §5.1 (RQ5 có thể giết chết đề tài; H3), §6 (H1–H5), §11 (VĐ-1…VĐ-5)
- `14_RESEARCH_STARTER_KIT_VI/03_KHOANG_TRONG_VA_TINH_MOI.md` — §11 (VĐ-1…VĐ-6)
- `14_RESEARCH_STARTER_KIT_VI/07_MO_HINH_VA_HUONG_THUAT_TOAN.md` — §3 (điều kiện soundness — đặc tả chuẩn), §7 (`FRESH`), §9 (F-01/F-02/F-03)
- `14_RESEARCH_STARTER_KIT_VI/08_PHUONG_AN_DU_LIEU.md` — §7.3 (đe dọa: kết luận âm không có thông tin), §8 (chỉ số fidelity)
- `14_RESEARCH_STARTER_KIT_VI/09_PHUONG_PHAP_NGHIEN_CRU.md` — §6 (mười quy tắc thực nghiệm), §8 (thống kê), §10.3 (kill criteria như tiền đăng ký), §11 (liêm chính học học), VĐ-10…VĐ-14
- `14_RESEARCH_STARTER_KIT_VI/18_TIEU_CHI_DANH_GIA_TIEN_DO.md` — §2 (chỉ số chính), §8 (quy tắc dừng theo RQ), §8.5.1 (ba mẫu kết luận RQ5), §9 (thống kê)
- `14_RESEARCH_STARTER_KIT_VI/12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md` — §2 (giao thức kiểm thử vi sai), §5 (property-based testing), §6 (metamorphic testing), §7 (phân loại và xử lý lỗi)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_12_TIEU_CHI_DANH_GIA_RQ.md` — §2 (ngưỡng pass theo RQ), §3 (hai bảng tiêu chí giết), §4.2 (N-1…N-7 cho kết quả âm), §6 (ma trận truy vết)
- `14_RESEARCH_STARTER_KIT_VI/_SUP_14_PHUONG_AN_DU_PHONG_LABEL.md` — §2 (fallback ladder họ nhãn), §3 (fallback động), §4 (fallback dữ liệu), §5 (fallback kết quả âm)
- `14_RESEARCH_STARTER_KIT_VI/16_HUONG_DAN_TU_NGHIEN_CUU.md` — §7 (môi trường Python tái lập được), §10 (nhật ký nghiên cứu)
- `14_RESEARCH_STARTER_KIT_VI/10_KE_HOACH_15_THANG.md` — phân bổ 1 950 h, dự trữ 180 h, cổng chặn Tuần 36, mốc nộp Tuần 61
- `14_RESEARCH_STARTER_KIT_VI/_SUP_21_QUYET_DINH_READY.md` — checklist sẵn sàng và phán đoán READY / CONDITIONAL READY / NOT READY
- `14_RESEARCH_STARTER_KIT_VI/23_CONG_VIEC_TAC_GIA_PHAI_TU_THUC_HIEN.md` — §2 (lịch trình và mốc chặn), §10 (trích dẫn và liêm chính học học)

## Tài liệu nền của cơ sở nghiên cứu (tiếng Anh) — nguồn thẩm quyền

- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — **§5 (tiêu chí giết K1–K5 — NGUỒN TRÍCH NGUYÊN VĂN cho §3.1)**, §1 (quyết định trong một đoạn), §2 (bằng chứng ủng hộ E1–E5), §3 (phản chứng C1–C7), §6 (trạng thái 7 cổng G1–G7), §7 (nếu mọi tiêu chí kích hoạt → D-D), §8 (cam kết rõ ràng), §9 (khối chữ ký)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §3 (cấu trúc D-A → D-B/C, D-D là sàn), §4 (bảng tiêu chí giết — **bản thứ hai**, khác hạn), §6 (rủi ro không thể ghi điểm số)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/GO_NO_GO_DECISION.md` — các nhánh Alt-1a…Alt-5b; bảng quyết định
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/RESEARCH_ROADMAP.md` — §2–§7 (P0–P5), §8 (đường tắc then chốt), §9 (phân bổ 1 300 giờ — bản 52 tuần), §10 (mẫu checkpoint tuần — nguồn cho §6), §11 (những điều không được làm)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` — §7 (RQ), §8 (H), §10 (T1–T5 trạng thái PROPOSED), §13 (A1–A7), §18 (hiệu chỉnh F-7/F-8/F-9), §29 (tiêu chí giết)
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/READING_LIST.md` — §5 (đếm 87 mục), §6 (kỷ luật đọc), §7 (bốn bài quyết định)
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` — §4, §5, §6
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` — §4.1 (bảng phán đoết 5 hàng), §4.5 (đường hợp pháp để lấy TODS 2021, IFCA 2023)
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` — §6, §7 (công thức tuyên bố được khuyến nghị)
- `11_RESEARCH_FOUNDATION_AUDIT/06_DATASET_AUDIT/DATASET_FEASIBILITY.md` — §6 (ba nút điều khiển, năm họ đồ thị)
- `11_RESEARCH_FOUNDATION_AUDIT/07_RESEARCH_GAPS/OPEN_PROBLEMS.md` — GAP-05…GAP-09
- `INDEPENDENT_RESEARCH_AUDIT/03_COUNTEREXAMPLES.md` — §10.2, §10.3, §11, §12

## Ghi chú về trạng thái xác minh

- **K1–K5**: trích **nguyên văn** từ `GO_NO_GO_DECISION.md` §5 — **ĐÃ XÁC MINH** (nguồn nội bộ).
- **Thân phận bài báo trong bản trích nguyên văn** của K1 (DOI `10.1145/3459997` "region";
  "Zou et al., TTP, VLDB 2025"): **lệch** so với các tài liệu đã xác minh sau đó
  (`10.1145/3451159`; TTP = Andre Byrd, Zenodo preprint 2026, DOI `10.5281/zenodo.20786402` /
  `10.5281/zenodo.20793383` / `10.5281/zenodo.20838847`). Xem VĐ-3.
- **Sổ rủi ro ở §2**: xác suất và tác động là **ĐỀ XUẤT** của tài liệu này — cần tác giả xác
  nhận, xem [§8](#8-vấn-đề-cần-tác-giả-quyết-định).
- **Ngân sách giờ (60 h cho T1, 12/20/30 h cho chuyển nhánh)**: **ĐỀ XUẤT** — cần tác giả xác
  nhận.
- **T1–T5**: **PROPOSED — CHƯA CÓ LỜI CHỨNG MINH**. Tài liệu này không viết lời chứng minh.
