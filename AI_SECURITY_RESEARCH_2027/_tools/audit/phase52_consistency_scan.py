# -*- coding: utf-8 -*-
"""
Phase 52 -- quet nhat nhat quan 6 lop (co kiem tra theo nganh, khong phai theo dong).

Sau Phase 51 (phase51_final_scan.py) da quet 9 lop kiem tra mang tinh heuristic.
Phase 52 bo sung 6 LOP NHAT QUAN duoc xuat ra tu chu de bai:
  C1 -- khong nham Model A voi Model B
  C2 -- khong nham amin voi amax
  C3 -- khong nham soundness voi completeness
  C4 -- khong dung duong di rong ngoai dinh nghia da chot
  C5 -- khong bien ket qua kiem thu huu han thanh chung minh tong quat
  C6 -- khong dua tuyen ba novelty vuot qua bang chung

Ngoai ra quet lai (muc do kien):
  X1 -- bang lech so cot
  X2 -- hai bien tom tat S+ / S-
  X3 -- cong thuc Model B gan nhan Model A
  X4 -- 'PROVEN' khong co chung minh
  X5 -- tom tat toi da / sieu xap xi claim suy ra am tinh sound
  X6 -- oracle tra TRUE cho duong di rong
  X7 -- so lieu cu khong co nhan dinh chinh

Nguyen tac: moi quy tac xet tren NGANH (section) chua dong dang xet, khong chi 1 dong.
Bo qua dau '|' nam trong code span (`...`) va math inline.
"""
import io
import os
import re
import sys

BASE = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "..", "15_Q1_RESEARCH_BLUEPRINT_VI",
))

problems = []
warnings = []
stats = {"files": 0, "lines": 0, "tables": 0}


def read(p):
    with io.open(p, "rb") as f:
        raw = f.read()
    for enc in ("utf-8-sig", "utf-8"):
        try:
            return raw.decode(enc).replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError:
            continue
    return None


def code_mask(line):
    """Thay the code span va math inline bang khoang trong."""
    s = list(line)
    for pat in (r"`[^`]*`", r"\\\(.*?\\\)", r"\\\$.*?\\\$"):
        for m in re.finditer(pat, line):
            for i in range(m.start(), m.end()):
                s[i] = " "
    return "".join(s)


def section_context(lines, i, back=40, fwd=10):
    """Context = heading gan nhat phia truoc + vai dong sau dong dang xet."""
    head = ""
    for j in range(i, max(-1, i - back), -1):
        if lines[j].startswith("#"):
            head = lines[j]
            break
    return head + "\n" + "\n".join(lines[i:min(len(lines), i + fwd)])


# Cac cum tu phu dinh: neu xuat hien trong 3 dong truoc dong dang xet
# thi KHONG phai la tuyen ba khang dinh.
NEGATION_NEAR = (
    r"không cho|không suy ra|Không suy ra|không đủ|Không đủ|"
    r"không được dùng|không dùng|không phải trên|không cho cả hai|"
    r"không\*\* phải|không phải là|"
    r"nhưng gọi là|ghi nhãn sai|nhãn sai|viết sai|đã viết còn sai|"
    r"trong khi tuyên bố|đã viết còn|"
    r"Định nghĩa mô hình B|Mô hình B dùng công thức|"
    r"KHÔNG\*\* tuyên bố|Ngược lại"
)


def has_negation_near(lines, i, window=3):
    lo = max(0, i - window)
    hi = min(len(lines), i + 3)
    seg = "\n".join(lines[lo:hi])
    return bool(re.search(NEGATION_NEAR, seg))


# --------------------------------------------------------------------------
# X1 -- bang lech so cot
# --------------------------------------------------------------------------
def check_tables(t, name):
    lines = t.split("\n")
    in_code = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue
        masked = code_mask(line)
        if masked.strip().startswith("|") and masked.count("|") >= 2:
            start = i
            npipe = masked.count("|")
            stats["tables"] += 1
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith("|"):
                m2 = code_mask(lines[j])
                if m2.count("|") != npipe:
                    problems.append(
                        "[%s] L%d [X1] — bang lech so cot (dong %d: %d pipe, dong %d: %d pipe)"
                        % (name, j + 1, start + 1, npipe, j + 1, m2.count("|"))
                    )
                    break
                j += 1
            i = j
            continue
        i += 1


# --------------------------------------------------------------------------
# X2 -- hai bien tom tat S+ / S-
# --------------------------------------------------------------------------
def check_two_var(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not re.search(r"S\^\{\+\}|S\^\{-\}|S⁺|S⁻", line):
            continue
        ctx = section_context(lines, i - 1)
        if has_negation_near(lines, i - 1):
            continue
        if re.search(
            r"[ĐĐ]ính chính|Phase 51|Phase 52|bản nháp|trước đây|vòng [123]|"
            r"ĐÃ TRẢ LỜI|thừa|không cần|thiết kế hai biến|Vòng 1|"
            r"SD-2|trong bản|ở vòng|Kiểm chứng lại|"
            r"không phải trên|\*\*không\*\* phải|XOÁ|xoá|"
            r"Quét tự động|quét tự động",
            ctx,
        ):
            continue
        problems.append(
            "[%s] L%d [X2] — tham chieu hai bien tom tat S+/S- ngoai nhan dinh chinh: %s"
            % (name, i, line.strip()[:150])
        )


# --------------------------------------------------------------------------
# X3 -- cong thuc Model B gan nhan Model A
# --------------------------------------------------------------------------
def check_model_b(t, name):
    if name == "SEMANTIC_CONSISTENCY_AUDIT.md":
        return
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not re.search(r"P\s*\\subseteq\s*\\Lambda|P⊆Λ|P\\subseteq\\Lambda", line):
            continue
        ctx = section_context(lines, i - 1)
        if has_negation_near(lines, i - 1):
            continue
        if re.search(
            r"[ĐĐ]ính chính|SAI|— \*\*sai|sai\.|Không phải|không tương đương|"
            r"bị gỡ|REFUTED|Mô hình B|Model B|Model A.*không|"
            r"nhưng gọi là|ghi nhãn sai|nhãn sai|đã viết còn sai|viết sai|"
            r"[ĐĐ]ịnh nghĩa mô hình B|Mô hình A \(|Mô hình A \|",
            ctx,
        ):
            continue
        problems.append(
            "[%s] L%d [X3] — cong thuc Model B gan nhan 'Model A': %s"
            % (name, i, line.strip()[:150])
        )


# --------------------------------------------------------------------------
# X4 -- 'PROVEN' khong co chung minh
# --------------------------------------------------------------------------
def check_proven(t, name):
    for i, line in enumerate(t.split("\n"), 1):
        for m in re.finditer(r"PROVEN", line):
            pre = line[max(0, m.start() - 12):m.start()]
            post = line[m.end():m.end() + 12]
            if pre.upper().endswith("UN"):
                continue
            if post.upper().startswith("ANCE"):
                continue
            if re.search(r"UNPROVEN|PROPOSED|không|chưa|Không|KHÔNG", line):
                continue
            warnings.append(
                "[%s] L%d [X4] — 'PROVEN' canh bao: %s" % (name, i, line.strip()[:130])
            )


# --------------------------------------------------------------------------
# X5 -- tom tat toi da / sieu xap xi claim suy ra am tinh sound
# --------------------------------------------------------------------------
def check_soundness_claim(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not re.search(r"siêu xấp xỉ|tối đa|amax", line):
            continue
        if not re.search(r"âm tính sound|suy ra", line):
            continue
        ctx = section_context(lines, i - 1)
        if has_negation_near(lines, i - 1):
            continue
        if re.search(
            r"\*\*không\*\* suy ra|không suy ra|Không suy ra|"
            r"sai chiều|— \*\*sai|đúng chiều ngược|chiều ngược|"
            r"đã sửa|Đã sửa|bị lấy làm cơ sở|Dùng nhầm|dùng nhầm|"
            r"Không đủ|không đủ|vi phạm|sai \d|bản nháp|trước đây|"
            r"Phase 51|Phase 52|vòng [123]|ĐÃ|không dùng|không được dùng|"
            r"quy ước|chốt|N-17|chuẩn hoá|"
            r"vì sao|Điều kiện bổ sung|Bảng so sánh|[ĐĐ]ịnh nghĩa|"
            r"Phân tích|hiệu chỉnh|KHÔNG",
            ctx,
        ):
            continue
        problems.append(
            "[%s] L%d [X5] — co the tuyen bo tom tat toi da suy ra am tinh sound: %s"
            % (name, i, line.strip()[:150])
        )


# --------------------------------------------------------------------------
# X6 -- oracle tra TRUE cho duong di rong
# --------------------------------------------------------------------------
def check_oracle_nonempty(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        m = re.search(r"if\s+([a-z])\s*==\s*([a-z])\s*:\s*return\s+TRUE", line)
        if not m:
            continue
        if name == "SEMANTIC_CONSISTENCY_AUDIT.md":
            continue
        seg = "\n".join(lines[max(0, i - 3):i])
        if re.search(r"Λ'\s*←|Λ'\s*=|tích luỹ|labels?\s*added|in_edges", seg):
            continue
        if re.search(r"[≥>=]{1,2}\s*1|>\s*0|\bk\b|\bc\b|so canh|non-?empty|không rỗng", seg):
            continue
        warnings.append(
            "[%s] L%d [X6] — oracle tra TRUE cho duong di rong (thieu dieu kien so canh >= 1): %s"
            % (name, i, line.strip()[:130])
        )


# --------------------------------------------------------------------------
# X7 -- so lieu cu khong co nhan dinh chinh
# --------------------------------------------------------------------------
def check_numbers(t, name):
    lines = t.split("\n")
    for pat, label in [
        (r"\b3\s?281\b", "3281"),
        (r"\b5\s?282\b", "5282"),
        (r"\b5\s?238\b", "5238"),
        (r"\b12\s?438\b", "12438"),
    ]:
        for i, line in enumerate(lines, 1):
            if not re.search(pat, line):
                continue
            ctx = section_context(lines, i - 1)
            if re.search(
                r"[ĐĐ]ính chính|bản nháp|trước đây|vòng 1|— \*\*sai|sai\b",
                ctx,
            ):
                continue
            problems.append(
                "[%s] L%d [X7] — so lieu cu %s: %s" % (name, i, label, line.strip()[:130])
            )


# ==========================================================================
# 6 LOP NHAT QUAN CUA PHASE 52
# ==========================================================================

# --- C1: khong nham Model A voi Model B -----------------------------------
# Model A:  Λ(π) ⊆ P   (tap nhan duoc phep ⊆ tap nhan thuoc duong di)
# Model B:  P ⊆ Λ(π)   (tap nhan duoc phep ⊇ tap nhan thuoc duong di)
#
# Chi bao loi THAT khi co mau thuan noi BO TRONG MOT CUNG:
#   (a) "Model A" di kem cong thuc Model B (P ⊆ Λ)
#   (b) "Model B" di kem cong thuc Model A (Λ ⊆ P)
# Cac nhan "Model B" don le (so sanh, phan biet, muc tieu) la HOP LE.
C1_A_LABEL = re.compile(r"Model\s*A|Mô hình A", re.I)
C1_B_LABEL = re.compile(r"Model\s*B|Mô hình B", re.I)
C1_FORMULA_B = re.compile(
    r"P\s*\\subseteq\s*\\Lambda|P⊆Λ|P\\subseteq\\Lambda|"
    r"\\Lambda\s*\\supseteq\s*P|Λ\s*⊇\s*P"
)
C1_FORMULA_A = re.compile(
    r"\\Lambda\s*\\subseteq\s*P|Λ\s*⊆\s*P|"
    r"\\Lambda\([^)]*\)\s*\\sqsubseteq\s*P"
)


def _in_code_block(lines, i):
    """True neu dong i nam trong mot khoi code fence (``` ... ```)."""
    open_fence = False
    for j in range(i + 1):
        if lines[j].strip().startswith("```"):
            open_fence = not open_fence
    return open_fence


def check_c1(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if _in_code_block(lines, i - 1):
            continue
        # (a) nhan "Model A" + cong thuc Model B trong cung doan
        seg = "\n".join(lines[max(0, i - 2):i + 3])
        if C1_A_LABEL.search(seg) and C1_FORMULA_B.search(seg):
            ctx = section_context(lines, i - 1)
            if has_negation_near(lines, i - 1):
                continue
            if re.search(
                r"[ĐĐ]ính chính|đã sửa|Đã sửa|Phase 51|Phase 52|bản nháp|"
                r"trước đây|SAI|sai|Mô hình B dùng công thức|Model B|"
                r"REFUTED|bị gỡ|khác biệt|đối xứng|sai\.|"
                # tieu de muc "Dinh nghia mo hinh B" — cong thuc Model B o day la DUNG
                r"[ĐĐ]ịnh nghĩa mô hình B|Định nghĩa mô hình B|"
                # oracle A/B — ky hieu RIENG, khong phai mo hinh A/B
                r"Oracle A|Oracle B|oracle_forward|oracle_backward|"
                # oracle A/B la hai hien thuc cua cung mot ngu nghia Model A
                r"cùng một ngữ nghĩa",
                ctx,
            ):
                continue
            problems.append(
                "[%s] L%d [C1] — nhan 'Model A' di kem cong thuc Model B: %s"
                % (name, i, line.strip()[:150])
            )
        # (b) nhan "Model B" + cong thuc Model A trong cung doan
        if C1_B_LABEL.search(seg) and C1_FORMULA_A.search(seg):
            ctx = section_context(lines, i - 1)
            if has_negation_near(lines, i - 1):
                continue
            if re.search(
                r"[ĐĐ]ính chính|đã sửa|Đã sửa|Phase 51|Phase 52|bản nháp|"
                r"trước đây|SAI|sai|đối xứng|khác biệt|Mô hình A \(|"
                r"REFUTED|bị gỡ|Model A|dùng công thức",
                ctx,
            ):
                continue
            problems.append(
                "[%s] L%d [C1] — nhan 'Model B' di kem cong thuc Model A: %s"
                % (name, i, line.strip()[:150])
            )


# --- C2: khong nham amin voi amax -----------------------------------------
# Chi bao loi THAT khi "tinh amax" / "tom tat toi da" duoc gan nhan truc tiep
# voi chuc nang am tinh sound HOAC phai nham voi amin trong cung cau.
# "toi da hoa" (optimisation) KHONG phai la "tinh toi da" — phai loai tru.
C2_AMAX = re.compile(r"amax|tóm tắt\s*\*?\*?tối đa|tom tat toi da", re.I)
C2_AMAX_WORD = re.compile(r"\btối đa\b|\btoi da\b", re.I)
C2_FUNC = re.compile(r"âm tính sound|dương tính|truy vấn|chứng nhận|sound", re.I)


def check_c2(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if _in_code_block(lines, i - 1):
            continue
        if not C2_AMAX.search(line):
            continue
        # Loai tru: cau thuoc "toi da hoa" / "toi da nhat" — khong phai tom tat toi da.
        if C2_AMAX_WORD.search(line) and not C2_AMAX.search(line):
            continue
        seg = "\n".join(lines[max(0, i - 2):i + 4])
        if not C2_FUNC.search(seg):
            continue
        # Truong hop an toan: co tu phu dinh / canh bao trong doan.
        if re.search(
            r"không|Không|KHÔNG|loại bỏ|không dùng|không được dùng|"
            r"REFUTED|hỏng|sai|phá vỡ|giá của|về mặt toán học|"
            r"Đã sửa|đã sửa|Đính chính|đính chính|bản nháp|"
            r"không bảo toàn|vai trò|tránh|CẢNH BÁO|Cảnh báo|"
            r"phân biệt|Phân biệt|khác|so sánh|hỏng ở đâu|"
            r"Mô hình A dùng|giữ phần tử|ví dụ|Ví dụ|minh hoạ",
            seg,
        ):
            continue
        warnings.append(
            "[%s] L%d [C2] — kiem tra nham amin/amax: %s" % (name, i, line.strip()[:140])
        )



# --- C3: khong nham soundness voi completeness -----------------------------
# "sound" = khong bao gio tra FALSE sai.
# "complete" = khong bao gio tra TRUE sai.
# Khong duoc phep suy ra completeness tu soundness.
C3_PAT = re.compile(r"sound|đầy đủ|complete", re.I)
C3_BAD = re.compile(
    r"sound[^.\n]{0,80}(suy ra|do đó|cho nên|=>|\\Rightarrow|"
    r"vì vậy|dẫn đến|kéo theo)[^.\n]{0,60}"
    r"(complete|đầy đủ|không bỏ sót|không false negative)",
    re.I,
)


def check_c3(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not C3_BAD.search(line):
            continue
        ctx = section_context(lines, i - 1)
        if has_negation_near(lines, i - 1):
            continue
        if re.search(
            r"không|Không|KHÔNG|đã sửa|Đã sửa|Phase 51|Phase 52|bản nháp|"
            r"trước đây|sai|REFUTED|hỏng",
            ctx,
        ):
            continue
        problems.append(
            "[%s] L%d [C3] — co the suy ra completeness tu soundness: %s"
            % (name, i, line.strip()[:150])
        )


# --- C4: khong dung duong di rong ngoai dinh nghia da chot ------------------
C4_PAT = re.compile(r"đường đi rỗng|duong di rong|đường đi 0 cạnh|empty path", re.I)


def check_c4(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if _in_code_block(lines, i - 1):
            continue
        if not C4_PAT.search(line):
            continue
        ctx = section_context(lines, i - 1)
        if re.search(
            r"không rỗng|vô nghĩa|0/6|0 / 6|E-9|E-10|E-11|E-12|CEA-1|"
            r"quy ước|bắt buộc|phải|chốt|ít nhất một cạnh|"
            r"không tồn tại|đường đi một cạnh|"
            r"bật/tắt|chế độ bật|≥\s*1|>= 1|quy ước đường đi|"
            r"không dùng|Không dùng|KHÔNG",
            ctx,
        ):
            continue
        warnings.append(
            "[%s] L%d [C4] — nhoi 'duong di rong' nhung thieu dieu kien trong nganh: %s"
            % (name, i, line.strip()[:130])
        )


# --- C5: khong bien ket qua kiem thu huu han thanh chung minh tong quat -----
# Khong duoc phep viet "chung minh" / "chung minh duoc" cho ket qua may.
# Cac cum hay gap: "chung minh bang may", "da chung minh", "chung minh thuc nghiem".
C5_PAT = re.compile(
    r"chứng\s*minh\s*(bằng|qua)\s*(máy|machine|thực nghiệm|code|script|harness|"
    r"kiểm chứng|kiểm tra)",
    re.I,
)


def check_c5(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not C5_PAT.search(line):
            continue
        ctx = section_context(lines, i - 1)
        if re.search(
            r"không|Không|KHÔNG|chưa|Chưa|CHƯA|không phải|chỉ|duy nhất|"
            r"máy kiểm chứng|hợp lệ khi|điều kiện hữu hạn|"
            r"TESTED|MACHINE-CHECKED|giả thuyết|không thay thế|"
            r"Đã sửa|bản nháp|mẫu ngẫu nhiên|hữu hạn",
            ctx,
        ):
            continue
        problems.append(
            "[%s] L%d [C5] — co the bien kiem thu huu han thanh chung minh tong quat: %s"
            % (name, i, line.strip()[:150])
        )


# --- C6: khong dua tuyen ba novelty vuot qua bang chung ---------------------
# Chi bao loi THAT khi co TUYEN BA novelty (khong phai nhan tep/duong dan).
# Cac duong dan tep (vd `NOVELTY_AUDIT/...`) va tieu de muc KHONG phai tuy en ba.
C6_CLAIM = re.compile(
    r"chưa\s+(có\s+ai|ai\s+đã|công trình nào)|"
    r"đột phá|độc nhất vô nhị|chưa từng có|"
    r"lần đầu tiên trong|"
    r"(là|được xem là|được coi là)\s+(hoàn toàn\s+)?mới\b|"
    r"chưa\s+có\s+công trình",
    re.I,
)
# Duong dan tep / ten muc — phai bo qua.
C6_PATH = re.compile(r"`[^`]*`|NOVELTY|COUNTER_EVIDENCE|\.md|\.csv|kiểm toan tính mới", re.I)


def check_c6(t, name):
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not C6_CLAIM.search(line):
            continue
        if C6_PATH.search(line):
            continue
        seg = "\n".join(lines[max(0, i - 3):i + 4])
        if re.search(
            r"không|Không|KHÔNG|chưa chắc|chưa xác minh|giới hạn|"
            r"cần đối chiếu|chưa đối chiếu|chưa kiểm chứng|"
            r"đã sửa|bản nháp|trước đây|unverified|UNVERIFIED|"
            r"đã bị bác bỏ|REFUTED|phải đối chiếu|chưa có bằng chứng|"
            r"tuyên bố|giới hạn|không được nói|thận trọng|cẩn trọng|"
            r"đối chiếu|chưa có|không tuyên bố",
            seg,
        ):
            continue
        warnings.append(
            "[%s] L%d [C6] — kiem tra tuyen ba novelty vuot qua bang chung: %s"
            % (name, i, line.strip()[:140])
        )


# ==========================================================================
def main():
    mds = sorted(f for f in os.listdir(BASE) if f.endswith(".md"))
    for f in mds:
        p = os.path.join(BASE, f)
        t = read(p)
        if t is None:
            problems.append("[%s] KHONG DOC DUOC" % f)
            continue
        stats["files"] += 1
        stats["lines"] += t.count("\n") + 1
        # Xac nhat lai (muc do kien)
        check_tables(t, f)
        check_two_var(t, f)
        check_model_b(t, f)
        check_proven(t, f)
        check_soundness_claim(t, f)
        check_oracle_nonempty(t, f)
        check_numbers(t, f)
        # 6 lop nhat quan Phase 52
        check_c1(t, f)
        check_c2(t, f)
        check_c3(t, f)
        check_c4(t, f)
        check_c5(t, f)
        check_c6(t, f)

    print("=== PHASE 52 — QUET %d file Markdown trong %s ===" % (stats["files"], os.path.basename(BASE)))
    print("    Tong so dong: %d | So bang: %d" % (stats["lines"], stats["tables"]))
    print("    Lop nhat quan: C1 (Model A/B), C2 (amin/amax), C3 (sound/complete),")
    print("                   C4 (duong di rong), C5 (huu han -> tong quat), C6 (novelty)")
    if warnings:
        print("\n--- CANH BAO (%d) ---" % len(warnings))
        for w in warnings:
            print("  " + w)
    if problems:
        print("\n!!! VAN DE (%d):" % len(problems))
        for p in problems:
            print("  " + p)
        sys.exit(1)
    print("\nOK: khong phat hien mau thuan con lai.")


if __name__ == "__main__":
    main()
