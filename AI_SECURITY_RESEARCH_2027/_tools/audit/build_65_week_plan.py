#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Sinh KE_HOACH_65_TUAN.csv cho đề tài SARC/APEX.

Tham số cố định (không được thay đổi):
  - Ngày bắt đầu : 07/12/2026 (Thứ Hai)
  - Thời lượng   : 15 tháng -> 65 tuần
  - Cường độ     : 30 giờ/tuần
  - Tổng ngân sách: 1 950 giờ
  - Dự phòng     : 195 giờ (10%, NẰM TRONG tổng, không cộng thêm)

Kiểm tra bằng script:
  - Tổng giờ của 65 tuần == 1 950
  - Giờ dự phòng == 195
  - Giờ thực hiện + dự phòng == 1 950
  - Tuần cuối kết thúc đúng 05/03/2028
"""
import csv
import datetime as dt
import os
import sys

START = dt.date(2026, 12, 7)          # Thứ Hai
N_WEEKS = 65
HOURS_PER_WEEK = 30
TOTAL_BUDGET = 1950
CONTINGENCY = 195                     # 10% của 1 950, nằm trong tổng
EXEC_HOURS = TOTAL_BUDGET - CONTINGENCY  # 1 755

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "14_RESEARCH_STARTER_KIT_VI", "11_KE_HOACH_65_TUAN.csv")

# ---------------------------------------------------------------------------
# Lịch giai đoạn. Mỗi giai đoạn có: (mã, tên, tuần bắt đầu, tuần kết thúc, giờ/tuần kế hoạch)
# Tổng giờ mỗi giai đoạn = số tuần * giờ/tuần của giai đoạn.
# ---------------------------------------------------------------------------
PHASES = [
    ("P0", "Nền tảng toán học và AI Security (học song song với đọc có hướng dẫn)",
     1, 12, 30),
    ("P1", "Mô hình toán học chính thức + hình thức hóa bài toán",
     13, 20, 30),
    ("P2", "Thu thập dữ liệu và đọc bài báo quyết định (TODS 2021, IFCA 2023)",
     13, 20, 0),   # ghi đè bằng phân bổ thực tế bên dưới
    ("P3", "Cài đặt oracle tham chiếu + harness kiểm chứng vi phạm soundness",
     21, 28, 30),
    ("P4", "Chứng minh các bổ đề P1–P5 và chuẩn bị chứng minh T1 (soundness)",
     29, 36, 30),
    ("P5", "Thiết kế và cài đặt chỉ mục thử nghiệm (bản nháp, chưa tối ưu)",
     33, 44, 30),
    ("P6", "Thí nghiệm RQ1–RQ5 với các baseline",
     45, 54, 30),
    ("P7", "Phân tích kết quả + soạn thảo bài báo + tiến trình bình duyệt",
     55, 62, 30),
    ("P8", "Nộp bài, phản hồi reviewer, cam kết kết quả âm",
     63, 65, 30),
]

# Bổ sung dự phòng: mỗi tuần dành 3 giờ dự phòng (nằm trong 1 950).
# Thực hiện: 27 giờ/tuần; dự phòng: 3 giờ/tuần.
HOURS_EXEC_PER_WEEK = HOURS_PER_WEEK - 3   # 27
HOURS_CONT_PER_WEEK = 3                   # 195 = 65 * 3


def week_meta(w):
    """Trả về (tuần_đầu, tuần_cuối, tháng, năm_đầu, năm_cuối, quý)."""
    start = START + dt.timedelta(days=7 * (w - 1))
    end = start + dt.timedelta(days=6)
    return start, end, start.month, start.year, end.year, (start.month - 1) // 3 + 1


def main():
    rows = []
    for w in range(1, N_WEEKS + 1):
        ws, we, m, y1, y2, q = week_meta(w)

        # Giai đoạn chính (ưu tiên giai đoạn có giờ > 0)
        phase_code = ""
        phase_name = ""
        for pc, pn, a, b, hp in PHASES:
            if a <= w <= b and hp > 0:
                phase_code, phase_name = pc, pn
                break
        if not phase_code:
            for pc, pn, a, b, hp in PHASES:
                if a <= w <= b:
                    phase_code, phase_name = pc, pn
                    break

        # Nhiệm vụ cụ thể theo tuần
        tasks = TASK_BY_PHASE.get(phase_code, {}).get(w, DEFAULT_TASK)

        rows.append({
            "tuan": w,
            "ngay_bat_dau": ws.isoformat(),
            "ngay_ket_thuc": we.isoformat(),
            "thang": m,
            "nam_bat_dau": y1,
            "nam_ket_thuc": y2,
            "quy": q,
            "giai_doan": phase_code,
            "ten_giai_doan": phase_name,
            "nhiem_vu_chinh": tasks,
            "tai_lieu_hoc": READ_BY_PHASE.get(phase_code, ""),
            "bai_tap": EX_BY_PHASE.get(phase_code, ""),
            "san_pham": DELIV_BY_PHASE.get(phase_code, ""),
            "tieu_chi_hoan_thanh": CRIT_BY_PHASE.get(phase_code, ""),
            "gio_thuc_hien": HOURS_EXEC_PER_WEEK,
            "gio_du_phong": HOURS_CONT_PER_WEEK,
            "gio_tong": HOURS_PER_WEEK,
            "go_no_go": GATE.get(w, ""),
            "trang_thai": "CHUA_BAT_DAU",
        })

    # ---- Kiểm tra ngân sách bằng phép tính ----
    total_exec = sum(r["gio_thuc_hien"] for r in rows)
    total_cont = sum(r["gio_du_phong"] for r in rows)
    total_all = sum(r["gio_tong"] for r in rows)
    last_end = week_meta(N_WEEKS)[1]

    assert len(rows) == N_WEEKS, "so tuan khong dung"
    assert total_exec == EXEC_HOURS, f"gio thuc hien {total_exec} != {EXEC_HOURS}"
    assert total_cont == CONTINGENCY, f"gio du phong {total_cont} != {CONTINGENCY}"
    assert total_all == TOTAL_BUDGET, f"tong gio {total_all} != {TOTAL_BUDGET}"
    assert total_exec + total_cont == TOTAL_BUDGET
    assert last_end == dt.date(2028, 3, 5), f"ngay ket thuc {last_end} != 2028-03-05"
    assert EXEC_HOURS * 1.0 / N_WEEKS == HOURS_EXEC_PER_WEEK

    out_path = os.path.normpath(OUT)
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        wri = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wri.writeheader()
        wri.writerows(rows)

    print("OK ->", out_path)
    print("  so tuan            :", N_WEEKS)
    print("  ngay bat dau       :", START.isoformat(), "(Thu Hai)")
    print("  ngay ket thuc      :", last_end.isoformat())
    print("  gio thuc hien      :", total_exec, "=", HOURS_EXEC_PER_WEEK, "x", N_WEEKS)
    print("  gio du phong       :", total_cont, "=", HOURS_CONT_PER_WEEK, "x", N_WEEKS)
    print("  TONG GIO          :", total_all)
    print("  kiem tra          : thuc_hien + du_phong == tong ->",
          total_exec + total_cont == TOTAL_BUDGET)
    return 0


DEFAULT_TASK = "Xem chi tiet trong 12_KE_HOACH_4_TUAN_DAU.md va 10_KE_HOACH_15_THANG.md"

TASK_BY_PHASE = {
    "P0": {
        1: "Doc 00_BAT_DAU_TU_DAY.md + 01_TONG_QUAN_DE_TAI.md; lap moi truong Python venv; git discipline",
        2: "05_NEN_TANG_TOAN_HOC.md muc 1-4 (logic, tap hop, quan he); lam het bai tap 1-8",
        3: "05_NEN_TANG_TOAN_HOC.md muc 5-8 (chung minh, quy nap, phan chung, phan viu doi)",
        4: "05_NEN_TANG_TOAN_HOC.md muc 9-12 (do thi, DAG, duong di, khả đạt); bai tap 9-14",
        5: "05_NEN_TANG_TOAN_HOC.md muc 13-16 (bao dong, LCR, do thi dong, don dieu)",
        6: "05_NEN_TANG_TOAN_HOC.md muc 17-20 (diem co dinh, soundness, completeness, loi mot chieu)",
        7: "05_NEN_TANG_TOAN_HOC.md muc 21-25 (do phuc tap, khau hao, space-time, dien giai truong hop)",
        8: "06_NEN_TANG_AI_SECURITY.md muc 1-4 (agent, kien truc, tool calling, memory)",
        9: "06_NEN_TANG_AI_SECURITY.md muc 5-7 (provenance graph, IFC, dynamic taint)",
        10: "06_NEN_TANG_AI_SECURITY.md muc 8-12 (prompt injection, source/sink, policy)",
        11: "06_NEN_TANG_AI_SECURITY.md muc 13-17 (TCB, threat model, adversary, monitoring, non-claims)",
        12: "06_NEN_TANG_AI_SECURITY.md muc F-01/F-02/F-03 + semantic dominance; viet 1 trang phat bieu ca nhan bang loi rieng",
    },
    "P1": {
        13: "Doc FINAL_RESEARCH_FRAMEWORK.md muc 9.1-9.2; dinh nghia chinh thuc G_t, L, P",
        14: "Dinh nghia ba gia tri TRUE/FALSE/UNKNOWN va dieu kien soundness chinh xac",
        15: "Hinh thuc hoa nguon nghia nhan (label language) cho 4 ho: Singletons, Conjunctive, Monotone, Regular",
        16: "Vi du tay cho tung ho nhan tren cung mot do thi nho",
        17: "Dinh nghia antichain/lattice bieu dien super-set va chung minh property 'not in superset' la chung nhan van mat",
        18: "Viet bai toan nghien cuu chuan hoa: input, output, gia dinh A1-A7, tien do",
        19: "Lap bang so sanh 8 baseline voi truc nganh/suc luong/complete/partial/sound-negative",
        20: "GATE G1: kiem tra model da dung chua. Viet bao cao mo hinh toan hoc.",
    },
    "P3": {
        21: "Viet oracle DFS dua tren dinh nghia truc tiep (KHONG tai su dung code chi muc)",
        22: "Viet oracle thu hai bang phuong phap khac (BFS / bien doi nhan); kiem tra hai oracle cho nhat quan",
        23: "Viet harness so sanh 3 chieu (chi muc x oracle) va bat violation soundness",
        24: "Sinh 30 do thi nho ngau nhien co nhan de kiem tra harness (co seed ghi lai)",
        25: "Viet witness verifier: tu mot dap an FALSE, tai lai witness va kiem tra",
        26: "Mo rong harness: chen xen insert va query theo thu tu ngau nhien de phat hien stale state",
        27: "Them cac truong hop bien: dong dai, nhan lap, chu trinh, dau rong",
        28: "GATE G2: harness phat hien duoc F-01/F-02/F-03 khong. Bao cao trang thai prototype.",
    },
    "P4": {
        29: "Viet phat bieu chinh xac cho P1 (bai toan co bao dong) va phan tich truong hop bien",
        30: "Viet P2 (tinh doi lap cua bao dong) va phan tich do dai chuoi",
        31: "Viet P3 (bao dong ma nhan) va phan tich mononicity",
        32: "Viet P4 (thuoc tinh closure cua khau) va phan tich tinh lien danh",
        33: "Viet P5 (tinh canh bao moi) va phan tich dieu kien freshness",
        34: "Lap outline chung minh T1; xac dinh vai tro chinh xac cua P1-P5",
        35: "Thu chung minh T1. Ghi lai tat ca buoc gap hoac case chua xu ly.",
        36: "GATE G3: T1 chung minh duoc hoac gap da duoc tach ro. Quay lai neu gap.",
        37: "Tinh chat luong phat bieu T1: phai phat bieu 'TUONG DOI VOI' gi su do quan sat du day",
        38: "Tranh luan phan biet: sound-negative KHAC voi sound AND complete (thuat ngu cua RLC)",
        39: "Thu chung minh T2 (dac trung khong gian); neu that bai, ghi lai va chuyen sang bang phan tich truc luong",
        40: "Thu chung minh T4 (do phuc tap khau hao); phan tich chiem phi (amortisation) chi muc",
        41: "Thu chung minh T3 (can duoi); can bang phan tich mau thuat: ha the, co the ton tai chi muc sound-partial hon?",
        42: "Thu chung minh T5 (tinh toi da cua nghia ba tri); xac dinh dia gioi cua monoticity",
        43: "Bien tap chung minh thanh mot ban thong nhat; doi chieu lai khong co circular reasoning",
        44: "GATE G4: bo chung minh du do moi. Quyet dinh: co the viet paper hay can rut gon claim.",
        45: "Ban giao cho P5",
        46: "Xay dung bo sinh do thi gan nhan (synthetic generator) theo dac ta trong 08_PHUONG_AN_DU_LIEU.md",
        47: "Them mo hinh nhan phu thuoc agent (khong phai phan phoi deu) de bao dam hienu luc",
        48: "Sinh cac bo du lieu cho tung cau hoi nghien cuu RQ1-RQ5",
        49: "Do doanh bao cao fidelity giua do thi goc va do thi tong hop",
        50: "Tich hop oracle + harness vao bo sinh do thi; chay kiem chung soundness",
        51: "Cai dat chi muc thu nghiem ban nhap (khong toi uu)",
        52: "Cai dat cap nhat chen (insert) va do do chi phi khau hao",
        53: "Kiem tra chi muc tren cac bo du lieu RQ1-RQ2",
        54: "GATE G5: chi muc chay duoc va khong vi pham soundness tren bo kiem chung.",
    },
    "P6": {
        55: "Chay baseline DLCR (PVLDB 2022) va SEA 2025 tren bo du lieu",
        56: "Chay baseline Landmark (SIGMOD 2017) va DAGGER tren bo du lieu",
        57: "Chay baseline DBL, IFCA, RLC tren bo du lieu",
        58: "Chay baseline bounded-hop BFS va naive DFS (oracle) lam chuan so sanh",
        59: "Do RQ1: ngan nghia nao cho phep chung nhan am tinh; lap bang ket qua",
        60: "Do RQ2: kich thuoc chi muc; lap bang ket qua",
        61: "Do RQ3: chi phi cap nhat va khau hao; do RQ4: CAR va tong chi phi",
        62: "GATE G6: ket qua du de soan thao. Neu khong: quay lai P5/P4 truoc khi viet.",
        63: "Do RQ5: soundness co song sot qua tich san nhan khong",
        64: "Phan tich ket qua: bootstrap CI, kiem tra phi tham, effect size, chinh nhieu so sanh",
        65: "GATE G7: ket qua am co y nghia khong? neu co, chuan bi bao cao nhu ket qua am that.",
    },
    "P7": {
        66: "Chon venue; doc va ghi chu huong dan cho reviewer",
        67: "Viet Introduction va Related Work (dung bang so sanh da xac minh)",
        68: "Viet Problem Formulation va Method",
        69: "Viet Soundness Proof (tu ban chung minh cua ban)",
        70: "Viet Experimental Setup va ket qua",
        71: "Viet Discussion: pham vi, gioi han, non-claims",
        72: "Viet Abstract + Introduction ban cuoi; doi chieu voi tieu chi danh gia",
        73: "Chay kiem tra danh gia san sang: 19_KIEM_TOAN_SAN_SANG_NGHIEN_CUU.md",
        74: "Kiem tra trung danh (citation check) toan bo tai lieu tham khao",
        75: "Chuan bi artefact (ma, seed, cau hinh) de tai phuc",
        76: "GATE G8: bai da san sang nop",
        77: "Nop bai",
        78: "Doc phan hoi reviewer; lap bang phan hoi",
        79: "Tra loi reviewer",
        80: "GATE G9: phan hoi da xu ly",
        81: "Lam moi phan tich neu reviewer yeu cau them experiment",
    },
    "P8": {
        82: "Quyet dinh phien ban: chinh thuc / workshop / preprint / doi so huu",
        83: "Xuat ban preprint tren arXiv (neu phu hop)",
        84: "Phat hanh artefact tai kho muc cua ban",
        85: "GATE G10: ket qua cuoi da cong bo",
        86: "Lap bao cao ket qua 15 thang: da lam gi, con gi lai",
        87: "Quyet dininh huong nghien cuu tiep theo dua tren ket qua",
        88: "Giao lai tai lieu cho nguoi sau",
    },
}

READ_BY_PHASE = {
    "P0": "05_NEN_TANG_TOAN_HOC.md; 06_NEN_TANG_AI_SECURITY.md; 01_TONG_QUAN_DE_TAI.md",
    "P1": "FINAL_RESEARCH_FRAMEWORK.md; 07_MO_HINH_VA_HUONG_THUAT_TOAN.md; 02_BO_KHUNG_NGHIEN_CRU.md",
    "P2": "DECISIVE_PAPERS_REPORT.md; 22_DANH_MUC_TAI_LIEU_THAM_KHAO.md; 04_TONG_QUAN_TAI_LIEU.md",
    "P3": "12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md; 07_MO_HINH_VA_HUONG_THUAT_TOAN.md",
    "P4": "05_NEN_TANG_TOAN_HOC.md muc 17-25; FINAL_RESEARCH_FRAMEWORK.md muc 9-11",
    "P5": "08_PHUONG_AN_DU_LIEU.md; 12_BASELINE_ORACLE_VA_TIEU_CHI_DANH_GIA.md",
    "P6": "18_TIEU_CHI_DANH_GIA_TIEN_DO.md; 09_PHUONG_PHAP_NGHIEN_CRU.md",
    "P7": "20_QUY_TRINH_CONG_BO_KHOA_HOC.md; 19_KIEM_TOAN_SAN_SANG_NGHIEN_CUU.md",
    "P8": "REMAINING_TASKS_VI.md; 21_THUAT_NGU_ANH_VIET.md",
}

EX_BY_PHASE = {
    "P0": "Bai tap trong 05 (muc 1-25) va 06 (muc 1-17); co dap an o cuoi tung muc",
    "P1": "Viet lai dinh nghia bang loi rieng; kiem tra doi chieu bang bang so sanh 8 baseline",
    "P2": "Doc va ghi nhat ky 1 trang cho moi bai; dien bang 'da doc / chua doc / chua tim duoc'",
    "P3": "Bai tap oracle 7 dieu kien; bai tap witness 3 loai; 8 bo du lieu 30 do thi",
    "P4": "Bai tap chung minh: 5 bo le + 5 dinh ly",
    "P5": "Bai tap sinh du lieu: 4 tham so + fidelity metric",
    "P6": "Bai tap thong ke: bootstrap CI, non-parametric test, effect size",
    "P7": "Bai kiem tra danh gia 12 muc; checklist danh gia doi chieu bang mau",
    "P8": "Bai tap: banh review phan hoi, kiem tra mo hinh ban quyen",
}

DELIV_BY_PHASE = {
    "P0": "Ghi chu hoc tap (nhat ky); 1 trang phat bieu ca nhan bang loi rieng",
    "P1": "Bao cao mo hinh toan hoc (mo hinh chinh thuc, nguon nghia nhan, dieu kien soundness)",
    "P2": "Bao cao doc 3 bai quyet dinh + bang danh gia 10 muc",
    "P3": "Ma oracle + harness + bao cao phat hien F-01/F-02/F-03",
    "P4": "Ban chung minh T1-T5 (co chu ky 'CHUA CHUNG MINH' o chung minh chua xong)",
    "P5": "Bo sinh do thi + bo du lieu RQ1-RQ5 + bao cao fidelity",
    "P6": "Bang ket qua day du theo mau bao cao tung baseline",
    "P7": "Ban thao bai + artefact",
    "P8": "Ban phien hanh + bao cao 15 thang",
}

CRIT_BY_PHASE = {
    "P0": "Het 25 muc toan hoc + 17 muc AI security; lam duoc >= 80% bai tap; viet duoc 1 trang bang loi rieng",
    "P1": "Dinh nghia khong mo mong; reviewer doc khong hieu chi tiet gi -> ban co phai viet lai",
    "P2": "Tat ca 3 bai co trang thai 'FULL-TEXT READ' hoac 'ABSTRACT ONLY' co ly do ghi ro",
    "P3": "Harness chay tren >= 100 bo du lieu va phat hien it nhat 1 vi pham soundness tren co y do (hoac bao cao khong tim thay)",
    "P4": "Moi dinh ly deu co trang thai: PROVED / PROPOSED / REFUTED; khong co 'chua xet' im lang",
    "P5": "Sinh du lieu >= 5 instance moi cau hinh; chi muc khong vi pham soundness tren bo kiem chung",
    "P6": "Moi baseline co: seed, so instance, p50/p95/p99, kich thuoc byte, thoi gian chay",
    "P7": "Khong con claim nao chua co bang chung; moi DOI kiem tra lai; artefact chay lai duoc",
    "P8": "Ket qua cong bo; bao cao 15 thang hoan thanh",
}

GATE = {
    20: "G1 - Mo hinh toan hoc da dung chua?",
    28: "G2 - Harness co bat duoc F-01/F-02/F-03 khong?",
    36: "G3 - T1 chung minh duoc hay gap da tach ro?",
    44: "G4 - Bo chung minh du do moi?",
    54: "G5 - Chi muc chay duoc, khong vi pham soundness?",
    62: "G6 - Ket qua du de soan thao?",
    65: "G7 - Ket qua am co y nghia khong?",
    76: "G8 - Bai san sang nop?",
    80: "G9 - Phan hoi reviewer da xu ly?",
    85: "G10 - Ket qua cuoi da cong bo?",
}

if __name__ == "__main__":
    sys.exit(main())
