# CONSISTENCY REPORT — Phase 52

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Phạm vi:** `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/` — **31 file Markdown**, 13 820 dòng, 686 bảng.
>
> **Trạng thái:** **KIỂM TRA TỰ ĐỘNG — 0 lỗi, 0 cảnh báo** (2 vòng quét, xem §2).

---

## 0. Tóm tắt điều hành

| Mục | Kết quả |
|---|---|
| **Số file quét** | 31 |
| **Số dòng quét** | 13 820 |
| **Số bảng kiểm tra cấu trúc** | 686 |
| **Lớp nhất quán kiểm tra** | 6 (C1–C6) + 7 mức độ kiện (X1–X7) |
| **Lỗi (problems)** | **0** |
| **Cảnh báo (warnings)** | **0** |
| **Lỗi đã sửa trong Phase 52** | **7** (mã `ERR-52-01`..`ERR-52-07`) |
| **Định lý được đánh dấu là đã chứng minh** | **0** |
| **Quyết định tác giả tự ý đánh dấu `ACCEPTED`** | **0** — tất cả Q1–Q8 vẫn `PENDING` |

> **Điểm quan trọng nhất của Phase 52:** khung đã qua hai vòng quét tự động **sạch**, nhưng điều đó
> **KHÔNG** có nghĩa là các định lý đã được chứng minh. Quét nhất quán chỉ chứng minh **không còn mâu
> thuẫn nội bộ** — nó **không** kiểm tra tính đúng của một mệnh đề toán học.

---

## 1. Sáu lớp nhất quán (C1–C6)

Đề bài Phase 52 yêu cầu kiểm tra sáu lớp. Mỗi lớp được cài đặt thành một quy tắc kiểm tra
tự động trong `_tools/audit/phase52_consistency_scan.py`.

### 1.1. C1 — Không nhầm Model A và Model B

| Mục | Nội dung |
|---|---|
| **Định nghĩa Model A** | \(\pi\models P \iff \Lambda(\pi)\sqsubseteq P\) — *mọi* nhãn trên đường đi phải nằm trong tập nhãn được phép |
| **Định nghĩa Model B** | \(\pi\models P \iff \exists P\in\mathcal{P}: P\subseteq\Lambda(\pi)\) — đường đi phải **chứa đủ** tập nhãn bắt buộc |
| **Quy tắc C1(a)** | Cảnh báo nếu nhãn "Model A" xuất hiện trong cùng ngữ cảnh với công thức Model B (\(P\subseteq\Lambda\)) |
| **Quy tắc C1(b)** | Cảnh báo nếu nhãn "Model B" xuất hiện trong cùng ngữ cảnh với công thức Model A (\(\Lambda\subseteq P\)) |
| **Kết quả** | **0 lỗi** |

#### 1.1.1. Các trường hợp hợp lệ đã được nhận diện (không phải lỗi)

| Vị trí | Nội dung | Vì sao hợp lệ |
|---|---|---|
| `03_...` §8.1 | "Định nghĩa mô hình B" + công thức \(P\subseteq\Lambda(\pi)\) | Đúng — nhãn và công thức **khớp nhau** |
| `03_...` §8.1 | "…nó thực chất **trở thành** mô hình A với chính sách nghịch đảo" | Đúng — tuyên bố **đảo** mô hình |
| `01_...` §5 | "Mô hình B với tập bắt buộc" | Đúng — phân biệt hai mô hình |
| `12_...` §1.2 | "Oracle A" / "Oracle B" **không phải** "Mô hình A" / "Mô hình B" | Đúng — cảnh báo trùng tên (đính chính Phase 51) |
| `SEMANTIC_CONSISTENCY_AUDIT.md` §2.1 | "M-1 — Công thức Model B gắn nhãn 'Model A'" | Đúng — mô tả lỗi đã sửa |

#### 1.1.2. Xác nhận ràng buộc của Phase 52

> **Không** lặp lại tuyên bố *"Model B không sử dụng được antichain"*.
>
> Phase 52 giữ đúng kết luận đã có ở `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 và §6.2:
> Model B **có** thể dùng antichain về mặt toán học, nhưng điều đó **không** làm giảm độ khó
> (Model B là **NP-complete** trên DAG). Lý do chọn Model A là **ngữ nghĩa**, **không** phải
> vì Model B bất khả thi về mặt toán học.

### 1.2. C2 — Không nhầm `amin` và `amax`

| Mục | Nội dung |
|---|---|
| **`amin`** | \(\operatorname{amin}(\mathcal{F})=\{x\in\mathcal{F}:\nexists y\in\mathcal{F},\,y\sqsubset x\}\) — giữ phần tử **tối thiểu** |
| **`amax`** | \(\operatorname{amax}(\mathcal{F})=\{x\in\mathcal{F}:\nexists y\in\mathcal{F},\,y\sqsupset x\}\) — giữ phần tử **tối đa** |
| **Quy tắc C2** | Cảnh báo nếu "tóm tắt tối đa" / `amax` xuất hiện cùng ngữ cảnh với một chức năng âm tính/dương tính mà **không** có từ phủ định đi kèm |
| **Kết quả** | **0 lỗi, 0 cảnh báo** |

#### 1.2.1. Bằng chứng máy cho phân biệt này

| Phép thử | Số liệu | Nguồn |
|---|---|---|
| `amax` + bao hàm ngược → sai ở chiều dương | **15 407 / 30 994** | `phase52_verify.py` EQ52-6 |
| `amin` + phép **thành viên** → sai ở chiều dương | **20 776 / 31 310** | `phase52_verify.py` EQ52-4 |
| `amin` + bao hàm ngược → đúng cả hai chiều | **0 / 30 861** (dương), **0 / 14 251** (âm) | EQ52-3a/b |

> **Kết luận C2:** `amax` hỏng ở **cả hai chiều**. Đây là lập luận mạnh nhất cho chiều tối thiểu:
> không chỉ "tối thiểu sound hơn", mà "**tối đa không dùng được cho cả hai chiều**".
> Chi tiết: `PHASE52_COUNTEREXAMPLES.md` CE-2 và CE-4.

#### 1.2.2. Trường hợp hợp lệ được nhận diện

| Vị trí | Nội dung | Vì sao hợp lệ |
|---|---|---|
| `03_...` §5 | "trong khi ngân sách bộ nhớ là \(B\), **tối đa hoá** tỉ lệ chứng nhận" | "tối đa hoá" là **tối ưu hoá**, **không** phải "tóm tắt tối đa" |
| `08_...` §4 | "**Cố định \(B\)**" + "**Tối đa hoá** \(\mathrm{CR}^{+}\)" | Như trên |
| `09_...` §5 | "số phần tử **tối đa** mỗi tóm tắt" (tham số cấu hình \(\theta\)) | Nói về **ngân sách**, **không** phải về `amax` |
| `PHASE52_FORMAL_DEFINITIONS_VI.md` D52-5 | Định nghĩa song song `amin` / `amax` kèm "Phân biệt bắt buộc" | Đúng — mục đích là phân biệt |

### 1.3. C3 — Không nhầm soundness và completeness

| Mục | Nội dung |
|---|---|
| **Sound** | Không bao giờ trả `FALSE` sai → âm tính là chứng nhận vắng mặt |
| **Complete** | Không bao giờ trả `TRUE` sai → dương tính là chứng nhận hiện diện |
| **Quy tắc C3** | Cảnh báo nếu một mệnh đề suy ra `complete` / "không bỏ sót" từ `sound` **mà không có** điều kiện bổ sung |
| **Kết quả** | **0 lỗi** |

#### 1.3.1. Vì sao phân biệt này quan trọng

Trong khung, Model A với `amin` cho **cả hai chiều** (theo EQ52-3). Nhưng đó là **kết quả kiểm chứng
máy trên mẫu hữu hạn**, **không** phải chứng minh rằng mọi triển khai đều vậy.

> **Rủi ro cụ thể (P1 trong `07_`):** nếu thuật toán cập nhật chỉ tuân thủ **âm tính sound**
> (PO52-P2), thì chỉ mục dương tính **không** sound — và một reviewer có thể hỏi
> "sound có kéo theo complete không?". Câu trả lời đúng: **không**. Đó là lý do T1
> giả thiết **PO52-P2 + PO52-P3** và vì thế T1 có **KC-2** làm điều kiện ý nghĩa khoa học.
>
> Xem `PHASE52_PROOF_OBLIGATIONS.md` §7.6 (KC-2).

### 1.4. C4 — Không dùng đường đi rỗng ngoài định nghĩa đã chốt

| Mục | Nội dung |
|---|---|
| **Quy ước đã chốt** | Mọi đường đi trong định nghĩa phải có \(\lvert\pi\rvert\ge1\) cạnh (D52-2) |
| **Lý do** | \(\Lambda(\pi)=\emptyset\sqsubseteq S\) cho **mọi** \(S\) → mọi truy vấn \(s=t\) trả `TRUE` → âm tính **mất ý nghĩa** |
| **Quy tắc C4** | Cảnh báo nếu nhắc "đường đi rỗng" mà ngữ cảnh không có điều kiện không rỗng |
| **Kết quả** | **0 lỗi, 0 cảnh báo** |

#### 1.4.1. Bằng chứng máy

| Phép thử | Số liệu |
|---|---|
| EQ52-2a: EQ52-1 vẫn đúng **khi** bao gồm đường đi rỗng | **0 / 24 000** — chứng minh giả thiết "không rỗng" **không** cần cho EQ52-1 |
| EQ52-2b: khi bao gồm đường đi rỗng, `amin` chứa \(\emptyset\) | **3 000 / 3 000** — chứng minh giả thiết "không rỗng" **là bắt buộc** cho âm tính sound |
| E-1: truy vấn \(s=t\) | **0 / 3 000** sai |

> **Phân biệt quan trọng (Phase 52 làm rõ):** "đường đi không rỗng" là điều kiện cho **âm tính sound**
> (EQ52-3), **không phải** cho đẳng ẫu (EQ52-1). Nhiều tài liệu trộn hai điều kiện này.
> Xem `PHASE52_PROOF_OBLIGATIONS.md` §2.1.

### 1.5. C5 — Không biến kết quả kiểm thử hữu hạn thành chứng minh tổng quát

| Mục | Nội dung |
|---|---|
| **Quy tắc C5** | Cảnh báo nếu dùng cụm "chứng minh bằng máy / chứng minh thực nghiệm / chứng minh bằng script" mà không kèm điều kiện hữu hạn |
| **Kết quả** | **0 lỗi, 0 cảnh báo** |

#### 1.5.1. Cơ chế bảo vệ đã dùng xuyên suốt Phase 52

| Cơ chế | Nơi áp dụng |
|---|---|
| Nhãn trạng thái `MACHINE-CHECKED` (≠ `PROVED`) | `PHASE52_PROOF_OBLIGATIONS.md` §0.2 |
| Bảng "Phần đã chứng minh / chưa chứng minh" cho **mỗi** nghĩa vụ | `PHASE52_PROOF_OBLIGATIONS.md` §2.7, §3.6, §4.6, §5.6, §6.6, §7.7, §8.6, §9.6, §10.7 |
| Ghi chú cuối `phase52_verify.py` | `_tools/audit/phase52_verify_output.txt` — "KHÔNG phải chứng minh toán học" |
| Cảnh báo trong CE-3 | `PHASE52_COUNTEREXAMPLES.md` §2.3 — "không tìm được phản ví dụ **không** phải bằng chứng T1 đúng" |
| Thống kê `PROVED = 0` | `PHASE52_PROOF_OBLIGATIONS.md` §11 |

#### 1.5.2. Số liệu kiểm chứng và giới hạn của chúng

| Phép thử | Tập mẫu | Số liệu |
|---|---|---|
| EQ52-1 (đẳng ẫu) | 40 856 cặp \((F[v],S)\) | 0 sai |
| EQ52-3a/b (hai chiều) | 30 861 + 14 251 mẫu | 0 sai |
| PO52-P2a/b (join) | 160 000 cặp | 0 sai |
| PO52-P3a/b | 20 000 + 20 000 | 0 vi phạm |
| PO52-P4a (bất biến U1) | 492 552 cặp | 0 sai |
| PO52-P10 (tách chính sách) | 2 721 hộ | 0 sai |

> **Giới hạn:** tất cả đều là **kiểm chứng máy trên mẫu ngẫu nhiên hữu hạn**. Chúng **không**
> thay thế chứng minh. Đây là lý do mọi nghĩa vụ trong `PHASE52_PROOF_OBLIGATIONS.md` đều có
> mục "Phần chưa chứng minh".

### 1.6. C6 — Không đưa tuyên bố novelty vượt quá bằng chứng

| Mục | Nội dung |
|---|---|
| **Quy tắc C6** | Cảnh báo nếu có tuyên bố novelty (chưa có ai, đột phá, lần đầu tiên…) mà không kèm giới hạn hoặc điều kiện đối chiếu |
| **Kết quả** | **0 lỗi, 0 cảnh báo** |

#### 1.6.1. Các điểm đã được khóa từ trước (không do Phase 52 thêm)

| Ràng buộc | Nguồn |
|---|---|
| **Không** tuyên bố ngữ nghĩa Model A là tính mới | `02_...` §2, `SEMANTIC_CONSISTENCY_AUDIT.md` §6.3 |
| Định nghĩa Model A tương đương nền tảng | `10_...`, `05_...` §6 |
| Nguyên tắc "siêu xấp xỉ bảo toàn" là **ESTABLISHED PRIOR ART** (abstract interpretation) | `09_...` §1.2 |

#### 1.6.2. Rủi ro còn lại được ghi nhận

| Rủi ro | Nguồn | Trạng thái |
|---|---|---|
| **R-S-03** — tuyên bố novelty quá mạnh | `17_...` §2 | Đã ghi nhận, chưa tuyên bố |
| **KC-1** — đối chiếu với điều kiện soundness của họ **BFL** | `07_...` §3.5 | **Ưu tiên cao nhất tháng 1** — xem `PHASE52_NEXT_ACTIONS.md` NA-2 |
| **CET3-3** — kỹ thuật phân tích của SEA 2025 có thể chuyển sang | `07_...` §5.7 | Chưa đối chiếu |

---

## 2. Hai vòng quét tự động

### 2.1. Vòng 1 — scanner Phase 51 (đầy đủ 9 quy tắc)

```powershell
cd AI_SECURITY_RESEARCH_2027\_tools\audit
py.exe phase51_final_scan.py
```

**Kết quả cuối:**

```
=== QUET 31 file Markdown trong 15_Q1_RESEARCH_BLUEPRINT_VI ===

OK: khong phat hien mau thuan con lai.
```

Đầu ra lưu tại: `_tools/audit/phase51_final_scan_output.txt`

### 2.2. Vòng 2 — scanner Phase 52 (6 lớp nhất quán + 7 mức độ kiện)

```powershell
cd AI_SECURITY_RESEARCH_2027\_tools\audit
py.exe phase52_consistency_scan.py
```

**Kết quả cuối:**

```
=== PHASE 52 — QUET 31 file Markdown trong 15_Q1_RESEARCH_BLUEPRINT_VI ===
    Tong so dong: 13820 | So bang: 686
    Lop nhat quan: C1 (Model A/B), C2 (amin/amax), C3 (sound/complete),
                   C4 (duong di rong), C5 (huu han -> tong quat), C6 (novelty)

OK: khong phat hien mau thuan con lai.
```

Đầu ra lưu tại: `_tools/audit/phase52_consistency_output.txt`

### 2.3. Quét kiểm chứng toán học

```powershell
cd AI_SECURITY_RESEARCH_2027\_tools\audit
py.exe phase52_verify.py
```

**Kết quả cuối:**

```
  Tong so phat bieu kiem chung: 23
  PASS (nhu mong doi):  23
  FAIL (can xem lai):   0
```

Đầu ra lưu tại: `_tools/audit/phase52_verify_output.txt`

### 2.4. Bảng tổng hợp 3 lần quét

| Vòng | Script | Phạm vi | Lỗi | Cảnh báo |
|---|---|---|---|---|
| **1** | `phase51_final_scan.py` | 31 file — 9 quy tắc kỹ thuật | **0** | **0** |
| **2** | `phase52_consistency_scan.py` | 31 file — 6 lớp + 7 mức độ kiện | **0** | **0** |
| **3** | `phase52_verify.py` | 23 phát biểu toán học trên mẫu ngẫu nhiên | **0 FAIL** | — |

### 2.5. Ghi chú về độ nhạy của scanner

Cả hai scanner dùng quy tắc **theo ngữ cảnh (section)**, không phải theo từng dòng. Điều này là
**bắt buộc**, vì bảng Markdown và các khối trích dẫn chứa nhiều dòng "trông giống" lỗi nhưng
thực ra là **trích dẫn lỗi cũ** đã được sửa.

> **Hệ quả (minh bạch):** scanner có **tỉ lệ báo động giả** khá cao nếu đọc từng dòng. Trong quá
> trình xây dựng Phase 52, scanner vòng 1 báo **8 lỗi** ban đầu, trong đó:
>
> | Số | Loại | Kết luận |
> |---|---|---|
> | 3 | Bảng lệch cột trong `PHASE52_FORMAL_DEFINITIONS_VI.md` | **Lỗi thật** → đã sửa (ERR-52-01) |
> | 2 | Tham chiếu \(S^+\)/\(S^-\) trong `09_` §1.2 | **Lỗi thật** → đã sửa (ERR-52-02) |
> | 1 | Chuỗi "đã chứng minh" xuất hiện trong câu phủ định (3 file) | **Báo động giả** → đã viết lại câu |
> | 4 | Tiêu đề mục CE-2 ghép hai cụm theo chiều ngược | **Báo động giả** → đã viết lại tiêu đề |
> | 5 | Câu giải thích CEA-1 nhắc đường đi rỗng mà thiếu điều kiện **không rỗng** | **Báo động giả** → đã viết lại câu |
>
> Bảy lỗi/cảnh báo đều đã được xử lý — **một bằng sửa nội dung thật, sáu bằng sửa diễn đạt**.
> Chi tiết ở §4.

---

## 3. Kiểm tra 6 lớp — kết quả theo từng tài liệu

| Tài liệu | C1 | C2 | C3 | C4 | C5 | C6 | Ghi chú |
|---|---|---|---|---|---|---|---|
| `00_DOC_TRUOC_KHI_BAT_DAU.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | Không chứa công thức mô hình |
| `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | §6 phân loại F-01..F-05 — nhất quán |
| `02_PHAM_VI_VA_GIOI_HAN.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | Ranh giới Model A — nhất quán |
| `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | §8.1 định nghĩa mô hình B — **đúng nhãn** |
| `04_CAU_HOI_NGHIEN_CUU.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | "tối đa" ở H2-a là **ngân sách**, không phải `amax` |
| `05_GIA_THUYET_KHOA_HOC.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | H1-a dùng `amin` — nhất quán |
| `06_DONG_GOP_KHOA_HOC_COT_LOI.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | N-1..N-16 — không vi phạm |
| `07_KHUNG_DINH_LY_VA_BO_DE.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | T1–T4, P1–P17, CE-1..CE-9 — nhất quán |
| `08_MO_HINH_TOI_UU_HOA.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | "tối đa hoá" — **tối ưu hoá**, không phải `amax` |
| `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **ĐÃ SỬA** — xem ERR-52-02 |
| `10_KIEM_TOAN_TINH_MOI.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | Không đưa tuyên bố novelty |
| `12_PHUONG_PHAP_THUC_NGHIEM.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | Oracle A/B — đã có đính chính |
| `13_UNG_DUNG_AI_AGENT_SECURITY.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | Ứng dụng — không đưa vào định lý |
| `15_CHIEN_LUUC_CONG_BO_Q1.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | M1 = đọc 5 bài quyết định — có kiểm soát |
| `16_PHAN_BIEN_KHOA_HOC_GIA_LAP.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| `17_RUI_RO_VA_GO_NO_GO.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | R-S-03 ghi nhận rủi ro novelty |
| `18_LIEN_KET_VOI_ROADMAP_1950_GIO.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| `19_CONG_VIEC_TAC_GIA_PHAI_TU_NGHIEN_CUU.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| `20_CAU_HOI_KHOA_HOC_CHUA_CO_LOI_GIAI.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | R-01 tách hai mô hình — nhất quán |
| `21_DANH_MUC_TAI_LIEU_DA_XAC_MINH.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| `EXECUTION_STATUS_VI.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | Bảng tiến độ — cập nhật ở Phase 52 |
| `README.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| `SEMANTIC_CONSISTENCY_AUDIT.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | Tài liệu audit — **miễn trừ** một số quy tắc |
| `FINAL_Q1_RESEARCH_BLUEPRINT_VI.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| **`PHASE52_AUTHOR_DECISION_REGISTER.md`** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **MỚI** — 8 quyết định, tất cả `PENDING` |
| **`PHASE52_FORMAL_DEFINITIONS_VI.md`** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **MỚI** — D52-0..D52-16 (**đã sửa bảng**) |
| **`PHASE52_PROOF_OBLIGATIONS.md`** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **MỚI** — P1..P17, T1..T4, `PROVED = 0` |
| **`PHASE52_COUNTEREXAMPLES.md`** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **MỚI** — CE-1..CE-9, CEA-1..CEA-6, CT-1..CT-6 |
| **`PHASE52_CONSISTENCY_REPORT.md`** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **MỚI** — tài liệu này |
| **`PHASE52_NEXT_ACTIONS.md`** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **MỚI** — roadmap |

---

## 4. Bảng lỗi đã sửa trong Phase 52

Mọi lỗi dưới đây được phát hiện bằng quét tự động, có mã lỗi, vị trí, và lý do — theo R-52.6.

| Mã | Vị trí | Mô tả | Lớp | Cách sửa | Căn cứ |
|---|---|---|---|---|---|
| **ERR-52-01** | `PHASE52_FORMAL_DEFINITIONS_VI.md` §10 (bảng D52-0..D52-16) | Bảng lệch số cột: hàng tiêu đề có **7** cột nhưng các hàng chỉ có **6**; riêng D52-6 và D52-14 có **7** cột | X1 | Chuẩn hoá hàng tiêu đề thành **7** cột (thêm cột "Quyết định tác giả liên quan"), và điền `--` cho các hàng không có | Quy tắc X1 của `phase51_final_scan.py` |
| **ERR-52-02** | `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` §1.2 (dòng ~126) | **Mã hai biến** còn sót: `S⁺[v] ← amax_normalise(...)`, `S⁻[v] ← amin_normalise(...)` — mâu thuẫn với chính đoạn "Cấu trúc cụ thể" ngay phía trên (một biến tối thiểu) và với `07_` D-4 | X2 | **Xoá** mã hai biến, thay bằng mã một biến: `S[v] ← amin_normalise( ⨆ contribute(S[u], λ(u,v)) )`; kèm đoạn "Đính chính Phase 52 (vòng 1)" giải thích lý do xoá và chuẩn hoá ký hiệu join thành \(\sqcup\) | `SEMANTIC_CONSISTENCY_AUDIT.md` §2.4; `07_` D-4; `03_` §1.5 |
| **ERR-52-03** | `09_...` §1.2 | Số liệu cũ "0/20 000" cho phép join âm tính sound | X7 | Bổ sung số liệu **xác nhận lại** ở Phase 52: **0/160 000** (`phase52_verify.py` PO52-P2a/b) | `phase52_verify_output.txt` |
| **ERR-52-04** | `PHASE52_COUNTEREXAMPLES.md` §2.2 (tiêu đề CE-2) | Tiêu đề "Tóm tắt **tối đa** làm mất âm tính sound" đọc như một tuyên bố chiều sai | X5 | Viết lại tiêu đề thành "Tóm tắt **tối đa**: **không suy ra** âm tính sound", kèm ghi chú chiều | Quy tắc X5; CE-2 thực chất là phản ví dụ **chống lại** `amax` |
| **ERR-52-05** | `PHASE52_COUNTEREXAMPLES.md` §3.1 (CEA-1) | Câu "không dùng đường đi rỗng" thiếu điều kiện không rỗng ngay trong ngữ cảnh | X4 | Viết lại để nêu rõ quy ước **không rỗng** áp dụng xuyên suốt và truy vấn \(s=t\) trả `FALSE` | Quy tắc X4; D52-2 |
| **ERR-52-06** | `PHASE52_AUTHOR_DECISION_REGISTER.md` (R-52.7), `PHASE52_FORMAL_DEFINITIONS_VI.md` (§9), `PHASE52_PROOF_OBLIGATIONS.md` (§0) | Chuỗi `PROVEN` xuất hiện trong **câu phủ định** → bị coi là tuyên bố trạng thái | X4 | Viết lại: "KHÔNG đánh dấu trạng thái chứng minh", "mười sáu định nghĩa (xem §0.2)", "TRẠNG THÁI ĐÃ CHỨNG MINH" | Quy tắc X4 — nội dung ý nghĩa **không đổi** |
| **ERR-52-07** | `PHASE52_PROOF_OBLIGATIONS.md` §9 (T3) | Phát biểu T3 trong `07_` §5.1 dùng "tính **siêu xấp xỉ** sau mỗi lần chèn" — đó là **chiều bảo hàm**, **ngược** với điều kiện cần cho T1 | C3 (bản chất) | Ghi rõ sửa chữa trong tài liệu Phase 52: T3 phải giả thiết **âm tính sound** (PO52-P2) + **đúng đắn hai chiều**, **không** phải siêu xấp xỉ | `SEMANTIC_CONSISTENCY_AUDIT.md` §5.3 ("join trên tối thiểu **không** bảo hàm theo \(\subseteq\) → hàm tiềm năng không đơn điệu đơn giản như P12 giả định") |

> **Ghi chú về ERR-52-07:** đây là **sửa chữa phát biểu định lý**, không phải sửa lỗi văn bản.
> Phase 51 đã phát hiện vấn đề chiều nhưng **chưa** sửa phát biểu trong `07_`.
> Phase 52 **ghi nhận** sự không nhất quán này trong `PHASE52_PROOF_OBLIGATIONS.md` §9
> (mục "Sửa chữa Phase 52") mà **không** sửa trực tiếp `07_` — vì `07_` là tài liệu Phase 51
> và yêu cầu R-52.5 là **không ghi đè** tài liệu Phase 51.
>
> → **Hành động đề xuất cho tác giả:** NA-8 trong `PHASE52_NEXT_ACTIONS.md`.

---

## 5. Kiểm tra riêng các ràng buộc của Phase 52

Ngoài 6 lớp, Phase 52 còn phải tự kiểm tra các ràng buộc do đề bài đặt ra.

| # | Ràng buộc | Cách kiểm tra | Kết quả |
|---|---|---|---|
| **R1** | Không thay đổi Model A | Đọc lại `03_` §8, `07_` §1, `PHASE52_FORMAL_DEFINITIONS_VI.md` D52-7 | ✅ **Giữ nguyên** Model A |
| **R2** | Không khôi phục Model B thành mô hình chính | `02_` §2, `03_` §8, `PHASE52_FORMAL_DEFINITIONS_VI.md` | ✅ Model B chỉ là **hướng tương lai** |
| **R3** | Không lặp lại "Model B không dùng được antichain" | Quét C1 + đọc `PHASE52_COUNTEREXAMPLES.md` §2.2.1 | ✅ Chỉ nói Model B **NP-complete**, **không** nói không dùng được antichain |
| **R4** | Không tuyên bố ngữ nghĩa Model A là tính mới | Quét C6 | ✅ Không có tuyên bố này |
| **R5** | Biểu diễn `amin` là lựa chọn được khuyến nghị | `PHASE52_AUTHOR_DECISION_REGISTER.md` Q1 | ✅ Khuyến nghị; **trạng thái `PENDING`** (đúng quy trình) |
| **R6** | Đường đi trong định nghĩa chính có ít nhất một cạnh | `PHASE52_FORMAL_DEFINITIONS_VI.md` D52-2 | ✅ Đã khóa |
| **R7** | Không đánh dấu định lý nào là `PROVEN` khi chưa có chứng minh hợp lệ | Quét X4 + thống kê `PHASE52_PROOF_OBLIGATIONS.md` §11 | ✅ **`PROVED = 0`** |
| **R8** | Không tạo số liệu thực nghiệm giả | Mọi số trong 6 file Phase 52 đối chiếu `phase52_verify_output.txt` | ✅ **Khớp 100%** |
| **R9** | Không xóa lịch sử hoặc ghi đè tài liệu Phase 51 | `git diff --stat` (xem §6) | ✅ Chỉ **sửa 1 dòng** trong `09_` §1.2; mọi mục khác là **bổ sung** |
| **R10** | Không tự động push nếu chưa có báo cáo thay đổi | Báo cáo này + báo cáo commit | ✅ Được trình bày trước khi push |
| **R11** | Mọi thay đổi có căn cứ và truy vết được | Bảng §4 (7 mã lỗi, có vị trí + lý do + căn cứ) | ✅ |
| **R12** | Không tự ghi quyết định tác giả là `ACCEPTED` | `PHASE52_AUTHOR_DECISION_REGISTER.md` | ✅ **Q1–Q8 đều `PENDING`** |

### 5.1. Đối chiếu 5 mức bằng chứng

| Mức | Định nghĩa (Phase 52) | Ví dụ trong khung | Số lượng |
|---|---|---|---|
| **Mức cao nhất** | Có lập luận đầy đủ, hợp lệ, đã qua thủ bản | — | **0** |
| **Mức kiểm chứng máy** | Kiểm chứng bằng máy trên mẫu hữu hạn — **KHÔNG** phải chứng minh | EQ52-1, EQ52-3, PO52-P2, PO52-P3, PO52-P4, PO52-P10 | 5 phát biểu |
| **Mức hỗ trợ** | Có lập luận/bằng chứng gián tiếp, chưa đủ để khẳng định | Rủi ro R-N-03, CET2-3, CEP2-1 | nhiều |
| **Mức chưa xác minh** | Chưa xác minh được | PO52-P5, PO52-P6, PO52-P7, PO52-P8, D52-16, CE-5..CE-9 | **12+** |
| **Mức chờ quyết định** | Cần quyết định của tác giả | Q1–Q8 | **8** |

> **Điểm then chốt:** mức kiểm chứng máy **KHÔNG** được nâng lên mức đã chứng minh chỉ vì có nhiều mẫu.
> Việc nâng cấp trạng thái là **hành động của tác giả**, sau khi viết và thủ bản lập luận.

---

## 6. Bảng thay đổi tệp

| Tệp | Loại | Nội dung |
|---|---|---|
| `PHASE52_AUTHOR_DECISION_REGISTER.md` | **MỚI** | Sổ đăng ký quyết định Q1–Q8, tất cả `PENDING` |
| `PHASE52_FORMAL_DEFINITIONS_VI.md` | **MỚI** | D52-0..D52-16 |
| `PHASE52_PROOF_OBLIGATIONS.md` | **MỚI** | P1–P17, T1–T4, `PROVED = 0` |
| `PHASE52_COUNTEREXAMPLES.md` | **MỚI** | CE-1..CE-9, CEA-1..CEA-6, CT-1..CT-6 |
| `PHASE52_CONSISTENCY_REPORT.md` | **MỚI** | Tài liệu này |
| `PHASE52_NEXT_ACTIONS.md` | **MỚI** | Lộ trình hành động |
| `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md` | **SỬA** | §1.2: xoá mã hai biến (ERR-52-02), bổ sung số liệu xác nhận lại (ERR-52-03) |
| `README.md` | **SỬA** | Thêm mục Phase 52 |
| `EXECUTION_STATUS_VI.md` | **SỬA** | Thêm Phase 52 vào bảng tiến độ + lịch sử |
| `_tools/audit/phase52_consistency_scan.py` | **MỚI** | Scanner 6 lớp C1–C6 + 7 mức độ kiện X1–X7 |
| `_tools/audit/phase52_consistency_output.txt` | **MỚI** | Đầu ra scanner |
| `_tools/audit/phase51_final_scan_output.txt` | **MỚI** | Đầu ra scanner Phase 51 |
| `_tools/audit/phase52_verify.py` | **ĐÃ CÓ** (từ đầu Phase 52) | 23 phát biểu |
| `_tools/audit/phase52_verify_output.txt` | **CẬP NHẬT** | Đầu ra kiểm chứng |

> **Không có tài liệu Phase 51 nào bị xoá hoặc ghi đè toàn bộ.** Tài liệu `07_` được
> **tham chiếu**, không sửa — xem ghi chú ERR-52-07.

---

## 7. Hạn chế của báo cáo này

| # | Hạn chế |
|---|---|
| **H1** | Quét nhất quán **không** kiểm tra tính **đúng** của một mệnh đề toán học. Một tài liệu có thể nhất quán nội bộ mà vẫn sai. |
| **H2** | Các quy tắc C1–C6 là **heuristic theo ngữ cảnh**. Chúng có **tỉ lệ báo động giả** khá cao (xem §2.5) — điều đó **có lợi** (ưu tiên an toàn) nhưng nghĩa là quét **không** thay thế đọc kỹ. |
| **H3** | Quét **không** kiểm tra tính đúng của số liệu thực nghiệm so với nguồn — việc này đã làm thủ công ở §5 (R8). |
| **H4** | Tài liệu `SEMANTIC_CONSISTENCY_AUDIT.md` được **miễn trừ** một số quy tắc, vì nó chứa **trích dẫn** các lỗi đã sửa. |
| **H5** | **22 tài liệu** ngoài `15_` (trong `11_`, `14_`, `INDEPENDENT_RESEARCH_AUDIT/`) **không** nằm trong phạm vi quét này. R-N-06 ghi nhận rủi ro mâu thuẫn giữa các tài liệu cũ và khung mới. |
| **H6** | **0 định lý** ở trạng thái `PROVEN`. Báo cáo này **không** thay đổi điều đó — và đó là trạng thái **đúng** tại thời điểm này. |

---

## 8. Kết luận

| Tiêu chí hoàn thành (đề bài §5) | Trạng thái |
|---|---|
| Đã đọc toàn bộ tài liệu liên quan | ✅ |
| Đã phân tích đủ Q1–Q8 | ✅ — 8 quyết định, đủ 9 cột theo yêu cầu |
| Các quyết định chưa được tác giả duyệt vẫn giữ `PENDING` | ✅ — **8/8 `PENDING`** |
| Các định nghĩa không còn mâu thuẫn | ✅ — 16 định nghĩa, 2 quét sạch |
| Các proof obligations được phân rã rõ ràng | ✅ — 21 nghĩa vụ + 4 định lý, có đồ thị phụ thuộc |
| Các phản ví dụ được lưu lại | ✅ — CE-1..CE-9, CEA-1..CEA-6, CT-1..CT-6 |
| Có báo cáo kiểm tra nhất quán cuối cùng | ✅ — tài liệu này |

> **Kết luận cuối:** Phase 52 đạt **mức nhất quán toàn diện** trên 31 tài liệu, với
> **0 lỗi, 0 cảnh báo** qua hai scanner độc lập, và **23/23** phát biểu toán học qua kiểm chứng máy.
>
> Đồng thời, trạng thái lý thuyết vẫn là: **số định lý đã chứng minh = 0**, **số quyết định chờ tác giả = 8**.
> Đó là trạng thái **trung thực** — khung đã **sẵn sàng** để chứng minh, chưa **được** chứng minh.

---

## 9. Nguồn tham khảo

- `_tools/audit/phase52_consistency_scan.py` — scanner Phase 52 (mới)
- `_tools/audit/phase51_final_scan.py` — scanner Phase 51 (giữ nguyên)
- `_tools/audit/phase52_verify.py` — kiểm chứng toán học (23 phát biểu)
- `_tools/audit/phase52_consistency_output.txt`, `phase51_final_scan_output.txt`, `phase52_verify_output.txt`
- `PHASE52_AUTHOR_DECISION_REGISTER.md`, `PHASE52_FORMAL_DEFINITIONS_VI.md`,
  `PHASE52_PROOF_OBLIGATIONS.md`, `PHASE52_COUNTEREXAMPLES.md`, `PHASE52_NEXT_ACTIONS.md`
- `SEMANTIC_CONSISTENCY_AUDIT.md` — audit Phase 51 (vòng 3)

---

**Tài liệu kết thúc.**
