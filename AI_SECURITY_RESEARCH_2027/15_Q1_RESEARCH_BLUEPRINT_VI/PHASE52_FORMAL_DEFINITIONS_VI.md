# ĐỊNH NGHĨA TOÁN HỌC CHÍNH THỨC — Phase 52

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức giữ nguyên tiếng Anh.
>
> **Phạm vi:** `15_Q1_RESEARCH_BLUEPRINT_VI/` — bộ khung SARC/APEX.
> **Cơ sở:** `SEMANTIC_CONSISTENCY_AUDIT.md` (Phase 51, vòng 3), `PHASE52_AUTHOR_DECISION_REGISTER.md`.
>
> **Trạng thái tài liệu này:** **ĐỊNH NGHĨA ĐÃ KHÓA — nhưng các quyết định phụ thuộc tác giả (Q1, Q8)
> vẫn `PENDING`.** Xem §2 để biết giả định tạm nào đang được dùng.

---

## 0. Mục đích và cách đọc

Tài liệu này **gộp** và **chuẩn hoá** định nghĩa của Model A, tóm tắt antichain, ngữ nghĩa truy vấn,
chứng nhận âm tính và soundness — vốn nằm rải rác ở `03_` §1.4–§2.2, `03_` §1.5, `07_` §1.1, `05_` H1-a.

Mục tiêu: khi tác giả viết chứng minh, **không phải quyết định lại định nghĩa** — chỉ viết lập luận.

### 0.1. Nguyên tắc khóa định nghĩa

| # | Nguyên tắc | Lý do |
|---|---|---|
| **D-52.A** | Mỗi định nghĩa phải có **ký hiệu**, **miền giá trị**, **điều kiện áp dụng**, và **ví dụ** | Một định nghĩa không có ví dụ là một định nghĩa chưa được kiểm tra |
| **D-52.B** | Mỗi định nghĩa có **mã ổn định** (`D52-*`) để truy vết từ mọi tài liệu khác | Không dùng lại mã `D-3`, `D-4` cũ để tránh nhập nhằng với Phase 51 |
| **D-52.C** | Định nghĩa nào **phụ thuộc quyết định `PENDING`** phải ghi rõ giả định tạm | Để biết điều gì cần viết lại nếu tác giả chọn khác |
| **D-52.D** | Phân biệt rõ **định nghĩa** (tautology, không cần chứng minh) với **mệnh đề** (cần chứng minh) | Tránh KC-2: T1 phải có giá trị như một định lý, không phải một mệnh đề định nghĩa |
| **D-52.E** | Ví dụ trong tài liệu này dùng bảng chữ cái nhãn \(\mathcal{L} = \{\texttt{public}, \texttt{pii}, \texttt{secret}\}\) — **khớp** với ví dụ trong `05_`, `03_`, `07_` | Tính nhất quán xuyên suốt bộ khung |

### 0.2. Bảng chữ cáí nhãn dùng cho ví dụ

\[
\mathcal{L} \;=\; \{\texttt{public},\ \texttt{pii},\ \texttt{secret}\},
\qquad \sigma = 3
\]

Bộ nhãn đầy đủ: \(2^{\mathcal{L}}\) có \(2^3 = 8\) phần tử.

---

## 1. Ký hiệu chuẩn

| Ký hiệu | Ý nghĩa | Miền giá trị |
|---|---|---|
| \(\mathcal{L}\) | Bảng chữ cái nhãn | Tập hữu hạn, \(|\mathcal{L}| = \sigma \in \mathbb{N}_{\ge 1}\) |
| \(G_t = (V_t, E_t, \lambda_t)\) | Đồ thị có nhãn cạnh tại thời điểm \(t\) | \(V_t\) hữu hạn; \(E_t \subseteq V_t \times V_t\); \(\lambda_t : E_t \to \mathcal{L}\) |
| \(G\) | Đồ thị hiện tại (viết tắt cho \(G_t\)) | — |
| \(u \xrightarrow{\ell} v\) | Cạnh có hướng từ \(u\) tới \(v\) với nhãn \(\ell\) | \((u,v)\in E_t,\ \lambda_t(u,v)=\ell\) |
| \(\pi\) | Đường đi trong \(G\) | Chuỗi đỉnh \((v_0,\dots,v_m)\), \(v_0=s,\ v_m=t\) |
| \(\Lambda(\pi)\) | **Tập** nhãn của đường đi | \(\Lambda(\pi) = \{\lambda_t(e_i) : 1\le i\le m\}\subseteq\mathcal{L}\) |
| \(s \rightsquigarrow t\) | Có đường đi từ \(s\) tới \(t\) | — |
| \(\sqsubseteq\) | Quan hệ chứa tập | \(A \sqsubseteq B \iff A\subseteq B\) |
| \(\sqsubset\) | Chứa nghiêm | \(A \sqsubset B \iff A\subseteq B \wedge A\neq B\) |
| \(\mathcal{P}\) | **Họ chính sách** | \(\mathcal{P}\subseteq 2^{\mathcal{L}}\); mỗi \(P\in\mathcal{P}\) là tập nhãn **được phép** |
| \(S\) | Tập nhãn **được phép** của một truy vấn cụ thể | \(S\subseteq\mathcal{L}\) |
| \(Q\) | Truy vấn | \(Q = (s,t,\mathcal{P})\), \(s,t\in V_t\) |
| \(\tau(v)\) | Epoch của đỉnh \(v\) — thời điểm \(v\) được chèn | \(\tau:V_t\to\mathbb{N}\) |
| \(\log\) | Log chèn theo thứ tự U1 | \((v_1,\dots,v_n)\) |
| \(\mathrm{tail}(s,t)\) | Đuôi epoch | \((v_i : \tau(s) < \tau(v_i)\le t)\) |

> **Lưu ý về \(\Lambda\):** dùng **tập**, không dùng chuỗi. Đây là điểm phân biệt với RLC
> (ràng buộc **nối chuỗi** nhãn). Hệ quả: nhãn lặp lại trên một đường đi chỉ tính **một** lần.

---

## 2. Giả thiết làm việc — trạng thái và tính chất

### 2.1. Ba giả thiết cấu trúc

| Mã | Giả thiết | Nội dung | Vì sao cần |
|---|---|---|---|
| **AG-1** | **DAG** | \(G_t\) không chứa chu trình có hướng | Mọi đường đi là **đơn giản** → loại bỏ nhánh NP-completeness của Model B; cho phép quy nạp theo thứ tự tôpô (P4) |
| **AG-2** | **Bảng chữ cái hữu hạn** | \(\lvert\mathcal{L}\rvert = \sigma < \infty\) | Cho giới hạn Sperner (P9), cho phép biểu diễn tóm tắt hữu hạn |
| **AG-3** | **Mô hình cập nhật U1** | Chèn đỉnh mới theo thứ tự tôpô; **không** xoá cạnh; **không** đổi nhãn cạnh | Cho bất biến tóm tắt tại \(\tau(v)\) (P4) và cơ chế `FRESH` |

### 2.2. Định nghĩa chính thức của U1

> **D52-0 (Lịch sử chèn hợp lệ theo U1).**
> Một chuỗi \((v_1,\dots,v_n)\) các đỉnh là một **lịch sử chèn U1 hợp lệ** trên \(G\) nếu:
> 1. \(v_i\) là đỉnh **mới** (chưa tồn tại trước đó);
> 2. mọi **cha** của \(v_i\) (đỉnh \(u\) với \((u,v_i)\in E_t\)) đã xuất hiện trong \((v_1,\dots,v_{i-1})\);
> 3. **không** cạnh nào bị xoá;
> 4. **nhãn cạnh không bao giờ thay đổi** — \(\lambda_t(u,v) = \lambda_{\tau(v)}(u,v)\) cho mọi cạnh tồn tại.

**Điều kiện áp dụng:** \(i = 1,\dots,n\).
**Vì sao điều kiện 4 là quyết định thiết kế:** nó biến *tính đúng đắn của nhãn* thành **tiền điều kiện**,
không phải thứ có thể sửa sau. Xem `07_` AS-3.

> **U2 (chèn cạnh) là `OPEN QUESTION` — nằm ngoài phạm vi.** Với U2, một cạnh mới giữa hai đỉnh đã
> đóng băng có thể tạo đường đi mà **cả hai** tóm tắt đều không biết → tính bất biến tóm tắt
> **không còn đúng về nguyên tắc**. `07_` §7 Q-3.

### 2.3. Giả thiết tạm do quyết định `PENDING`

> **Cảnh báo:** các định nghĩa dưới đây giả định:

| Mã | Giả định tạm | Phụ thuộc | Nếu tác giả chọn khác |
|---|---|---|---|
| **TA-1** | Biến tóm tắt là **antichain tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) | Q1(a) | Nếu Q1(b) → thay §5 bằng biến upward-closed; P9′ thành ràng buộc chính |
| **TA-2** | Quy ước đường đi **không rỗng** (\(\ge 1\) cạnh) | Q8(a) | Nếu Q8(b) → mọi mệnh đề phải thêm điều kiện |
| **TA-3** | Phép kiểm tra là **bao hàm ngược** \(\exists x\in S[v],\, x\sqsubseteq S\) | Q1(a) | Nếu đổi → phải kiểm tra lại EQ52-1 |
| **TA-4** | Tóm tắt tính **một lần tại \(\tau(v)\)**, không đổi sau đó | `07_` P4 | Chưa mở |

---

## 3. Model A — ngữ nghĩa đường đi

### D52-1 — Tập nhãn của đường đi

> **Định nghĩa.** Với đường đi \(\pi = (v_0=s,\ e_1,\ v_1,\ \dots,\ e_m,\ v_m=t)\) trong \(G_t\), đặt
> \[
> \Lambda(\pi) \;=\; \bigl\{\lambda_t(e_i) : 1 \le i \le m\bigr\} \;\subseteq\; \mathcal{L}.
> \]

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\Lambda(\pi)\) |
| **Miền giá trị** | \(2^{\mathcal{L}}\) |
| **Điều kiện áp dụng** | \(\pi\) là đường đi trong \(G_t\); \(m = |\pi|-1\) là số cạnh |
| **Tính chất** | Là **tập** (không phải chuỗi) → nhãn lặp lại chỉ tính một lần (E-7) |

**Ví dụ.** Với \(s \xrightarrow{\texttt{public}} u \xrightarrow{\texttt{pii}} v \xrightarrow{\texttt{public}} t\):
\[
\Lambda(\pi) = \{\texttt{public}, \texttt{pii}\}
\]
— nhãn `public` xuất hiện hai lần nhưng chỉ đóng góp **một** phần tử.

**Định nghĩa liên quan (từ `07_` D-1).** Với đường đi **rỗng** \(\pi_{\emptyset} = (s)\):
\[
\Lambda(\pi_{\emptyset}) = \emptyset.
\]
> **Cảnh báo:** đường đi rỗng **không** được tính vào \(\mathcal{F}[v]\) theo quy ước TA-2. Xem D52-3.

---

### D52-2 — Đường đi không rỗng

> **Định nghĩa.** Một đường đi \(\pi\) trong \(G_t\) được gọi là **không rỗng** (non-empty) nếu
> \[
> |\pi| \;\ge\; 1 \quad\text{(ít nhất một cạnh).}
> \]
> Tương đương: \(\pi \neq (v_0)\), tức \(\pi\) không chỉ có một đỉnh.

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\pi\) non-empty |
| **Miền** | Tập các đường đi trong \(G_t\) |
| **Điều kiện áp dụng** | Mọi nơi dùng \(\mathcal{F}[v]\), oracle, và phát biểu truy vấn |

**Hệ quả trên DAG (AG-1).** Vì \(G_t\) là DAG, **không** tồn tại chu trình, nên với \(s = t\):
\[
\text{số đường đi không rỗng từ } s \text{ tới } s \;=\; 0.
\]
*(Đã kiểm chứng: 0/3 000 vi phạm — `phase52_verify.py` E-1.)*

**Vì sao quy ước này bắt buộc.** Đường đi rỗng có \(\Lambda = \emptyset\), và \(\emptyset \sqsubseteq S\) cho
**mọi** \(S\subseteq\mathcal{L}\). Vì vậy nếu tính đường đi rỗng thì **không tồn tại** truy vấn âm nào
trên bất kỳ đồ thị nào → **âm tính sound trở nên vô nghĩa**.

> **Kiểm chứng độc lập (Phase 52):** bật đường đi rỗng → `amin(F[v])` chứa `\emptyset` ở
> **3 000 / 3 000** họ giả thiết → E-11 bị vô hiệu hoàn toàn
> (`phase52_verify.py` EQ52-2b). Đây là lý do TA-2 là **giả thiết** chứ không phải lựa chọn thẩm mỹ.

**Ví dụ.** Trên DAG \(s \to v \to t\): đường đi \((s,v,t)\) là **không rỗng** (2 cạnh); chuỗi \((s)\)
là đường đi rỗng và **không** tính.

---

### D52-3 — Tập tóm tắt đường đi \(\mathcal{F}[v]\)

> **Định nghĩa.** Với đỉnh \(v\in V_t\), đặt
> \[
> \mathcal{F}[v] \;=\; \bigl\{\,\Lambda(\pi) \;:\; \pi \text{ là đường đi không rỗng trong } G_t \text{ từ } v \,\bigr\}
> \;\subseteq\; 2^{\mathcal{L}}.
> \]

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\mathcal{F}[v]\) |
| **Miền giá trị** | \(2^{\mathcal{L}}\) — tập các tập con của bảng chữ cái nhãn |
| **Điều kiện áp dụng** | \(v\in V_t\); đường đi **không rỗng** (D52-2) |
| **Tính chất** | Hữu hạn; \(\emptyset\notin\mathcal{F}[v]\) (E-11) |

**Ví dụ.** Với DAG \(v \xrightarrow{\texttt{public}} a \xrightarrow{\texttt{pii}} b \xrightarrow{\texttt{secret}} c\):
\[
\mathcal{F}[v] = \bigl\{\{\texttt{public},\texttt{pii}\},\ \{\texttt{public},\texttt{pii},\texttt{secret}\}\bigr\}.
\]
*Chỉ có một đường đi không rỗng từ \(v\), nên \(\mathcal{F}[v]\) có đúng một phần tử.*

**Trường hợp biên quan trọng — đỉnh không có đường đi ra:**
\[
\mathcal{F}[v] = \emptyset \quad\text{ khi } v \text{ là đỉnh nguồn (không có cha).}
\]
*(E-4, E-12.)*

---

## 4. Antichain — phần tử tối thiểu

### D52-4 — Antichain

> **Định nghĩa.** Một tập \(A\subseteq 2^{\mathcal{L}}\) là một **antichain** nếu
> \[
> \forall\, a, b \in A,\ a\neq b \;\Longrightarrow\; \neg(a\sqsubseteq b) \wedge \neg(b\sqsubseteq a).
> \]
> Tức không có hai phần tử nào chứa nhau.

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(A\) antichain trên \(2^{\mathcal{L}}\) |
| **Miền** | \(2^{\mathcal{L}}\) |
| **Điều kiện áp dụng** | \(\sigma = |\mathcal{L}| < \infty\) (AG-2) |

---

### D52-5 — Phép `amin` (phần tử tối thiểu)

> **Định nghĩa.** Với tập hữu hạn \(\mathcal{F}\subseteq 2^{\mathcal{L}}\), đặt
> \[
> \operatorname{amin}(\mathcal{F}) \;=\; \bigl\{\,x\in\mathcal{F} \;:\; \nexists\, y\in\mathcal{F},\ y\sqsubset x \,\bigr\}.
> \]
> Tức: giữ lại các phần tử **tối thiểu** — không còn phần tử nào chứa nó.

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\operatorname{amin}(\mathcal{F})\) |
| **Miền giá trị** | Tập con của \(\mathcal{F}\); là một **antichain** |
| **Điều kiện áp dụng** | \(\mathcal{F}\) hữu hạn |
| **Tính chất** | (i) \(\operatorname{amin}(\mathcal{F})\subseteq\mathcal{F}\); (ii) là antichain; (iii) \(|S[v]|\le\binom{\sigma}{\lfloor\sigma/2\rfloor}\) (Sperner, P9) |

> **Phân biệt bắt buộc — `amin` vs `amax`:**
> \[
> \operatorname{amax}(\mathcal{F}) = \{x\in\mathcal{F} : \nexists\, y\in\mathcal{F},\ y\sqsupset x\}
> \]
> giữ phần tử **tối đa**. **Mô hình A dùng `amin`.** Xem D52-8 và `SEMANTIC_CONSISTENCY_AUDIT.md` §4.

**Ví dụ.**
\[
\mathcal{F} = \bigl\{\{\texttt{public}\},\ \{\texttt{public},\texttt{pii}\}\bigr\}
\]
\[
\operatorname{amin}(\mathcal{F}) = \bigl\{\{\texttt{public}\}\bigr\},
\qquad
\operatorname{amax}(\mathcal{F}) = \bigl\{\{\texttt{public},\texttt{pii}\}\bigr\}.
\]
*Vì \(\{\texttt{public}\}\sqsubset\{\texttt{public},\texttt{pii}\}\), phần tử tối thiểu là \(\{\texttt{public}\}\).*

---

### D52-6 — Biến tóm tắt \(S[v]\)

> **Định nghĩa.** Với đỉnh \(v\in V_t\), đặt
> \[
> \boxed{\;S[v] \;=\; \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)\;}
> \]
> Đây là **biến tóm tắt duy nhất** của chỉ mục (phục vụ **cả hai** chiều dương tính và âm tính sound).

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(S[v]\) |
| **Miền giá trị** | Tập con của \(2^{\mathcal{L}}\); là một antichain; không chứa `\emptyset` |
| **Điều kiện áp dụng** | AG-1, AG-2, AG-3; TA-1, TA-2 |
| **Tính chất** | (i) \(S[v]\subseteq\mathcal{F}[v]\); (ii) \(S[v]\) là antichain; (iii) mọi phần tử của \(S[v]\) **không rỗng** (E-11) |

**Ví dụ.** Tiếp ví dụ D52-3: \(\mathcal{F}[v] = \{\{\texttt{public},\texttt{pii}\},\{\texttt{public},\texttt{pii},\texttt{secret}\}\}\).
\[
S[v] = \operatorname{amin}(\mathcal{F}[v]) = \bigl\{\{\texttt{public},\texttt{pii}\}\bigr\}.
\]
*Phần tử lớn bị loại vì nó chứa phần tử nhỏ hơn.*

---

## 5. Ngữ nghĩa truy vấn — Mô hình A

### D52-7 — Mô hình A: đường đi thỏa tập nhãn được phép

> **Định nghĩa.** Với \(P\subseteq\mathcal{L}\) là một tập nhãn **được phép**, đường đi \(\pi\) trong
> \(G_t\) **thỏa** \(P\) (ký hiệu: \(\pi \models P\)) nếu và chỉ nếu
> \[
> \boxed{\;\Lambda(\pi) \;\sqsubseteq\; P\;}
> \]

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\pi \models P\) |
| **Miền giá trị** | Đường đi × \(2^{\mathcal{L}}\) → {\(\top,\bot\)} |
| **Điều kiện áp dụng** | Đường đi **không rỗng** (D52-2) |

**Chiều của quan hệ bao hàm.** Quan hệ là **hướng lên** theo \(\sqsubseteq\): tập nhãn được phép
**càng rộng** thì đường đi **càng dễ** thỏa. Đây là điểm phân biệt với Model B.

> **Mô hình B (để đối chiếu, KHÔNG dùng):** \(\pi \models_B P \iff P\sqsubseteq\Lambda(\pi)\) — đường đi
> phải **chứa đủ** tập nhãn bắt buộc. Hai mô hình **không tương đương**: chúng trả lời khác nhau ở
> **12 397 / 20 000** bộ ngẫu nhiên (`phase51_verify_v2.py`).

**Ví dụ.**
| Đường đi | \(P\) | \(\Lambda(\pi)\sqsubseteq P\)? |
|---|---|---|
| \(\Lambda=\{\texttt{public}\}\) | \(\{\texttt{public},\texttt{internal}\}\) | **Có** |
| \(\Lambda=\{\texttt{public},\texttt{pii}\}\) | \(\{\texttt{public}\}\) | **Không** |

---

### D52-8 — Truy vấn, `Reach_A`, truy vấn dương tính và truy vấn âm tính

> **Định nghĩa — Truy vấn.** Một **truy vấn** là bộ ba \(Q = (s,t,\mathcal{P})\) với \(s,t\in V_t\) và
> \(\mathcal{P}\subseteq 2^{\mathcal{L}}\) là họ chính sách.

> **Định nghĩa — `Reach_A`.**
> \[
> \operatorname{Reach}_A(s,t,P) \;\iff\; \exists\, \pi \text{ không rỗng}: s\rightsquigarrow t \text{ trong } G_t \text{ với } \Lambda(\pi)\sqsubseteq P.
> \]

> **Định nghĩa — Truy vấn dương tính (positive query).** Một truy vấn \(Q=(s,t,\mathcal{P})\) là
> **dương tính** nếu
> \[
> \exists\, P\in\mathcal{P},\quad \operatorname{Reach}_A(s,t,P).
> \]
> *Tức: có ít nhất một tập nhãn được phép mà đường đi thỏa.*

> **Định nghĩa — Truy vấn âm tính (negative query).** Một truy vấn \(Q=(s,t,\mathcal{P})\) là
> **âm tính** nếu
> \[
> \nexists\, P\in\mathcal{P},\quad \operatorname{Reach}_A(s,t,P).
> \]
> *Tức: không tập nhãn được phép nào có đường đi thỏa.*

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(Q=(s,t,\mathcal{P})\); \(\operatorname{Reach}_A(s,t,P)\) |
| **Miền giá trị** | \(Q\): \(V_t\times V_t\times 2^{\,2^{\mathcal{L}}}\); \(\operatorname{Reach}_A\): \(\{\top,\bot\}\) |
| **Điều kiện áp dụng** | AG-1, AG-2; TA-2 (đường đi không rỗng) |

**Vì sao phân biệt dương/âm là bắt buộc.** Âm tính sound là phát biểu về truy vấn **âm tính**.
Nếu không có khái niệm "truy vấn âm tính", thì "âm tính sound" **không có nội dung** (xem D52-10).

**Ví dụ.**
- \(s \xrightarrow{\texttt{public}} t\), \(\mathcal{P}=\{\{\texttt{public}\}\}\) → **dương tính**
  (đường đi thỏa).
- \(s \xrightarrow{\texttt{public}} t\), \(\mathcal{P}=\{\{\texttt{pii}\}\}\) → **âm tính**
  (không đường đi nào thỏa).

---

### D52-9 — Phép kiểm tra bằng tóm tắt

> **Định nghĩa.** Với biến tóm tắt \(S[v]\) (D52-6) và tập nhãn được phép \(P\subseteq\mathcal{L}\),
> đặt
> \[
> \mathsf{Check}(v,P) \;:=\; \exists\, x\in S[v] \text{ với } x\sqsubseteq P .
> \]

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\mathsf{Check}(v,P)\) |
| **Miền giá trị** | \(\{\top,\bot\}\) |
| **Điều kiện áp dụng** | \(v\in V_t\); \(S[v]\) đã được tính (D52-6); TA-1, TA-3 |
| **Chi phí** | \(O(\lvert S[v]\rvert)\) — quét antichain |

> **Đây là phép kiểm tra DUY NHẤT.** Dùng phép **thành viên** \(P\in S[v]\) là **sai** ở chiều dương:
> **20 776 / 31 310** mẫu (`phase52_verify.py` EQ52-4). Vì `amin` giữ phần tử **tối thiểu**, tập nhãn
> được phép \(P\) thường **lớn hơn** phần tử được lưu — nên phải kiểm tra **bao hàm ngược**.

**Ví dụ.** \(S[v]=\bigl\{\{\texttt{public},\texttt{pii}\}\bigr\}\):
- \(P=\{\texttt{public},\texttt{pii}\}\) → \(\mathsf{Check}=\top\) (đúng).
- \(P=\{\texttt{public}\}\) → \(\mathsf{Check}=\bot\).
- \(P=\{\texttt{public},\texttt{pii},\texttt{secret}\}\) → \(\mathsf{Check}=\top\)
  (tập được phép rộng hơn → đường đi vẫn thỏa).

---

### D52-10 — Soundness (âm tính sound)

> **Định nghĩa.** Một chỉ mục \(I\) trên đồ thị quan sát \(G_t\) là **sound** (âm tính sound) nếu
> \[
> \boxed{\;\operatorname{Sound}(I) \;\iff\; \forall\, Q,\quad I(Q)=\mathsf{FALSE} \;\Longrightarrow\; \neg\operatorname{True}(Q)\;}
> \]
> với \(\operatorname{True}(Q) \iff \exists P\in\mathcal{P},\ \operatorname{Reach}_A(s,t,P)\).

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\operatorname{Sound}(I)\), \(\operatorname{True}(Q)\) |
| **Miền giá trị** | \(\{\top,\bot\}\) |
| **Điều kiện áp dụng** | \(I\) trả về \(\{\mathsf{TRUE},\mathsf{FALSE},\mathsf{UNKNOWN}\}\) |

**Tương đương khác — dạng "không có đường đi thỏa":**
\[
\operatorname{Sound}(I) \;\iff\; \forall\, (s,t,\mathcal{P}),\ \Bigl[\ I(s,t,\mathcal{P})=\mathsf{FALSE} \ \Longrightarrow\ \nexists\,P\in\mathcal{P},\ \exists\,\pi: s\rightsquigarrow t \text{ thỏa } P\ \Bigr].
\]

**Điểm cần nói rõ — soundness là tương đối.**
`Sound(I)` là thuộc tính của **cặp (chỉ mục, đồ thị đã quan sát)**. Nó **không** nói gì về hệ thống
thật. Nếu một cạnh phụ thuộc thật bị bỏ sót khi ghi, hoặc một cạnh bị gán sai nhãn, thì `FALSE`
vẫn **đúng** với đồ thị đã quan sát nhưng **sai** với hệ thống thật.

> **Cơ sở thực nghiệm:** TTP (Byrd 2026) đo được recall chéo phiên giảm từ **100 % → 3 %** khi phụ
> thuộc đi qua ranh giới phiên mà không được đọc lại. **VERIFIED FACT** (đo được, CC-BY-4.0).

> **Phân biệt bắt buộc — soundness ≠ completeness.**
> - **Soundness**: không có **âm tính giả** (no false negatives). Mọi kết luận `FALSE` phải đúng.
> - **Completeness**: chỉ mục trả lời **chính xác** mọi truy vấn. Chỉ mục sound-partial **không** đầy đủ.
>
> **Cảnh báo va chạm thuật ngữ:** RLC (ICDE 2023) dùng *"sound and complete"* theo nghĩa
> **biconditional**. Một reviewer chỉ đọc abstract có thể nghĩ "sound-negative đã có sẵn". **Sai.**
> Tính đầy đủ là **chiều đối diện** của tính một phần. Xem bảng định vị ở `03_` §2.3.

**Ví dụ.** Chỉ mục trả `FALSE` cho \(Q=(s,t,\{\{\texttt{pii}\}\})\) trong khi có đường đi
\(\Lambda=\{\texttt{public},\texttt{pii}\}\) → đây là **âm tính giả** → `Sound(I)` **sai**.

---

## 6. Đẳng ẩu nền tảng

### D52-11 — Đẳng ẫu \(\mathcal{F}[v]\) ↔ \(\operatorname{amin}(\mathcal{F}[v])\)

> **Mệnh đề (EQ52-1).** Với mọi tập hữu hạn \(\mathcal{F}\subseteq 2^{\mathcal{L}}\) và mọi
> \(S\subseteq\mathcal{L}\):
> \[
> \exists\,p\in\mathcal{F},\ p\sqsubseteq S
> \;\Longleftrightarrow\;
> \exists\,x\in\operatorname{amin}(\mathcal{F}),\ x\sqsubseteq S .
> \]

**Phạm vi giả thiết — chính xác:**

| # | Điều kiện | Bắt buộc? |
|---|---|---|
| **G1** | \(\mathcal{L}\) hữu hạn, \(\sigma=|\mathcal{L}|\) | **Có** — cần để `amin` là antichain hữu hạn |
| **G2** | \(\mathcal{F}\) hữu hạn | **Có** — `amin` cần tập hữu hạn |
| **G3** | \(S\subseteq\mathcal{L}\) bất kỳ | **Có** |
| **G4** | \(\mathcal{F}\) **không** chứa `\emptyset` | **Không** — EQ52-1 vẫn đúng khi có `\emptyset` |

> **G4 là điểm then chốt, cần nói rõ.** Đẳng ẫu EQ52-1 **không** cần giả thiết "đường đi không
> rỗng" — nó là mệnh đề **thuần toán** về poset. Điều kiện "không rỗng" (TA-2) là cần cho
> **âm tính sound** (D52-12), **không** phải cho EQ52-1. Đây là phân biệt mà Phase 51 chưa nêu rõ.

**Lập luận dự kiến (ghi lại để tác giả dùng — Phase 52 KHÔNG đánh dấu trạng thái chứng minh):**

- \((\Rightarrow)\) Giả sử \(\exists\,p\in\mathcal{F}\) với \(p\sqsubseteq S\). Vì \(\mathcal{F}\) hữu hạn,
  tồn tại phần tử **tối thiểu** \(x\) của \(\mathcal{F}\) với \(x\sqsubseteq p\). (Nếu không, dãy
  \(p \supsetneq p_1 \supsetneq p_2 \supsetneq \dots\) trong \(\mathcal{F}\) sẽ vô hạn — mâu thuẫn hữu hạn.)
  Do đó \(x\in\operatorname{amin}(\mathcal{F})\) và \(x\sqsubseteq p\sqsubseteq S\).
- \((\Leftarrow)\) Giả sử \(\exists\,x\in\operatorname{amin}(\mathcal{F})\) với \(x\sqsubseteq S\). Vì
  \(\operatorname{amin}(\mathcal{F})\subseteq\mathcal{F}\), ta có \(x\in\mathcal{F}\), tức
  \(x=\Lambda(\pi)\) cho một đường đi \(\pi\) nào đó, và \(\Lambda(\pi)=x\sqsubseteq S\).

> **Trạng thái:** `TESTED` — 0 vi phạm trên **40 856** cặp \((F[v],S)\) (`phase52_verify.py` EQ52-1).
> Chứng minh ở trên là **lập luận** của tác giả, **chưa** được kiểm tra thủ bản.

**Hệ quả — vì sao MỘT biến tối thiểu đủ cho CẢ HAI chiều.** Từ EQ52-1, suy ra trực tiếp:

\[
\operatorname{Reach}_A(s,t,S) \;\Longleftrightarrow\; \mathsf{Check}(s,S) \;\Longleftrightarrow\; \exists\,x\in S[s],\ x\sqsubseteq S .
\]

> **Ghi chú quan trọng:** EQ52-1 là **mệnh đề định nghĩa** trên poset, **không phải** kết quả nghiên cứu.
> Vì vậy **không được** tuyên bố là đóng góp mới (`06_` N-17).

---

### D52-12 — Hệ quả âm tính sound

> **Mệnh đề (EQ52-3).** Với mọi \(v\in V_t\) và mọi \(S\subseteq\mathcal{L}\):
> \[
> \neg\operatorname{Reach}_A(v,t,S) \;\Longrightarrow\; \nexists\,x\in S[v]\ \text{với}\ x\sqsubseteq S .
> \]
> Tức: phép kiểm tra bằng tóm tắt **không bao giờ** báo "không có đường đi thỏa" một cách sai.

**Phạm vi giả thiết:** AG-1, AG-2; TA-1, TA-2; và \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) với
\(\mathcal{F}[v]\) gồm tật nhãn của các đường đi **không rỗng** từ \(v\) **tại thời điểm \(\tau(v)\)**.

> **Trạng thái:** `TESTED` — âm tính **0 / 14 251** sai; dương tính **0 / 30 861** sai
> (`phase52_verify.py` EQ52-3a/3b).

> **Cảnh báo về phạm vi:** EQ52-3 nói về đồ thị **tại thời điểm tính tóm tắt**. Ở thời điểm muộn hơn,
> đường đi **mới** có thể xuất hiện → kết luận có thể sai → đó là lý do cần `FRESH`. Xem D52-14.

---

## 7. Ngữ nghĩa độc lập chính sách

### D52-13 — Policy-independent semantics

> **Định nghĩa.** Ngữ nghĩa của đề tài là **độc lập chính sách** (policy-independent) nếu định nghĩa
> của `Reach_A`, \(\mathcal{F}[v]\), và \(S[v]\) **không** tham chiếu tới tập nhãn được phép \(P\)
> hay họ chính sách \(\mathcal{P}\) của truy vấn.

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | Tính chất `P10` (tách độc lập chính sách) |
| **Miền** | Đặc tả của chỉ mục |
| **Điều kiện áp dụng** | D52-3, D52-6, D52-8 |

**Cơ sở cấu trúc.** Theo định nghĩa:
\[
\mathcal{F}[v] \text{ phụ thuộc } (V_t, E_t, \lambda_t) \text{ — KHÔNG phụ thuộc } \mathcal{P};
\qquad
S[v] = \operatorname{amin}(\mathcal{F}[v]) \text{ — cũng không phụ thuộc } \mathcal{P}.
\]

**Hệ quả thực hành — câu trả lời cho "policy drift":** khi chính sách thay đổi, **không cần** xây lại
chỉ mục. Chỉ cần đánh giá lại vị từ `FRESH` vì `FRESH` là hàm của chính sách.

> **Trạng thái:** `TESTED` — kết quả truy vấn suy ra được **từ \(S[v]\) một mình** với mọi tập nhãn
> được phép \(S\) và mọi họ chính sách \(\mathcal{P}\), 0 / 2 721 họ giả thiết sai
> (`phase52_verify.py` PO52-P10).

> **Đây là ưu thế cấu trúc của Mô hình A.** Với **Model B**, tóm tắt phải lưu tập nhãn **đã qua**
> (không phải tập nhãn đường đi) → tóm tắt **phụ thuộc \(P\)** → mất tính chất này.
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.2 lý do 2.

> **Điều kiện cảnh báo (R-N-08 / F-02):** tính chất này **bị phá** nếu tóm tắt bị "gộp lớp theo
> chính sách" — tức nếu thuật toán cập nhật dùng \(\mathcal{P}\) để quyết định cái gì được lưu.
> Khi đó chỉ mục **không** sound và **không** phục vụ được phép dương tính.

---

## 8. `FRESH`, chứng nhận âm tính, chứng nhận âm

### D52-14 — Vị từ `FRESH`

> **Định nghĩa.** Với truy vấn \(Q=(s,t,\mathcal{P})\), thời điểm hiện tại \(t\), và log chèn
> \(\log=(v_1,\dots,v_n)\), một vị từ \(\mathrm{FRESH}(s,\mathcal{P},t,\log)\) là **sound** nếu
> \[
> \boxed{\;\mathrm{FRESH}(s,\mathcal{P},t,\log) \;\Longrightarrow\;
> \nexists\, \pi: s\rightsquigarrow t \text{ trong } G_t \setminus G_{\tau(s)}
> \text{ với } \Lambda(\pi)\sqsubseteq P \text{ cho } P\in\mathcal{P}\;}
> \]

Tức: **không có** đường đi **mới** (sinh ra sau \(\tau(s)\)) nào thỏa chính sách.

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(\mathrm{FRESH}(s,\mathcal{P},t,\log)\) |
| **Miền giá trị** | \(\{\top,\bot\}\) |
| **Điều kiện áp dụng** | AG-3 (U1); đường đi không rỗng |
| **Chiều** | **Chiều âm** của Mô hình A: \(\Lambda(\pi)\sqsubseteq P\) — khớp với biến tóm tắt tối thiểu |

**Ba yêu cầu của `FRESH` (P5):**

| # | Yêu cầu | Nội dung |
|---|---|---|
| **1** | **Sound** | Điều kiện trong hộp ở trên |
| **2** | **Checkable** | Tính được trong \(O(\lvert\mathrm{tail}(s,t)\rvert\cdot\mathrm{polylog}\,n)\) hoặc \(O(1)\) với cấu trúc phụ trợ |
| **3** | **Policy-relative** | Là hàm của \((s,\mathcal{P},\log)\), **không chỉ** của đồ thị |

**Vì sao cần `FRESH`.** Tóm tắt \(S[s]\) được tính **một lần** tại \(\tau(s)\) và không đổi sau đó.
Đường đi **mới** sinh ra sau đó không được phản ánh trong \(S[s]\). Vì vậy một kết luận `FALSE` dựa
trên \(S[s]\) có thể **sai** ở thời điểm \(t > \tau(s)\).

> **Đây không phải lỗi — đây là đặc điểm thiết kế.** Đề tài chấp nhận "chỉ mục một phần": nó chứng
> nhận âm tính **khi điều kiện freshness được xác nhận**. Xem `04_` §1.4.

> **Trạng thái:** `UNVERIFIED` — P5 **chưa có** chứng minh. Đây là bổ đề **rủi ro cao nhất** trong
> toàn bộ khung (`07_` §2). Các bổ đề P6 ("đường đi mới chỉ qua đuôi") và P7 ("kiểm tra đuôi đủ")
> **chưa tồn tại** — tác giả phải phát biện.

**Ví dụ (minh hoạ cơ chế (a) — đuôi epoch).**
\[
\mathrm{tail}(s,t) = (v_i : \tau(s) < \tau(v_i)\le t).
\]
`FRESH` kiểm tra rằng **không** có đường đi thỏa nào đi qua ít nhất một đỉnh trong đuôi.

---

### D52-15 — Chứng nhận âm tính (negative certificate)

> **Định nghĩa.** Một **đối tượng chứng nhận âm** \(c\) là một cấu trúc dữ liệu mà, từ \(c\) và đồ thị
> quan sát \(G_t\), **có thể kiểm chứng** rằng không tồn tại đường đi \(s\rightsquigarrow t\) thỏa
> \(\mathcal{P}\).

> **Định nghĩa — Quan hát chứng nhận.**
> \[
> \operatorname{Cert}(c, G_t, s, t, \mathcal{P}) \;\in\; \{\mathsf{ok},\ \mathsf{fail}\}.
> \]

| Mục | Nội dung |
|---|---|
| **Ký hiệu** | \(c\); \(\operatorname{Cert}(c,G_t,s,t,\mathcal{P})\) |
| **Miền giá trị** | \(c\): tùy cấu trúc; \(\operatorname{Cert}\): \(\{\mathsf{ok},\mathsf{fail}\}\) |
| **Điều kiện áp dụng** | Chứng nhận phải dựa trên **biến tóm tắt tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\), **không** phải tóm tắt tối đa |

**Sự khác biệt giữa chứng nhận âm và kết luận âm.**

| | Kết luận âm | Chứng nhận âm |
|---|---|---|
| **Bản chất** | Giá trị `FALSE` mà chỉ mục trả về | **Artefact** có thể kiểm chứng độc lập |
| **Phạm vi** | Thuộc tính của chỉ mục | Thuộc tính của **cặp (chỉ mục, đồ thị quan sát)** |
| **Bắt buộc cho T1?** | **Không** — soundness là về **kết luận**, không về artefact | **Không** — đối tượng chứng nhận là **stretch** (SC-4) |

> **Ghi chú:** `07_` Q-4 đã chốt: T1 **không** yêu cầu đối tượng chứng nhận.

---

### D52-16 — Quan hệ giữa chứng nhận âm và âm tính sound

> **Mệnh đề.** Nếu \(\operatorname{Cert}(c,G_t,s,t,\mathcal{P})=\mathsf{ok}\) thì
> \[
> \nexists\,\pi: s\rightsquigarrow t \text{ thỏa } \mathcal{P}.
> \]

**Vì sao điều này cần được nêu:** một chứng nhận âm **có thể** được kiểm chứng mà vẫn sai — nếu nó
dựa trên cơ sở **không đúng**. Đây là điểm phân biệt giữa "chứng nhận có thể kiểm chứng" và
"chứng nhận đúng".

> **Trạng thái:** `UNVERIFIED` — cần định nghĩa cụ thể `c` và chứng minh.

---

## 9. Trường hợp biên — bảng chuẩn

Bảng này **chuẩn hoá** lại toàn bộ trường hợp biên đã rải rác ở `07_` §3.5 và §4.6.

| Mã | Trường hợp | Kết quả chuẩn | Kiểm chứng |
|---|---|---|---|
| **E-1** | \(s = t\) | Không có đường đi không rỗng hợp lệ (DAG) → trả `FALSE` | `phase52_verify.py` E-1: **0/3 000** vi phạm |
| **E-2** | \(\mathcal{P}=\{\emptyset\}\) | Không đường đi không rỗng nào thỏa (\(\Lambda\neq\emptyset\)) → `FALSE` cho mọi cặp | Suy ra từ E-11 |
| **E-3** | \(\mathcal{P}=\emptyset\) | Không đường đi nào thỏa → `FALSE` cho mọi cập | Hiển nhiên |
| **E-4** | Đỉnh không có cha | \(\mathcal{F}[v]=\emptyset\) → \(S[v]=\emptyset\) → `FALSE` cho mọi truy vấn từ \(v\) | Suy ra từ E-12 |
| **E-5** | Đuôi rỗng (\(\mathrm{tail}(s,t)=\emptyset\)) | `FRESH` trả TRUE ngay | Suy ra từ D52-14 |
| **E-6** | Đường đi dài nhất qua đuôi | Trường hợp xấu nhất của chi phí `FRESH` | — |
| **E-7** | Nhãn lặp lại trên một đường đi | \(\Lambda\) là **tập** → không đếm lần | Theo D52-1 |
| **E-8** | \(\sigma = 1\) | Không gian đơn điệu nhỏ nhất; \(\binom{1}{0}=1\) → \(|S[v]|\le1\) | Theo P9 |
| **E-9** | \(S=\emptyset\) (tập nhãn được phép rỗng) | Không đường đi không rỗng nào thỏa → `FALSE`. Kiểm tra âm tính: \(\nexists x\in S[v], x\sqsubseteq\emptyset\) → đúng, vì mọi \(x\in S[v]\) **không rỗng** | `phase52_verify.py` E-9: **0/2 715** vi phạm |
| **E-10** | Đường đi rỗng từ \(s\) tới \(s\) | \(\Lambda=\emptyset\sqsubseteq P\) cho **mọi** \(P\) → thỏa mọi chính sách. **Đây là lý do quy ước D52-2 là bắt buộc** | `phase52_verify.py` EQ52-2a/2b |
| **E-11** | Antichain tối thiểu không chứa \(\emptyset\) | Với quy ước D52-2, mọi phần tử của \(S[v]\) **không rỗng** → điều kiện cần để E-9 trả `FALSE` **đúng** | `phase52_verify.py`: **0/22 077** vi phạm |
| **E-12** | \(S[v]=\emptyset\) (đỉnh không có đường đi ra) | \(\mathsf{Check}(v,S)=\bot\) cho mọi \(S\) → âm tính sound **đúng** (vì thật sự không có đường đi nào) | `phase52_verify.py` E-12: **0/6 256** vi phạm |
| **E-13** | \(\sigma\) lớn | \(\kappa\) tiến triển theo \(\binom{\sigma}{\lfloor\sigma/2\rfloor}\) — **chi phí theo cấp số mũ**; hạn chế thực tế lớn nhất | Theo P9 |
| **E-14** | \(w(G_t)=1\) (chuỗi) | Tóm tắt nhỏ; \(\mathrm{CR}^{+}\) có thể rất cao | — |
| **E-15** | Chèn đỉnh có nhiều cha | Chi phí cập nhật bằng tổng chi phí cha | — |
| **E-16** | Chèn theo thứ tự tôpô | Trường hợp **thuận lợi**; phải báo cáo riêng | — |
| **E-17** | Chèn theo thứ tự đối nghịch | Trường hợp **xấu nhất**; khung cũ §18 yêu cầu báo cáo | — |
| **E-18** | \(B\to\infty\) | \(\mathrm{CR}^{+}\to 1\) (chỉ mục đầy đủ là giới hạn) | — |
| **E-19** | Chính sách đổi giữa các truy vấn | Bộ nhớ **không** tăng — đây là điều cần chứng minh của P10 | `phase52_verify.py` PO52-P10 |

> **Ghi chú về mã số:** `07_` dùng mã E-9..E-12 cho **hai** nhóm khác nhau (trường hợp biên của T1 và
> trường hợp biên của T2). Phase 52 **đánh số lại** để tránh trùng: E-13 trở đi là nhóm của T2/T3/T4.

---

## 10. Bảng tổng hợp — mười định nghĩa chính

| Mã | Tên | Ký hiệu | Miền | Trạng thái | Phụ thuộc | Quyết định tác giả liên quan |
|---|---|---|---|---|---|---|
| **D52-1** | Tập nhãn của đường đi | \(\Lambda(\pi)\) | \(2^{\mathcal{L}}\) | **KHÓA** | — | — |
| **D52-2** | Đường đi không rỗng | \(|\pi|\ge1\) | Tập đường đi | **KHÓA** | — | Q8 |
| **D52-3** | Tập tóm tắt đường đi | \(\mathcal{F}[v]\) | \(2^{\mathcal{L}}\) | **KHÓA** | D52-1, D52-2 | — |
| **D52-4** | Antichain | \(A\) | \(2^{\mathcal{L}}\) | **KHÓA** | AG-2 | — |
| **D52-5** | Phép `amin` | \(\operatorname{amin}(\mathcal{F})\) | \(\subseteq 2^{\mathcal{L}}\) | **KHÓA** | D52-4 | — |
| **D52-6** | **Biến tóm tắt duy nhất** | \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) | \(\subseteq 2^{\mathcal{L}}\) | **KHÓA** | D52-3, D52-5 | Q1 |
| **D52-7** | Mô hình A — thỏa | \(\pi\models P \iff \Lambda(\pi)\sqsubseteq P\) | \(\{\top,\bot\}\) | **KHÓA** | D52-1 | — |
| **D52-8** | Truy vấn / `Reach_A` / dương / âm | \(Q\), \(\operatorname{Reach}_A\) | — | **KHÓA** | D52-7 | — |
| **D52-9** | Phép kiểm tra bằng tóm tắt | \(\mathsf{Check}(v,P)\) | \(\{\top,\bot\}\) | **KHÓA** | D52-6 | Q1 |
| **D52-10** | **Soundness** | \(\operatorname{Sound}(I)\) | \(\{\top,\bot\}\) | **KHÓA** | D52-8 | — |
| **D52-11** | Đẳng ẫu \(\mathcal{F}\leftrightarrow\operatorname{amin}\) | EQ52-1 | — | `TESTED` | D52-5 | — |
| **D52-12** | Hệ quả âm tính sound | EQ52-3 | — | `TESTED` | D52-11 | — |
| **D52-13** | Ngữ nghĩa độc lập chính sách | P10 | — | `TESTED` | D52-3, D52-6 | — |
| **D52-14** | Vị từ `FRESH` | \(\mathrm{FRESH}(s,\mathcal{P},t,\log)\) | \(\{\top,\bot\}\) | **KHÓA (định nghĩa)** | AG-3 | Q5 |
| **D52-15** | Chứng nhận âm tính | \(c\), \(\operatorname{Cert}\) | — | **KHÓA (định nghĩa)** | D52-6 | — |
| **D52-16** | Quan hệ chứng nhận ↔ âm tính sound | — | — | `UNVERIFIED` | D52-15 | — |

---

## 11. Những gì tài liệu này **không** làm

- **Không** viết bước chứng minh hoàn chỉnh cho T1–T4 hay P1–P17 — đó là việc của tác giả.
- **Không** đánh dấu bất kỳ mệnh đề nào là `PROVEN`.
- **Không** tạo số liệu thực nghiệm mới ngoài script `phase52_verify.py`.
- **Không** thay đổi Model A, không khôi phục Model B.
- **Không** giải quyết Q1–Q8 — xem `PHASE52_AUTHOR_DECISION_REGISTER.md`.

---

## 12. Nguồn tham khảo

**Nguồn nội bộ:**
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/SEMANTIC_CONSISTENCY_AUDIT.md` — §1–§6, §9
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` — §1.1–§1.5, §2.1–§2.3, §3
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/07_KHUNG_DINH_LY_VA_BO_DE.md` — §1.1–§1.3, §2, §3, §6
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/05_GIA_THUYET_KHOA_HOC.md` — H1-a, H1-b, H1-c
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/04_CAU_HOI_NGHIEN_CUU.md` — §1.4
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/PHASE52_AUTHOR_DECISION_REGISTER.md`

**Công cụ kiểm chứng:**
- `AI_SECURITY_RESEARCH_2027/_tools/audit/phase52_verify.py` — 23 phát biểu, 23/23 PASS
- `AI_SECURITY_RESEARCH_2027/_tools/audit/phase52_verify_output.txt` — bản ghi kết quả
- `AI_SECURITY_RESEARCH_2027/_tools/audit/phase51_verify_v2.py` — số liệu Phase 51

---

**Tài liệu kết thúc.**
