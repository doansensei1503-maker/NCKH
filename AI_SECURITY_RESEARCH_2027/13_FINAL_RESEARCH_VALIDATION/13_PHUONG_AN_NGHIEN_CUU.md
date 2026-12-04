# 13 — So sánh các hướng nghiên cứu ứng viên



**Ngày:** 2026-12-04 · **Mục đích:** Đánh giá trung thực xem **có nên giữ APEX hay chuyển hướng**.



> **Nguyên tắc.** Một hướng nghiên cứu chỉ được gọi là "đóng góp mới" **sau khi** đã kiểm

> tra nghiên cứu liên quan. Trong tài liệu này, **không** hướng nào được tuyên bố là đóng

> góp mới — tất cả đều là **ứng viên**, cần kiểm chứng.



---



## 0. Tóm tắt kết luận



> **Khuyến nghị: GIỮ HƯỚNG, nhưng thu hẹp phạm vi tuyên bố và sửa thuật toán.**

>

> Lý do:

> 1. **Khoảng trống nghiên cứu là thật** — CSUR §5.1 nói rõ *"designing partial indexes

>    without false negatives for dynamic graphs remains an open challenge"*, và đây là

>    **trích dẫn nguyên văn, đã kiểm chứng từ toàn văn lưu trữ** (dòng 472, §5.1).

> 2. **Nền tảng toán học là chắc** — Theorem A.1, A.3, A.5 đã chứng minh và kiểm thử máy.

> 3. **Nhưng** cơ chế cốt lõi của APEX v2.0 **có lỗi** (CE-10) và **phải** sửa (v3.0).

> 4. **Rủi ro trùng lặp thật** với cache truyền thống — xem `03_KIEM_TRA_TRUNG_LAP.md`.

> 5. **Không nên** đổi hướng hoàn toàn, vì thuật toán thay thế nào cũng đòi hỏi cùng một

>    lõi toán học mà dự án đã xây dựng được.



---



## 1. Tiêu chí đánh giá



Mỗi hướng được chấm theo 12 tiêu chí bắt buộc:



| # | Tiêu chí |

|---|---|

| 1 | Câu hỏi nghiên cứu rõ ràng? |

| 2 | Khoảng trống khoa học có bằng chứng? |

| 3 | Mô hình toán học định nghĩa được? |

| 4 | Cơ chế thuật toán cụ thể? |

| 5 | Phương pháp gần nhất đã biết? |

| 6 | Điểm khác biệt về cơ chế? |

| 7 | Có định lý nào hướng tới được? |

| 8 | Độ khó kỹ thuật? |

| 9 | Nhu cầu dữ liệu? |

| 10 | Nhu cầu tính toán? |

| 11 | Khả thi cho một sinh viên trong 12 tháng? |

| 12 | Tiêu chí loại bỏ? |



---



## 2. Hướng A — **APEX v3** (giữ hướng, sửa cơ chế)



### 2.1 Câu hỏi nghiên cứu



> Trên đồ thị nguồn gốc chỉ-ghi-thêm với ràng buộc nhãn, liệu có thể xây dựng một chỉ

> mục **một phần** mà các câu trả lời **FALSE** của nó là **chắc chắn đúng**, với

> chi phí truy vấn \(O(1)\) khi chỉ mục còn hiện hành, và chi phí cập nhật khấu hao?



### 2.2 Khoảng trống khoa học



**Có, và đã kiểm chứng.** CSUR §5.1 (Zhang, Bonifati & Özsu, ACM CSUR 58(6) Art. 156,

2025), dòng 472, trích nguyên văn:



> *"For path-constrained reachability queries, designing partial indexes without false

> negatives for dynamic graphs remains an open challenge."*



Bản dịch: *"Với các truy vấn reachability ràng buộc đường đi, việc thiết kế chỉ mục một

phần không có âm tính giả cho đồ thị động vẫn là một thách thức mở."*



**Đã kiểm chứng bằng cách đọc trực tiếp toàn văn lưu trữ** — không phải trích dẫn từ trí

nhớ hay từ báo cáo trước.



### 2.3 Mô hình toán học



* Đồ thị có hướng có nhãn \(G=(V,E,\Sigma)\), DAG, chỉ-ghi-thêm.

* Truy vấn LCR: \(Q(s,t,\Psi) := \exists P,\ \lambda(P)\sqsubseteq\Psi\).

* Bất biến âm tính: FALSE ⟹ sự thật là FALSE.

* Chỉ mục: \(\mathcal{I}\) với ba giá trị TRUE / FALSE / UNKNOWN.



### 2.4 Cơ chế thuật toán



Chứng nhận bão hòa (saturation certificate): cache một tập \(F\) đã đóng dưới

\(\mathrm{out}_\Psi\); nếu \(t\notin F\) thì không có đường đi \(\Psi\)-hợp lệ.



**Cơ chế then chốt sau khi sửa CE-10:** theo dõi cạnh mới theo version, quét lại đúng vùng

bị ảnh hưởng (xem `10_THUAT_TOAN_DA_SUA.md` §2.3).



### 2.5 Phương pháp gần nhất



| Công trình | Khoảng cách với APEX |

|---|---|

| **DLCR** (Chen, Peng, Wang, Yu, PVLDB 15(8), 2022) | **Chỉ mục đầy đủ**, không một phần; giá \(O(\|V\|\cdot\|E\|)\) |

| **Landmark index** (Valstar et al.) | Một phần, nhưng **có âm tính giả** và **chỉ tĩnh** — hướng đảo ngược |

| **SEA 2025 Incremental Reachability Index** | Tăng dần, append-only, nhưng **không ràng buộc nhãn** và **đầy đủ** |

| **BFL** (theo CSUR) | Một phần, không âm tính giả — nhưng cho **reachability thuần**, không label-constrained động |



### 2.6 Điểm khác biệt về cơ chế



1. **Hướng của âm tính giả:** APEX hướng **FALSE là chắc chắn**; landmark hướng FALSE là

   *có thể sai*.

2. **Ràng buộc nhãn + động đồng thời:** landmark tĩnh; DLCR động nhưng đầy đủ.

3. **Ba giá trị trả lời** với UNKNOWN bắt buộc quay lại duyệt.



### 2.7 Định lý có thể hướng tới



| Định lý | Trạng thái hiện tại |

|---|---|

| A.1 — chứng nhận closure là đúng | **ĐÃ CHỨNG MINH** + kiểm thử máy (23 112 bộ ba) |

| A.3 — \(\mathcal{I}_{\mathrm{LC}}\) là sound | **ĐÃ CHỨNG MINH** |

| A.5 — chỉ mục target-aware đầy đủ là chính xác | **ĐÃ CHỨNG MINH** + đo (CAR 100 %) |

| S — tính đúng đắn toàn cục của APEX v3 | **Chứng minh trên giấy**, chưa kiểm chứng bằng thực thi |

| R1 — cận dưới \(\Omega\binom{k}{k/2}\) | **CHƯA XÁC MINH** |

| R2 — đặc trưng đánh đổi space/CAR | **CHƯA XÁC MINH** |

| R3 — cận cập nhật khấu hao | **CHƯA XÁC MINH** |

| R4 — khi nào chứng nhận vắng mặt khả thi | **CHƯA XÁC MINH** |



### 2.8 Độ khó



| Thành phần | Độ khó |

|---|---|

| Sửa CE-10 + kiểm thử hồi quy | Trung bình — đã xong trên giấy |

| Viết bộ kiểm thử fuzz đan xen | Trung bình |

| Chứng minh R1 (cận dưới) | **Cao** — cần giảm về set-cover |

| Chứng minh R2 (đặc trưng đánh đổi) | **Cao** |

| Chứng minh R4 | Cao |



### 2.9 Nhu cầu dữ liệu và tính toán



* **Dữ liệu:** đồ thị tổng hợp (có thể sinh) + trace agent thật (cần tìm nguồn công khai).

* **Tính toán:** trung bình — một sinh viên có thể chạy thử nghiên cứu đồ thị \(n\le10^5\).



### 2.10 Khả thi cho sinh viên năm 3 trong 12 tháng?



**Có, với điều kiện.** Ước lượng thực tế cho một sinh viên có nền tảng toán học còn hạn chế:



| Việc | Ước lượng |

|---|---|

| Đọc + hiểu CSUR + 8 công trình chính | 6–8 tuần |

| Viết oracle + bộ kiểm thử đúng đắn | 8–10 tuần |

| Viết APEX v3 + sửa lỗi | 6–8 tuần |

| **Cận dưới R1** | **12–20 tuần — đây là phần rủi ro cao nhất** |

| Đo lường + phân tích thống kê | 8–10 tuần |

| Viết bản thảo | 10–12 tuần |

| **Tổng** | **60–78 tuần > 52 tuần** |



> **Kết luận khả thi:** **KHÔNG** thực hiện được **toàn bộ** hướng A trong 12 tháng nếu giữ

> cả R1. Phải **cắt bớt**. Xem §5.



### 2.11 Tiêu chí loại bỏ



| Điều kiện | Hành động |

|---|---|

| R1 không chứng minh được trong 16 tuần đầu | **Hạ** R1 xuống "kết quả tham khảo"; tuyên bố đánh đổi **mô tả** thay vì **định lý** |

| Không tìm được trace agent công khai | Dùng `SYN-AGENT`, **ghi rõ** là mô phỏng |

| CAR của APEX ≤ CAR của `RCACHE-INC` cùng ngân sách | **Dừng hướng A** (xem `03_KIEM_TRA_TRUNG_LAP.md`) |



---



## 3. Hướng B — **Chứng nhận dùng chung giữa nhiều chính sách** (policy-shared certificates)



### 3.1 Câu hỏi nghiên cứu



> Nhiều chính sách \(\Psi_1\neq\Psi_2\) có thể dùng chung một chứng nhận vắng mặt không?

> Nếu một tập \(F\) là đóng dưới \(\mathrm{out}_{\Psi_1}\) thì nó có nói được gì về

> \(\Psi_2\)?



### 3.2 Khoảng trống khoa học



**Cần kiểm chứng.** Đây là hướng **ít** được khảo sát hơn hướng A, nhưng **không** được

coi là khoảng trống cho tới khi tìm kiếm độc lập (xem `03_KIEM_TRA_TRUNG_LAP.md`).



*Về mặt toán học:* nếu \(\Psi_1\supseteq\Psi_2\) thì \(F_{\Psi_1}\subseteq F_{\Psi_2}\),

tức chính sách hẹp hơn có frontier **lớn hơn**. Điều này cho ta một **đơn hình lattice**

trên các chính sách.



### 3.3 Mô hình toán học



Lattice của các tập nhãn \((2^\Sigma,\sqsubseteq)\). Một chứng nhận là một cặp

\((\Psi_{\text{base}}, F)\) với \(\mathrm{out}_{\Psi_{\text{base}}}(F)\subseteq F\).

Với \(\Psi\supseteq\Psi_{\text{base}}\), ta có \(\mathrm{out}_{\Psi}(F)\subseteq F\) —

tức chứng nhận **mở rộng được** sang chính sách lớn hơn.



### 3.4 Cơ chế thuật toán



Cache một frontier "cơ sở" cho chính sách nhỏ nhất, và **phái sinh** frontier cho chính sách

lớn hơn bằng cách chỉ thêm các cạnh có nhãn mới.



### 3.5 Phương pháp gần nhất



* **Lattice-based IFC** (Denning): nhãn tạo thành lattice; đây là nền tảng lý thuyết.

* **Hướng dẫn phân quyền theo nhãn**: dùng label lattice để suy ra quyền.

* **Điểm khác biệt:** ở đây lattice được dùng để **tái sử dụng chứng nhận vắng mặt**, không

  phải để suy ra quyền.



### 3.6 Điểm khác biệt



Tái sử dụng chứng nhận **về mặt cấu trúc**, thay vì tái sử dụng chỉ số đường đi. Đây là

một ý tưởng **có cấu trúc**, không phải một tối ưu hiệu năng.



### 3.7 Định lý có thể hướng tới



* **Định lý:** nếu \(F\) đóng dưới \(\mathrm{out}_{\Psi_0}\) và \(\Psi_0\subseteq\Psi\),

  thì \(F\) đóng dưới \(\mathrm{out}_\Psi\) ⇒ chứng nhận vắng mặt truyền được.

* **Định lý:** với \(p\) chính sách trên một lattice, số chứng nhận cần lưu là

  \(O(\text{đường bao}/\text{lattice})\) thay vì \(O(p)\).



### 3.8 Độ khó



Trung bình–cao. Cần suy nghĩ về **hiệu quả của việc phái sinh** (khi frontier cơ sở đã

thay đổi, các frontier phái sinh có còn đúng không?).



### 3.9–3.10 Dữ liệu và tính toán



* **Dữ liệu:** workload nhiều chính sách (đây là điểm khó — workload hiện tại có 3 chính

  sách, quá ít để thấy lợi ích).

* **Tính toán:** thấp.



### 3.11 Khả thi cho 12 tháng?



**Có, nếu làm thành một phần mở rộng của hướng A** — không phải hướng thay thế. Ước lượng

6–10 tuần cho phần lý thuyết + 4–6 tuần cho triển khai thử nghiệm.



### 3.12 Tiêu chí loại bỏ



| Điều kiện | Hành động |

|---|---|

| Workload thực tế không có nhiều chính sách | Không đáng đầu tư công sức |

| Frontier phái sinh phải dựng lại toàn bộ khi frontier cơ sở đổi | Mất ý nghĩa |



---



## 4. Hướng C — **Nén chứng nhận theo lattice nhãn** (lattice-compressed certificates)



### 4.1 Câu hổi nghiên cứu



> Có thể biểu diễn nhiều chứng nhận vắng mặt của các chính sách khác nhau bằng **một**

> biểu diễn nén trên lattice nhãn không?



### 4.2 Khoảng trống khoa học



**Cần kiểm chứng.** Tương tự hướng B.



### 4.3 Mô hình toán học



Mỗi chứng nhận là một tập đóng dưới \(\mathrm{out}_\Psi\). Với nhiều \(\Psi\), có thể

lưu một **cấu trúc cây/lattice** chia sẻ phần chung.



### 4.4 Cơ chế



* Biểu diễn chứng nhận bằng **lattice nhãn**: một frontier \(F\) + một "nhãn tối thiểu"

  \(\Psi_0\) mà nó đóng.

* Nén: hai chứng nhận có cùng tập đỉnh nhưng khác nhãn tối thiểu → dùng chung.



### 4.5–4.6 Phương pháp gần nhất và điểm khác biệt



Gần nhất: **quy hoạch động trên lattice nhãn** trong IFC, và **shared-prefix indexing**

trong cơ sở dữ liệu. Điểm khác biệt: nén **ở cấp độ chứng nhận vắng mặt**, không phải ở

cấp độ quyền.



### 4.7 Định lý có thể hướng tới



* **Định lý:** với \(p\) chính sách và đường bao \(h\) trên lattice, nén được không quá

  \(h\cdot(|V| + k)\) thay vì \(p\cdot|V|\).



### 4.8–4.10 Độ khó, dữ liệu, tính toán



* **Độ khó:** cao — bổ sung vào hướng B.

* **Dữ liệu:** cần workload nhiều chính sách (như hướng B).

* **Tính toán:** trung bình.



### 4.11 Khả thi cho 12 tháng?



**Không, nếu là hướng độc lập.** Chỉ khả thi như **mở rộng của hướng B**, và chỉ sau khi

hướng A có kết quả thực nghiệm.



### 4.12 Tiêu chí loại bỏ



| Điều kiện | Hành động |

|---|---|

| Tỷ lệ nén < 1.5× trên workload thực tế | Không đáng công |

| Chi phí giải mã làm mất lợi ích bộ nhớ | Bỏ |



---



## 5. Hướng D — **Chứng nhận kiểm tra độc lập** (independently checkable certificates)



### 5.1 Câu hỏi nghiên cứu



> Có thể làm cho một chứng nhận vắng mặt **tự kiểm** được trong thời gian \(O(\log n)\) mà

> không cần tin vào chỉ mục không?



### 5.2 Khoảng trống khoa học



**Cần kiểm chứng.** Đây là hướng gần với **proof-carrying data** và **verifiable computation**.



### 5.3 Mô hình toán học



Chứng nhận = một tập đóng \(F\) kèm một **bằng chứng bão hòa** có thể kiểm tra độc lập:

một hàm băm Merkle trên tập đỉnh, cộng với bằng chứng rằng không có cạnh \(\Psi\)-ra nào

thoát ra ngoài.



### 5.4 Cơ chế



* Chứng nhận bao gồm: (i) tập đỉnh \(F\) dạng Merkle tree, (ii) một tập "biên" chứng minh

  mọi cạnh \(\Psi\)-ra từ \(F\) nằm trong \(F\).

* Kiểm tra: chỉ cần kiểm tra các cạnh **ra** của \(F\) — tức một duyệt cục bộ, không cần

  tin vào việc \(F\) được xây đúng.



### 5.5–5.6 Phương pháp gần nhất và khác biệt



* **Merkle trees / authenticated data structures**: cấu trúc xác thực nội dung.

* **Verifiable computation**: SNARK, Bulletproofs.

* **Khác biệt:** ở đây chứng nhận là **tính đúng đắn của thuật toán**, không phải tính

  đúng đắn của phép tính.



### 5.7 Định lý có thể hướng tới



* **Định lý:** nếu bộ chứng nhận xác thực, thì việc kiểm tra một chứng nhận vắng mặt là

  \(O(|F| + \text{cạnh biên})\), và độc lập với việc chỉ mục có bị can thiệp hay không.



### 5.8–5.10 Độ khó, dữ liệu, tính toán



* **Độ khó:** cao — kết hợp Merkle + bằng chứng bão hòa là không trực quan.

* **Dữ liệu:** không cần dataset riêng.

* **Tính toán:** trung bình.



### 5.11 Khả thi cho 12 tháng?



**Không, nếu là hướng độc lập** cho sinh viên năm 3. Rủi ro cao: cần nắm vững Merkle

tree, bằng chứng không kiểm chứng, và phải chứng minh tính đúng đắn của chính cơ chế bằng

chứng minh.



### 5.12 Tiêu chí loại bỏ



| Điều kiện | Hành động |

|---|---|

| Chi phí kiểm tra > chi phí duyệt lại | Vô nghĩa về mặt thực tiễn — bỏ |

| Không thể chứng minh tính đúng đắn của bằng chứng | Bỏ |



---



## 6. Hướng E — **Phân bổ ngân sách bộ nhớ theo workload** (workload-aware memory budgeting)



### 6.1 Câu hỏi nghiên cứu



> Thay vì phân bổ bộ nhớ đồng đều cho các nguồn, có thể **học** từ workload để phân bổ

> ngân sách sao cho CAR tối đa hoá?



### 6.2 Khoảng trống khoa học



**Cần kiểm chứng.** Gần với **caching under known distributions** và **Belady/MIN**.



### 6.3 Mô hình toán học



Bài toán tối ưu: chọn tập nguồn \(S\) để cache (với \(|S|\le c_{\max}\)) tối đa hoá

CAR trên workload đã biết.



### 6.4 Cơ chế



* Ước lượng "giá trị" của một nguồn: tỉ lệ truy vấn mà nguồn đó **chưa** được chứng nhận.

* Chọn theo giá trị/chi phí (giống MIN nhưng theo CAR).



### 6.5–6.6 Phương pháp gần nhất và khác biệt



Gần nhất: **LRU**, **Belady**, và các chính sách cache có biết phân phối. Khác biệt: hàm

mục tiêu là **CAR** chứ không phải tỉ lệ trúng.



### 6.7 Định lý có thể hướng tới



* **Định lý (phỏng đoán):** với workload đã biết và mô hình truy vấn độc lập, chính sách

  "giá trị/chi phí" là tối ưu theo nghĩa CAR.

* **Định lý (kỳ vọng):** với workload **không** biết trước, LRU là thỏa mãn \(O(1)\)-amortised

  và khó vượt hơn hằng số; đây là lý do cần giữ LRU làm mặc định.



### 6.8–6.10 Độ khó, dữ liệu, tính toán



* **Độ khó:** thấp–trung bình.

* **Dữ liệu:** cần workload **đã biết trước** — mâu thuẫn với tình huống runtime thực tế.

* **Tính toán:** thấp.



### 6.11 Khả thi cho 12 thấp?



**Có**, và rẻ. Ước lượng 4–6 tuần. Nhưng **giá trị khoa học thấp** — đây là tối ưu kỹ

thuật, không phải đóng góp khái niệm.



### 6.12 Tiêu chí loại bỏ



| Điều kiện | Hành động |

|---|---|

| CAR tăng < 5 % so với LRU trên workload thực tế | Không đáng công bố riêng — đưa vào phần "triển khai" |

| Workload không ổn định theo thời gian | Bỏ |



---



## 7. So sánh tổng hợp



| Tiêu chí | **A: APEX v3** | **B: Chứng nhận dùng chung** | **C: Nén theo lattice** | **D: Kiểm tra độc lập** | **E: Ngân sách theo workload** |

|---|---|---|---|---|---|

| Câu hỏi rõ | ✔ | ✔ | ✔ | ✔ | ✔ |

| Khoảng trống **đã chứng minh** | **✔ (CSUR §5.1)** | ✘ cần kiểm chứng | ✘ cần kiểm chứng | ✘ cần kiểm chứng | ✘ cần kiểm chứng |

| Mô hình toán học | ✔ | ✔ | ✔ | ✔ | ✔ |

| Cơ chế cụ thể | ✔ | ✔ | ✔ | ✔ | ✔ |

| Phương pháp gần nhất đã biết | ✔ | ✔ | ✔ | ✔ | ✔ |

| Định lý hướng tới được | ✔ | ✔ | ✔ | ✔ | ✔ |

| Độ khó | Cao | TB–Cao | Cao | Cao | Thấp |

| Dữ liệu | TB | TB (nhiều chính sách) | TB | Thấp | Thấp |

| Tính toán | TB | Thấp | TB | TB | Thấp |

| **Khả thi 12 tháng** | **Có, nếu cắt R1** | Có (mở rộng) | Không | Không | Có (rẻ) |

| **Giá trị khoa học** | **Cao** | TB | TB | Cao nhưng rủi ro | Thấp |



---



## 8. Khuyến nghị



### 8.1 Quyết định



> **GIỮ HƯỚNG A (APEX), với ba điều kiện bắt buộc:**

>

> 1. **Sửa CE-10** và xây bộ kiểm thử thực thi trước khi làm bất cứ việc hiệu năng nào.

> 2. **Cắt R1** (cận dưới) khỏi kỳ vọng nếu không chứng minh được trong 16 tuần đầu;

>    tuyên bố đánh đổi space/CAR ở dạng **kết quả thực nghiệm + phỏng đoán**, không phải

>    định lý.

> 3. **Thu hẹp tuyên bố** "amortised O(1) per insertion" → "amortised \(O(1)\) per query

>    **khi** chính sách ổn định và nhóm truy vấn đủ lớn", kèm điều kiện hòa vốn đã sửa.

>

> **Bổ sung hướng B** như một **mở rộng tùy chọn** (Phần B của bản thảo), chỉ nếu

> workload thực tế cho thấy nhiều chính sách.

>

> **Không** chuyển sang C, D, E như hướng chính.



### 8.2 Vì sao **không** đổi hướng



| Lý do | Giải thích |

|---|---|

| **Khoảng trống đã được xác minh bằng trích dẫn nguyên văn** | CSUR §5.1 nói đúng thứ cần nói. Đổi hướng sẽ đánh đổi một khoảng trống *đã chứng minh* lấy một khoảng trống *chưa biết*. |

| **Nền tảng toán học đã xây và đã kiểm thử máy** | Theorem A.1/A.3/A.5 đã có bằng chứng thực thi. Hướng mới sẽ phải xây lại từ đầu. |

| **Lỗi CE-10 chưa phá hỏng ý tưởng** | Nó phá hỏng **cơ chế quản lý cache**, không phải **bản chất chứng nhận bão hòa**. Sửa được (v3.0). |

| **Rủi ro về tính khả thi** | Hướng D (chứng nhận kiểm tra độc lập) có giá trị khoa học cao nhưng **rủi ro rất cao** cho sinh viên năm 3 — cần Merkle tree, bằng chứng không kiểm chứng, và chứng minh tính đúng đắn của chính cơ chế. |

| **Nguy cơ "APEX chỉ là cache"** | Đây là rủi ro thật nhưng **giải quyết được bằng thiết kế thực nghiệm công bằng**, không phải bằng đổi hướng. Xem `03_KIEM_TRA_TRUNG_LAP.md`. |



### 8.3 Điều kiện để đảo ngược quyết định



Quyết định này **bị đảo ngược** nếu bất kỳ điều nào sau xảy ra:



| Điều kiện | Hành động |

|---|---|

| `RCACHE-INC` cùng ngân sách bộ nhớ **tương đương** APEX v3 | **NO-GO** cho hướng A; chuyển sang hướng B hoặc D |

| Không chứng minh được R1 **và** không đo được đánh đổi rõ ràng | **CONDITIONAL GO** yếu; cân nhắc hướng B |

| Tìm được công trình đã công bố giải quyết đúng CSUR §5.1 | **NO-GO**; phải tìm hướng khác |

| Không có môi trường thực nghiệm sạch trong 6 tháng | Đóng băng phần đo lường; chỉ làm lý thuyết — nhưng khi đó **không** đủ cho bài Q2 |



---



*Tài liệu liên quan: `03_KIEM_TRA_TRUNG_LAP.md`, `06_KHOANG_TRONG_NGHIEN_CUU.md`,

`19_QUYET_DINH_CUOI_CUNG.md`.*

