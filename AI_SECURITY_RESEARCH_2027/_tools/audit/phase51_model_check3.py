"""Phase 51 - Phan 3: xac minh lai hai ket luat dang nghi ngo.

(1) Tom tat downward-closed: co lam DUNG ca 'sieu xap xi' va 'kiem tra duong' khong?
    Lan truoc co dong in hard-code "0 sai" trong khi so dem la 2398 -- phai kiem lai.

(2) Model B voi tom tat TOI DA: ket luat 'sai 0/5000' co that khong?
    Cac truong hop 'sai' phai duoc ghi lai va phan tich.
"""
from __future__ import annotations

import itertools
import random
from typing import FrozenSet, Set

LabSet = FrozenSet[str]


def amax(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(a < b for b in f)}


def amin(f: Set[LabSet]) -> Set[LabSet]:
    return {a for a in f if not any(b < a for b in f)}


def check_downward() -> None:
    print("=" * 74)
    print("(1) TOM TAT DOWNWARD-CLOSED -- kiem chung lai")
    print("=" * 74)
    labels = ["a", "b", "c"]
    all_subsets = {frozenset(c) for k in range(len(labels) + 1)
                   for c in itertools.combinations(labels, k)}
    rng = random.Random(990)
    err_check = 0
    err_super = 0
    example = None
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        S = frozenset(rng.sample(labels, rng.randint(0, 3)))
        truth = any(p <= S for p in fam)
        down = {C for C in all_subsets if any(C <= p for p in fam)}
        # (a) kiem tra duong: S ∈ down  <=>  ton tai duong di thoa S
        if (S in down) != truth:
            err_check += 1
            if example is None:
                example = (fam, S, truth, sorted(map(sorted, down)), S in down)
        # (b) sieu xap xi: moi Lambda(pi) ∈ down
        if not all(p in down for p in fam):
            err_super += 1
    print(f"  (a) Sai khi kiem tra duong 'S ∈ down': {err_check} / 5000")
    print(f"  (b) Sai khi sieu xap xi 'Lambda(pi) ∈ down': {err_super} / 5000")
    if example:
        fam, S, truth, down, in_down = example
        print()
        print("  VI DU phan biet:")
        print(f"    tap nhan duong di = {[sorted(x) for x in sorted(fam, key=sorted)]}")
        print(f"    S = {sorted(S)}")
        print(f"    su that: ton tai duong di thoa S = {truth}")
        print(f"    down-closed = {down}")
        print(f"    S ∈ down ? {in_down}")
        print()
        print("    Nhan xet: 'S ∈ down' nghia la TON TAI C ⊆ Lambda(pi) voi C = S.")
        print("    Nhung dieu kien 'duong di thoa S' la Lambda(pi) ⊆ S -- CHIEU NGHICH DAO!")
        print("    => 'ton tai tap nhan duong di ⊆ S' (C nho, ⊆ S) KHONG phai 'S ⊆ Lambda(pi)'.")
    print()
    print("  => KET LUUN: tom tat downward-closed theo dinh nghia 'C ⊆ Lambda(pi)'")
    print("     KHONG phai la tuong duong cua dieu kien 'Lambda(pi) ⊆ S'.")
    print("     Do do dinh nghia do SAI cho muc tieu kiem tra duong.")


def check_downward_correct() -> None:
    print()
    print("=" * 74)
    print("(1b) TOM TAT DOWNWARD-CLOSED -- dinh nghia DUNG")
    print("=" * 74)
    print("  Dinh nghia dung cho muc tieu 'kiem tra duong':")
    print("    S[v] = { C ⊆ L : TON TAI duong di pi tu v voi Lambda(pi) ⊆ C }")
    print("  Tuc: C la tap nhan duoc PHEP ma van co duong di nam trong C.")
    print("  Day la tap UPWARD-CLOSED (superset-closed) theo bao ham.")
    print()
    labels = ["a", "b", "c"]
    all_subsets = {frozenset(c) for k in range(len(labels) + 1)
                   for c in itertools.combinations(labels, k)}
    rng = random.Random(990)
    err_check = err_super = 0
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        S = frozenset(rng.sample(labels, rng.randint(0, 3)))
        truth = any(p <= S for p in fam)
        up = {C for C in all_subsets if any(p <= C for p in fam)}
        if (S in up) != truth:
            err_check += 1
        if not all(p in up for p in fam):
            err_super += 1
    print(f"  (a) Sai khi kiem tra duong 'S ∈ up': {err_check} / 5000")
    print(f"  (b) Sai khi sieu xap xi 'Lambda(pi) ∈ up': {err_super} / 5000")
    print()
    print("  => Dinh nghia UPWARD-CLOSED la dung cho ca hai muc:")
    print("     (i)  sieu xap xi: moi Lambda(pi) ∈ S[v]")
    print("     (ii) kiem tra duong: S ∈ S[v]  <=>  ton tai duong di thoa S")
    print()
    print("  DO DONG cua upward-closed:")
    print("    S[v] chua TAT CA tap nhan duoc phep ma van co duong di.")
    print("    => |S[v]| ≤ 2^sigma. Khong phai antichain; Sperner khong ap dung.")
    print()
    print("  NHUNG: co phai antichain duoc rut gon duoc khong?")
    print("    Antichain {tap nhan toi DA cua duong di} + downward-closed")
    print("    = tap nhan toi DA + moi tap nhan CON chua no.")
    print("    Vi du: duong di {public,secret} -> tom tat {public,secret},")
    print("           {public}, {secret}, {}")
    print("    Kiem tra S={public}: 'S ∈ tom tat' ? CO -> dung (duong di {public} thoa).")


def check_model_b_maximal() -> None:
    print()
    print("=" * 74)
    print("(2) MODEL B voi tom tat TOI DA -- ket luat 'sai 0/5000' co that khong?")
    print("=" * 74)
    labels = ["a", "b", "c"]
    rng = random.Random(4242)
    err = 0
    examples = []
    for _ in range(5000):
        P = frozenset(rng.sample(labels, rng.randint(0, 2)))
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        truth = any(P <= p for p in fam)
        mx = amax(fam)
        got = any(P <= a for a in mx)
        if got != truth:
            err += 1
            if len(examples) < 3:
                examples.append((P, fam, truth, mx, got))
    print(f"  Model B, tom tat TOI DA, kiem tra 'P ⊆ A': sai {err} / 5000")
    for P, fam, truth, mx, got in examples:
        print(f"    P={sorted(P)} fam={[sorted(x) for x in sorted(fam, key=sorted)]} "
              f"truth={truth} got={got} max={[sorted(x) for x in sorted(mx, key=sorted)]}")
    print()
    print("  PHAN TICH:")
    print("  'ton tai duong di chua P'  <=>  'ton tai tap nhan toi DA A ⊇ P'.")
    print("  Vì: duong di chua P <=> Lambda ⊇ P <=> ton tai A (toi da) chua P.")
    print("  Tap nhan toi DA cua duong di la tap LON nhat, nen P ⊆ A cho A toi da")
    print("  DUNG khi ton tai duong di nao chua P.")
    print("  => VOI P LA TAP BAT BUOC CO DINH, tom tat TOI DA CO THE DUNG!")
    print()
    print("  NHUNG: kiem tra la 'P ⊆ A' cho A = tap toi da -- DUNG, nhung")
    print("  phai so voi TAT CA phan tu cua tom tat, va chi khi P la tap CU THE.")
    print("  Tinh phuc tap: neu P thay doi, tom tat co dung khong?")
    rng = random.Random(777)
    err_multi = 0
    for _ in range(5000):
        fam = {frozenset(rng.sample(labels, rng.randint(0, 3)))
               for _ in range(rng.randint(1, 4))}
        P1 = frozenset(rng.sample(labels, rng.randint(0, 2)))
        P2 = frozenset(rng.sample(labels, rng.randint(0, 2)))
        mx = amax(fam)
        t1 = any(P1 <= p for p in fam)
        t2 = any(P2 <= p for p in fam)
        g1 = any(P1 <= a for a in mx)
        g2 = any(P2 <= a for a in mx)
        if (g1 != t1) or (g2 != t2):
            err_multi += 1
    print(f"  Kiem tra voi HAI tap P khac nhau tren cung tom tat: sai {err_multi} / 5000")
    print()
    print("  => KET LUUN CORRECTED:")
    print("     Model B voi tom tat {tap nhan TOI DA} co the DUNG cho kiem tra 'duong di")
    print("     chua tap nhan bat buoc P', VOI DIEU KIEN P la tap CU THE (khong phai")
    print("     tap nhieu) va chinh sach P DUNG.")
    print("     Cac do kho con lai: (i) do kho NP-complete cua path-contains khi P")
    print("     la tap nhieu hoac co nhan cam; (ii) chi phi kiem tra la O(|S[v]| * |P|)")
    print("     thay vi O(1) nhieu; (iii) khi P la tap nhieu, phai so sanh TUNG cap.")


if __name__ == "__main__":
    check_downward()
    check_downward_correct()
    check_model_b_maximal()
    print()
    print("=" * 74)
    print("HET PHAN 3")
    print("=" * 74)
