# KIỂM TOÁN NHẤT QUÁN NGỮ NGHĨA — Phase 51

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Phạm vi:** `15_Q1_RESEARCH_BLUEPRINT_VI/` — bộ khung SARC/APEX.
> **Không** chạy lại Phase 33–50. **Không** tái tạo bộ khung. **Không** viết chứng minh thay tác giả.
>
> **Trạng thái tài liệu này:** **KIỂM TOÁN ĐÃ HOÀN TẤT — QUYẾT ĐỊNH: GIỮ MÔ HÌNH A, THIẾT KẾ MỘT BIẾN TÓM TẮT TỐI THIỂU.**
> Trạng thái của đề tài **không đổi**: vẫn là **CONDITIONAL GO** (`FINAL_` §12).
>
> **Tài liệu này đã qua 3 vòng kiểm toán.** Bản đầu tiên (vòng 1) kết luận cần **hai**
> biến tóm tắt. Vòng 2 **bác bỏ** kết luận đó bằng kiểm chứng máy, và vòng 3 **đồng bộ toàn bộ**
> bộ khung theo kết luận mới. Số liệu ở dưới là của **vòng 3**, khớp với
> `_tools/audit/phase51_verify_v2.py`.

---

## 0. Tóm tắt điều hành

| Mục | Kết quả |
|---|---|
| **Mâu thuẫn được xác nhận?** | **Có** — và nghiêm trọng hơn mô tả ban đầu |
| **Loại mâu thuẫn** | (i) ghi nhãn sai công thức; (ii) tuyên bố cấu trúc sai; (iii) **lỗ hổng toán học trong định nghĩa tóm tắt D-4**; (iv) **lỗ hổng quy ước đường đi rỗng** (M-4); (v) **mã giả oracle vi phạm quy ước** (M-5) |
| **Quyết định mô hình** | **Giữ Mô hình A** — nhưng **không** vì lý do nêu trong khung hiện tại |
| **Lý do thật** | Model B (không rút gọn) **NP-complete** trên DAG; Model A là **duy nhất** có ngữ nghĩa *đường đi đơn giản* |
| **Phát hiện quan trọng nhất** | Tóm tắt **tối đa** (siêu xấp xỉ) **không** suy ra được phép **dương tính** (sai 53,02 %). Nhưng **một** antichain **tối thiểu** là **chính xác tuyệt đối ở cả hai chiều** — nên **một** biến tóm tắt là đủ |
| **Quy ước bắt buộc** | \(\mathcal{F}[v]\) chỉ gồm đường đi **không rỗng** (≥ 1 cạnh) — nếu không, **không tồn tại** truy vấn âm nào |
| **Số định nghĩa bổ đề bị ảnh hưởng** | D-3, D-4, D-5, D-6, D-10, D-11, P1–P11, H1-a, T1, T2 |
| **Số file đã sửa** | **17** file trong `15_Q1_RESEARCH_BLUEPRINT_VI/` + 1 file mới (`SEMANTIC_CONSISTENCY_AUDIT.md`) |
| **Định lý nào được đánh dấu `PROVEN`?** | **Không** — tất cả vẫn `PROPOSED` |
| **Kết quả thực nghiệm giả?** | **Không** — không có kết quả thực nghiệm nào được tạo |

> **Cảnh báo cho tác giả — đây là điểm cần đọc trước tiên.**
> Bản khung trước Phase 51 có một **lỗ hổng logic** trong cơ sở lý thuyết của T1: tóm tắt
> siêu xấp xỉ (`D-4`, antichain **tối đa**) được dùng để suy ra **âm tính sound**, nhưng kiểm
> chứng trực tiếp cho thấy điều đó **không đúng**. Phase 51 đã sửa lại định nghĩa tóm tắt; giờ
> T1 có một đường chứng minh khả thi, nhưng **chưa** có chứng minh.

> **Thay đổi so với bản vòng 1 (cần biết nếu bạn đã đọc bản cũ).**
> Vòng 1 kết luận: cần **hai** biến \(S^{+}\) (tối đa, dương tính) và \(S^{-}\) (tối thiểu, âm tính).
> **Kết luận đó bị bác bỏ ở vòng 2.** Kiểm chứng máy cho thấy **một** antichain tối thiểu đã đúng
> ở **cả hai** chiều, nhờ đẳng ẫu:
> \[
> \exists\,p\in\mathcal{F}[v],\ p\subseteq S
> \;\iff\;
> \exists\,x\in\operatorname{amin}(\mathcal{F}[v]),\ x\subseteq S
> \]
> Hệ quả: thiết kế chỉ mục đơn giản hơn, hệ số bộ nhớ T2 giảm, và **một** phép join.

---

## 1. Mô tả mâu thuẫn

### 1.1. Bản chất

Bộ khung chốt **Mô hình A**: một đường đi \(\pi\) thỏa khi **mọi** nhãn trên đường đi đều thuộc
tập nhãn được phép \(S\).

\[
\operatorname{Reach}_A(s,t,S) \;\iff\; \exists\, \pi : s \rightsquigarrow t \text{ trong } G_t \text{ với } \Lambda(\pi) \subseteq S
\]

Mô hình B dùng công thức **ngược chiều**: đường đi phải **chứa đủ** tập nhãn bắt buộc \(P\).

\[
\operatorname{Reach}_B(s,t,P) \;\iff\; \exists\, \pi : s \rightsquigarrow t \text{ trong } G_t \text{ với } P \subseteq \Lambda(\pi)
\]

### 1.2. Kiểm chứng: hai mô hình **không** tương đương

Kiểm chứng bằng sinh ngẫu nhiên (20 000 bộ \(\Lambda, S, P\) trên bảng chữ cái 3 nhãn):

| Kiểm tra | Kết quả |
|---|---|
| Số trường hợp hai mô hình trả lời **khác nhau** | **12 397 / 20 000** |
| Ví dụ cụ thể | \(\Lambda(\pi)=\{\texttt{pii},\texttt{public}\}\), \(S=\{\texttt{public}\}\), \(P=\{\texttt{pii}\}\): Model A → **không thỏa**, Model B → **thỏa** |

> **Kết luận:** Model A và Model B **không phải** hai cách ghi cùng một thứ. Mọi tài liệu phải
> phân biệt chúng tuyệt đối.
>
> *(Đính chính: bản vòng 1 ghi 12 438. Con số đúng theo script hiện hành là **12 397**.)*

### 1.3. Năm lớp mâu thuẫn được phát hiện

| # | Lớp | Mức độ | Mô tả |
|---|---|---|---|
| **M-1** | **Ghi nhãn sai công thức** | Trung bình | Công thức Model B (`P ⊆ Λ(π)`) được gắn nhãn "Model A" tại **3 nơi** |
| **M-2** | **Tuyên bố cấu trúc sai** | Cao | Khung khẳng định "Model B **không** biểu diễn được bằng antichain" — kiểm chứng cho thấy **sai** |
| **M-3** | **Lỗ hổng toán học trong D-4** | **Nghiêm trọng** | Tóm tắt siêu xấp xỉ **không** suy ra được phép **dương tính** — nền tảng của T1 |
| **M-4** | **Quy ước đường đi rỗng** | **Nghiêm trọng** | Đường đi rỗng có \(\Lambda=\emptyset\subseteq S\) cho **mọi** \(S\) → **không tồn tại** truy vấn âm → âm tính sound **vô nghĩa**. Xem §2.4 |
| **M-5** | **Mã giả oracle vi phạm quy ước** | Trung bình | Oracle A trả TRUE cho đường đi rỗng → phá vỡ tính độc lập của hai oracle. Xem §2.5 |

> **M-4 và M-5 là hai vòng phát hiện muộn** — lần đầu chỉ thấy mâu thuẫn *giữa các file*, phải
> kiểm tra *bên trong* định nghĩa và mã giả mới thấy. Đó là lý do Phase 51 có nhiều vòng.

---

## 2. Bằng chứng trong từng file

### 2.1. M-1 — Công thức Model B gắn nhãn "Model A"

| File | Vị trí | Nội dung sai | Sửa thành |
|---|---|---|---|
| `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | §1.4, dòng công thức `sat_𝒫` | \(\exists\,P\in\mathcal{P},\; P\subseteq\Lambda(\pi)\) — ghi chú "Với mô hình A" | \(\exists\,P\in\mathcal{P},\; \Lambda(\pi)\subseteq P\) — tức **tập nhãn được phép** |
| `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | §9 (bản tóm tắt) | "thỏa \(\mathcal{P}\) theo nghĩa \(P\subseteq\Lambda(\pi)\)" | theo nghĩa \(\Lambda(\pi)\subseteq P\) |
| `07_KHUNG_DINH_LY_VA_BO_DE.md` | §1.1, **D-3** | \(\operatorname{sat}_{\mathcal{P}}(\pi)\iff\exists P\in\mathcal{P},\; P\subseteq\Lambda(\pi)\) — cột "Vì sao cần" ghi "Mô hình A" | \(\operatorname{sat}_{\mathcal{P}}(\pi)\iff\exists P\in\mathcal{P},\; \Lambda(\pi)\subseteq P\) |

**Bối cảnh thêm — bảng họ chính sách trong `03_` §1.4** mô tả:

| Họ | Mô tả trong tài liệu | Thực tế |
|---|---|---|
| Singleton | "mỗi nhãn bắt buộc phải xuất hiện" | **Mô tả Model B** |
| Conjunctive | "một tập bắt buộc duy nhất" | **Mô tả Model B** |

Hai họ này được mô tả bằng ngôn ngữ Model B nhưng đặt trong khung của Model A. Đã sửa thành
"mỗi nhãn **được phép** phải xuất hiện" / "một tập nhãn **được phép** duy nhất" — tức nhãn
được phép là điều kiện **cần**, nhãn ngoài tập đó là điều kiện **bị loại**.

### 2.2. M-2 — Tuyên bố cấu trúc sai về antichain

| File | Vị trí | Tuyên bố | Thực tế |
|---|---|---|---|
| `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` | §, lý do chọn mô hình | "Mô hình B **không cho phép** biểu diễn bằng antichain một cách trực tiếp" | **SAI** — kiểm chứng 0/5000 sai |
| `02_PHAM_VI_VA_GIOI_HAN.md` | §2.1 bảng so sánh | "Biểu diễn bằng antichain: A = **Được**, B = Không trực tiếp" | **SAI** |
| `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | §8.2 bảng so sánh | "Khả năng chứng minh: A = Cao — cơ chế antichain hoạt động; B = Thấp hơn" | **Sai lý do** — cả hai đều dùng antichain, nhưng theo **chiều đảo** |
| `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | §8.3 kết luận | "Mô hình B không đơn điệu theo tập nhãn của đường đi, nên không biểu diễn được bằng tập phần tử tối đa. Đây … là lý do *cấu trúc*" | **SAI** — xem §4.3 |

**Bằng chứng phản bác (kiểm chứng trực tiếp, không dựa vào tài liệu):**

| Phép kiểm tra trên Model B | Kết quả |
|---|---|
| Tóm tắt \(=\operatorname{amax}\{\Lambda(\pi): P\subseteq\Lambda(\pi)\}\), kiểm tra "\(P\subseteq A\)" | **0 / 5000 sai** |
| Tóm tắt \(=\operatorname{amin}\{\Lambda(\pi): P\subseteq\Lambda(\pi)\}\), suy ra âm tính | **0 / 5000 sai** |
| Tóm tắt \(=\operatorname{amax}\), kiểm tra với **hai** tập \(P_1,P_2\) khác nhau trên cùng tóm tắt | **0 / 5000 sai** |

> **Nghĩa:** Model B **có** biểu diễn antichain, theo chiều **tối thiểu** (đảo của chiều tối đa).
> Tuyên bố ngược lại trong `01_`, `02_`, `03_` là **REFUTED CLAIM** và đã bị gỡ.

### 2.3. M-3 — Lỗ hổng toán học trong D-4 (nghiêm trọng nhất)

**Định nghĩa hiện tại (`07_` D-4, bản gốc trước Phase 51):**

> **D-4 (Tóm tắt siêu xấp xỉ)** — \(S[v] \subseteq 2^{\mathcal{L}}\), với \(\Lambda(\pi) \subseteq S[v]\) cho mọi đường đi \(\pi\) từ \(v\).

**Vấn đề:** D-4 là **chiều bảo hàm** ("mọi đường đi đều được bao hàm"). Nhưng T1 cần **âm tính
sound** — tức suy ra *không có* đường đi thỏa. Đây là **chiều ngược**.

**Kiểm chứng trực tiếp** trên tập 4 đường đi
\(\{\texttt{public}\}\), \(\{\texttt{public},\texttt{pii}\}\), \(\{\texttt{pii}\}\), \(\{\texttt{public},\texttt{secret}\}\):

| Biến tóm tắt | Truy vấn \(S=\{\texttt{pii}\}\) | Kết luận |
|---|---|---|
| Tóm tắt = **tối đa** (`amax`) | \(\{\texttt{public,pii}\},\{\texttt{public,secret}\}\) — không phần tử nào \(\subseteq\{\texttt{pii}\}\) | Suy ra "không có đường đi thỏa" — **SAI**, đường đi \(\{\texttt{pii}\}\) thỏa |
| Tóm tắt = **tối thiểu** (`amin`) | \(\{\texttt{pii}\},\{\texttt{public}\}\) — có phần tử \(\subseteq\{\texttt{pii}\}\) | Suy ra "có đường đi thỏa" — **ĐÚNG** |
| Tóm tắt = **upward-closed** | chứa \(\{\texttt{public,pii}\},\{\texttt{public,secret}\},\{\texttt{pii}\},\ldots\) | Suy ra đúng theo **cả hai** chiều |

**Đối chiếu định lý trên 6 000 mẫu ngẫu nhiên** (oracle đầy đủ trên DAG, đường đi không rỗng;
script `phase51_verify_v2.py`):

| Biến tóm tắt | Phép kiểm tra | Chiều **dương** (3 412 mẫu dương) | Chiều **âm** (2 224 mẫu âm) |
|---|---|---|---|
| **tối đa** (`amax`) | bao hàm ngược \(\exists x\subseteq S\) | sai **1 809 (53,02 %)** | **0** sai |
| **tối đa** (`amax`) | thành viên \(S\in S[v]\) | sai **2 300 (67,41 %)** | **0** sai |
| **tối thiểu** (`amin`) | **bao hàm ngược** \(\exists x\subseteq S\) | **0** sai | **0** sai |
| **tối thiểu** (`amin`) | thành viên \(S\in S[v]\) | sai **1 698 (49,77 %)** | **0** sai |
| **upward-closed** | thành viên \(S\in S^{\uparrow}[v]\) | **0** sai | **0** sai |

**Kết luận M-3:**

1. Tóm tắt **tối đa** (mà D-4 + D-5 + D-6 mô tả) **không** suy ra được phép **dương tính** —
   đây là lỗ hổng chí mạng: phép kiểm tra dương tính trên tóm tắt tối đa sai 53,02 % (bao hàm
   ngược) hoặc 67,41 % (thành viên). *Lưu ý:* tóm tắt tối đa **vẫn** suy ra được âm tính sound
   qua phép bao hàm ngược (0/2 224 sai) — nhưng phép đó **không** dùng được cho chiều dương tính,
   nên không dùng làm phép kiểm tra thống nhất của chỉ mục.
2. Tóm tắt **tối thiểu** với phép kiểm tra **bao hàm ngược** là **đúng tuyệt đối ở cả hai
   chiều** — với chi phí \(O(|S[v]|)\), không phải \(O(1)\).
3. Tóm tắt **upward-closed** đúng ở cả hai chiều với tra cứu \(O(1)\), nhưng **không rút gọn**
   (\(|S^{\uparrow}[v]| \le 2^\sigma\)).
4. Phép **join** trên tối đa **giữ** bảo hàm theo \(\subseteq\) (0/20 000 vi phạm) và giữ âm
   tính sound (0/20 000 sai) — nhưng **không** dùng được cho phép dương tính, nên **không** dùng
   làm phép cập nhật của chỉ mục. Phép join trên tối thiểu **không** giữ bảo hàm theo \(\subseteq\)
   (522/20 000 vi phạm) **nhưng** giữ **âm tính sound** (0/20 000 sai) — vì phần tử bị loại bỏ
   luôn là tập nhãn **tối thiểu** của tập hợp bị hợp, nên nó \(\subseteq\) tập nhãn lớn hơn.

> **Đây là lý do T1 chưa thể chứng minh được từ khung hiện tại.** Bổ đề P2 ("join bảo toàn tính
> siêu xấp xỉ") và bổ đề P4 ("bất biến theo U1") đều phát biểu về **chiều bảo hàm** — tức
> **đúng chiều ngược** với điều kiện cần cho âm tính sound.

### 2.4. M-4 — Quy ước đường đi rỗng (phát hiện vòng 2)

Đây không phải mâu thuẫn *giữa hai file*, mà là **lỗ hổng trong chính định nghĩa Model A**.

**Vấn đề:** đường đi rỗng \(\pi=(s)\) có \(\Lambda(\pi)=\emptyset\), và \(\emptyset\subseteq S\)
cho **mọi** \(S\). Vậy nếu \(\mathcal{F}[v]\) chứa \(\emptyset\), thì **mọi** truy vấn đều dương
tính — **không tồn tại** truy vấn âm nào, và **âm tính sound trở nên vô nghĩa**.

**Kiểm chứng máy** (cùng script, 6 000 mẫu):

| Chế độ | Số trường hợp **có** đường đi thỏa | Số trường hợp **không** có |
|---|---|---|
| **Bao gồm** đường đi rỗng | 5 637 | **0** |
| **Không** gồm đường đi rỗng (chuẩn hoá) | 3 412 | **2 224** |

**Xử lý:** chốt quy ước \(\mathcal{F}[v]\) chỉ gồm tập nhãn của các đường đi **có ít nhất một
cạnh**. Ghi thành **E-10** (lý do), **E-9** (\(S=\emptyset\)), **E-11** (antichain tối thiểu không
chứa \(\emptyset\)), **E-12** (\(S[v]=\emptyset\)) trong `07_`, và là quy ước dùng chung cho
oracle lẫn chỉ mục.

### 2.5. M-5 — Oracle A vi phạm quy ước đường đi không rỗng (phát hiện vòng cuối)

M-4 đã chốt quy ước ở **mức định nghĩa** (`07_`, `03_`), nhưng khi rà soát lần cuối phát hiện
**oracle trong `12_` vẫn dùng quy ước cũ**:

```
oracle_A:  stack ← [(s, ∅)] ;  if v == t: return TRUE     # ← trả TRUE cho đường đi rỗng
```

**Vấn đề:** với \(s=t\), oracle A trả TRUE **ngay lập tức** mà chưa đi cạnh nào. Đây là
đường đi **rỗng** — vi phạm quy ước E-9..E-12, và làm oracle **không còn độc lập** với chỉ mục
(vốn dùng quy ước không rỗng). Tệ hơn: với \(P=\emptyset\), oracle A vẫn trả TRUE cho \(s=t\),
trong khi oracle B trả FALSE — hai oracle **lệch nhau**, phá vỡ kiểm tra OC-1.

**Xử lý:** oracle A được sửa để đếm số cạnh \(k\) và chỉ trả TRUE khi \(v=t\) **và** \(k\ge 1\).
Oracle B **vốn đã đúng** (tích luỹ nhãn \(\lambda\) trước khi so sánh \(u=s\), nên luôn ≥1 cạnh).
Tiêu chí kiểm tra **OC-3** sửa thành \(s=t\Rightarrow\) **FALSE**, và **thêm OC-3b**:
\(s=t\) **và** tồn tại chu trình qua \(s\) với mọi nhãn thuộc \(P\) \(\Rightarrow\) **TRUE**.

> **Ghi chú:** đây là lỗi **thực thi mã giả** trong tài liệu, **không** phải lỗi toán học của định
> nghĩa. Nó không làm thay đổi kết luận nào ở §6 — nhưng nếu bỏ qua thì mọi kết luận thực nghiệm
> về oracle đều không đáng tin.

---

## 3. Bảng so sánh Model A / Model B

Điền theo 12 tiêu chí của Phase 51. Mọi mục **đã kiểm chứng bằng script**
(`_tools/audit/phase51_verify_v2.py` và `phase51_model_check*.py`), không suy đoán.

| # | Tiêu chí | **Model A** (\(\Lambda(\pi)\subseteq S\)) | **Model B** (\(P\subseteq\Lambda(\pi)\)) |
|---|---|---|---|
| **1** | **Định nghĩa hình thức** | \(\operatorname{Reach}_A(s,t,S)\iff\exists\pi:s\rightsquigarrow t,\ \Lambda(\pi)\subseteq S\) | \(\operatorname{Reach}_B(s,t,P)\iff\exists\pi:s\rightsquigarrow t,\ P\subseteq\Lambda(\pi)\) |
| **2** | **Ví dụ chấp nhận / từ chối** | Chấp nhận: \(\Lambda=\{\texttt{public}\}, S=\{\texttt{public,internal}\}\). Từ chối: \(\Lambda=\{\texttt{public,pii}\}, S=\{\texttt{public}\}\) | Chấp nhận: \(\Lambda=\{\texttt{public,pii}\}, P=\{\texttt{pii}\}\). Từ chối: \(\Lambda=\{\texttt{public}\}, P=\{\texttt{pii}\}\) |
| **3** | **Tính đơn điệu** | **Đơn điệu theo tập nhãn được phép**: \(S\subseteq S'\Rightarrow\operatorname{Reach}_A(s,t,S)\Rightarrow\operatorname{Reach}_A(s,t,S')\) — **0/2000 vi phạm**. (Không đơn điệu theo \(\Lambda\): nếu \(\Lambda\subseteq S\) thì \(\Lambda'\supseteq\Lambda\) có thể không \(\subseteq S\).) | **Không đơn điệu** theo tập nhãn bắt buộc: \(P\subseteq P'\) **không** kéo theo \(P'\subseteq\Lambda(\pi)\) — **279/2000 vi phạm** |
| **4** | **Quan hệ thứ tự trên các tập nhãn** | Poset \((\mathcal{P}(\mathcal{L}),\subseteq)\). Điều kiện "đường đi thỏa" là **đẳng cấp bao hàm**: \(\Lambda(\pi)\subseteq S\) | Poset \((\mathcal{P}(\mathcal{L}),\subseteq)\), nhưng điều kiện là **siêu tập**: \(P\subseteq\Lambda(\pi)\) |
| **5** | **Cấu trúc antichain thích hợp** | **Tối thiểu** (`amin`), dùng cho **cả hai** chiều, với phép kiểm tra bao hàm ngược \(\exists x\subseteq S\). Phương án thay thế: **upward-closed** (đúng cả hai chiều, tra cứu \(O(1)\), nhưng không rút gọn) | **Tối thiểu** theo chiều đảo (trên \(\{\Lambda(\pi):P\subseteq\Lambda(\pi)\}\)); tóm tắt **phụ thuộc \(P\)** |
| **6** | **Điều kiện soundness** | Âm tính sound đòi hỏi antichain **tối thiểu** (hoặc upward-closed). Tóm tắt tối đa **không** đủ cho bất kỳ chiều nào | Âm tính sound đòi hỏi tối thiểu trên \(\{\Lambda(\pi): P\subseteq\Lambda(\pi)\}\) — tương đương Model A về hình dạng |
| **7** | **Khả năng xây partial index** | **Có**, với điều kiện: chỉ âm tính sound (một chiều) | **Có**, nhưng tóm tắt phụ thuộc \(P\) → phá vỡ P10 "tách độc lập chính sách" |
| **8** | **Tương thích U1** | **Có** — join theo thứ tự tôpô, bất biến tóm tắt tự nhiên. Kiểm chứng join `amin` qua U1: âm tính đúng **0/20000 sai** | **Có**, nhưng phải lưu tập nhãn **đã qua** (không phải tập nhãn đường đi) → bộ nhớ lớn hơn |
| **9** | **T1–T4 ứng viên** | T1 khả thi trên **một** biến tối thiểu; T2 đơn giản hơn (một hệ số \(\kappa\)); T3 cần hàm tiềm năng trên **công việc tồn đọng**; T4 không đổi | T1 khả thi; T2 khó hơn (tóm tắt phụ thuộc chính sách); T3 khó hơn |
| **10** | **Trùng lặp với prior art** | **Cao** ở tầng bài toán: DLCR, Chen & Singh, Landmark, P2H+ | **Thấp hơn** ở tầng ngữ nghĩa *index*, nhưng **cao** ở tầng *độ khó*: path-contains |
| **11** | **Giá trị khoa học** | Tính mới **phải** nằm ở tổ hợp (partial + âm tính sound + động + ngân sách bộ nhớ), không ở ngữ nghĩa | Tính mới **có thể** nằm ở ngữ nghĩa, nhưng gặp rào cản NP-completeness |
| **12** | **Ứng dụng AI Agent Security** | "Chỉ được dùng nhãn đã phép" — whitelist IFC (Bell-LaPadula). Trả lời: *"luồng này có **an toàn** không?"* | "Luồng này có mang nhãn `pii` không?" — taint-tracking (TTP). Trả lời: *"luồng này có **bị nhiễm** không?"* |

### 3.1. Bổ sung: độ khó toán học

| Mô hình | Độ khó trên DAG | Ghi chú |
|---|---|---|
| **Model A** | **Không NP-hard** | Rút gọn về "đường đi mà mọi nhãn đều thuộc \(S\)" — quy đổi tương đương với đường đi trên đồ thị **bỏ nhãn**. Trả lời duy nhất |
| **Model B** (không rút gọn) | **NP-complete** | "Đường đi chứa đủ tập nhãn" = **path-contains**. Đã công bố là NP-complete cho đường đi đơn giản trên DAG (Zhang et al. 2023, §III — **ESTABLISHED PRIOR ART**, đã trích trong `03_` §1.1) |
| **Model B** (rút gọn, bỏ nhãn cấm) | **≡ Model A** | "Đường đi chỉ mang nhãn thuộc \(S\)" — **đúng bằng** Model A. `03_` §8.1 đã ghi nhận điều này |

> **Điểm then chốt:** *bản rút gọn* của Model B **trùng** Model A. *Bản đầy đủ* của Model B
> NP-complete. Như vậy **giá trị của Model B nằm ở đúng chỗ bị NP-completeness chặn** —
> tức không có giá trị nghiên cứu thực tế trong phạm vi hiện tại.

---

## 4. Phân tích antichain — phải giữ tối đa hay tối thiểu?

Đây là câu hỏi trung tâm của Phase 51, và câu trả lời **không phải** "tối đa" như khung gốc giả định.

### 4.1. Bảng tổng hợp (số liệu chính thức — vòng 3)

| Biến tóm tắt | Phép kiểm tra | Dùng cho **dương tính** | Dùng cho **âm tính** | Bảo hàm theo \(\subseteq\) |
|---|---|---|---|---|
| `amax` — tối đa | bao hàm ngược | **SAI** (1 809/3 412 = 53,02 %) | **Đúng** (0/2 224 sai) | **Đúng** (0/20 000 vi phạm) |
| `amax` — tối đa | thành viên | **SAI** (2 300/3 412 = 67,41 %) | **Đúng** (0/2 224 sai) | **Đúng** |
| **`amin` — tối thiểu** | **bao hàm ngược** | **ĐÚNG (0/3 412 sai)** | **ĐÚNG (0/2 224 sai)** | Sai (522/20 000) — **nhưng âm tính vẫn đúng** |
| `amin` — tối thiểu | thành viên | **SAI** (1 698/3 412 = 49,77 %) | **Đúng** (0/2 224 sai) | Sai |
| `upward-closed` | thành viên | **Đúng** (0 sai) | **Đúng** (0 sai) | **Đúng** — nhưng \(|S^{\uparrow}[v]|\le 2^\sigma\) |

### 4.2. Nguyên tắc — tại sao một biến tối thiểu đủ cho cả hai chiều

> "Đường đi thỏa \(S\)" \(\iff\) "\(S\) là tập **bao hàm** tập nhãn đường đi".

Điều kiện bao hàm là **hướng lên** theo quan hệ \(\subseteq\). Vì vậy:

- Muốn **tra cứu \(O(1)\)** → cần tóm tắt chứa **mọi** tập bao hàm → **upward-closed**
  (không rút gọn, \(|S^{\uparrow}[v]|\le 2^\sigma\)).
- Muốn tóm tắt **rút gọn** (antichain) → dùng **chiều tối thiểu**, và phép kiểm tra là
  **bao hàm ngược** \(\exists\,x\in S[v],\, x\subseteq S\).

**Đẳng ẩu then chốt** (đây là phát hiện của vòng 2 — vòng 1 đã sai khi kết luận cần hai biến):

\[
\exists\,p\in\mathcal{F}[v],\ p\subseteq S
\;\iff\;
\exists\,x\in\operatorname{amin}(\mathcal{F}[v]),\ x\subseteq S
\]

*Chứng minh (ghi lại để tác giả dùng khi viết chứng minh):*

- \((\Rightarrow)\) Nếu \(\exists\,p\in\mathcal{F}[v]\) với \(p\subseteq S\), thì \(p\) chứa một
  phần tử **tối thiểu** \(x\) của \(\mathcal{F}[v]\) với \(x\subseteq p\subseteq S\), và
  \(x\in\operatorname{amin}(\mathcal{F}[v])\).
- \((\Leftarrow)\) Nếu \(x\in\operatorname{amin}(\mathcal{F}[v])\) và \(x\subseteq S\), thì
  \(x\in\mathcal{F}[v]\), tức \(x=\Lambda(\pi)\) cho một đường đi \(\pi\) nào đó, và
  \(\Lambda(\pi)\subseteq S\).

Vậy **một** antichain tối thiểu với **một** phép kiểm tra bao hàm ngược là **chính xác tuyệt đối**
cho Model A — ở **cả hai** chiều.

> **Hệ quả thực tế:** không cần hai biến \(S^{+}\)/\(S^{-}\). Hệ số bộ nhớ \(\kappa\) trong T2
> chỉ cần phát biểu cho **một** biến. Phép join chỉ còn **một**.

### 4.3. Bác bỏ tuyên bố "chỉ Model A dùng được antichain"

Tuyên bố trong `01_`, `02_`, `03_` là: *"Mô hình B không đơn điệu theo tập nhãn của đường đi, nên
không biểu diễn được bằng tập phần tử tối đa."*

| Bước của tuyên bố | Kiểm chứng | Kết luận |
|---|---|---|
| "Model B không đơn điệu theo tập nhãn của đường đi" | Đúng: \(P\subseteq\Lambda\) không kéo theo với \(\Lambda'\) bất kỳ | **Đúng** |
| "→ không biểu diễn được bằng tập phần tử tối đa" | \(A=\operatorname{amax}\{\Lambda(\pi):P\subseteq\Lambda(\pi)\}\), kiểm tra \(P\subseteq A\): **0/5000 sai** | **SAI** |
| "→ đây là lý do *cấu trúc*" | Cả hai mô hình đều dùng được antichain — theo **chiều tối thiểu** | **SAI** |

> **Điểm mấu chốt:** mối liên hệ giữa Model A và Model B là **đối xứng theo phép đảo tập nhãn**.
> Cụ thể: Model B với tập bắt buộc \(P\) và tập cấm \(\mathcal{F}\) là **tương đương** Model A
> trên bảng chữ cái đảo \(\mathcal{L}' = \mathcal{L} \setminus \mathcal{F}\), với tập nhãn được phép
> \(S = \mathcal{L}' \setminus P\). Đây là phép đảo quy nạp, **không** phải trường hợp đặc biệt.

### 4.4. Hệ quả cho thiết kế

| Quyết định | Nội dung |
|---|---|
| **D-4** | **Một** biến: \(S[v] = \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)\), \(\mathcal{F}[v]\) chỉ gồm đường đi **không rỗng**. Phép kiểm tra duy nhất: **bao hàm ngược** |
| **D-4′** | Phương án thay thế: một biến **upward-closed** \(S^{\uparrow}[v]\) — đúng cả hai chiều, tra cứu \(O(1)\), nhưng \(\lvert S^{\uparrow}[v]\rvert\le 2^\sigma\) (**không rút gọn**) |
| **D-5** | Antichain theo **chiều tối thiểu** cho Model A. `amax` **không** dùng được cho phép dương tính |
| **D-6** | **Một** phép join \(\sqcup\) trên antichain tối thiểu: giữ **âm tính sound**, **không** giữ bảo hàm theo \(\subseteq\) |
| **P2** | Join giữ **âm tính sound** (và tính đúng đắn hai chiều) — **không** phát biểu theo chiều bảo hàm |
| **P9** | Sperner áp dụng cho **một** biến antichain; **không** áp dụng cho biến upward-closed |
| **T2** | \(\operatorname{mem}(I)=\operatorname{mem}(S)+\operatorname{mem}(\text{phụ trợ})\) — **một** hệ số \(\kappa\) |

---

## 5. Phân tích các định lý bị ảnh hưởng

### 5.1. T1 — SOUNDNESS

| Mục | Đánh giá |
|---|---|
| **Trạng thái trước** | `PROPOSED` — chưa có chứng minh |
| **Trạng thái sau** | **`PROPOSED`** — vẫn chưa có chứng minh (không đổi) |
| **Vì sao bị ảnh hưởng** | Giả định (i) "tính siêu xấp xỉ (P2, P4)" là **chiều bảo hàm** — ngược với điều cần cho âm tính sound. T1 như định nghĩa hiện tại **không suy ra được** từ P2/P4 |
| **Điều kiện thay thế** | Thay (i) bằng: **âm tính sound của biến tóm tắt tối thiểu** (P2) + bất biến U1 (P4), trên \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) |
| **Bằng chứng thực nghiệm** | Kiểm chứng join `amin` qua U1 cho âm tính đúng trên **20 000/20 000** mẫu — đây là **cơ sở thực nghiệm**, **không phải chứng minh** |
| **Phản ví dụ còn cần** | CE-1, CE-2, CE-3 — chưa dựng |
| **KC-2 — nguy cơ mệnh đề định nghĩa** | Vẫn nguyên. T1 chỉ có giá trị nếu chứng minh được *từ dữ liệu hạn chế* |
| **KC-1 — đối chiếu BFL** | Chưa làm — **ưu tiên cao nhất, tháng 1** |

### 5.2. T2 — RÀNG BUỘC BỘ NHỚ

| Mục | Đánh giá |
|---|---|
| **Ảnh hưởng** | Hằng số \(\kappa\) chỉ cần bao hàm **một** biến tóm tắt — đây là **đánh đổi có lợi** so với thiết kế hai biến của vòng 1 |
| **Sửa** | \(\operatorname{mem}(I) = \operatorname{mem}(S) + \operatorname{mem}(\text{phụ trợ})\), với \(\kappa = \kappa(\sigma,\mathscr{P})\) |
| **P9 (Sperner)** | Vẫn đúng cho biến antichain. **Không** dùng được cho biến upward-closed — nếu chọn D-4′ thì \(\kappa\) phải chứa \(2^\sigma\), tệ hơn hẳn theo asymptotic so với \(\binom{\sigma}{\lfloor\sigma/2\rfloor}\) |
| **P10/P11** | P10 ("tóm tắt không phụ thuộc chính sách") **vẫn đúng** cho Model A — đây là ưu thế thật của Model A so với Model B |
| **Trạng thái** | `PROPOSED` — không đổi |

### 5.3. T3 — BẢO TRÌ TĂNG DẦN

| Mục | Đánh giá |
|---|---|
| **Ảnh hưởng** | Hàm tiềm năng \(\Phi\) đo công việc tồn đọng cho **một** phép join (chiều tối thiểu) — đơn giản hơn thiết kế hai biến |
| **Rủi ro mới** | Join trên tối thiểu **không** bảo hàm theo \(\subseteq\) → hàm tiềm năng không đơn điệu đơn giản như P12 giả định |
| **Trạng thái** | `PROPOSED` — không đổi, nhưng **P12 cần sửa** |

### 5.4. T4 — ĐẶC TRƯNG \(\mathcal{F}(B)\)

| Mục | Đánh giá |
|---|---|
| **Ảnh hưởng** | \(\mathcal{F}\) đo trên **cấu trúc chỉ mục cụ thể** → phải ghi rõ đó là **một** biến tóm tắt tối thiểu |
| **Trạng thái** | `PROPOSED` — không đổi |

### 5.5. Bổ đề và giả thuyết bị ảnh hưởng

| Mã | Vấn đề | Xử lý Phase 51 |
|---|---|---|
| **D-3** | Công thức Model B gắn nhãn Model A | **Đã sửa** |
| **D-4** | Tóm tắt siêu xấp xỉ không suy ra được phép **dương tính** | **Đã sửa** — **một** biến tối thiểu, dùng cho cả hai chiều |
| **D-4′** | Phương án thay thế upward-closed | **Đã thêm** (vòng 2) |
| **D-5** | Antichain chưa chỉ rõ chiều | **Đã sửa** — chiều **tối thiểu** cho Model A |
| **D-6** | Join chưa nêu rõ tính chất | **Đã sửa** — **một** phép join, chiều tối thiểu |
| **D-10, D-11** | Đối tượng chứng nhận âm phải phù hợp với biến âm tính | **Đã sửa** |
| **P1** | Đơn điệu của `contribute` — phải xác định trên biến nào | **Đã sửa** |
| **P2** | "Join bảo toàn tính siêu xấp xỉ" — chiều bảo hàm, ngược âm tính | **Đã sửa** — phát biểu theo chiều âm tính sound |
| **P3** | Kết hợp–giao hoán của join | **Đã sửa** |
| **P4** | Bất biến theo U1 — nội dung "siêu xấp xỉ" phải thay bằng "âm tính sound" | **Đã sửa** |
| **P5** | `FRESH` — vị từ phải khớp **đúng chiều toán học** của mô hình | **Đã sửa** |
| **P8** | "Đơn điệu của `project`" — phải xác định theo biến nào | **Đã sửa** |
| **P9** | Sperner — chỉ cho biến antichain | **Đã sửa** |
| **P10, P11** | "Không phụ thuộc chính sách" — ưu thế thật của Model A | **Giữ**, làm rõ |
| **H1-a** | Phát biểu bằng ngôn ngữ siêu xấp xỉ, yêu cầu hai biến | **Đã viết lại** (vòng 3) — một biến tối thiểu, đúng cả hai chiều |
| **H1-b** | `FRESH` sound | **Đã sửa** — nêu rõ chiều |
| **CE-2** | Phản ví dụ "gộp lớp quá mức" | **Đã sửa** |
| **E-9..E-12** | Trường hợp biên | **Đã thêm** (vòng 2) — gồm quy ước đường đi không rỗng |

> **Lưu ý:** P6–P7, P12–P17, T1–T4, CE-1..CE-9 vẫn ở trạng thái `PROPOSED`.
> **Không** định lý nào được đánh dấu `PROVEN`. **Không** viết chứng minh thay tác giả.

---

## 6. Kết luận và lý do lựa chọn

### 6.1. Quyết định: **GIỮ MÔ HÌNH A**

> **Không** phải `DECISION_PENDING` — bằng chứng đủ để chốt.
> **Không** phải `CONDITIONAL GO` *mới* — trạng thái đề tài vẫn là `CONDITIONAL GO` (`FINAL_` §12), và
> Phase 51 **không** nâng hay hạ trạng thái đó.

### 6.2. Lý do thật (thay thế lý do sai)

Lý do nêu trong khung hiện tại (*"Model B không dùng được antichain"*) là **sai** và đã bị gỡ.
Lý do thật, theo thứ tự sức nặng:

| # | Lý do | Loại | Bằng chứng |
|---|---|---|---|
| **1** | **Model B (không rút gọn) NP-complete trên DAG** | **Cấu trúc** | `03_` §1.1 đã trích: "đường đi đơn giản với ràng buộc nối chuỗi nhãn là NP-complete" (Zhang et al. 2023 §III — ESTABLISHED PRIOR ART). Bản rút gọn của Model B **trùng** Model A, nên **không** có phiên bản nào vừa khác vừa dễ |
| **2** | **Model A giữ được tính độc lập chính sách (P10)** | **Cấu trúc** | Tóm tắt Model A chỉ phụ thuộc tập nhãn; Model B phải lưu tập nhãn **đã qua** → phụ thuộc \(P\) → phá P10, và phá trực tiếp câu trả lời cho "policy drift" |
| **3** | **Tiền lệ mạnh, so sánh được** | Thực tiện | DLCR, Chen & Singh, Landmark đều dùng ngữ nghĩa Model A |
| **4** | **Khả thi trong 1.950 giờ với một tác giả** | Thực tiện | Oracle, harness, prototype đã có |

> **Lưu ý về lý do 2 — đây là lý do mới, chưa từng nêu trong khung.** Việc Model B buộc phải
> lưu tập nhãn đã qua (không phải tập nhãn đường đi) làm tăng bộ nhớ theo cấp số mũ của
> \(\sigma\) — điều tương phản trực tiếp với trục tối ưu "ngân sách bộ nhớ" của đề tài.

### 6.3. Đánh giá lại tính mới sau khi sửa

> **Không** tuyên bố tính mới tuyệt đối.

| Tầng | Đánh giá |
|---|---|
| **Ngữ nghĩa** | **KHÔNG** có tính mới — đã có tiền lệ dày (DLCR, Chen & Singh, Landmark, P2H+). Bài báo **không được** tuyên bố mới ở tầng này |
| **Âm tính sound + một phần** | Đây là **tổ hợp** chưa có tiền lệ đầy đủ. **Đây** là nơi tính mới phải nằm |
| **Bất biến U1 + âm tính sound** | **Khoảng trống thật** — DLCR chèn/xóa, Landmark tĩnh; U1 (append-only theo thứ tự tôpô) chưa được khai thác cho âm tính sound |
| **Ngân sách bộ nhớ như tham số tối ưu** | **Khoảng trống thật** — các công trình trước cho bộ nhớ phụ thuộc \(\sigma\), chưa coi bộ nhớ là biến quyết định |
| **Đóng góp mới sau Phase 51** | **Định nghĩa biến tóm tắt tối thiểu** cho âm tính sound — nhưng đây là **kỹ thuật chuẩn hoá**, không phải phát minh. **Phải nêu rõ** là chuẩn hoá, không phải đóng góp lý thuyết mới |

> **Kết luận về tính mới:** đóng góp vẫn **có thật**, nhưng **nhỏ hơn** so với những gì bộ khung
> gợi ý trước đây. Phase 51 **không** phủ nhận đóng góp; nó **thu hẹp** phạm vi tuyên bố cho
> trung thực.

### 6.4. Điều chỉnh kill criteria

| Mã | Điều chỉnh |
|---|---|
| **K6** | Bổ sung: bài quyết định phải khớp **âm tính sound + một phần + Mô hình A**, **và** phải chứng minh được điều kiện âm tính sound trên **biến tóm tắt tối thiểu** (không chỉ trên tóm tắt siêu xấp xỉ) |
| **K4 / K4b** | Kích thước biến tóm tắt **tối thiểu** phải siêu bậc hai nhất quán — **hoặc** biến upward-closed vượt ngân sách |
| **K3 / K3b** | Phải lập luận soundness **qua** tóm tắt tối thiểu trong 12 tuần, không chỉ "lập luận soundness" chung chung |
| **RB-1.x** | Nhánh pivot: nếu tóm tắt tối thiểu không cho \(\mathrm{CR}^+\) chấp nhận được → chuyển sang biến upward-closed đơn nhất (đánh đổi bộ nhớ) |

---

## 7. Các file đã sửa

Tất cả trong `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/`.

| # | File | Nội dung sửa |
|---|---|---|
| 1 | `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` | **Gỡ** tuyên bố "Model B không dùng được antichain"; thay bằng phân biệt đúng; cập nhật lý do chọn (NP-complete + P10); điều kiện biến tối thiểu |
| 2 | `02_PHAM_VI_VA_GIOI_HAN.md` | Bảng so sánh §2.1 sửa (đơn điệu có số đo; antichain của Model B **Được**); họ chính sách mô tả lại; lý do chọn sửa + đính chính |
| 3 | `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | **§1.4 công thức sửa** thành \(\Lambda(\pi)\subseteq P\); bảng Singleton/Conjunctive sửa; **thêm §1.5** — định nghĩa **một** biến tóm tắt + quy ước đường đi không rỗng + bảng kiểm chứng; §8 và §9 sửa |
| 4 | `04_CAU_HOI_NGHIEN_CUU.md` | §1.4 đính chính: định nghĩa toán học của RQ1 nêu **một** biến tối thiểu (đã **xoá** khối đính chính bị lặp); H1-a trong §1.5 sửa |
| 5 | `05_GIA_THUYET_KHOA_HOC.md` | **H1-a viết lại hoàn toàn** — một biến tối thiểu, đúng cả hai chiều, kèm bằng chứng đẳng ẩu và quy ước đường đi không rỗng; bảng kiểm chứng và phép thử bác bỏ sửa |
| 6 | `06_DONG_GOP_KHOA_HOC_COT_LOI.md` | Thêm **tuyên bố cấm N-17**: không được tuyên bố "dùng antichain tối thiểu là đóng góp mới" |
| 7 | `07_KHUNG_DINH_LY_VA_BO_DE.md` | **D-3, D-4, D-4′, D-5, D-6, D-10 sửa**; **P1–P8 viết lại** theo một biến; T1 giả định sửa; **E-9..E-12 thêm** (quy ước đường đi không rỗng); CE-2 sửa; T2 sửa (κ cho **một** biến); P9 bổ sung; P5 sửa |
| 8 | `08_MO_HINH_TOI_UU_HOA.md` | D-2 viết lại: cơ chế lỗi là **dùng nhầm biến tóm tắt**, kèm số đo kiểm chứng mới |
| 9 | `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` | Hướng A mô tả **một** biến tối thiểu; Decision Matrix sửa; **SD-2′** chuyển từ OPEN QUESTION → **ĐÃ TRẢ LỜI** |
| 10 | `10_KIEM_TOAN_TINH_MOI.md` | Bảng "bốn chân": đính chính cột "Âm tính sound"; thu hẹp phạm vi tuyên bố tính mới; số đo kiểm chứng cập nhật |
| 11 | `12_PHUONG_PHAP_THUC_NGHIEM.md` | §1.2 thêm đính chính: "Oracle A / Oracle B" là **hai hiện thực của Mô hình A**, **không** phải hai mô hình ngữ nghĩa; **§1.2 sửa oracle_A** theo quy ước đường đi không rỗng (đếm số cạnh \(k\), chỉ trả TRUE khi \(k\ge 1\)); **§1.4 sửa OC-3** (\(s=t\) → FALSE) và **thêm OC-3b** (chu trình qua \(s\) → TRUE) |
| 12 | `13_UNG_DUNG_AI_AGENT_SECURITY.md` | §5 nêu rõ: chứng nhận âm tính dựa trên **biến tối thiểu**; phân biệt bài toán đề tài với taint-tracking |
| 13 | `17_RUI_RO_VA_GO_NO_GO.md` | Thêm **K3b**, **K4b**; thêm rủi ro **R-N-08** (đã **xoá bản lặp**), **R-N-09**, **R-N-10** (quên quy ước đường đi không rỗng) |
| 14 | `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | §2.3 đính chính Phase 51 (lý do mới + biến tối thiểu); số liệu **12 397**; danh mục tài liệu thêm file audit |
| 15 | `README.md` | Cảnh báo Phase 51 ở đầu; mục **2b** viết lại theo kết luận vòng 3; số liệu **12 397**; thêm audit vào lộ trình |
| 16 | `EXECUTION_STATUS_VI.md` | Thêm **Phase 51** vào bảng tiến độ; sửa **Q-1**; thêm **Q-12..Q-14** (viết lại theo một biến); thêm rủi ro **P2-51**, **F-04** (sửa), **NP-51**; thêm §3.1 (bốn lỗi ngữ nghĩa); thêm lần 3 vào lịch sử |
| — | `SEMANTIC_CONSISTENCY_AUDIT.md` | **File mới** — tài liệu này (vòng 3) |

**Đã kiểm tra và KHÔNG cần sửa** (không chứa công thức hay tuyên bố phụ thuộc mô hình):
`00_DOC_TRUOC_KHI_BAT_DAU.md`, `11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv`,
`14_SAN_PHAM_DONG_GOP_CONG_DONG.md`, `15_CHIEN_LUUC_CONG_BO_Q1.md`,
`16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md`, `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`,
`19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CU.md`, `20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md`,
`21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md`.

> **Ghi chú về `11_MA_TRAN_SO_SANH_CONG_TRINH_TRUOC.csv`:** cột `axis_2_mo_hinh_nhan` ghi `"A (labels(path) subset S)"`
> cho DLCR, Chen & Singh, Landmark, P2H+ — **đã đúng** ngay từ đầu, khớp với Mô hình A. Cột này
> **không cần sửa**. Riêng hàng TTP ghi `"KHONG_AP_DUNG"` cho ngữ nghĩa — đúng, vì TTP dùng ngữ nghĩa
> taint (Mô hình B).

### 7.1. Công cụ kiểm chứng

| File | Nội dung |
|---|---|
| `_tools/audit/phase51_verify_v2.py` | **Script chuẩn của vòng 2–3.** Phân biệt A/B (20 000 mẫu); đơn điệu; antichain `amax`/`amin`/`upward-closed` × 2 phép kiểm tra × 2 chiều; join qua U1; chế độ bật/tắt đường đi rỗng |
| `_tools/audit/phase51_patch_v2_03.py` | Vá marker-based cho `03_` §1.5 |
| `_tools/audit/phase51_patch_v3.py` | Vá vòng 3 cho 8 file (`04_`, `05_`, `09_`, `13_`, `17_`, `01_`, `FINAL_`, `README`) |
| `_tools/audit/phase51_patch_v4.py` | Vá vòng 4 — dọn tham chiếu cũ `S+`/`S-` và số liệu vòng 1 trong 8 file |
| `_tools/audit/phase51_model_check*.py` | Các script kiểm chứng vòng 1 (đơn điệu, antichain, join, độ khó, Model B) — vẫn giữ làm **đối chiếu chéo** |

---

## 8. Nội dung chưa thể xác minh

> Danh sách trung thực những gì Phase 51 **không** làm được.

| # | Nội dung | Vì sao chưa xác minh |
|---|---|---|
| **1** | **Độ khó NP-completeness của Model B** | Dựa trên trích dẫn **ESTABLISHED PRIOR ART** (Zhang et al. 2023 §III) trong `03_` §1.1 — **không** tự chứng minh lại. Chưa đọc toàn văn bài gốc trong Phase 51 |
| **2** | **Tính đúng đắn của `FRESH`** (P5, P6, P7) | Chưa có chứng minh. Phase 51 chỉ xác định **chiều toán học** mà `FRESH` phải khớp |
| **3** | **T1, T2, T3, T4** | Tất cả vẫn `PROPOSED`. Phase 51 **không** viết chứng minh |
| **4** | **P1–P8 (bản viết lại)** | Được **định nghĩa lại** và kiểm chứng bằng mẫu ngẫu nhiên, nhưng **chưa** có chứng minh toán học |
| **5** | **Sai số của kiểm chứng ngẫu nhiên** | Các kiểm chứng là **thực nghiệm trên mẫu ngẫu nhiên**, **không phải chứng minh**. Tỉ lệ sai 0/N trên N mẫu **không** chứng minh tính đúng đắn nói chung |
| **6** | **Đối chiếu prior art với DLCR, Chen & Singh, Landmark, RLC** | `10_` đã làm ở Phase 39. Phase 51 **không** đọc lại toàn văn. Trạng thái bảng so sánh giữ nguyên, chỉ sửa phần **mô tả ngữ nghĩa** |
| **7** | **Điều kiện soundness của họ BFL** (KC-1) | Chưa đọc — vẫn là ưu tiên cao nhất của tháng 1 |
| **8** | **Độ lớn thực tế của \(\mathrm{CR}^{+}\) với biến tối thiểu** | Chưa có thực nghiệm. Có rủi ro \(\mathrm{CR}^{+}\) giảm so với thiết kế tối đa — **cần đo** |
| **9** | **Bộ nhớ thực tế của thiết kế một biến tối thiểu** | Chưa đo. Về lý thuyết **nhỏ hơn** thiết kế hai biến của vòng 1, nhưng cần đo trước khi chốt T2 |
| **10** | **Tính đúng đắn của oracle** | Phase 51 **không** chứng minh oracle đúng — nhưng đã **tìm ra và sửa** một lỗi quy ước (M-5: oracle A trả TRUE cho đường đi rỗng). Xem §2.5. Kiểm tra OC-1..OC-6 vẫn **chưa chạy** — đó là công việc tuần 1 |
| **11** | **Tính đúng đắn của quy ước "đường đi không rỗng" trong ngữ cảnh thực** | Quy ước đã được **chốt về mặt toán học** và kiểm chứng, nhưng tác giả phải cân nhắc hệ quả với trường hợp \(s=t\) trong bài báo |
| **12** | *(mới)* **Mã giả oracle sau khi sửa đã được chạy thật chưa?** | **Chưa.** M-5 sửa mã giả **trong tài liệu**; mã nguồn oracle thực tế (tuần 1) phải được viết lại theo đúng mã giả này. Nếu không, mọi kết luận thực nghiệm sẽ dùng oracle sai |

---

## 9. Những quyết định cần tác giả xác nhận

> Những điểm dưới đây **không** thể quyết được bằng kiểm chứng máy — chúng là **lựa chọn
> khoa học**, và tác giả phải xác nhận.

| # | Quyết định | Phương án | Khuyến nghị | Ưu tiên |
|---|---|---|---|---|
| **Q1** | **Chọn biến tóm tắt nào làm cơ sở** | (a) Một biến antichain **tối thiểu**; (b) Một biến **upward-closed** | **(a)** — rút gọn, đúng cả hai chiều, \(\kappa\) nhỏ; (b) tra cứu \(O(1)\) nhưng \(\kappa\) chứa \(2^\sigma\), tệ hơn hẳn theo asymptotic | **Rất cao** |
| **Q2** | **Phạm vi âm tính sound trong T1** | (a) Chỉ âm tính (một chiều); (b) Cả hai chiều | **(b)** — biến tối thiểu đã đúng cả hai chiều, không tốn thêm gì | Cao |
| **Q3** | **Có đưa Model B thành "hướng tương lai" trong bài báo không?** | (a) Có, nêu tường minh; (b) Không | **(a)** — `02_` §2.4 và `03_` §8.4 **đã yêu cầu** nêu rõ; bỏ qua sẽ bị reviewer chất vấn | Cao |
| **Q4** | **Phạm vi tuyên bố tính mới** | (a) Thu hẹp theo §6.3; (b) Giữ rộng như cũ | **(a)** — bắt buộc; (b) rủi ro bị bác bỏ ở KC | **Rất cao** |
| **Q5** | **Có dùng `FRESH` theo chiều âm không?** | (a) Có; (b) Chỉ chiều dương | **(a)** — bắt buộc cho F-01/F-03; (b) nghĩa là mất âm tính sound | Cao |
| **Q6** | **Ngân sách giờ cho giai đoạn sửa lại khung** | (a) Không tính vào 1.950 giờ; (b) Phân bổ lại | **(a)** — sửa khung không phải nghiên cứu; nhưng cần nêu rõ trong bài báo | Trung bình |
| **Q7** | **Có thực hiện KC-1 (đối chiếu BFL) sớm không?** | (a) Có, tháng 1; (b) Trì hoãn | **(a)** — rủi ro K3 | Cao |
| **Q8** | *(mới, vòng 2)* **Quy ước đường đi không rỗng trong bài báo** | (a) Chốt như hiện tại (≥ 1 cạnh); (b) Xử lý riêng trường hợp \(s=t\) | **(a)** — và nói rõ trong §Định nghĩa. Trường hợp \(s=t\) nên được xử lý như một truy vấn riêng, không phải bằng đường đi rỗng | **Rất cao** |

---

## 10. Trạng thái sau Phase 51

| Hạng mục | Trước | Sau |
|---|---|---|
| Mô hình ngữ nghĩa | Model A (ghi nhãn sai ở 3 nơi) | **Model A thống nhất** |
| Lý do chọn mô hình | **Sai** ("Model B không dùng antichain") | **Đúng** (NP-complete + P10) |
| Định nghĩa tóm tắt D-4 | Siêu xấp xỉ — **không** suy ra được phép **dương tính** | **Một biến tối thiểu**; đúng **cả hai** chiều |
| Quy ước đường đi | Chưa chốt (đường đi rỗng làm hỏng âm tính sound) | **Đã chốt**: ≥ 1 cạnh |
| Mã giả oracle | Oracle A trả TRUE cho đường đi rỗng (vi phạm quy ước) | **Đã sửa** (M-5): đếm cạnh \(k\), chỉ TRUE khi \(k\ge 1\); OC-3 sửa + thêm OC-3b |
| Số biến tóm tắt | 1 (sai) → 2 (vòng 1) | **1** (đúng, vòng 2) |
| Cơ sở lý thuyết của T1 | **Rỗng** (chiều ngược) | **Có hướng** — vẫn `PROPOSED`, chưa chứng minh |
| Trạng thái đề tài | `CONDITIONAL GO` | **`CONDITIONAL GO`** (không đổi) |
| Định lý `PROVEN` | 0 | **0** — không đổi |
| Kết quả thực nghiệm giả | 0 | **0** — không đổi |

> **Tác giả có thể bắt đầu nghiên cứu trên bài toán đã được định nghĩa thống nhất.**
> Việc còn lại là **chứng minh** — và đó là đúng vai trò của tác giả.

---

## 11. Ghi chú về quy trình

| Mục | Ghi chú |
|---|---|
| **Lịch sử** | **Không** xóa. Các sửa đổi Phase 51 được ghi ở tài liệu này và trong `EXECUTION_STATUS_VI.md` |
| **Kết quả thực nghiệm** | **Không** tạo, **không** sửa, **không** bịa. Các "kiểm chứng" trong tài liệu này là **kiểm chứng máy trên tập ngẫu nhiên**, được ghi rõ là *bằng chứng thực nghiệm*, **không phải chứng minh toán học** |
| **Chứng minh** | **Không** viết thay tác giả. Mọi định lý vẫn `PROPOSED` |
| **Tính mới** | **Không** tuyên bố tuyệt đối — §6.3 nêu rõ tầng nào không có tính mới |
| **Ngôn ngữ** | Toàn bộ tiếng Việt; thuật ngữ, DOI, công thức giữ nguyên tiếng Anh |
| **Quét tự động** | `_tools/audit/phase51_final_scan.py` quét **25** file Markdown — bảng, công thức Model B gán nhầm nhãn, tuyên bố `PROVEN` không có chứng minh, hai biến `S⁺/S⁻`, số liệu cũ, quy ước đường đi rỗng, **và** mã giả oracle không có điều kiện số cạnh. Kết quả cuối: **0 lỗi, 0 cảnh báo** |

---

**Tài liệu kết thúc.**
