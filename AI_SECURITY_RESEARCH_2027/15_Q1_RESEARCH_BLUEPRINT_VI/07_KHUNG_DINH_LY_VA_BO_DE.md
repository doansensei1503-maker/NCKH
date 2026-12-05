# KHUNG ĐỊNH LÝ VÀ BỘ ĐỀ — Phase 37

> **Ngày:** 05/12/2026
> **Ngôn ngữ:** tiếng Việt. Thuật ngữ kỹ thuật, tên bài báo, DOI, công thức, tên bổ đề giữ nguyên tiếng Anh.
>
> ## ⚠ CẢNH BÁO VỀ TRẠNG THÁI
>
> **Không định lý nào trong tài liệu này đã được chứng minh.** Tất cả đều ở trạng thái
> **PROPOSED**. Không có bước chứng minh nào được viết ở đây — đó là công việc của tác giả.
>
> Mục đích của tài liệu này là **giảm rủi ro chứng minh**: nêu trước giả định, định nghĩa cần
> chuẩn hoá, bổ đề cần có, kiến thức toán học liên quan, trường hợp biên, dạng phản ví dụ cần tìm,
> và **những nghiên cứu trước có thể đã chứng minh kết quả tương đương**.

---

## 0. Tại sao tài liệu này tồn tại

Sai lầm phổ biến nhất trong một bài lý thuyết về chỉ mục là: chứng minh một điều **đã có**, rồi
tưởng là mới. Nguyên nhân là thiếu bước **đối chiếu với tài liệu trước** ở giai đoạn phát biểu.

Vì vậy mỗi định lý ở đây có **mục "Nghiên cứu trước có thể đã chứng minh"** — và tác giả phải điền
vào nó **trước khi** viết chứng minh.

---

## 1. Chuẩn bị: định nghĩa và ký hiệu

### 1.1. Định nghĩa cần chuẩn hoá

| Mã | Định nghĩa | Nội dung | Vì sao cần |
|---|---|---|---|
| **D-1** | **Tập nhãn của đường đi** | Với đường đi \(\pi = (v_0, e_1, v_1, \dots, e_m, v_m)\), \(\Lambda(\pi) = \{\lambda(e_i) : 1 \le i \le m\}\) | Dùng **tập**, không dùng chuỗi — đây là điểm phân biệt với RLC |
| **D-2** | **Chính sách** | \(\mathcal{P} \subseteq 2^{\mathcal{L}}\), mỗi \(P\in\mathcal{P}\) là một tập nhãn **được phép** | Ràng buộc tập nhãn |
| **D-3** | **Thỏa chính sách** | \(\operatorname{sat}_{\mathcal{P}}(\pi) \iff \exists P\in\mathcal{P},\; \Lambda(\pi) \subseteq P\) | **Mô hình A** — đường đi thỏa nếu **mọi** nhãn của nó thuộc tập nhãn được phép |
| **D-4** | **Tóm tắt (biến duy nhất)** | \(S[v] = \operatorname{amin}\bigl(\mathcal{F}[v]\bigr)\), trong đó \(\mathcal{F}[v]=\{\Lambda(\pi) : \pi \text{ đường đi không rỗng từ } v\}\) | **Định nghĩa quan trọng nhất** — phục vụ **cả hai** chiều: dương tính *và* âm tính sound |
| **D-4′** | **Tóm tắt upward-closed** *(phương án thay thế)* | \(S^{\uparrow}[v] = \{C\subseteq\mathcal{L} : \exists\,A\in\mathcal{F}[v],\, A\subseteq C\}\) | Cũng phục vụ **cả hai** chiều với tra cứu \(O(1)\), nhưng \(\lvert S^{\uparrow}[v]\rvert\le 2^\sigma\) — **không rút gọn** |
| **D-5** | **Antichain** | Tập \(A \subseteq 2^{\mathcal{L}}\) không có hai phần tử chứa nhau. **Chiều dùng cho Model A: tối thiểu.** \(\operatorname{amin}\) giữ phần tử **tối thiểu**; \(\operatorname{amax}\) giữ phần tử **tối đa** | Biểu diễn rút gọn của D-4. **Xem hộp cảnh báo bên dưới — chiều tối đa KHÔNG dùng được cho phép dương tính** |
| **D-6** | **Join trên antichain** | \(A \sqcup B = \operatorname{amin}\{a \cup b : a\in A, b\in B\}\) (chiều **tối thiểu**) | Phép toán cập nhật — giữ **âm tính sound**, **không** giữ bảo hàm theo \(\subseteq\) |
| **D-7** | **Epoch** | \(\tau(v) =\) thời điểm \(v\) được chèn; \(t\) là thời điểm hiện tại | Cơ sở của điều kiện freshness |
| **D-8** | **Log chèn** | \(\log = (v_1,\dots,v_n)\) theo thứ tự chèn | Đầu vào của `FRESH` |
| **D-9** | **Đuôi epoch** | \(\mathrm{tail}(v, t) = (v_{i} : \tau(v) < \tau(v_i) \le t)\) — các đỉnh chèn sau \(v\) | Cơ chế (a) |
| **D-10** | **Chứng nhận âm** | Một đối tượng \(c\) mà từ \(c\) và đồ thị quan sát có thể **kiểm chứng** rằng không có đường đi thỏa | Tùy chọn — xem §6. Phải dựa trên **tóm tắt D-4** (chiều tối thiểu), không phải tóm tắt tối đa |
| **D-11** | **Quan hát chứng nhận** | \(\operatorname{Cert}(c, G_t, s, t, \mathcal{P}) \in \{\mathsf{ok}, \mathsf{fail}\}\) | Kiểm tra chứng nhận |
| **D-12** | **Ngân sách bộ nhớ** | \(B\) tính bằng bit; \(\operatorname{mem}(I)\) gồm mọi thành phần §3.2 của `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` | Bảo đảm tính đúng đắn của ngân sách |

> **⚠ Đính chính Phase 51 — D-3.**
> Bản nháp trước đây ghi D-3 là \(\operatorname{sat}_{\mathcal{P}}(\pi)\iff\exists P\in\mathcal{P},\; P\subseteq\Lambda(\pi)\)
> và ghi chú "Mô hình A". **Sai.** Công thức đó là **Mô hình B** — đường đi phải **chứa đủ**
> tập nhãn bắt buộc. Hai mô hình không tương đương (kiểm chứng: **12 397/20 000** mẫu trả lời
> khác nhau). Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §1–§2.

> **⚠ Đính chính Phase 51 — D-4: MỘT biến tóm tắt, phục vụ CẢ HAI chiều.**
> Bản nháp trước đây có **một** định nghĩa duy nhất: \(S[v]\) thỏa \(\Lambda(\pi)\subseteq S[v]\)
> cho mọi đường đi \(\pi\) từ \(v\) — tức một tóm tắt **siêu xấp xỉ**. Định nghĩa đó **chỉ** phục vụ
> kiểm tra **dương tính**. Nó **không** suy ra được **âm tính sound**, vì âm tính sound đòi hỏi
> suy ra *không có* đường đi thỏa — chiều **ngược** với chiều bảo hàm.
>
> Bản nháp sau lần sửa đầu tiên của Phase 51 đã tách thành **hai** biến \(S^{+}\) (tối đa) và
> \(S^{-}\) (tối thiểu). **Kiểm chứng lại (Phase 51, vòng 2) cho thấy cách tách đó là thừa**:
> một **biến tối thiểu duy nhất** đã đúng ở **cả hai** chiều.
>
> **Kiểm chứng máy** (oracle đầy đủ trên DAG ngẫu nhiên, đường đi không rỗng, 6 000 mẫu;
> script `_tools/audit/phase51_verify_v2.py`):
>
> | Biến tóm tắt | Phép kiểm tra | Chiều **dương** | Chiều **âm** |
> |---|---|---|---|
> | **tối đa** (`amax`) | bao hàm ngược | **sai 53,02 %** | đúng **100 %** |
> | **tối đa** (`amax`) | thành viên | sai **67,41 %** | đúng 100 % |
> | **tối thiểu** (`amin`) | **bao hàm ngược** | **đúng 100 %** | **đúng 100 %** |
> | **tối thiểu** (`amin`) | thành viên | sai 49,77 % | đúng 100 % |
> | **upward-closed** | thành viên | **đúng 100 %** | **đúng 100 %** |
>
> **Kết luận (đảo ngược kết luận vòng 1):** Model A **không** cần hai biến tóm tắt.
> Một **antichain tối thiểu** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) với phép kiểm tra
> **bao hàm ngược** \(\exists\,x\in S[v],\ x\subseteq S\) là **chính xác** cho cả dương tính lẫn
> âm tính sound. Tóm tắt **tối đa** **không** suy ra được phép dương tính.
>
> **Lý do toán học của đẳng ẩu này** (ghi lại để tác giả dùng khi viết chứng minh):
> nếu \(\exists\,p\in\mathcal{F}[v]\) với \(p\subseteq S\), thì \(p\) chứa một phần tử **tối thiểu**
> \(x\) của \(\mathcal{F}[v]\) với \(x\subseteq p\subseteq S\), và \(x\in\operatorname{amin}(\mathcal{F}[v])\).
> Ngược lại, \(x\in\operatorname{amin}(\mathcal{F}[v])\) thì \(x\in\mathcal{F}[v]\).
> Vậy hai vế **đẳng ẩu**.
>
> Hệ quả: **T1 có một đường chứng minh khả thi** — nhưng **chưa** có chứng minh.
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 và §4.

> **⚠ Đính chính Phase 51 — quy ước về đường đi rỗng.**
> Đường đi rỗng có \(\Lambda(\pi)=\emptyset\), và \(\emptyset\subseteq S\) cho **mọi** \(S\). Vậy nếu
> tính đường đi rỗng, **không tồn tại** truy vấn âm nào trên bất kỳ đồ thị nào — âm tính sound
> trở nên **vô nghĩa**. Kiểm chứng máy xác nhận: ở chế độ "bao gồm đường đi rỗng", số trường hợp
> âm là **0/6 000**.
>
> Vì vậy, **từ Phase 51 vòng 2**, \(\mathcal{F}[v]\) chỉ gồm tập nhãn của các đường đi **có ít nhất
> một cạnh** (tức \(s\neq t\), hoặc quy ước tương đương). Tác giả phải **chốt** quy ước này
> trong bài báo — xem E-1, E-9, E-10 và `SEMANTIC_CONSISTENCY_AUDIT.md` §9 (Q8).

> **⚠ Đính chính Phase 51 — D-6: một phép join, chiều tối thiểu.**
> Phép join theo chiều **tối đa** giữ bảo hàm (0/20 000 vi phạm) — nhưng **không** dùng được
> cho phép dương tính nên **không** dùng làm phép cập nhật của chỉ mục. Phép join theo chiều
> **tối thiểu** **không** giữ bảo hàm theo \(\subseteq\) — **nhưng** giữ **âm tính sound**,
> vì phần tử bị loại bỏ luôn là tập nhãn **tối thiểu** của tập hợp bị hợp, nên nó \(\subseteq\)
> tập nhãn lớn hơn. Vì vậy D-6 giữ **một** phép join, theo chiều tối thiểu.

### 1.2. Ký hiệu chuẩn

\[
G_t=(V_t,E_t,\lambda_t),\quad \mathcal{L},\quad \sigma=|\mathcal{L}|,\quad
\mathcal{P}\subseteq 2^{\mathcal{L}},\quad Q=(s,t,\mathcal{P})
\]

Dùng `\sqsubseteq` cho quan hệ chứa tập, `\sqsubset` cho chứa nghiêm.

### 1.3. Định nghĩa đường đi

Một **đường đi** từ \(s\) đến \(t\) là một chuỗi đỉnh \((v_0=s, v_1,\dots,v_m=t)\) với
\((v_{i-1}, v_i) \in E_t\). Vì \(G_t\) là DAG, mọi đường đi là **đơn giản** — điều này loại bỏ toàn
bộ nhánh NP-completeness của mô hình B (xem `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §8.2).

---

## 2. Bộ bổ đề — nền tảng cho mọi định lý

> **Yêu cầu (từ `ALGORITHM_REVIEW.md` §2.1):** các bổ đề P1–P5 phải **đứng trước** bất kỳ phát
> biểu định lý nào. Tài liệu này giữ nguyên yêu cầu đó.

### Bổ đề P1 — Đơn điệu của phép góp

> **P1 (Monotonicity of `contribute`).** Cho \(\sigma\) hữu hạn và họ chính sách \(\mathscr{P}\), nếu
> \(\mathcal{P}\) đóng dưới phép hợp thì hàm
> \[
> \operatorname{contribute}(S, \ell) \;=\; \operatorname{amin}\{s \cup \{\ell\} : s \in S\}
> \]
> là đơn điệu theo thứ tự chứa tập: \(S \sqsubseteq S' \Rightarrow \operatorname{contribute}(S,\ell)\sqsubseteq \operatorname{contribute}(S',\ell)\).

**Trạng thái:** **PROPOSED** — chứng minh bằng quy nạp trên cấu trúc phân rã của antichain.

> **Đính chính Phase 51 (vòng 1).** Bổ đề trước đây là **một** định lý P1 cho "phép góp" trên một
> tóm tắt duy nhất. Vì D-4 lúc đó được tách thành hai biến, P1 tạm thời tách thành P1⁺/P1⁻.
>
> **Đính chính Phase 51 (vòng 2) — bỏ phân tách.** Vì D-4 cuối cùng chỉ còn **một** biến tóm tắt
> (chiều tối thiểu), P1 **quay lại một phát biểu duy nhất**, theo chiều tối thiểu — chiều mà
> chỉ mục thực sự dùng. Phép góp theo chiều tối đa **không còn** dùng ở đâu trong thuật toán.

**Kiến thức toán học liên quan:** phân rã của antichain (antichain decomposition), tính đơn điệu
của hàm đơn giản trên lattice.

**Phản ví dụ cần tìm:** nếu chính sách **không** đóng dưới hợp, có phải P1 vẫn đúng không? (Câu
trả lời dự kiến: P1 là thuộc tính của *cấu trúc* tóm tắt, không phụ thuộc chính sách — nhưng
điều này cần được chứng minh, không giả định.) Ngoài ra: có phải đơn điệu của \(\operatorname{contribute}\)
kéo theo đơn điệu của `project` không? (Đây là mối liên hệ **cần**, vì T1 dựa vào nó — xem P8.)

---

### Bổ đề P2 — Âm tính sound của phép join

> **P2 (Soundness of the join).** Với mọi antichain \(A,B\) trên \(2^{\mathcal{L}}\), đặt
> \[
> J = \operatorname{amin}\{a \cup b : a\in A, b\in B\}.
> \]
> Khi đó với **mọi** tập nhãn được phép \(S\):
> \[
> \bigl(\nexists\, x \in J \text{ với } x \subseteq S\bigr) \;\Longrightarrow\; \bigl(\nexists\, a\in A, b\in B \text{ với } a\cup b \subseteq S\bigr).
> \]
> Tương đương (theo chiều ngược lại, dùng tính đúng đắn của tóm tắt): với mọi \(S\),
> \[
> \bigl(\exists\, x \in J \text{ với } x \subseteq S\bigr) \;\Longleftrightarrow\; \bigl(\exists\, a\in A, b\in B \text{ với } a\cup b \subseteq S\bigr).
> \]

**Trạng thái:** **PROPOSED**.

> **Đính chính Phase 51 — đây là bổ đề quan trọng nhất trong toàn bộ khung.**
> Bổ đề P2 trước đây chỉ có **một** phát biểu, theo chiều **bảo hàm** (tối đa). Bổ đề đó **không**
> suy ra được âm tính sound — hướng của nó **ngược** với điều kiện cần cho T1.
> P2 là phát biểu **đúng chiều**: nó bảo đảm phép join trên chiều tối thiểu **không** tạo ra
> âm tính giả, **đồng thời** không làm mất đường đi thỏa (nên phép dương tính vẫn đúng).
>
> **Kiểm chứng máy (20 000 mẫu ngẫu nhiên; script `_tools/audit/phase51_verify_v2.py`):**
>
> | Phép kiểm tra | Kết quả |
> |---|---|
> | Join trên **tối đa** có bảo hàm tập nhãn cha? | **0 / 20 000** vi phạm → bảo hàm theo \(\subseteq\) **đúng** ở chiều tối đa |
> | Join trên **tối thiểu** có bảo hàm tập nhãn cha? | **vi phạm** → bảo hàm theo \(\subseteq\) **KHÔNG đúng** ở chiều tối thiểu |
> | Join trên **tối đa** có giữ **âm tính sound**? | **0 / 20 000** sai → âm tính sound **đúng** ở chiều tối đa |
>
> **Diễn giải vì sao P2 đúng:** phần tử bị loại bỏ khi chuẩn hoá theo chiều tối thiểu luôn là
> tập nhãn **tối thiểu** của tập hợp bị hợp — tức nó \(\subseteq\) tập nhãn lớn hơn. Với mục tiêu
> âm tính ("không có đường đi thỏa \(S\)"), việc loại bỏ tập nhãn nhỏ hơn **không** làm hỏng
> kết luận: nếu \(S\) chứa tập nhãn nhỏ hơn thì \(S\) cũng chứa tập nhãn lớn hơn.
>
> **Vì sao đây là điểm quyết định:** nếu P2 **sai**, thì cấu trúc tóm tắt không còn sound,
> và **T1 không thể chứng minh được** → nhánh D-C. Đây vẫn là điểm quyết định đầu tiên
> của đề tài, nhưng **điều kiện** đã thay đổi.

**Kiến thức toán học liên quan:** join (supremum) trên lattice của tập con; tính phân phối;
điểm cực đại theo bao hàm của tập hợp các tập con.

**Phản ví dụ cần tìm:** với cấu trúc tóm tắt khác (ví dụ: tóm tắt theo *đường đi* thay vì theo
*tập nhãn*), P2 có còn đúng không? Câu trả lời định hình cách cấu trúc tóm tắt phải được thiết kế.

---

### Bổ đề P3 — Join kết hợp và giao hoán

> **P3 (Associativity and commutativity).** Phép \(\sqcup\) trên antichain (chiều tối thiểu) là kết hợp và giao hoán.

**Trạng thái:** **PROPOSED**.

> **Đính chính Phase 51 (vòng 1).** P3 được tách theo chiều. Đáng chú ý: trên chiều tối thiểu, phép join
> **không** bảo hàm theo \(\subseteq\) (xem P2), nên tính kết hợp–giao hoán phải được chứng minh
> **riêng** cho chiều này — không được suy ra từ chiều tối đa.
>
> **Đính chính Phase 51 (vòng 2).** Vì chỉ còn một phép join (chiều tối thiểu), P3 quay lại
> **một** phát biểu. Việc chứng minh **riêng** cho chiều tối thiểu vẫn là **yêu cầu bắt buộc**.

**Ý nghĩa:** đảm bảo tóm tắt của một đỉnh **không phụ thuộc thứ tự xử lý các cha**. Đây là tính
chất **hiển nhiên mong muốn** nhưng khung cũ ghi rõ: *"the harness must test this: parent-order
permutation test"*. Vì vậy đây vừa là bổ đề toán học vừa là **phép kiểm thử bắt buộc**.

**Kiến thức toán học liên quan:** lattice join; tính kết hợp–giao hoán–đơn điệu (AC-monotone).

**Phản ví dụ cần tìm:** nếu thay antichain bằng một biểu diễn khác (ví dụ: danh sách không chuẩn
hoá), P3 có còn đúng không?

---

### Bổ đề P4 — Tương thích bất biến với mô hình U1

> **P4 (Bất biến theo U1, kèm âm tính sound).** Trong mô hình U1, tóm tắt \(S[v]\) của một đỉnh \(v\) được
> tính đúng một lần tại thời điểm \(\tau(v)\) và không đổi sau đó, và \(S[v]\) **bảo toàn tính
> âm tính sound**: với mọi tập nhãn được phép \(S\), nếu không có đường đi thỏa \(S\) từ \(v\) trong
> \(G_{\tau(v)}\) thì không tồn tại \(x\in S[v]\) với \(x\subseteq S\).
>
> **Hệ quả (định nghĩa trực tiếp của chỉ mục).** Vì \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) và
> \(\mathcal{F}[v]=\{\Lambda(\pi):\pi \text{ đường đi không rỗng từ }v\}\), đẳng ẩu ở §1.1 cho ta:
> \[
> \operatorname{Reach}_A(v,t,S) \;\Longleftrightarrow\; \exists\,x\in S[v],\ x\subseteq S.
> \]

**Trạng thái:** **PROPOSED** — chứng minh bằng quy nạp theo thứ tự tôpô.

> **Đính chính Phase 51 (vòng 1).** Bổ đề P4 trước đây chỉ nêu **chiều bảo hàm** (siêu xấp xỉ). Chiều đó
> **không** đủ cho âm tính sound. P4⁻ là phát biểu **đúng chiều** mà T1 cần, và nó phải được
> chứng minh **riêng** — không suy ra từ chiều bảo hàm.
>
> **Đính chính Phase 51 (vòng 2).** P4 quay lại **một** phát biểu, vì chỉ còn một biến tóm tắt.
> Phần "hệ quả" ở trên là phát biểu **mới** — nó là mối nối giữa định nghĩa tóm tắt và định nghĩa
> truy vấn, và **phải** được chứng minh cùng P4.

> **Cảnh báo quan trọng:** P4 chỉ nói về \(G_{\tau(v)}\) — tức **tại thời điểm chèn**. Đường đi mới
> sinh ra sau đó sẽ không được phản ánh. **Đó chính là lý do cần `FRESH`**, và là nơi F-01/F-03
> xuất hiện. P4 **không** phải là tính bất biến "đúng" — nó là tính bất biến "đúng tại thời điểm".

**Phản ví dụ cần tìm:** một đồ thị mà tóm tắt đóng băng tại \(\tau(v)\) dẫn tới kết luận FALSE
sai — đây là **phản ví dụ chuẩn** phải trình bày trong bài báo. Với P4 ở dạng âm tính sound,
phản ví dụ này mang lại **âm tính giả** — tức vi phạm trực tiếp \(\mathrm{FNR}=0\).

---

### Bổ đề P5 — `FRESH` kiểm tra được với chi phí nêu rõ

> **P5 (Checkability of `FRESH`).** Tồn tại một vị từ \(\mathrm{FRESH}(s,\mathcal{P},t,\log)\) thỏa:
> 1. **Sound:** \(\mathrm{FRESH} \Rightarrow\) không có đường đi thỏa \(s\leadsto t\) nào được tạo ra
>    trong \(G_t \setminus G_{\tau(s)}\);
> 2. **Checkable:** có thể tính trong thời gian \(O(|\mathrm{tail}(s,t)| \cdot \mathrm{polylog}\, n)\)
>    hoặc \(O(1)\) với một cấu trúc phụ trợ;
> 3. **Policy-relative:** là hàm của \((s,\mathcal{P},\log)\), không chỉ của đồ thị.

**Trạng thái:** **PROPOSED**.

> **Đính chính Phase 51 — chiều của `FRESH`.** `FRESH` phải khớp **đúng chiều toán học** của mô
> hình đã chọn. Với Mô hình A, "đường đi thỏa" nghĩa là \(\Lambda(\pi)\subseteq P\). Vì vậy điều kiện
> (1) của P5 phải được hiểu là: **không có** đường đi \(s\leadsto t\) **mới** nào (sinh ra sau
> \(\tau(s)\)) thỏa \(\Lambda(\pi)\subseteq P\) với \(P\in\mathcal{P}\) — tức theo **chiều âm**
> của Mô hình A, khớp với biến tóm tắt tối thiểu \(S[v]=\operatorname{amin}(\mathcal{F}[v])\).
>
> Bản nháp trước đây để điều kiện (1) ở dạng "không có đường đi thỏa nào được tạo ra" mà không
> chỉ rõ hướng bao hàm — đủ để gây hiểu nhầm khi kết hợp với P2/P4 cũ.

**Phụ thuộc:** P5 **không** suy ra từ P1–P4. Nó là bổ đề **riêng**, và có thể thất bại độc lập.

> **Đây là bổ đề có rủi ro cao nhất.** Điều kiện (1) là điều kiện soundness thực sự; (2) và (3) là
> điều kiện **tiện dụng**. Nếu chỉ chứng minh được (1), thì RQ1 chỉ đạt một phần.

---

## 3. T1 — SOUNDNESS

### 3.1. Phát biểu ứng viên

> **T1 (Soundness).** Cho một chỉ mục \(I\) trên đồ thị có nhãn \(G_t\) thỏa mãn:
> (i) **âm tính sound của tóm tắt** \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) (P2, P4) cho mọi đỉnh \(v \in V_t\);
> (ii) tính bất biến theo U1 (P4);
> (iii) vị từ `FRESH` thỏa P5;
>
> thì với mọi truy vấn \(Q=(s,t,\mathcal{P})\), nếu \(I(Q)=\mathsf{FALSE}\) thì **không tồn tại**
> đường đi \(s\leadsto t\) trong \(G_t\) thỏa \(\mathcal{P}\).
>
> Tức là: \(\operatorname{FNR}(I)=0\).

> **⚠ Đính chính Phase 51 — giả định (i) đã đổi chiều.**
> Bản nháp trước đây yêu cầu "(i) tính **siêu xấp xỉ** (P2, P4)". Điều đó **không** đủ — và
> thực ra **ngược chiều**. "Siêu xấp xỉ" là chiều **bảo hàm**: mọi đường đi đều được bao hàm.
> Còn âm tính sound đòi hỏi suy ra *không có* đường đi thỏa — chiều **ngược**.
>
> **Kiểm chứng máy** (oracle đầy đủ trên DAG, đường đi không rỗng, 6 000 mẫu; script
> `_tools/audit/phase51_verify_v2.py`), đếm số lần vi phạm:
>
> | Tóm tắt | Vi phạm âm tính sound | Vi phạm phép **dương** tính |
> |---|---|---|
> | **tối đa** (`amax`) | **0** | **1 809 / 3 412 (53,02 %)** |
> | **tối thiểu** (`amin`) | **0** | **0 / 3 412** |
> | **upward-closed** | **0** | **0** |
>
> Bản nháp cũ vì vậy **không chứng minh được T1** — T1 được phát biểu từ các giả thiết theo
> chiều ngược. Đây là lỗi nghiêm trọng nhất mà Phase 51 phát hiện và sửa.
>
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §2.3 và §5.1.

### 3.2. Giả định cần thiết

| # | Giả định | Loại | Nếu vi phạm |
|---|---|---|---|
| **AS-1** | \(G_t\) là DAG | Cấu trúc | Đường đi không còn đơn giản; phải dùng ngữ nghĩa bất kỳ đường đi |
| **AS-2** | Mô hình cập nhật là U1 | Cấu trúc | Bổ đề P4 không áp dụng; cần cơ chế khác |
| **AS-3** | Nhãn cạnh **không thay đổi** sau khi gán | Hệ thống | Tóm tắt có thể lỗi thời theo nhãn → cần theo dõi chứng nhận đã dùng |
| **AS-4** | \(\mathcal{P}\) là chính sách **cố định** trong suốt đời đời chỉ mục | Hệ thống | Nếu chính sách đổi, phải tính lại `FRESH` → xem giả thiết cần chuẩn hoá |
| **AS-5** | Tóm tắt được tính đúng (tức thuật toán cập nhật tuân thủ **P2** và **P3** trên chiều **tối thiểu**) | Triển khai | **Đây là giả định triển khai, không phải lý thuyết** — và nó chính là lý do cần harness |

> **AS-4 là giả định cần chuẩn hoá.** Khung cũ §12.5 nêu T-B "policy drift" và giải quyết bằng cách
> lưu **tập nhãn** thay vì phán quyết theo chính sách. Nhưng `FRESH` là hàm của chính sách — nên
> khi chính sách đổi, `FRESH` phải được **tính lại**. Đây là một **OPEN QUESTION**: chứng minh
> tính đúng đắn khi chính sách đổi, hay yêu cầu tính lại toàn bộ? Xem `07_KHUNG_DINH_LY_VA_BO_DE.md`
> §7.

> **Lưu ý về AS-5 (Phase 51).** Bản nháp cũ chỉ yêu cầu thuật toán cập nhật "tuân thủ P2/P3" — tức
> **một** chiều. Với thiết kế **một** biến tóm tắt (chiều tối thiểu), yêu cầu là tuân thủ
> **P2** (quyết định **âm tính sound** — điều kiện tiên quyết) **và** **P3** (kết hợp–giao hoán —
> quyết định tính độc lập với thứ tự xử lý cha). Nếu chỉ tuân thủ chiều tối đa, chỉ mục
> **không** sound và **không** phục vụ được phép dương tính.

### 3.3. Các bổ đề có thể cần

| Bổ đề | Vai trò | Trạng thái |
|---|---|---|
| **P1, P2, P3, P4** | **Chuỗi nền cho tóm tắt \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) — đây là chuỗi T1 thực sự dựa vào** | PROPOSED |
| **P6 — Đường đi mới chỉ qua đuôi** | Nếu một đường đi thỏa mới xuất hiện sau \(\tau(s)\), thì nó phải đi qua ít nhất một đỉnh trong \(\mathrm{tail}(s,t)\) | PROPOSED — **bổ đề then chốt** |
| **P7 — Kiểm tra đuôi đủ** | Nếu `FRESH` xác nhận không có đường đi thỏa nào qua đuôi, thì không có đường đi thỏa mới | PROPOSED |
| **P8 — Tính đơn điệu của `project`** | Phép chiếu tóm tắt \(S[v]\) xuống một tập nhãn được phép giữ **âm tính sound** (và giữ đúng phép dương tính) | PROPOSED — **điều kiện T1 thực sự dựa vào** |

> **P6 là bổ đề mà tác giả phải tự phát hiện.** Khung cũ không có nó. Nó là mắt xích nối
> "tóm tắt đúng tại \(\tau(s)\)" với "kết luận đúng tại \(t\)".

### 3.4. Kiến thức toán học liên quan

| Kiến thức | Ở đâu dùng |
|---|---|
| Quy nạp theo thứ tự tôpô | Chứng minh P4 |
| Phân rã antichain | Chứng minh P1, P2 |
| Tính kết hợp–giao hoán–đơn điệu | Chứng minh P3 |
| Lattice join / tính phân phối | Chứng minh P2 |
| **Điểm cực đại / cực tiểu theo bao hàm** | **Chứng minh P2** — tập nhãn tối thiểu của tập hợp bị hợp |
| Quy nạp theo log chèn (thay vì theo đồ thị) | Chứng minh P6, P7 |
| Phân tích độ phức tạp amortised với hàm tiềm năng | Chứng minh T3 |

### 3.5. Trường hợp biên

| # | Trường hợp | Kỳ vọng |
|---|---|---|
| **E-1** | **\(s = t\)** | **Quy ước Phase 51 (vòng 2): chỉ xét đường đi có ít nhất một cạnh.** Vậy \(s=t\) **không** có đường đi hợp lệ → truy vấn trả `FALSE` (trừ khi \(t\) đi ra khỏi \(s\) theo một chu trình — vô hiệm vì DAG). Tác giả phải **chốt** quy ước này trong bài báo |
| **E-2** | \(\mathcal{P} = \{\emptyset\}\) | Với **Mô hình A**: \(\Lambda(\pi)\subseteq\emptyset\) ⟺ \(\Lambda(\pi)=\emptyset\) → **không** đường đi nào (không rỗng) thỏa → chỉ mục trả `FALSE` cho mọi cặp. *(Bản nháp cũ nói "chỉ đường đi rỗng thỏa" — đúng **chỉ khi** tính đường đi rỗng; với quy ước mới thì không còn đường đi rỗng.)* |
| E-3 | \(\mathcal{P} = \emptyset\) | Không đường đi nào thỏa → chỉ mục trả FALSE cho mọi cặp |
| **E-4** | **Đỉnh không có cha** | \(\mathcal{F}[v]=\emptyset\) → \(S[v]=\operatorname{amin}(\emptyset)=\emptyset\) (antichain rỗng) → không có đường đi thỏa nào → trả `FALSE` cho mọi truy vấn từ \(v\). *Chú ý: với quy ước mới, đỉnh không có cha **không** có đường đi rỗng trong tóm tắt.* |
| E-5 | Đuôi rỗng | `FRESH` trả TRUE ngay |
| E-6 | Đường đi dài nhất qua đuôi | Trường hợp xấu nhất của chi phí `FRESH` |
| E-7 | Nhãn lặp lại trên một đường đi | \(\Lambda\) là **tập** nên không đếm lần — khác với chuỗi |
| E-8 | \(\sigma = 1\) | Không gian đơn điệu nhỏ nhất; trường hợp kiểm tra đơn giản |
| **E-9** | **\(S = \emptyset\)** (tập nhãn được phép rỗng) | Với quy ước mới: không đường đi không rỗng nào thỏa (\(\Lambda\neq\emptyset\) cho mọi đường đi có cạnh) → trả `FALSE`. **Kiểm tra âm tính:** \(\nexists\,x\in S[v]\) với \(x\subseteq\emptyset\) → đúng, vì mọi \(x\in S[v]\) là \(\neq\emptyset\). Trước Phase 51 vòng 2, trường hợp này là **điểm yếu** vì \(\emptyset\in S[v]\) khi đường đi rỗng được tính |
| **E-10** | **Đường đi rỗng từ \(s\) tới \(s\)** | \(\Lambda(\pi)=\emptyset\), và \(\emptyset\subseteq P\) cho **mọi** \(P\) → đường đi rỗng thỏa **mọi** chính sách. **Đây là lý do quy ước "đường đi không rỗng" là bắt buộc**: nếu tính đường đi rỗng thì **không tồn tại** truy vấn âm nào → âm tính sound trở nên vô nghĩa. Kiểm chứng máy: ở chế độ bao gồm đường đi rỗng, số trường hợp âm là **0/6 000** |
| **E-11** | **Antichain tối thiểu không chứa \(\emptyset\)** | Với quy ước mới, mọi phần tử của \(S[v]\) đều **không rỗng**. Đây là điều kiện cần để E-9 trả `FALSE` đúng |
| **E-12** *(mới, vòng 2)* | **\(S[v]\) rỗng** (đỉnh không có đường đi ra) | \(S[v]=\emptyset\) → phép kiểm tra \(\exists x\in S[v], x\subseteq S\) trả `FALSE` cho mọi \(S\) → âm tính sound **đúng** (vì thật sự không có đường đi nào) |

> **Đính chính Phase 51 — E-2 đã được sửa.** Bản nháp trước đây ghi "\(\mathcal{P}=\{\emptyset\}\) →
> mọi đường đi thỏa". Điều này **chỉ đúng với Mô hình B** (\(\emptyset\subseteq\Lambda(\pi)\) cho
> mọi \(\pi\)). Với **Mô hình A**, \(\Lambda(\pi)\subseteq\emptyset\) chỉ đúng khi \(\Lambda(\pi)=\emptyset\).
>
> **Đính chính Phase 51 (vòng 2).** Với quy ước **đường đi không rỗng**, \(\Lambda(\pi)\neq\emptyset\)
> cho mọi đường đi hợp lệ → **không** đường đi nào thỏa \(\mathcal{P}=\{\emptyset\}\) → chỉ mục trả
> `FALSE` cho mọi cặp. E-9, E-10, E-11, E-12 được thêm/bổ sung để phủ các trường hợp biên
> sinh ra từ quy ước này.

### 3.6. Dạng phản ví dụ cần tìm

Tác giả phải dựng ít nhất **ba** phản ví dụ sau, và đưa vào bài báo:

| # | Dạng | Mục đích |
|---|---|---|
| **CE-1** | Đồ thị mà một cạnh chèn muộn tạo đường đi thỏa, và `FRESH` **không** bắt được | Chứng minh `FRESH` là cần, không phải chi tiết kỹ thuật |
| **CE-2** | Đồ thị mà tóm tắt \(S[v]=\operatorname{amin}(\mathcal{F}[v])\) bị gộp lớp quá mức (F-02) → mất âm tính sound | Chứng minh **P2** là cần. Đây là phản ví dụ trực tiếp chống lại việc dùng tóm tắt **tối đa** thay cho **tối thiểu** |
| **CE-3** | Đồ thị mà chỉ mục trả FALSE cho một truy vấn thực sự thỏa | Phản ví dụ trực tiếp cho T1 — và là **bằng chứng cho giá trị của harness** |
| **CE-4** *(mới, vòng 2)* | Đồ thị mà việc dùng **tóm tắt tối đa** làm chỉ mục **trả FALSE** cho một truy vấn thực sự thỏa | Phản ví dụ trực tiếp chứng minh **tóm tắt tối đa không đủ** cho phép dương tính — tức cái giá của việc chọn chiều tối thiểu |

> **CE-3 đặc biệt quan trọng:** nếu tác giả **không** tìm được phản ví dụ nào (tức không tìm được
> trường hợp `FALSE` sai), thì đó **không** phải bằng chứng T1 đúng — đó chỉ là bằng chứng rằng
> harness chưa đủ mạnh. Bài báo phải nói rõ điều này.

### 3.7. Điều kiện để T1 có ý nghĩa khoa học

T1 chỉ có giá trị nếu **không** phải hệ quả tức thì của một định lý đã biết. Cụ thể:

| Kiểm tra | Làm thế nào | Nếu thất bại |
|---|---|---|
| **KC-1** | So sánh với điều kiện soundness của họ **BFL** | Nếu T1 chỉ là BFL viết lại → đóng góp yếu (xem O-2 trong `06_DONG_GOP_KHOA_HOC_COT_LOI.md`) |
| **KC-2** | Kiểm tra có phải T1 chỉ là **mệnh đề định nghĩa** (tautology) không | Nếu `FALSE` được định nghĩa là "không có đường đi", thì T1 là hiển nhiên → phải chứng minh `FRESH` **thực sự** suy ra nó từ dữ liệu hạn chế |
| **KC-3** | Kiểm tra có phải T1 là hệ quả của DLCR (đầy đủ) không | Nếu có → đóng góp không có |

> **KC-2 là cảnh báo quan trọng nhất.** T1 nghe có vẻ hiển nhiên, vì "FALSE nghĩa là không có đường đi"
> là định nghĩa. **T1 thú vị chỉ khi** nó nói: *từ một cấu trúc dữ liệu hạn chế và một vị từ
> freshness kiểm tra được, suy ra được kết luận đó*. Nếu không chứng minh được điều đó, T1 là
> **mệnh đề định nghĩa** và không thể là đóng góp.

### 3.8. Nghiên cứu trước có thể đã chứng minh tương đương

| Công trình | Tương đương ở mức nào | Phải làm gì |
|---|---|---|
| **Họ BFL** | Âm tính sound cho reachability tĩnh thuần | **Bắt buộc** đọc và đối chiếu điều kiện soundness của họ. Nếu điều kiện của họ **tương đương** `FRESH` → T1 là kết quả đã biết. Đây là kiểm tra KC-1 |
| **Landmark** (SIGMOD 2017) | Một phần + nhãn, nhưng **dương tính giả** | Đối chiếu để chỉ ra **sự đảo chiều** bảo đảm — phải làm rõ vì sao âm tính sound khó hơn |
| **DLCR** (PVLDB 2022) | Đầy đủ → có soundness theo nghĩa biconditional | Không phải tương đương, nhưng reviewer sẽ hỏi |
| **RLC** (ICDE 2023) | "Sound and complete" theo nghĩa biconditional | **Phải nêu rõ sự khác biệt ngữ nghĩa** — xem `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` §2.3 |
| **Abstract interpretation** | Nguyên tắc siêu xấp xỉ bảo toàn | Đối chiếu: chứng minh của TA có **phạm vi** rộng hơn không? Nếu có → đóng góp là **hiện dụng hoá** chứ không phải phát minh |
| **FMR / bounded-visit** | Ngữ nghĩa ba giá trị | Đối chiếu |

### 3.9. Trạng thái hiện tại

> **T1: PROPOSED — chưa có chứng minh.**
>
> - Bổ đề P1–P5: **PROPOSED** — chưa có chứng minh.
> - Bổ đề P6–P8: **PROPOSED** — chưa tồn tại, tác giả phải phát biện.
> - Chuỗi **âm tính sound** (P1, P2, P4, P8): **PROPOSED** — chưa có chứng minh.
> - **Kiểm chứng máy** (không phải chứng minh): tóm tắt **tối thiểu** cho âm tính đúng
>   **0/2 224** trường hợp âm và phép dương đúng **3 412/3 412**; tóm tắt **tối đa** âm tính
>   đúng **0/2 224** nhưng phép **dương** sai **1 809/3 412 (53,02 %)**;
>   `upward-closed` đúng **cả hai** chiều nhưng không rút gọn. (6 000 mẫu; script
>   `_tools/audit/phase51_verify_v2.py`.)
> - Phản ví dụ CE-1..CE-4: **chưa dựng**.
> - Kiểm tra KC-1 (đối chiếu BFL): **chưa làm** — **ưu tiên cao nhất trong tháng 1**.
> - Tổng thời gian ước tính cho KC-1: **4–6 giờ** (đọc BFL + đọc lại điều kiện soundness của họ).

---

## 4. T2 — RÀNG BUỘC BỘ NHỚ

### 4.1. Phát biểu ứng viên

> **T2 (Memory bound).** Với mọi chỉ mục \(I\) thỏa T1, tồn tại một hằng số \(\kappa = \kappa(\sigma, \mathscr{P})\) sao cho
> \[
> \operatorname{mem}(I) \;\le\; \kappa \cdot |V_t| \cdot w
> \]
> trong đó \(w\) là **độ rộng** (width) của \(G_t\) theo một định nghĩa cụ thể, và \(\kappa\) phụ thuộc
> **chỉ** vào kích thước bảng chữ cái nhãn và họ chính sách — **không** phụ thuộc vào kích thước
> chính sách \(|\mathcal{P}|\).

**Trạng thái:** **PROPOSED**.

> **⚠ Đính chính Phase 51 (vòng 1) — \(\kappa\) bao hàm hai biến tóm tắt.**
> Với thiết kế hai biến (D-4a \(S^{+}\) và D-4b \(S^{-}\)), bộ nhớ chỉ mục là
> \(\operatorname{mem}(I) = \operatorname{mem}(S^{+}) + \operatorname{mem}(S^{-}) + \operatorname{mem}(\text{phụ trợ})\).
> Vì vậy \(\kappa\) phải được phát biểu cho **tổng** của hai biến, không phải cho một biến.
>
> **Đính chính Phase 51 (vòng 2) — \(\kappa\) chỉ cần MỘT biến.**
> Vì D-4 cuối cùng là **một** biến \(S[v]=\operatorname{amin}(\mathcal{F}[v])\), bộ nhớ chỉ mục là
> \(\operatorname{mem}(I) = \operatorname{mem}(S) + \operatorname{mem}(\text{phụ trợ})\).
> Vì vậy \(\kappa\) được phát biểu cho **một** biến — **đây là đánh đổi có lợi cho T2**:
> hệ số bộ nhớ giảm so với thiết kế hai biến.
>
> Nếu tác giả chọn phương án **D-4′** (một biến upward-closed đơn nhất), thì
> \(\lvert S^{\uparrow}[v]\rvert \le 2^\sigma\) và Sperner **không** áp dụng — \(\kappa\) sẽ chứa
> cấp số mũ của \(2^\sigma\), tức tệ hơn hẳn theo asymptotic so với
> \(\binom{\sigma}{\lfloor\sigma/2\rfloor}\). Đây là đánh đổi cần đo, không được giả định.
>
> Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §5.2 và §9 (Q1).

### 4.2. Vì sao phát biểu này

Khung cũ định nghĩa \(O(|V| \cdot f(\sigma,k))\) — quá mơ hồ để là một định lý. Định nghĩa cụ thể ở
trên buộc phải trả lời: **chi phí bộ nhớ phụ thuộc vào cái gì, và không phụ thuộc vào cái gì.**

Cụ thể:

| Phụ thuộc | Không phụ thuộc |
|---|---|
| \(\sigma = |\mathcal{L}|\) | \(|\mathcal{P}|\) — số chính sách (đây là điểm phải chứng minh) |
| Họ chính sách \(\mathscr{P}\) | Số đỉnh |
| Độ rộng \(w(G_t)\) | Số cạnh |

### 4.3. Giả định

| # | Giả định |
|---|---|
| **AS-6** | Tóm tắt dùng biểu diễn **antichain chuẩn hoá** (đã loại phần tử bị chứa) |
| **AS-7** | Mỗi antichain có kích thước bị chặn bởi một hàm của \(\sigma\) và ngân sách bộ nhớ |
| **AS-8** | Có một cấu trúc phụ trợ phụ thuộc **chỉ** vào \(\sigma\) (không phụ thuộc chính sách) |

### 4.4. Bổ đề liên quan

| Bổ đề | Nội dung |
|---|---|
| **P9 — Giới hạn kích thước antichain** | Với \(|\mathcal{L}|=\sigma\), antichain đã chuẩn hoá trên \(2^{\mathcal{L}}\) có kích thước \(\le \binom{\sigma}{\lfloor\sigma/2\rfloor}\) (điểm cực đại của Sperner). Áp dụng cho tóm tắt \(S[v]\) |
| **P9′ — Giới hạn biến upward-closed** *(nếu chọn phương án D-4′)* | \(\lvert S^{\uparrow}[v]\rvert \le 2^\sigma\) — **không** áp dụng Sperner. Nếu chọn phương án này thì \(\kappa\) phải chứa cấp số mũ của \(2^\sigma\) |
| **P10 — Tách độc lập chính sách** | Tóm tắt có thể được tính mà không phụ thuộc vào \(\mathcal{P}\) cụ thể — chỉ phụ thuộc vào tập nhãn |
| **P11 — Chi phí `project`** | Phép chiếu tóm tắt xuống một tập nhãn được phép có chi phí \(O(\lvert S[s]\rvert)\) và **không** cần lưu trữ gì thêm theo chính sách |

> **P10/P11 là nơi "không phụ thuộc \(|\mathcal{P}|\)" có ý nghĩa.** Đây là điểm mạnh của thiết kế
> "lưu tập nhãn, không lưu phán quyết theo chính sách" — và nó là câu trả lời cho T-B "policy drift".
> Nhưng nó **cũng** là giả định mà F-02 có thể phá: nếu tóm tắt bị gộp lớp theo chính sách thì
> nó sẽ phụ thuộc \(\mathcal{P}\).

> **Đính chính Phase 51 — P10/P11 là ưu thế thật của Mô hình A.**
> Với Mô hình B, tóm tắt phải lưu tập nhãn **đã qua** (không phải tập nhãn đường đi) → tóm tắt
> **phụ thuộc \(P\)** → P10 **không** còn đúng. Đây là lý do *cấu trúc* thứ hai cho việc chọn
> Mô hình A, bổ sung cho lý do NP-completeness. Xem `SEMANTIC_CONSISTENCY_AUDIT.md` §6.2.

### 4.5. Kiến thức toán học liên quan

- **Định lý Sperner** — giới hạn kích thước antichain (P9)
- **Lattice of subsets** — cấu trúc nền
- **Băng độ rộng** (bandwidth) — nếu dùng định nghĩa độ rộng theo thứ tự tôpô

### 4.6. Trường hợp biên

| # | Trường hợp | Kỳ vọng |
|---|---|---|
| E-9 | \(\sigma=1\) | \(\kappa=1\); tóm tắt có 1 phần tử |
| E-10 | \(\sigma\) lớn | \(\kappa\) tiến triển theo \(\binom{\sigma}{\sigma/2}\) — **chi phí theo cấp số mũ**; đây là hạn chế thực tế lớn nhất |
| E-11 | \(w(G_t)=1\) (chuỗi) | Tóm tắt nhỏ; \(\mathrm{CR}^+\) có thể rất cao |
| E-12 | \(w(G_t)\) lớn | Bộ nhớ tăng tuyến tính theo \(w\) — cần kiểm chứng định lý không phụ thuộc |
| E-13 | Chính sách đổi giữa các truy vấn | Bộ nhớ **không** tăng — đây là điều cần chứng minh của P10 |

### 4.7. Phản ví dụ cần tìm

| # | Dạng |
|---|---|
| **CE-4** | Một lớp đồ thị mà mọi chỉ mục sound-partial đều cần \(\Omega(|V|^2)\) bộ nhớ → **phủ định T2**. Đây là trường hợp RB-1.1 |
| **CE-5** | Một lớp đồ thị mà bộ nhớ chỉ mục **không** phụ thuộc \(w\) → cho thấy định nghĩa độ rộng là không cần thiết (tốt cho bài báo) |

### 4.8. Điều kiện để T2 có ý nghĩa

| Kiểm tra | Nội dung |
|---|---|
| KC-4 | T2 có phải là hệ quả của một phép đếm đơn giản trên antichain không? Nếu có → đóng góp yếu, nhưng vẫn dùng được như một bổ đề |
| KC-5 | Hằng số \(\kappa\) có **thực sự** phụ thuộc vào \(\sigma\) theo cách không theo cấp số mũ không? Nếu có → đó là phát hiện quan trọng, phải báo cáo |
| KC-6 | Có cần định nghĩa độ rộng không, hay \(\kappa\) chỉ phụ thuộc \(\sigma\)? Nếu không cần → T2 đơn giản hơn và mạnh hơn |

### 4.9. Trạng thái

> **T2: PROPOSED — chưa có chứng minh.** Bổ đề P9 có thể chứng minh nhanh (là định lý Sperner,
> 1 giờ). P10/P11 cần công việc thật.

---

## 5. T3 — BẢO TRÌ TĂNG DẦN

### 5.1. Phát biểu ứng viên

> **T3 (Incremental soundness and amortised complexity).** Cho quy trình cập nhật \(\mathsf{Upd}\) thỏa
> (i) tính bất biến theo U1 và (ii) tính siêu xấp xỉ sau mỗi lần chèn, tồn tại một hàm tiềm năng
> \(\Phi\) trên trạng thái chỉ mục và các hằng số \(\alpha, \beta > 0\) sao cho với **mọi** lịch sử
> chèn:
> \[
> \sum_{i=1}^{n} T_{\text{ins}}(v_i) \;\le\; \alpha\cdot\Phi(I_n) - \Phi(I_0) + \beta\cdot n
> \]
> và sau mỗi lần chèn, \(I_i\) vẫn thỏa T1.

**Trạng thái:** **PROPOSED**.

### 5.2. Vì sao dạng này

Khung cũ đã sửa H4 theo đúng lý do: dạng "O(1) mỗi lần chèn" gần như chắc chắn sai. Dạng khấu
hao với hàm tiềm năng \(\Phi\) là dạng chuẩn, chứng minh được, và **có thể bị bác bỏ** một cách
trung thực.

### 5.3. Giả định

| # | Giả định |
|---|---|
| **AS-9** | Tóm tắt của một đỉnh được tính đúng một lần tại thời điểm chèn (bất biến U1) |
| **AS-10** | Hàm tiềm năng \(\Phi\) đo **lượng công việc còn tồn đọng** (pending work) — không phải kích thước chỉ mục |
| **AS-11** | `FRESH` được kiểm tra khi truy vấn, không phải khi chèn |

### 5.4. Bổ đề liên quan

| Bổ đề | Nội dung |
|---|---|
| **P12 — Đơn điệu của chi phí cập nhật theo kích thước tóm tắt** | \(T_{\text{ins}}(v)\) bị chặn trên bởi hàm bậc nhất của \(|S[v]|\) và số cha |
| **P13 — Tổng tăng kích thước tóm tắt bị chặn** | \(\sum_v (|S[v]| - |S[v]^-_{\text{cha}}|)\) bị chặn trên bởi hàm của \(n, |E|, \sigma\) |
| **P14 — Tương thích với `FRESH`** | Cập nhật không phá vỡ tính đúng đắn của `FRESH` — vì đuôi epoch được cập nhật theo |

### 5.5. Trường hợp biên

| # | Trường hợp | Kỳ vọng |
|---|---|---|
| E-14 | Chèn một đỉnh có nhiều cha | Chi phí cập nhật bằng tổng chi phí cha |
| E-15 | Chèn đỉnh có tóm tắt lớn | \(\Phi\) tăng — cần giới hạn tăng trưởng |
| E-16 | Chèn theo thứ tự tôpô | Đây là trường hợp **thuận lợi**; phải báo cáo riêng |
| E-17 | Chèn theo thứ tự đối nghịch | Trường hợp **xấu nhất** — khung cũ §18 yêu cầu báo cáo |
| E-18 | Chèn cạnh (U2) | **Ngoài phạm vi chính**; xem §7 |

### 5.6. Phản ví dụ cần tìm

| # | Dạng |
|---|---|
| **CE-6** | Một lịch sử chèn mà tổng chi phí cập nhật là \(\Omega(n^2)\) dù tổng chi phí **không** khấu hao được → đây là trường hợp RB-3.2 |
| **CE-7** | Một lịch sử chèn mà \(\Phi(I_n)\) không phản ánh công việc tồn đọng → chứng minh hàm tiềm năng đã chọn sai |

### 5.7. Nghiên cứu trước có thể đã chứng minh tương đương

| Công trình | Mức tương đương | Ghi chú |
|---|---|---|
| **SEA 2025** (Bulteau et al.) | **Cao** — cùng mô hình append-only, có phân tích chi phí cập nhật | **Bắt buộc** đối chiếu. SEA 2025 không có nhãn — nhưng phương pháp phân tích có thể áp dụng trực tiếp |
| **DLCR** (PVLDB 2022) | Trung bình — chèn/xóa, đầy đủ | Có thể mượn kỹ thuật phân tích |
| **DAGGER**, **DBL** | Thấp — đầy đủ, khác mô hình | |

> **Đây là điểm rủi ro cao nhất của T3:** nếu kỹ thuật phân tích của SEA 2025 chuyển được nguyên
> vẹn sang trường hợp có nhãn, thì T3 là **kết quả đã biết** với nhãn dán mới. Đối chiếu bắt buộc.

### 5.8. Trạng thái

> **T3: PROPOSED — chưa có chứng minh.** Ưu tiên đọc SEA 2025 đầy đủ: **3–4 giờ**.

---

## 6. T4 — ĐÁNH ĐỔI BỘ NHỚ – KHẢ NĂNG CHỨNG NHẬN

> **Đây là mục tiêu đóng góp lý thuyết có chiều sâu cao nhất.** Không yêu cầu cận dưới tổng quát
> cho toàn bộ lớp thuật toán đồ thị — đó là điều ngoài tầm với 1.950 giờ và một tác giả.

### 6.1. Phát biểu ứng viên

> **T4 (Memory–certification trade-off).** Với một lớp đồ thị \(\mathcal{G}_{\sigma,\mathscr{P}}\) cố định
> (kích thước nhãn \(\sigma\), họ chính sách \(\mathscr{P}\)), tồn tại một hằng số \(\alpha\in(0,1]\) và
> một hàm \(\varphi\) sao cho với mọi chỉ mục sound \(I\) trên \(\mathcal{G}_{\sigma,\mathscr{P}}\):
> \[
> \mathrm{CR}^+(I) \;\le\; \min\!\Bigl(1,\; \varphi\!\left(\frac{\operatorname{mem}(I)}{n}\right)\Bigr)
> \]
> và với mọi \(\varepsilon>0\), tồn tại một chỉ mục sound \(I_\varepsilon\) với
> \(\operatorname{mem}(I_\varepsilon)=O(n)\) và \(\mathrm{CR}^+(I_\varepsilon)\ge\alpha-\varepsilon\).

**Trạng thái:** **PROPOSED**.

### 6.2. Vì sao phát biểu này có ý nghĩa

Nó nói **hai điều**:

1. **Trần trên:** với ngân sách bộ nhớ nhỏ, không thể chứng nhận quá nhiều — và mức trần phụ thuộc
   ngân sách.
2. **Cận dưới khả thi:** với bộ nhớ tuyến tính, có thể đạt một tỉ lệ chứng nhận **hằng số** \(\alpha\)
   — tức là chứng nhận âm **không** phải là hiện tượng hiếm.

Điểm (2) là điều làm cho đóng góp **có giá trị thực tế**: nó nói với người thiết kế runtime
monitor rằng việc giữ bộ nhớ tuyến tính **không** đánh đổi mất toàn bộ khả năng chứng nhận.

### 6.3. Giả định

| # | Giả định |
|---|---|
| **AS-12** | Lớp đồ thị \(\mathcal{G}_{\sigma,\mathscr{P}}\) được định nghĩa cụ thể (ví dụ: DAG ngẫu nhiên với tỉ lệ khả đạt cố định) |
| **AS-13** | Workload truy vấn cố định và **công bố** — nếu workload thay đổi, \(\varphi\) thay đổi |
| **AS-14** | \(\mathrm{CR}^+\) được đo trên các truy vấn **thực sự không thỏa** |

> **AS-13 là giả định cần nói rõ trong bài báo.** Nếu \(\varphi\) phụ thuộc workload, thì đây là
> đặc trưng của **lớp (chỉ mục, workload)**, không phải của lớp chỉ mục. Bài báo phải nói rõ và
> phải báo cáo độ nhạy với workload.

### 6.4. Bổ đề liên quan

| Bổ đề | Nội dung |
|---|---|
| **P15 — Chuẩn hoá antichain giữ nguyên \(\mathrm{CR}^+\)** | Chuẩn hoá không mất thông tin chứng nhận |
| **P16 — Độ nhạy với tham số cấu hình** | \(\mathrm{CR}^+\) tăng đơn điệu theo tham số cấu hình, cho tới một điểm bão hoà |
| **P17 — Định lý "trần trên" cho một cấu trúc cụ thể** | Với cấu trúc \(C\), chứng minh \(\mathrm{CR}^+_C(B) \le \varphi_C(B)\) |

### 6.5. Kiến thức toán học liên quan

| Kiến thức | Ở đâu dùng |
|---|---|
| **Tính bão hoà** của một hàm tăng | P16 |
| **Phân tích trường hợp xấu nhất** theo cấu trúc | P17 |
| **Bất đẳng thức counting** để chặn trên | Định lý "trần trên" |
| **Antichain bound (Sperner)** | Chặn kích thước tóm tắt |

### 6.6. Trường hợp biên

| # | Trường hợp | Kỳ vọng |
|---|---|---|
| E-19 | \(B \to \infty\) | \(\mathrm{CR}^+\to 1\) (chỉ mục đầy đủ là giới hạn) |
| E-20 | \(B = O(n)\) | \(\mathrm{CR}^+ \ge \alpha-\varepsilon\) — **điểm mấu chốt** |
| E-21 | \(B = O(1)\) | Chỉ mục rất nhỏ; \(\mathrm{CR}^+\) có thể → 0 |
| E-22 | \(\sigma\) tăng | \(\alpha\) giảm — cần định lượng |

### 6.7. Phản ví dụ cần tìm

| # | Dạng |
|---|---|
| **CE-8** | Một lớp workload mà \(\mathrm{CR}^+\to 0\) khi \(B=O(n)\) → phủ định phần "cận dưới khả thi" của T4 |
| **CE-9** | Một lớp đồ thị mà mọi cấu trúc đều có trần trên thấp hơn nhiều → cho thấy \(\alpha\) là giới hạn |

### 6.8. Điều kiện để T4 có ý nghĩa

| Kiểm tra | Nội dung |
|---|---|
| KC-7 | \(\varphi\) có phải chỉ là hằng số? Nếu \(\mathrm{CR}^+\) không đổi theo \(B\) → T4 suy yếu thành một tuyên bố đơn giản. **Phải đo trước xem có phải không** |
| KC-8 | Phần "trần trên" có **thực sự** là một định lý, hay chỉ là một quan sát thực nghiệm? Nếu chỉ là quan sát → hạ xuống đóng góp thực nghiệm |
| KC-9 | Có công trình nào đã đặc trưng trade-off tương tự cho chỉ mục âm tính sound tĩnh (BFL) không? Nếu có → đóng góp phải là **sự mở rộng**, phải nói rõ |

### 6.9. Trạng thái

> **T4: PROPOSED — chưa có chứng minh.**
>
> **Đánh giá mức độ khả thi (tự thực tế):**
>
> | Hình thức | Khả thi trong 1.950 giờ? | Ghi chú |
> |---|---|---|
> | **T4 định tính** (chỉ có hằng số \(\alpha>0\), không cần định lượng) | **Có** | Đủ để là một tuyên bố lý thuyết có giá trị |
> | **T4 định lượng** (\(\varphi\) là hàm cụ thể) | Trung bình | Cần phân tích cấu trúc cụ thể; có thể vượt khả năng |
> | **T4 đầy đủ** (cả trần trên chặt + cận dưới khả thi) | Thấp | **Không nên là mục tiêu bắt buộc** |
>
> **Khuyến nghị:** nhắm **T4 định tính** làm mục tiêu, và coi phần định lượng là **stretch**.
> Điều này được nêu ở `06_DONG_GOP_KHOA_HOC_COT_LOI.md` §2.2 (TQSC-2: "định tính hoặc định lượng").

---

## 7. Các vấn đề mở ảnh hưởng đến định lý

| # | Vấn đề | Ảnh hưởng | Xử lý |
|---|---|---|---|
| **Q-1** | Chính sách thay đổi giữa các truy vấn | T1 giả định AS-4 (chính sách cố định). Nếu chính sách đổi, `FRESH` phải tính lại | **Chọn:** giữ AS-4 cho T1; phát biểu một **phiên bản yếu hơn** cho chính sách động như một định lý riêng, **nếu còn thời gian** |
| **Q-2** | Nhãn cạnh thay đổi | T1 giả định AS-3 (bất biến nhãn) | **Chọn:** giữ bất biến nhãn cho bài chính; nêu rõ trong "Limitations" |
| **Q-3** | Mô hình U2 (chèn cạnh) | P4 không áp dụng | **Chọn:** đưa ra ngoài phạm vi chính; phát biểu như **OPEN QUESTION** trong §8 của `03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md` |
| **Q-4** | Đối tượng chứng nhận (D-10, D-11) | T1 **không** yêu cầu đối tượng chứng nhận — soundness là về kết luận, không về artefact | **Chọn:** để T1 không phụ thuộc; đối tượng chứng nhận là **stretch** (SC-4) |
| **Q-5** | Mô hình truy vấn B | T1 phụ thuộc mô hình A | **Chọn:** mô hình A; B là hướng tương lai |
| **Q-6** | Có cần định nghĩa độ rộng \(w\) không (AS-8) | T2 phụ thuộc | **Chọn:** dùng định nghĩa đơn giản nhất (số đỉnh cùng tầng tôpô) và kiểm tra xem \(w\) có thật sự cần không |

---

## 8. Bảng tổng hợp trạng thái

| Mã | Phát biểu | Phụ thuộc | Trạng thái | Ưu tiên tác giả |
|---|---|---|---|---|
| **P1** | **Đơn điệu của `contribute` (chiều tối thiểu)** | — | PROPOSED | **Cao — T1 dựa vào** |
| **P2** | **Âm tính sound của join (chiều tối thiểu)** | — | PROPOSED | **Rất cao — quyết định T1** |
| **P3** | **Join kết hợp & giao hoán (chiều tối thiểu)** | — | PROPOSED | Cao — phải chứng minh **riêng** cho chiều tối thiểu |
| **P4** | **Tương thích bất biến U1 + âm tính sound** | — | PROPOSED | **Rất cao — T1 dựa vào** |
| **P5** | **`FRESH` kiểm tra được** | — | PROPOSED | **Rất cao — rủi ro cao nhất** |
| P6 | Đường đi mới chỉ qua đuôi | P4 | PROPOSED (chưa có) | Rất cao — tác giả phải phát biện |
| P7 | Kiểm tra đuôi đủ | P6 | PROPOSED (chưa có) | Cao |
| **P8** | **`project` giữ âm tính sound (và phép dương tính)** | **P2, P1** | PROPOSED (chưa có) | **Rất cao — T1 dựa vào** |
| P9 | Giới hạn kích thước antichain (Sperner) | — | PROPOSED (gần như có sẵn) | Thấp — 1 giờ |
| **P9′** | **Giới hạn biến upward-closed** (≤ 2^σ) | — | PROPOSED (chưa có) | Thấp — nhưng **ảnh hưởng κ** |
| P10 | Tách độc lập chính sách | — | PROPOSED (chưa có) | Cao |
| P11 | Chi phí `project` | — | PROPOSED (chưa có) | Trung bình |
| P12 | Đơn điệu chi phí cập nhật | — | PROPOSED (chưa có) | Cao |
| P13 | Chặn tổng tăng kích thước tóm tắt | — | PROPOSED (chưa có) | Trung bình |
| P14 | `FRESH` tương thích cập nhật | P5 | PROPOSED (chưa có) | Cao |
| P15 | Chuẩn hoá giữ \(\mathrm{CR}^+\) | P2 | PROPOSED (chưa có) | Trung bình |
| P16 | Đơn điệu theo tham số cấu hình | — | PROPOSED (chưa có) | Trung bình |
| P17 | Trần trên cho cấu trúc cụ thể | — | PROPOSED (chưa có) | Cao — nhưng có thể hạ xuống định tính |
| **T1** | **Soundness** | **P1–P4, P5, P8** | **PROPOSED** | **Tất cả** |
| T2 | Ràng buộc bộ nhớ | P6, P9–P11 | PROPOSED | Cao |
| T3 | Bảo trì tăng dần | P12–P14 | PROPOSED | Cao |
| T4 | Trade-off bộ nhớ–chứng nhận | P15–P17 | PROPOSED | Cao (định tính) |

---

## 9. Ưu tiên đọc cho bước chứng minh

Đây là thứ tự đọc mà tài liệu này khuyến nghị, không phải lộ trình 15 tháng (lộ trình ở
`18_LIEN_KET_VOI_ROADMAP_1950_GIO.md`).

| # | Đọc gì | Vì sao | Giờ |
|---|---|---|---|
| 1 | **Họ BFL** — điều kiện soundness của họ | KC-1 — nguy cơ lớn nhất về đóng góp | **4–6** |
| 2 | **SEA 2025** — phân tích chi phí cập nhật | T3 — có thể đã chứng minh tương đương | **3–4** |
| 3 | **DLCR** — §4.1.6 (giải thích vì sao landmark không thể âm tính sound) | Hiểu chính xác ranh giới bài toán | **2–3** |
| 4 | **Landmark** (SIGMOD 2017) | Cơ chế một phần + nhãn | **2** |
| 5 | **CSUR §5.1** — lại đọc | Xác nhận phát biểu khoảng trống | **0.5** |
| 6 | **IFCA** (ICDE 2023) | Hiểu vì sao động + thuần không lấp được khoảng trống | **2** |
| | | | **≈14–16** |

> **Đây là ưu tiên cao nhất của tháng 1** — trước cả viết oracle. Vì nếu KC-1 cho thấy T1 là
> kết quả đã biết, thì toàn bộ kế hoạch chứng minh phải đổi, và viết oracle trước sẽ lãng phí
> thời gian.

---

## 10. Nguồn tham khảo

**Nguồn nội bộ:**
- `11_RESEARCH_FOUNDATION_AUDIT/09_FINAL_FOUNDATION/FINAL_RESEARCH_FRAMEWORK.md` §9.3, §9.4, §9.5, §10, §11
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/ALGORITHM_REVIEW.md` §2.1, §2.3, §3
- `11_RESEARCH_FOUNDATION_AUDIT/10_INDEPENDENT_REVIEW/MATHEMATICS_REVIEW.md`
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/COUNTER_EVIDENCE.md` CE-4, CE-5, CE-6
- `11_RESEARCH_FOUNDATION_AUDIT/05_NOVELTY_AUDIT/NOVELTY_VERIFICATION_REPORT.md` §4.3, §4.4
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/03_PHAT_BIEU_BAI_TOAN_TOAN_HOC.md`
- `AI_SECURITY_RESEARCH_2027/15_Q1_RESEARCH_BLUEPRINT_VI/06_DONG_GOP_KHOA_HOC_COT_LOI.md`

**Tài liệu tham khảo đã xác minh:**
- CSUR 2025/2026 Reachability Indexing Survey — DOI `10.1145/3776737` (§5.1)
- Chen & Singh, ACM TODS 46(2):1–50, 2021 — DOI `10.1145/3451159` — **ABSTRACT_ONLY**
- Zhang et al., ICDE 2023, pp. 67–81 — DOI `10.1109/icde55515.2023.00013` — **FULL_TEXT_READ**
- Byrd, A., Zenodo preprint 2026 — DOI `10.5281/zenodo.20793383` — **FULL_TEXT_READ**
- DLCR, PVLDB 15(8):1645–1657, 2022 — DOI `10.14778/3529337.3529348`
- Landmark Indexing, SIGMOD:345–358, 2017 — DOI `10.1145/3035918.3035955`
- Bulteau et al., *Incremental Reachability Index*, SEA 2025 — DOI `10.4230/LIPIcs.SEA.2025.9`
- IFCA, ICDE 2023, pp. 2220–2234 — DOI `10.1109/icde55515.2023.00172` — **METADATA_ONLY**
- Abstract interpretation / conservative data-flow — dòng tiền lệ, **không phải** đóng góp của đề tài
