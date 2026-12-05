# PHÁT BIỂU BÀI TOÁN TOÁN HỌC — Phase 34

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, mã định danh giữ nguyên tiếng Anh.
>
> **Nhãn trạng thái nội dung:**
>
> | Nhãn | Ý nghĩa |
> |---|---|
> | **VERIFIED FACT** | Đã xác minh bằng bằng chứng sơ cấp |
> | **ESTABLISHED PRIOR ART** | Kết quả đã công bố, không phải của đề tài này |
> | **RESEARCH HYPOTHESIS** | Giả thuyết chưa kiểm chứng |
> | **PROPOSED DESIGN** | Đề xuất thiết kế, chưa hiện thực |
> | **OPEN QUESTION** | Câu hỏi khoa học chưa có lời giải |
> | **UNVERIFIED CLAIM** | Chưa xác minh |
> | **REFUTED CLAIM** | Đã bị bác bỏ |

---

## 0. Định hướng đã chọn (tóm tắt lý do)

Chiến lược: **NARROW SCOPE — DEEP THEORY — STRONG CONTRIBUTION — Q1 TARGET**.

Ba quyết định cấu trúc được chốt ở Phase 33, và mọi nội dung dưới đây phụ thuộc chúng:

| # | Quyết định | Chọn | Lý do |
|---|---|---|---|
| Q-1 | Ngữ nghĩa ràng buộc nhãn | **Mô hình A** (`labels(π) ⊆ S`) | Là mô hình duy nhất mà cơ chế antichain — tức cơ chế của chỉ mục sound-partial — hoạt động. Có tiền lệ mạnh (DLCR, Chen & Singh, Landmark) |
| Q-2 | Mô hình cập nhật | **U1: vertex-append theo thứ tự tôpô** | Khớp provenance AI Agent; khớp SEA 2025 nên so sánh được; giữ được bất biến tóm tắt — điều kiện cần cho T1 |
| Q-3 | Trục tối ưu | **Tỉ lệ chứng nhận dưới ngân sách bộ nhớ** | Đưa tham số bộ nhớ vào bài toán, biến "sub-quadratic" mơ hồ thành một đại lượng tối ưu hoá đo được |

---

## 1. Không gian đầu vào

### 1.1 Đồ thị có hướng, có nhãn cạnh, không chu trình

Cho một bảng chữ cái nhãn hữu hạn \(\mathcal{L}\), \(|\mathcal{L}| = \sigma\).

Một **đồ thị có nhãn cạnh** \(G = (V, E, \lambda)\) với:

- \(V\): tập đỉnh hữu hạn;
- \(E \subseteq V \times V\): tập cạnh có hướng;
- \(\lambda : E \to \mathcal{L}\): hàm gán nhãn.

**Điều kiện DAG:** \(G\) không chứa chu trình có hướng.

**Vì sao DAG, không phải đồ thị chung:** (i) đồ thị provenance của agent là DAG theo thứ tự thời gian;
(ii) RLC (ICDE 2023) đã chỉ ra rằng dưới ngữ nghĩa đường đi đơn giản với ràng buộc nối chuỗi nhãn,
bài toán là **NP-complete** — với DAG, ngữ nghĩa đường đi bất kỳ quy về ngữ nghĩa đường đi đơn giản
mà không tăng chi phí, vì không có chu trình để lặp. Đây là **ESTABLISHED PRIOR ART** (Zhang et al.
2023, §III).

### 1.2 Mô hình cập nhật: U1 (vertex-append, thứ tự tôpô)

Một **lịch sử chèn** là chuỗi \((v_1, v_2, \dots, v_n)\) các đỉnh mới, sao cho tại mỗi bước:

- \(v_i\) là đỉnh mới (chưa tồn tại);
- tất cả cha của \(v_i\) (đỉnh có cạnh đi vào \(v_i\)) đã tồn tại ở bước trước;
- không có cạnh nào được xóa, và **nhãn cạnh không bao giờ thay đổi**.

Điều kiện cuối cùng — bất biến nhãn — là một quyết định thiết kế, không phải hệ quả. Nó có hệ quả
quan trọng: **tính đúng đắn của nhãn là điều kiện tiên quyết**, không phải thứ có thể sửa sau.

> **PROPOSED DESIGN (có cân nhắc thay đổi):** cơ chế *certificate invalidation* (RQ3) có thể cho
> phép sửa nhãn cạnh, nhưng khi đó phải theo dõi tập nhãn đã dùng để chứng nhận. Khung chính
> thức giữ bất biến nhãn; mở rộng này nằm trong `07_KHUNG_DINH_LY_VA_BO_DE.md` như giả định mở rộng.

### 1.3 Mô hình U2 (edge-insert) — được giữ như phạm vi mở rộng

Cho phép chèn cạnh \((u,v)\) giữa hai đỉnh đã tồn tại, **với điều kiện bảo toàn DAG**: hoặc \(u\)
không đến được \(v\), hoặc \(v\) không đến được \(u\) (tức thêm cạnh không tạo chu trình).

**Vì sao không đánh đồng với U1 — xem `01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` §4 (CONTRADICTION C-2).**

Tóm tắt: với U1, tóm tắt của một đỉnh chỉ phụ thuộc vào tóm tắt của các đỉnh cha → hệ thống
chuẩn hóa theo thứ tự tôpô → tính bất biến tự nhiên. Với U2, cạnh mới giữa hai đỉnh đã đóng băng
có thể tạo đường đi mà **cả hai** tóm tắt đều không biết → tóm tắt bất biến **không còn đúng về
nguyên tắc**.

**U2 là OPEN QUESTION** cụ thể: liệu có thể mở rộng chỉ mục sound-partial sang U2 mà vẫn giữ được
T1 không? Tài liệu này **không** khẳng định là có thể.

### 1.4 Chính sách

Một **chính sách** là một tập các tập nhãn **được phép**: \(\mathcal{P} \subseteq 2^{\mathcal{L}}\).

> **Quy ước ký hiệu — làm rõ hướng của quan hệ bao hàm.**
> Trong toàn bộ bộ khung này, \(P \in \mathcal{P}\) luôn là một tập nhãn **được phép**.
> Đường đi \(\pi\) **thỏa** chính sách khi **mọi** nhãn trên đường đi đều thuộc \(P\):
> \[
> \Lambda(\pi) \subseteq P
> \]
> Đây là **Mô hình A**. Chiều của quan hệ bao hàm là **hướng lên** theo \(\subseteq\): tập nhãn
> được phép càng rộng thì càng dễ thỏa. Xem §1.5 để đối chiếu với Mô hình B.

Với mô hình A, một đường đi \(\pi\) **thỏa** \(\mathcal{P}\) nếu:

\[
\operatorname{sat}_{\mathcal{P}}(\pi) \;\iff\; \exists\, P \in \mathcal{P} \;\; \Lambda(\pi) \subseteq P
\]

trong đó \(\Lambda(\pi) \subseteq \mathcal{L}\) là **tập nhãn** của đường đi (không phải chuỗi; xem §2).

**Tính đơn điệu — điều kiện tiên quyết của cơ chế:**

\[
P \subseteq Q \;\Longrightarrow\; \bigl(\operatorname{sat}_{\{P\}}(\pi) \Rightarrow \operatorname{sat}_{\{Q\}}(\pi)\bigr)
\]

Tức là nếu một đường đi thỏa tập nhãn được phép \(P\), thì nó thỏa **mọi** tập nhãn được phép
chứa \(P\). Hệ quả: tập các đường đi thỏa là **đơn điệu theo tập nhãn**, và do đó có thể biểu
diễn bằng một **antichain** — mỗi đường đi bị thay bằng một tập nhãn "tối đa".

> **Đính chính (Phase 51).** Bản nháp trước đây viết công thức \(P \subseteq \Lambda(\pi)\) và gọi
> đó là "Mô hình A" — **sai**. \(P \subseteq \Lambda(\pi)\) là ngữ nghĩa **Mô hình B** (§1.5),
> nghĩa là đường đi phải **chứa đủ** tập nhãn bắt buộc. Hai mô hình **không tương đương**:
> kiểm chứng trên 20 000 bộ ngẫu nhiên cho thấy chúng trả lời **khác nhau** ở 12 397 trường hợp.
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §1.2.

> **Đính chính (Phase 51) — về antichain.** Bản nháp trước đây nêu "Model B không biểu diễn được
> bằng antichain" như một lý do cấu trúc để chọn Mô hình A. Điều đó **không đúng** — Mô hình B
> cũng dùng được antichain, theo chiều **tối thiểu** (kiểm chứng: 0/5000 sai). Lý do thật để
> chọn Mô hình A là **độ khó NP-complete** của Mô hình B trên DAG. Xem §8.3 và
> `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3.

> **Tính chất này không tự nó dựng nên âm tính sound.** Việc "đơn điệu theo tập nhãn" là điều
> kiện **cần** để có antichain, nhưng để **suy ra** âm tính sound cần thêm một điều kiện khác —
> xem §1.5.

**Họ chính sách được xét (theo độ khó tăng dần):**

| Họ | Định nghĩa | Đơn điệu? | Phạm vi |
|---|---|---|---|
| **Singleton** | \(\mathcal{P} = \{\{l_1\},\dots,\{l_k\}\}\) — mỗi tập nhãn được phép là một nhãn đơn lẻ; đường đi thỏa nếu **mọi** nhãn của nó thuộc một trong các tập đó | Có | Chính |
| **Conjunctive** | \(\mathcal{P} = \{\{l_1,\dots,l_k\}\}\) — một tập nhãn được phép duy nhất; đường đi thỏa nếu **mọi** nhãn của nó thuộc tập đó | Có | Chính |
| **Monotone** | \(\mathcal{P}\) đóng dưới phép hợp: \(P,Q\in\mathcal{P}\Rightarrow P\cup Q\in\mathcal{P}\) | Có | Chính |
| **Regular** | Thỏa bằng **automaton thường trên chuỗi nhãn** | **Không** theo nghĩa trên | **Ngoài phạm vi** — chỉ đặc trưng hóa |

> **Đính chính (Phase 51).** Bản nháp trước đây mô tả Singleton và Conjunctive bằng ngôn ngữ
> **Mô hình B** — "mỗi nhãn **bắt buộc** phải xuất hiện", "một tập **bắt buộc** duy nhất".
> Với Mô hình A, nhãn trong tập là nhãn **được phép** (điều kiện **cần**); nhãn **ngoài** tập là
> nhãn bị **loại** (điều kiện **bị loại**). Hai cách mô tả này **không tương đương**:
> xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.1.

> **Điểm phân biệt then chốt:** mô hình A dùng **tập nhãn** (`Λ(π)`), nên `Regular` — vốn ràng buộc
> **thứ tự** — không thuộc cùng họ. RLC (ICDE 2023) nằm ở phía bên kia: nó ràng buộc **nối chuỗi**
> nhãn (Kleene-plus), và chính vì vậy tác giả RLC nói rõ các chỉ mục LCR **không áp dụng được** cho
> RLC. Đây là **ESTABLISHED PRIOR ART** (Zhang et al. 2023, §II).

---

## 1.5 Biến tóm tắt — điều kiện cần cho âm tính sound

> **Mục thêm trong Phase 51.** Mục này ghi lại phát hiện quan trọng nhất của kiểm toán
> ngữ nghĩa, vì nó quyết định tính khả thi của T1.

### 1.5.1 Vì sao đơn điệu là chưa đủ

§1.4 cho thấy tập đường đi thỏa là **đơn điệu**, nên có thể biểu diễn bằng antichain. Nhưng
âm tính sound (§2.2) đòi hỏi suy ra **"không có đường đi thỏa"** — đây là **chiều ngược** với
chiều bảo hàm mà antichain theo phần tử **tối đa** cung cấp.

Cụ thể, với một tóm tắt \(\mathcal{S}[v]\) lưu các tập nhãn đường đi:

| Cách kiểm tra âm tính | Điều kiện | Biến tóm tắt nào làm đúng? |
|---|---|---|
| **(A)** So sánh trực tiếp | \(S \notin \mathcal{S}[v]\Rightarrow\) không có đường đi thỏa \(S\) | Chỉ biến **upward-closed** hoặc tóm tắt **không rút gọn** |
| **(B)** So sánh bao hàm | \(\nexists\,A\in\mathcal{S}[v]\) với \(A\subseteq S\Rightarrow\) không có đường đi thỏa \(S\) | Biến **tối thiểu** (`amin`) |

> **Kiểm chứng máy (oracle đầy đủ trên DAG ngẫu nhiên, đường đi không rỗng, 6 000 mẫu;
> script `_tools/audit/phase51_verify_v2.py`):**
>
> | Biến tóm tắt | (A) sai ở chiều âm | (B) sai ở chiều âm | (B) sai ở chiều **dương** |
> |---|---|---|---|
> | **tối đa** (`amax`) | **0** | **0** | **1 809 / 3 412 (53,02 %)** |
> | **tối thiểu** (`amin`) | **0** | **0** | **0 / 3 412** |
> | **upward-closed** | **0** | **0** | **0 / 3 412** |
>
> *(Bản nháp đầu tiên của Phase 51 ghi con số 3 281 / 5 282 / 5 238 — **sai**, vì mẫu ngẫu nhiên
> không bảo đảm có trường hợp âm; con số đúng là số ở bảng trên.)*
>
> **Kết luận:** tóm tắt **tối đa** — mà bản nháp trước đây dùng làm cơ sở duy nhất cho T1 —
> **không suy ra được phép dương tính**. Đồng thời, phép **thành viên** (A) trên antichain
> tối thiểu cũng **không** dùng được cho phép dương tính.

### 1.5.2 Định nghĩa mới — MỘT biến tóm tắt

> **Quy ước quan trọng (Phase 51, vòng 2).** \(\mathcal{F}[v]\) chỉ gồm tập nhãn của các đường đi
> **có ít nhất một cạnh** (tức đường đi **không rỗng**). Lý do: đường đi rỗng có
> \(\Lambda(\pi)=\emptyset\), và \(\emptyset\subseteq S\) cho **mọi** \(S\) → nếu tính đường đi rỗng
> thì **không tồn tại** truy vấn âm nào → âm tính sound trở nên **vô nghĩa**. Kiểm chứng máy:
> ở chế độ bao gồm đường đi rỗng, số trường hợp âm là **0/6 000**. Xem `07_` E-1, E-9, E-10.

Với \(\mathcal{F}[v] = \{\Lambda(\pi) : \pi \text{ là đường đi không rỗng từ } v\}\), định nghĩa:

\[
S[v] \;=\; \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)
\qquad\text{(antichain tối thiểu — phần tử tối thiểu theo quan hệ } \subseteq\text{)}
\]

**Phép kiểm tra duy nhất — bao hàm ngược:**

\[
\operatorname{Reach}_A(s,t,S)
\;\Longleftrightarrow\;
\exists\,x\in S[s] \text{ với } x\subseteq S
\]

| Chiều | Phép kiểm tra | Kết quả kiểm chứng | Chi phí |
|---|---|---|---|
| **Dương tính** — "có đường đi thỏa?" | \(\exists\,x\in S[s]\) với \(x\subseteq S\) | **đúng 100 %** (3 412/3 412) | \(O(\lvert S[s]\rvert)\) |
| **Âm tính** — "chắc chắn không có?" | \(\nexists\,x\in S[s]\) với \(x\subseteq S\) | **đúng 100 %** (0/2 224 sai) | \(O(\lvert S[s]\rvert)\) |

> **Vì sao MỘT biến tối thiểu đủ cho CẢ HAI chiều?** Vì hai vế sau là **đẳng ẩu**:
>
> - \((\Rightarrow)\) Nếu \(\exists\,p\in\mathcal{F}[s]\) với \(p\subseteq S\), thì \(p\) chứa một
>   phần tử **tối thiểu** \(x\) của \(\mathcal{F}[s]\) với \(x\subseteq p\subseteq S\), và
>   \(x\in\operatorname{amin}(\mathcal{F}[s])=S[s]\).
> - \((\Leftarrow)\) Nếu \(x\in S[s]\) và \(x\subseteq S\), thì \(x\in\mathcal{F}[s]\), tức \(x=\Lambda(\pi)\)
>   cho một đường đi \(\pi\) nào đó, và \(\Lambda(\pi)\subseteq S\).
>
> Vậy **một** antichain tối thiểu với **một** phép kiểm tra bao hàm ngược là **chính xác tuyệt đối**
> cho cả hai chiều. Tóm tắt **tối đa** thì **không** — nó loại mất các tập nhãn nhỏ hơn, nên
> không phát hiện được đường đi thỏa.

**Phương án thay thế:** một biến **upward-closed** duy nhất
\[
S^{\uparrow}[v] = \{C\subseteq\mathcal{L} : \exists\,A\in\mathcal{F}[v],\ A\subseteq C\}
\]
cho phép cả hai chiều với phép kiểm tra **thành viên** \(S\in S^{\uparrow}[v]\) — cũng chính xác
tuyệt đối — nhưng \(\lvert S^{\uparrow}[v]\rvert\le 2^\sigma\) là **không rút gọn**. Xem
`SEMANTIC_CONSISTENCY_AUDIT.md` §9 (Q1) để biết quyết định còn bỏ ngỏ.
> **Trạng thái:** đây là **PROPOSED DESIGN**. Việc chọn giữa hai phương án thuộc quyền quyết
> định của tác giả và ảnh hưởng trực tiếp đến hằng số \(\kappa\) trong T2.

---

## 2. Ngữ nghĩa truy vấn

Một **truy vấn** là bộ ba \(Q = (s, t, \mathcal{P})\) với \(s,t \in V\), \(\mathcal{P} \subseteq 2^{\mathcal{L}}\).

Định nghĩa:

\[
\mathsf{True}(Q) \;\iff\; \exists\, \pi : s \leadsto t \text{ trong } G \text{ với } \operatorname{sat}_{\mathcal{P}}(\pi)
\]

### 2.1 Ngữ nghĩa ba giá trị

Chỉ mục trả về một trong ba giá trị:

\[
I(Q) \in \{\mathsf{TRUE},\ \mathsf{FALSE},\ \mathsf{UNKNOWN}\}
\]

| Giá trị | Nghĩa |
|---|---|
| \(\mathsf{TRUE}\) | Chỉ mục tìm thấy một đường đi thỏa → **chứng nhận dương** |
| \(\mathsf{FALSE}\) | Chỉ mục **chứng nhận** rằng không có đường đi thỏa → **chứng nhận âm** |
| \(\mathsf{UNKNOWN}\) | Chỉ mục không đủ thông tin để quyết định |

### 2.2 Điều kiện tính đúng đắn (soundness)

\[
\boxed{\;\operatorname{Sound}(I) \;\iff\; \forall\, Q,\;\; I(Q) = \mathsf{FALSE} \;\Longrightarrow\; \neg\mathsf{True}(Q)\;}
\]

Tức là: **không có âm tính giả** (no false negatives). Mọi kết luận `FALSE` phải đúng.

**Điểm cần nói rõ — và đây là mâu thuẫn thường bị hiểu sai:**

`Sound(I)` là thuộc tính của **cặp (chỉ mục, đồ thị được quan sát)**. Nó **không** nói gì về hệ thống
thật. Đặc biệt:

> **Soundness là tương đối với tính đầy đủ và tính đúng đắn của quan sát.** Nếu một cạnh phụ thuộc
> thật bị bỏ sót khi ghi, hoặc một cạnh bị gán sai nhãn, thì `FALSE` vẫn đúng *với đồ thị đã quan
> sát* nhưng sai *với hệ thống thật*.

Cơ sở thực nghiệm: TTP (Byrd 2026) đo được recall chéo phiên giảm từ **100 % → 3 %** khi phụ thuộc
đi qua ranh giới phiên mà không được đọc lại — và bản v0.3 đo được việc bật kênh hand-off có
instrumentation khôi phục recall về **100 %**. Đây là **VERIFIED FACT** (đo được, CC-BY-4.0) và
là lý do điều kiện phải được nêu tường minh.

### 2.3 Tính đầy đủ (completeness) là thuộc tính khác

Một chỉ mục **đầy đủ** (complete) trả lời chính xác mọi truy vấn. Chỉ mục sound-partial **không
đầy đủ** — và đó là điểm.

**Cảnh báo va chạm thuật ngữ (đã xác định trong `DECISIVE_PAPERS_REPORT.md` §2.3):** RLC dùng từ
*"sound and complete"* theo nghĩa **biconditional** — không có dương tính giả và không có âm tính giả.
Một reviewer chỉ đọc abstract của RLC có thể nghĩ "sound-negative đã có sẵn". **Sai.** Tính đầy đủ
là **chiều đối diện** của tính một phần.

Bảng định vị (VERIFIED, sau khi đọc ba bài quyết định):

| Công trình | Nhãn | Động | Mô hình cập nhật | Một phần | Đầy đủ | Âm tính sound |
|---|---|---|---|---|---|---|
| Chen & Singh, TODS 2021 | Có (tập) | Không | tĩnh | Không | **Có** | n/a (đầy đủ) |
| RLC, ICDE 2023 | Có (nối chuỗi) | Không | tĩnh + tập trung | Không | **Có** | n/a (đầy đủ) |
| DLCR, PVLDB 2022 | Có (tập) | Có | chèn/xóa | Không | **Có** | n/a (đầy đủ) |
| Landmark, SIGMOD 2017 | Có (tập) | Không | tĩnh | **Có** | Không | **Không** (dương tính giả) |
| GRAIL, PVLDB 2010 | Không | Không | tĩnh | Có | Không | Không |
| DAGGER, 2013 | Không | Có | động | Không | Có | n/a |
| DBL, 2021 | Không | Có | chèn | Không | Có | n/a |
| IFCA, ICDE 2023 | **Không** | Có | động, không chỉ mục | n/a | Có (chính xác cả hai cực) | n/a |
| SEA 2025 | Không | Có | append-only | Không | Có | n/a |
| TTP, Zenodo 2026 | **Không** | Có | append-only | Không | Có | Không (không có chứng nhận) |
| **Đề tài này** | **Có (tập)** | **Có** | **U1 append-only** | **Có** | **Không** | **Có** |

Cột "Một phần" và "Âm tính sound" chỉ đầy ở hàng cuối. Đây là **VERIFIED FACT** — và là cơ sở của
đóng góp.

---

## 3. Ngân sách bộ nhớ

Đây là tham số trung tâm của bài toán mới.

### 3.1 Định nghĩa

Cho ngân sách \(B\) tính bằng **bit** (để so sánh công bằng giữa các cấu trúc dùng byte hay word).

Một chỉ mục \(I\) **tuân thủ ngân sách \(B\)** nếu:

\[
\operatorname{mem}(I) \;\le\; B
\]

trong đó \(\operatorname{mem}(I)\) là **kích thước thực tế của toàn bộ cấu trúc chỉ mục** tính bằng bit.

### 3.2 Phải tính cả những gì — đây là điểm hay bị bỏ sót

| Thành phần | Có tính? | Ghi chú |
|---|---|---|
| Cấu trúc chỉ mục chính | **Có** | |
| Dữ liệu phụ trợ (ví dụ: bảng ánh xạ chính sách) | **Có** | |
| **Bộ nhớ làm việc** (scratch) của truy vấn | **Có** | Phải tính cả khi tạm thời |
| **Đồ thị đầu vào** | **Tùy chọn** | Phải **công bố rõ** có tính hay không — và nếu không tính thì phải báo cáo riêng |
| Chi phí xây dựng | Không phải bộ nhớ, nhưng phải báo cáo | |
| Chi phí cập nhật | Không phải bộ nhớ, nhưng phải báo cáo | |

> **Quy ước bắt buộc cho bài báo:** bảng kết quả phải có **cột riêng** cho "kích thước đồ thị đầu vào"
> và "kích thước chỉ mục", để reviewer có thể tự tính lại tổng. Một bảng chỉ ghi "index size" mà
> không nói có tính đồ thị hay không là **không tái lập được**.

### 3.3 Vì sao đây là thay đổi quan trọng

Khung cũ nói "sub-quadratic space" — một thuộc tính **định tính** của một cấu trúc cụ thể. Bài toán mới
biến nó thành **một ràng buộc tối ưu hoá**: *trong khi ngân sách bộ nhớ là \(B\), tối đa hoá tỉ lệ
chứng nhận*. Đây là khác biệt giữa một bài "xây một chỉ mục" và một bài "nghiên cứu một lớp chỉ mục".

---

## 4. Mô hình chi phí tính toán

### 4.1 Các phép đo

| Phép đo | Định nghĩa | Ghi chú |
|---|---|---|
| **Chi phí xây dựng** | Thời gian xây chỉ mục từ đồ thị rỗng, theo lịch sử chèn | Phải bao gồm **toàn bộ** preprocessing |
| **Chi phí cập nhật** | Thời gian xử lý một phép chèn | Có thể là amortised |
| **Chi phí truy vấn** | Thời gian trả lời một truy vấn | Báo cáo p50/p95/**p99** |
| **Chi phí fallback** | Thời gian quét đồ thị khi chỉ mục trả `UNKNOWN` | **Phải tính** — nếu không, tổng chi phí bị giả |
| **Chi phí chứng nhận** | Chi phí xây dựng và kiểm tra đối tượng chứng nhận | Nếu có đối tượng chứng nhận riêng |

### 4.2 Worst-case hay amortised

- **Truy vấn**: **worst-case** — một runtime monitor không được có đuôi không kiểm soát (đây là
  lập luận DoS mà tài liệu giáo trình đã nêu).
- **Cập nhật**: **amortised** theo lịch sình chèn, với một **hàm tiềm năng** được nêu tường minh.
  Khung cũ đã sửa H4 theo đúng lý do này: dạng "O(1) mỗi lần chèn" gần như chắc chắn sai.
- **Xây dựng**: worst-case.

### 4.3 Workload biết trước hay trực tuyến

Bài toán mới giả định **workload trực tuyến** (streaming truy vấn xen kẽ chèn), nhưng **cho phép**
biết trước tập chính sách — vì đây là cấu hình tự nhiên của một runtime monitor: chính sách thay đổi
ít, truy vấn thì nhiều.

Đây là một **giả định thiết kế có lợi**: nó mở đường cho thiết kế "chỉ mục theo chính sách" (một
chỉ mục riêng cho mỗi chính sách), vốn là một trong các hướng thiết kế ứng viên.

---

## 5. Đầu ra

Chỉ mục trả về:

| Đầu ra | Ý nghĩa | Yêu cầu kèm theo |
|---|---|---|
| \(\mathsf{TRUE}\) + một đường đi làm chứng cứ | Chứng nhận dương | Đường đi phải **kiểm tra được** bởi người đọc |
| \(\mathsf{FALSE}\) + (tùy chọn) một đối tượng chứng nhận | Chứng nhận âm | Đối tượng phải **tự kiểm tra được** (self-certifying) |
| \(\mathsf{UNKNOWN}\) | Không đủ thông tin | Không cần chứng cứ |

> **Vấn đề thiết kế chưa giải quyết:** đối tượng chứng nhận âm có thực sự cần thiết không? Có ba
> lựa chọn: (a) không có đối tượng, chỉ trả FALSE; (b) một đối tượng chứng minh rằng đồ thị đã quan
> sát không chứa đường đi thỏa — có thể dài; (c) một đối tượng tham chiếu tới trạng thái chỉ mục
> tại epoch cụ thể. Đây là **OPEN QUESTION**, xem `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`.
>
> **Lưu ý:** khung cũ định nghĩa "soundness" theo nghĩa "no false negatives" — nghĩa là đối tượng
> chứng nhận **không bắt buộc** cho tính soundness. Nhưng nếu mục tiêu là một runtime monitor mà
> người vận hành **tin được**, thì đối tượng chứng nhận lại là điều kiện để giá trị thực tế. Đây là
> một trong những câu hỏi thiết kế cần tác giả trả lời.

---

## 6. Điều kiện chỉ mục được coi là hữu ích

Một chỉ mục `I` được coi là **hữu ích** nếu thỏa cả ba điều kiện:

| # | Điều kiện | Hệ quả nếu vi phạm |
|---|---|---|
| **U-1** | \(\operatorname{Sound}(I)\): không âm tính giả | **Vô dụng** — một chứng nhận sai còn tệ hơn không có chỉ mục |
| **U-2** | \(\operatorname{mem}(I) \le B\): nằm trong ngân sách | Vô nghĩa với đề tài — bài toán là về ngân sách bộ nhớ |
| **U-3** | Tỉ lệ chứng nhận **dương** (\(\mathrm{CR}^+\)) đủ lớn để tổng chi phí thấp hơn quét đồ thị | Không có lợi thế thực tế — xem §7 |

### 6.1 Định nghĩa các tỉ lệ

Với tập truy vấn \(\mathcal{Q}\), và một **oracle** xác định sự thật:

\[
\mathrm{CR}^+ \;=\; \frac{\bigl|\{Q \in \mathcal{Q} : I(Q)=\mathsf{FALSE}\}\bigr|}{\bigl|\{Q \in \mathcal{Q} : \neg\mathsf{True}(Q)\}\bigr|}
\qquad
\mathrm{CR}^{-} \;=\; \frac{\bigl|\{Q \in \mathcal{Q} : I(Q)=\mathsf{FALSE}\}\bigr|}{|\mathcal{Q}|}
\]

| Ký hiệu | Tên | Mô tả |
|---|---|---|
| \(\mathrm{CR}^{+}\) | **Tỉ lệ chứng nhận âm trên các truy vấn thực sự không thỏa** | Đo **khả năng chứng nhận thực tế**. Đây là tỉ lệ tác giả nên tối ưu |
| \(\mathrm{CR}^{-}\) | Tỉ lệ chứng nhận âm trên **toàn bộ** truy vấn | Bị phủ bởi tỉ lệ truy vấn dương trong workload |
| \(\mathrm{FNR}\) | Tỉ lệ âm tính giả | **Phải bằng 0.** Không phải mục tiêu tối ưu |
| \(\mathrm{UR}\) | Tỉ lệ `UNKNOWN` | **Cái giá** của bảo đảm soundness |
| \(\mathrm{TPR}\) | Tỉ lệ dương tính thật (trả `TRUE` khi đúng) | Đo tính đầy đủ một phần |

> **Vì sao \(\mathrm{CR}^{+}\) chứ không phải \(\mathrm{CR}^{-}\):** \(\mathrm{CR}^{-}\) phụ thuộc vào
> tỉ lệ truy vấn dương của workload — một đặc tính của workload, không phải của chỉ mục. Nếu tối ưu
> \(\mathrm{CR}^{-}\), thay đổi workload sẽ đổi "điểm tối ưu" của thuật toán, tức tối ưu trên dữ
> liệu kiểm thử. \(\mathrm{CR}^{+}\) đo **thuộc tính của chỉ mục**, không phụ thuộc workload.
>
> **VERIFIED FACT (CSUR 2025 §5.1, trích nguyên văn):** tỉ lệ khả đạt trong đồ thị thực rất thấp,
> nên *"most queries are likely to return False"*. Đây là lý do chứng nhận âm là trường hợp thú vị.

### 6.2 Tổng chi phí — chỉ số sơ cấp

Với một workload gồm các truy vấn \(q_1,\dots,q_m\) xen kẽ chèn:

\[
\operatorname{TC}(I, \mathcal{Q}) \;=\; T_{\text{build}} \;+\; \sum_{\text{insert}} T_{\text{ins}} \;+\; \sum_{i=1}^{m} T_{\text{query}}(q_i) \;+\; \sum_{\{i:\, I(q_i)=\mathsf{UNKNOWN}\}} T_{\text{fallback}}(q_i)
\]

**Đây là chỉ số sơ cấp.** Mọi tối ưu hoá CAR mà bỏ qua \(T_{\text{fallback}}\) là **không hợp lệ** —
chỉ mục trả `UNKNOWN` vẫn phải trả lời, và việc đó tốn thời gian.

---

## 7. Phòng ngừa các thiết kế tầm thường

Một đề tài về "tối đa hoá tỉ lệ chứng nhận dưới ngân sách bộ nhớ" có thể bị bác bỏ vì tối ưu hoá
một hàm tầm thường. Bảng dưới liệt kê các thiết kế tầm thường và cách phát hiện.

| # | Thiết kế tầm thường | Vì sao tầm thường | Cách phát hiện |
|---|---|---|---|
| **D-1** | Chỉ mục luôn trả `UNKNOWN` | \(\mathrm{CR}^+=0\), bộ nhớ ≈ 0, không bao giờ sai | Bắt buộc đo \(\mathrm{CR}^+\) **và** so sánh với D-1. Ghi D-1 vào mọi bảng kết quả như một dòng cơ sở |
| **D-2** | Chỉ mục trả `FALSE` sai | Vi phạm U-1 | **Differential testing với oracle**; \(\mathrm{FNR}\) phải bằng 0 |
| **D-3** | Chỉ mục lưu trước đáp án của tập truy vấn đánh giá | Không phải thuật toán, là ghi nhớ | Kiểm tra: chỉ mục có **được xây trước** khi tập truy vấn đánh giá được biết không? Báo cáo thứ tự xây dựng |
| **D-4** | Chỉ mục dùng bộ nhớ ngoài ngân sách | Vi phạm U-2 | Đo `mem(I)` gồm mọi thành phần §3.2; báo cáo công khai kích thước |
| **D-5** | Chi phí xây dựng/cập nhật quá lớn | Thực tế vô dụng | Báo cáo **tổng** chi phí, không chỉ chi phí truy vấn |
| **D-6** | Tối ưu trên dữ liệu kiểm thử | Không tổng quát hoá | Cấu hình phải chọn trên bộ **tinh chỉnh** riêng, bộ đánh giá tách biệt; báo cáo cả hai |
| **D-7** | Chỉ trả `TRUE`, không trả `FALSE` | \(\mathrm{CR}^+=0\) | Như D-1 |
| **D-8** | Tận dụng "phần lớn truy vấn là âm" để không làm gì cả | Tương đương D-1 | Bắt buộc có dòng D-1 trong bảng |

> **Quy tắc báo cáo bắt buộc:** mọi bảng kết quả phải chứa **một dòng D-1** (chỉ mục trả
> `UNKNOWN` luôn) làm mốc so sánh. Nếu thuật toán không vượt D-1 trên một phép đo, phải nói thẳng.

---

## 8. So sánh hai mô hình ngữ nghĩa truy vấn

Đây là phần Phase 34 yêu cầu. So sánh theo bảy tiêu chí.

### 8.1 Định nghĩa mô hình B

Mô hình B: đường đi \(\pi\) thỏa \(\mathcal{P}\) nếu **chứa đầy đủ** một tập nhãn bắt buộc, và
**không mang nhãn nào bị cấm**:

\[
\operatorname{sat}^{(B)}_{\mathcal{P}}(\pi) \;\iff\; \exists\, P \in \mathcal{P} : P \subseteq \Lambda(\pi) \quad\wedge\quad \Lambda(\pi) \cap \mathcal{F} = \emptyset
\]

trong đó \(\mathcal{F} \subseteq \mathcal{L}\) là tập nhãn **bị cấm**. (Bản rút gọn phổ biến: chỉ
yêu cầu "chứa đủ" mà bỏ điều kiện cấm — khi đó nó thực chất **trở thành** mô hình A với chính
sách nghịch đảo.)

### 8.2 Bảng so sánh

| Tiêu chí | **Mô hình A** (`Λ(π) ⊆ S`) | **Mô hình B** (`P ⊆ Λ(π)`, có nhãn cấm) |
|---|---|---|
| **Độ khó toán học** | Trung bình. Quy về truy vấn khả đạt với ràng buộc tập nhãn; có thuật toán \(O(|V|^2)\) và các biến thể | **Khó hơn đáng kể.** Bản tổng quát của "path contains" — liên quan đến **đường đi chứa mẫu**, với đường đi đơn giản là **NP-complete**. Cần tránh cạm bẫy này bằng việc cấm nhãn |
| **Tính mới** | **Đã có tiền lệ dày** — DLCR, Chen & Singh, Landmark, P2H+. Không có tính mới ở tầng bài toán; tính mới phải nằm ở **tổ hợp** (một phần + âm tính sound + động + ngân sách bộ nhớ) | **Ít tiền lệ hơn trong ngữ nghĩa index**. Đây là nơi tính mới **có thể** nằm — nhưng cũng là nơi rủi ro cao nhất |
| **Trùng lặp với nghiên cứu trước** | Cao ở tầng bài toán. Phải **không** tuyên bố mới ở tầng này | Thấp hơn. Nhưng phải đối chiếu với toàn bộ họ "path-constrained reachability" |
| **Khả năng chứng minh** | **Cao** — có tính đơn điệu rõ ràng; cơ chế antichain hoạt động theo **chiều tối thiểu**, và **một** biến tóm tắt đủ cho **cả hai** chiều (dương tính *và* âm tính sound) — xem §1.5 | **Cao hơn so với nhận định cũ** — Mô hình B **cũng** dùng được antichain, theo chiều **tối thiểu** (kiểm chứng: 0/5000 sai). Nhưng tóm tắt phải phụ thuộc \(P\) → phá vỡ P10 |
| **Khả năng triển khai** | Cao | Trung bình — cần cơ chế xử lý đường đi chứa mẫu |
| **Giá trị ứng dụng AI Security** | Trung bình — "chỉ được dùng nhãn đã phép" là chính sách thực tế | **Cao hơn** — "luồng này có mang nhãn `pii` không" là câu hỏi taint-tracking thực tế (TTP dùng ngữ nghĩa kiểu B) |
| **Khả thi trong 1.950 giờ** | **Cao** — có oracle, có harness, có prototype | **Thấp hơn** — phải xây lại cơ chế tóm tắt từ đầu |

> **Đính chính (Phase 51) — hai dòng "khả năng chứng minh" và "trùng lặp".**
> Bản nháp trước đây ghi Mô hình B là "không biểu diễn được bằng antichain một cách trực tiếp".
> Kiểm chứng trực tiếp bằng máy cho thấy điều đó **sai**: với tóm tắt
> \(\operatorname{amax}\{\Lambda(\pi) : P\subseteq\Lambda(\pi)\}\), phép kiểm tra "\(P\subseteq A\)"
> cho **0/5000** sai; với tóm tắt \(\operatorname{amin}\{\Lambda(\pi): P\subseteq\Lambda(\pi)\}\),
> phép suy ra âm tính cho **0/5000** sai.
> Mối liên hệ giữa hai mô hình là **đối xứng theo phép đảo tập nhãn** — Mô hình B với tập bắt
> buộc \(P\) và tập cấm \(\mathcal{F}\) tương đương Mô hình A trên bảng chữ cái
> \(\mathcal{L}'=\mathcal{L}\setminus\mathcal{F}\) với tập được phép \(S=\mathcal{L}'\setminus P\).
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §4.3.

### 8.3 Kết luận — chọn A, nhưng có điều kiện

> **Mô hình A được chọn.** Lý do theo thứ tự sức nặng:
>
> 1. **Mô hình B (không rút gọn) là NP-complete trên DAG.** Bản "đường đi chứa đủ tập nhãn" là
>    bài toán *path-contains*, đã công bố là NP-complete cho đường đi đơn giản trên DAG
>    (Zhang et al. 2023 §III — **ESTABLISHED PRIOR ART**, đã trích ở §1.1). Bản rút gọn của
>    Mô hình B — bỏ điều kiện nhãn cấm — thì **trùng** Mô hình A. Như vậy **không** tồn tại
>    phiên bản nào của Mô hình B vừa **khác** Mô hình A vừa **dễ** hơn. Đây không phải lý do
>    tiện lợi — đây là lý do *cấu trúc*.
> 2. **Mô hình A giữ được tính độc lập chính sách (P10).** Tóm tắt của Mô hình A chỉ phụ thuộc
>    tập nhãn đường đi. Mô hình B buộc phải lưu tập nhãn **đã qua** — tức phải theo dõi *đường đi*,
>    không chỉ *tập nhãn* — nên tóm tắt trở nên **phụ thuộc \(P\)**. Điều này phá vỡ trực tiếp
>    P10 và làm mất câu trả lời cho "policy drift". Đây là lý do *cấu trúc* thứ hai, và **chưa**
>    từng được nêu trong bộ khung trước đây.
> 3. **Reviewer sẽ hiểu ngay.** DLCR, Chen & Singh, Landmark đều dùng mô hình A, nên so sánh được
>    trực tiếp. Mô hình B sẽ đòi reviewer phải học thêm một định nghĩa trước khi đánh giá.
> 4. **Khả thi trong 1.950 giờ** với một tác giả, toán học yếu.
>
> **Điều kiện bắt buộc:** lựa chọn này **được ràng buộc bởi kết quả Phase 39**. Nếu Phase 39
> phát hiện một chỉ mục partial sound-negative cho LCR động trong mô hình A — tức khoảng trống đã
> bị lấp — thì phải **chuyển sang mô hình B**, ghi lại lý do khoa học, và xây lại cơ chế tóm tắt.
>
> **Không được** chọn mô hình B chỉ vì "thú vị hơn" hoặc "gần ứng dụng hơn", và **không được** ở lại
> mô hình A chỉ vì đã bắt đầu. Tiêu chí là: **mô hình nào còn chứa khoảng trống sau Phase 39?**

> **Điều kiện bổ sung do Phase 51 đặt ra:** Mô hình A chỉ được giữ **với điều kiện** âm tính
> sound được chứng minh trên **tóm tắt tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) (xem §1.5),
> chứ không phải trên tóm tắt siêu xấp xỉ. Nếu không chứng minh được, nhánh dự phòng là chuyển sang
> biến **upward-closed** đơn nhất — đánh đổi bộ nhớ. Xem `17_RUI_RO_VA_GO_NO_GO.md` (nhánh RB-1.x).
>
> **Đính chính Phase 51 (vòng 2) — điều kiện được nới lỏng.** Vòng 1 của kiểm toán yêu cầu
> *hai* biến tóm tắt. Kiểm chứng lại cho thấy **một** biến tối thiểu là **đủ** cho cả hai chiều
> (xem §1.5.2) — nên điều kiện hiện tại là: âm tính sound phải được chứng minh trên
> \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) **và** quy ước đường đi không rỗng phải được chốt.

### 8.4 Hệ quả phải nói rõ trong bài báo

Bài báo **phải** có một đoạn tường minh nói rằng:

- Mô hình ngữ nghĩa là mô hình A (ràng buộc **tập nhãn**), **khác** với mô hình "đường đi chứa
  nhãn bắt buộc" (mô hình B) và **khác** với ràng buộc **nối chuỗi nhãn** của RLC;
- Vì sao mô hình B và ngữ nghĩa taint kiểu TTP **không** nằm trong phạm vi;
- Tại sao điều này **không phải** là sự né tránh — mô hình B là một hướng nghiên cứu tương lai được
  ghi rõ, không phải một lỗ hổng bị che giấu.

---

## 9. Bản tóm tắt để trích dẫn

> **Bài toán (B-APEX).** Cho một lịch sử chèn \(U1\) trên đồ thị có hướng có nhãn cạnh \(G_t\) không
> chu trình với tập nhãn hữu hạn \(\mathcal{L}\), \(|\mathcal{L}|=\sigma\), và một ngân sách bộ nhớ
> \(B\) (bit), xây dựng một chỉ mục \(I\) trên \(G_t\) sao cho: (i) với mọi truy vấn
> \(Q=(s,t,\mathcal{P})\), nếu \(I(Q)=\mathsf{FALSE}\) thì không tồn tại đường đi \(s\leadsto t\) trong
> \(G_t\) nào thỏa \(\mathcal{P}\) theo nghĩa \(\Lambda(\pi)\subseteq P\) với \(P\in\mathcal{P}\);
> (ii) \(\operatorname{mem}(I)\le B\);
> (iii) tối đa hoá \(\mathrm{CR}^+(I)\), tỉ lệ chứng nhận âm trên các truy vấn thực sự không thỏa.
>
> **Ba mô hình cập nhật phải phân biệt:** \(U1\) (vertex-append theo thứ tự tôpô) là mô hình chính;
> \(U2\) (edge-insert giữa các đỉnh cũ, bảo toàn DAG) là phạm vi mở rộng được phát biểu như một
> **OPEN QUESTION**; mô hình đầy đủ (chèn/xóa) **không** nằm trong phạm vi.

---

## 10. Những gì tài liệu này **không** làm

- **Không** chứng minh bất kỳ định lý nào. T1–T4 là **PROPOSED**, xem `07_KHUNG_DINH_LY_VA_BO_DE.md`.
- **Không** chọn thuật toán cuối cùng. Xem `09_KHONG_GIAN_THIET_KE_THUAT_TOAN.md`.
- **Không** chạy thực nghiệm. Xem `12_PHUONG_PHAP_THUC_NGHIEM.md`.
- **Không** tuyên bố tính mới của bài toán. Xem `10_KIEM_TOAN_TINH_MOI.md`.
- **Không** xử lý mô hình B hay U2 — chỉ nêu điều kiện và lý do.

---

## 11. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.1–§9.5
- `11_RESEARCH_FOUNDATION_AUDIT/03_LITERATURE_DATABASE/DECISIVE_PAPERS_REPORT.md` §2.3, §4.1
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` §3.1, §6
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` CE-3, CE-4
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` §2.1, §2.3, §3
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/MATHEMATICS_REVIEW.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/01_DINH_HUONG_NGHIEN_CUU_CHINH_THUC.md` §3, §4

**Tài liệu tham khảo đã xác minh:**
- Chen, Y., Singh, G. *Graph Indexing for Efficient Evaluation of Label-constrained Reachability Queries.* ACM TODS 46(2):1–50, 2021. DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- Zhang, C., Bonifati, A., Kapp, H., Haprian, V. I., Lozi, J.-P. *A Reachability Index for Recursive Label-Concatenated Graph Queries.* ICDE 2023, pp. 67–81. DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- Byrd, A. *Transitive Taint Propagation for Shared Agent State.* Zenodo preprint, 2026. DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ**
- DLCR: PVLDB 15(8):1645–1657, 2022. DOI `10.14778/3529337.3529348`
- Landmark Indexing: SIGMOD:345–358, 2017. DOI `10.1145/3035918.3035955`
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737` (§5.1: khoảng trống được phát biểu hai lần)
