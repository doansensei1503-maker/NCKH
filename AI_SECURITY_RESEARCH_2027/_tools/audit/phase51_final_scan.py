# -*- coding: utf-8 -*-
"""
Phase 51 -- quet nhat quan cuoi (v4): kiem tra khong con mau thuan giua cac
dinh nghia toan hoc sau khi dong bo vong 3.

Nguyen tac:
  - Moi quy tac xet tren NGANH (section) chua dong dang xet, khong chi 1 dong.
  - Bo qua dau '|' nam trong code span (`...`) va math.
  - Phan biet kiem tra 'khang dinh' vs 'phu dinh' trong viec phat hien
    tuyen ba sai ve soundness.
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


def read(p):
    with io.open(p, "rb") as f:
        raw = f.read()
    for enc in ("utf-8-sig", "utf-8"):
        try:
            return raw.decode(enc).replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError:
            continue
    return None


# --------------------------------------------------------------------------
def code_mask(line):
    """Thay the code span va math inline bang khoang trang."""
    s = list(line)
    for pat in (r"`[^`]*`", r"\\\(.*?\\\)"):
        for m in re.finditer(pat, line):
            for i in range(m.start(), m.end()):
                s[i] = " "
    return "".join(s)


def section_context(lines, i, back=30, fwd=8):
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
    r"Định nghĩa mô hình B|Mô hình B dùng công thức"
)


def has_negation_near(lines, i, window=3):
    """True neu co cum phu dinh trong `window` dong truoc HOAC trong dong dang xet
    va 2 dong ke tiep (do cau vanh bao co the viet ngan sau dong so)."""
    lo = max(0, i - window)
    hi = min(len(lines), i + 3)
    seg = "\n".join(lines[lo:hi])
    return bool(re.search(NEGATION_NEAR, seg))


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
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith("|"):
                m2 = code_mask(lines[j])
                if m2.count("|") != npipe:
                    problems.append(
                        "[%s] L%d — bang lech so cot (dong %d: %d pipe, dong %d: %d pipe)"
                        % (name, j + 1, start + 1, npipe, j + 1, m2.count("|"))
                    )
                    break
                j += 1
            i = j
            continue
        i += 1


def check_two_var(t, name):
    """S+/S- chi duoc phep xuat hien trong nhan 'dinh chinh' / 'lich su'."""
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not re.search(r"S\^\{\+\}|S\^\{-\}", line):
            continue
        ctx = section_context(lines, i - 1)
        if has_negation_near(lines, i - 1):
            continue
        if re.search(
            r"[ĐĐ]ính chính|Phase 51|bản nháp|trước đây|vòng [123]|"
            r"ĐÃ TRẢ LỜI|thừa|không cần|thiết kế hai biến|Vòng 1|"
            r"SD-2|trong bản|ở vòng|Kiểm chứng lại|"
            r"không phải trên|\*\*không\*\* phải",
            ctx,
        ):
            continue
        problems.append(
            "[%s] L%d — tham chieu hai bien tom tat S+/S- ngoai nhan dinh chinh: %s"
            % (name, i, line.strip()[:150])
        )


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
                "[%s] L%d — so lieu cu %s: %s" % (name, i, label, line.strip()[:130])
            )


def check_model_b(t, name):
    """Cong thuc Model B (P ⊆ Λ) khong duoc gan nhan 'Model A'.

    Ngoai le: file kiem toan (SEMANTIC_CONSISTENCY_AUDIT.md) — tai do cac cong thuc
    Model B xuat hien trong muc 'Mo ta mau thuan', va phai duoc gan nhan ro rang.
    """
    if name == "SEMANTIC_CONSISTENCY_AUDIT.md":
        return
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not re.search(r"P\s*\\subseteq\s*\\Lambda|P⊆Λ", line):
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
            "[%s] L%d — cong thuc Model B gan nhan 'Model A': %s"
            % (name, i, line.strip()[:150])
        )


def check_proven(t, name):
    for i, line in enumerate(t.split("\n"), 1):
        for m in re.finditer(r"PROVEN", line):
            pre = line[max(0, m.start() - 12):m.start()]
            post = line[m.end():m.end() + 12]
            if pre.upper().endswith("UN"):
                continue
            if post.upper().startswith("ANCE"):
                continue
            if re.search(r"UNPROVEN|PROPOSED|không|chưa|Không", line):
                continue
            warnings.append(
                "[%s] L%d — 'PROVEN' canh bao: %s" % (name, i, line.strip()[:130])
            )


def check_soundness_claim(t, name):
    """Khong duoc tuyen bo TU tom tat toi da (sieu xap xi) suy ra am tinh sound."""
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
            r"Phase 51|vòng [123]|ĐÃ|không dùng|không được dùng|"
            r"quy ước|chốt|N-17|chuẩn hoá|"
            r"vì sao|Điều kiện bổ sung|Bảng so sánh|[ĐĐ]ịnh nghĩa|"
            r"Phân tích|hiệu chỉnh",
            ctx,
        ):
            continue
        problems.append(
            "[%s] L%d — co the tuyen bo tom tat toi da suy ra am tinh sound: %s"
            % (name, i, line.strip()[:150])
        )


def check_nonempty_paths(t, name):
    """Neu noi den duong di rong, phai co dieu kien khong rong trong cung nganh."""
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if "đường đi rỗng" not in line:
            continue
        ctx = section_context(lines, i - 1)
        if re.search(
            r"không rỗng|vô nghĩa|0/6|0 / 6|E-9|E-10|E-11|E-12|"
            r"quy ước|bắt buộc|phải|chốt|ít nhất một cạnh|"
            r"không tồn tại|đường đi một cạnh|"
            r"bật/tắt|chế độ bật",
            ctx,
        ):
            continue
        warnings.append(
            "[%s] L%d — nhoi 'duong di rong' nhung thieu dieu kien trong nganh: %s"
            % (name, i, line.strip()[:130])
        )


def check_oracle_nonempty(t, name):
    """Pseudocode oracle phai tuan le quy uoc duong di KHONG rong (>= 1 canh).

    Bat ky dong nao kiem tra `v == t` va tra TRUE phai co dieu kien so canh > 0;
    dong nao `u == s` va tra TRUE trong oracle nguoc phai tuong lai.
    """
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        m = re.search(r"if\s+([a-z])\s*==\s*([a-z])\s*:\s*return\s+TRUE", line)
        if not m:
            continue
        a, b = m.group(1), m.group(2)
        # Audit report trich nguyen mang "code loi" de minh hoa -> khong phai loi that.
        if name == "SEMANTIC_CONSISTENCY_AUDIT.md":
            continue
        # dieu kien so canh phai xuat hien tren cung dong HOAC trong 3 dong truoc
        seg = "\n".join(lines[max(0, i - 3):i])
        # Oracle nguoc (duyet tu t): nhanh da cong nhan truoc khi so sanh
        # => so canh >= 1 dc cam bao truc tiep, khong can dieu kien rieng.
        if re.search(r"Λ'\s*←|Λ'\s*=|tích luỹ|labels?\s*added|in_edges", seg):
            continue
        if re.search(r"[≥>=]{1,2}\s*1|>\s*0|\bk\b|\bc\b|so canh|non-?empty|không rỗng", seg):
            continue
        warnings.append(
            "[%s] L%d — oracle tra TRUE cho duong di rong (thieu dieu kien so canh >= 1): %s"
            % (name, i, line.strip()[:130])
        )


def check_amin_universal(t, name):
    """Moi phat bieu 'tieu chuan' ve tom tat phai dung bien amin hoac upward-closed."""
    lines = t.split("\n")
    for i, line in enumerate(lines, 1):
        if not re.search(r"tóm tắt", line):
            continue
        if not re.search(r"tối đa|siêu xấp xỉ|amax", line):
            continue
        if not re.search(r"âm tính sound|dương tính|truy vấn", line):
            continue
        ctx = section_context(lines, i - 1)
        # bo qua neu co TU PHU DINH (khong cho / khong suy ra / khong du cho...)
        if has_negation_near(lines, i - 1):
            continue
        if re.search(
            r"Đã sửa|đã sửa|sai|Phase 51|[ĐĐ]ính chính|bản nháp|trước đây|"
            r"vòng [123]|N-17|dùng nhầm|Dùng nhầm|bị lấy làm cơ sở|chiều ngược|"
            r"nhưng gọi là|ghi nhãn sai|nhãn sai",
            ctx,
        ):
            continue
        warnings.append(
            "[%s] L%d — kiem tra: %s" % (name, i, line.strip()[:140])
        )


def main():
    mds = sorted(f for f in os.listdir(BASE) if f.endswith(".md"))
    for f in mds:
        p = os.path.join(BASE, f)
        t = read(p)
        if t is None:
            problems.append("[%s] KHONG DOC DUOC" % f)
            continue
        check_tables(t, f)
        check_two_var(t, f)
        check_numbers(t, f)
        check_model_b(t, f)
        check_proven(t, f)
        check_soundness_claim(t, f)
        check_nonempty_paths(t, f)
        check_oracle_nonempty(t, f)
        check_amin_universal(t, f)

    print("=== QUET %d file Markdown trong %s ===" % (len(mds), os.path.basename(BASE)))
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
