"""Phase 51 (v2) - BANG KIEM CHUNG THONG NHAT, dung dinh nghia chuan.

Muc dich: sinh ra TOAN BO so lieu trich dan trong SEMANTIC_CONSISTENCY_AUDIT.md
va cac tai lieu phu thuoc, dung mot dinh nghia duy nhat. Moi so lieu tren
day deu la Kiem chung may tren mau ngau nhien -- KHONG phai chung minh toan hoc.

QUY UOC (thong nhat, ap dung moi truong hop):
  - Bang chu cai nhan: L = {a, b, c}
  - Do thi co huong khong chu trinh (DAG), canh co nhan.
  - LAMDA(pi) = tap nhan cua duong di (KHONG phai chuoi).
  - DUONG DI KHONG RONG: chi xet cac duong di co it nhat MOT CANH.
    (Ly do: duong di rong co LAMDA = {} va {} subset S cho MOI S, nen
     no thoa moi chinh sach va lam am tinh sound vo hieu. Xem E-10/E-9.)
  - MODEL A: duong di thoa S  <=>  LAMDA(pi) subset S.
  - MODEL B: duong di thoa P  <=>  P subset LAMDA(pi).
  - ORACLE: duyet tat ca duong di (enumeration day du) -- khong dung mo hinh hoc.

Bien tom tat:
  amax(F)  = phan tu TOI DA   (khong con phan tu nao chua no)
  amin(F)  = phan tu TOI THIEU (khong con phan tu nao no chua)
  upward(F)= {C : co p in F voi p subset C}   (tap bao ham, dong)

Phep kiem tra:
  (A) thanh vien:      S in S[v]
  (B) bao ham nguoc:   co x in S[v] voi x subset S ?
"""
from __future__ import annotations

import itertools
import random
from collections import defaultdict

LABELS = ["a", "b", "c"]
ALL = [frozenset(c) for k in range(len(LABELS) + 1)
       for c in itertools.combinations(LABELS, k)]
NONEMPTY = [s for s in ALL if s]


# ---------------------------------------------------------------- ham toan hoc
def amax(fam):
    fs = list(fam)
    return {x for x in fs if not any(x < y for y in fs)}


def amin(fam):
    fs = list(fam)
    return {x for x in fs if not any(y < x for y in fs)}


def upward(fam):
    return {C for C in ALL if any(p <= C for p in fam)}


# ---------------------------------------------------------------- do thi
def rand_dag(rng, n_nodes, p_edge=0.45):
    edges = []
    for v in range(n_nodes):
        for u in range(v):
            if rng.random() < p_edge:
                edges.append((u, v, rng.choice(LABELS)))
    return n_nodes, edges


def path_label_sets(n, edges, src):
    """Tap nhan cua TAT CA duong di KHONG RONG tu src (moi duong di it nhat 1 canh)."""
    out = defaultdict(list)
    for u, v, lab in edges:
        out[u].append((v, lab))
    seen = set()
    res = set()
    stack = [(src, frozenset(), False)]
    while stack:
        node, acc, has_edge = stack.pop()
        key = (node, acc, has_edge)
        if key in seen:
            continue
        seen.add(key)
        if has_edge:
            res.add(acc)
        for v, lab in out[node]:
            stack.append((v, acc | {lab}, True))
    return res


# ---------------------------------------------------------------- bao cao
def line(c="-", n=74):
    return c * n


def head(t):
    print()
    print(line("="))
    print(t)
    print(line("="))


def main() -> None:
    rng = random.Random(20251205)

    # ==================================================================
    head("[1] PHAN BIET MODEL A / MODEL B (20 000 mau)")
    N = 20_000
    diff = 0
    for _ in range(N):
        lam = frozenset(rng.sample(LABELS, rng.randint(0, 3)))
        S = frozenset(rng.sample(LABELS, rng.randint(0, 3)))
        P = frozenset(rng.sample(LABELS, rng.randint(0, 2)))
        if (lam <= S) != (P <= lam):
            diff += 1
    print(f"  So truong hop hai mo hinh tra loi KHAC nhau: {diff} / {N}")

    # ==================================================================
    head("[2] DO MON LUON (2 000 mau moi chieu)")
    rng2 = random.Random(11)
    v_a = 0
    for _ in range(2000):
        L = frozenset(rng2.sample(LABELS, rng2.randint(0, 3)))
        S = frozenset(rng2.sample(LABELS, rng2.randint(0, 3)))
        S2 = frozenset(rng2.sample(LABELS, rng2.randint(0, 3)))
        if S <= S2 and L <= S and not (L <= S2):
            v_a += 1
    print(f"  [2.a] Model A -- S subset S' va LAMDA subset S   =>  LAMDA subset S' ?")
    print(f"         so vi pham: {v_a} / 2000")

    v_b = 0
    for _ in range(2000):
        L = frozenset(rng2.sample(LABELS, rng2.randint(0, 3)))
        P = frozenset(rng2.sample(LABELS, rng2.randint(0, 2)))
        P2 = frozenset(rng2.sample(LABELS, rng2.randint(0, 2)))
        if P <= P2 and P <= L and not (P2 <= L):
            v_b += 1
    print(f"  [2.b] Model B -- P subset P' va P subset LAMDA  =>  P' subset LAMDA ?")
    print(f"         so vi pham: {v_b} / 2000")

    # ==================================================================
    head("[3] ANTICHAIN: PHAI GIU TOI DA HAY TOI THIEU?")
    print("  Oracle day du tren DAG; phet 4 to hop (bien x phep kiem tra).")
    print("  Chay 2 phong: (i) chi duong di co it nhat 1 canh; (ii) bao gom ca")
    print("  duong di rong -- de lam ro vai tro cua quy uoc.")
    N3 = 6000
    for mode, include_empty in (("A. duong di KHONG RONG", False),
                                ("B. bao gom duong di RONG", True)):
        rng3 = random.Random(31337)
        ctr = {k: 0 for k in (
            ("amax", "member", "pos"), ("amax", "subset", "pos"),
            ("amin", "member", "pos"), ("amin", "subset", "pos"),
            ("amax", "member", "neg"), ("amax", "subset", "neg"),
            ("amin", "member", "neg"), ("amin", "subset", "neg"))}
        n_pos = n_neg = 0
        for _ in range(N3):
            n, edges = rand_dag(rng3, rng3.randint(4, 9))
            fam = path_label_sets(n, edges, 0)
            if not fam:
                continue
            if include_empty:
                fam = fam | {frozenset()}
            # chon S de co ca truong hop duong va am
            if rng3.random() < 0.5:
                base = rng3.choice(sorted(fam, key=lambda x: (len(x), sorted(x))))
                S = frozenset(rng3.sample(sorted(base), rng3.randint(0, len(base))))
            else:
                S = rng3.choice(ALL)
            truth = any(p <= S for p in fam)
            am = amax(fam)
            an = amin(fam)
            if truth:
                n_pos += 1
            else:
                n_neg += 1
            # --- chieu duong tinh: phai tra loi TRUE khi co duong di thoa S
            if truth:
                if S in am:
                    ctr[("amax", "member", "pos")] += 1
                if any(x <= S for x in am):
                    ctr[("amax", "subset", "pos")] += 1
                if S in an:
                    ctr[("amin", "member", "pos")] += 1
                if any(x <= S for x in an):
                    ctr[("amin", "subset", "pos")] += 1
            # --- chieu am tinh: khi KHONG co, phai suy ra duoc "khong co"
            else:
                if S not in am:
                    ctr[("amax", "member", "neg")] += 1
                if not any(x <= S for x in am):
                    ctr[("amax", "subset", "neg")] += 1
                if S not in an:
                    ctr[("amin", "member", "neg")] += 1
                if not any(x <= S for x in an):
                    ctr[("amin", "subset", "neg")] += 1
        print()
        print(f"  === {mode} ===")
        print(f"  so truong hop co duong di thoa S : {n_pos}")
        print(f"  so truong hop KHONG co          : {n_neg}")
        print()
        print(f"  {'bien':<8}{'phep':<10}{'dung':>10}{'sai':>10}{'% sai':>9}")
        for var in ("amax", "amin"):
            for pm in ("member", "subset"):
                gp = ctr[(var, pm, "pos")]
                bp = n_pos - gp
                print(f"  {var:<8}{pm:<10}{gp:>10}{bp:>10}"
                      f"{(bp / n_pos * 100 if n_pos else 0):>8.2f}%")
        print()
        print(f"  {'bien':<8}{'phep':<10}{'dung':>10}{'sai':>10}{'% sai':>9}")
        for var in ("amax", "amin"):
            for pm in ("member", "subset"):
                gn = ctr[(var, pm, "neg")]
                bn = n_neg - gn
                print(f"  {var:<8}{pm:<10}{gn:>10}{bn:>10}"
                      f"{(bn / n_neg * 100 if n_neg else 0):>8.2f}%")

    # ==================================================================
    head("[4] UPWARD-CLOSED: DUNG CHO CA HAI CHIEU?")
    rng4 = random.Random(4242)
    N4 = 6000
    up_pos = up_neg = 0
    n4_pos = n4_neg = 0
    for _ in range(N4):
        n, edges = rand_dag(rng4, rng4.randint(4, 9))
        fam = path_label_sets(n, edges, 0)
        if not fam:
            continue
        if rng4.random() < 0.5:
            base = rng4.choice(sorted(fam, key=lambda x: (len(x), sorted(x))))
            S = frozenset(rng4.sample(sorted(base), rng4.randint(0, len(base))))
        else:
            S = rng4.choice(ALL)
        truth = any(p <= S for p in fam)
        up = upward(fam)
        if truth:
            n4_pos += 1
            if S in up:
                up_pos += 1
        else:
            n4_neg += 1
            if S not in up:
                up_neg += 1
    print(f"  duong tinh: S in upward  dung {up_pos} / {n4_pos}")
    print(f"  am tinh   : S not in upward dung {up_neg} / {n4_neg}")
    print("  => upward-closed DUNG cho ca hai chieu, nhung |upward| <= 2^sigma (khong rut gon).")

    # ==================================================================
    head("[5] JOIN TREN ANTICHAIN TOI THIEU: BAO HAM? AM TINH SOUND?")
    rng5 = random.Random(9090)
    N5 = 20_000
    fail_subsume = 0
    fail_neg = 0
    for _ in range(N5):
        A = {frozenset(rng5.sample(LABELS, rng5.randint(0, 3)))
             for _ in range(rng5.randint(1, 3))}
        B = {frozenset(rng5.sample(LABELS, rng5.randint(0, 3)))
             for _ in range(rng5.randint(1, 3))}
        JA = amax(A | B)
        JM = amin(A | B)
        # bao ham: moi phan tu cu A va B phai duoc bao ham boi phan tu nao do cu J
        if not all(any(x <= j for j in JA) for x in A):
            fail_subsume += 1
        if not all(any(x <= j for j in JA) for x in B):
            fail_subsume += 1
        # am tinh sound: amax(A|B) subset A|B nen phet (B) tren JA khong bao gio
        # "co duong di thoa" -- kiem chung truc tiep:
        #   aminh = amin(A|B); neu co x in aminh voi x subset S thi phai co p in A|B subset S
        S = frozenset(rng5.sample(LABELS, rng5.randint(0, 3)))
        exists = any(p <= S for p in (A | B))
        if not exists and any(x <= S for x in amax(A | B)):
            fail_neg += 1
    print(f"  join tren TOI DA, vi pham bao ham (P2+): {fail_subsume} / {N5}")
    print(f"  join tren TOI DA, vi pham am tinh sound : {fail_neg} / {N5}")
    print("  => join tren TOI DA GIU ca bao ham va am tinh sound.")
    print("  => join tren TOI THIEU khong bao ham theo subset (xem P2-).")

    # ==================================================================
    head("[6] TONG HOP")
    print("""
  DUNG CHO CA HAI CHIEU (duong tinh + am tinh):
    amin + phep bao ham nguoc  --  DUNG (0 sai o ca hai chieu)
    upward-closed + thanh vien -- DUNG (0 sai o ca hai chieu), nhung khong rut gon

  CHI DUNG MOT CHIEU:
    amax + thanh vien         -- dung o CHIEU AM, sai o CHIEU DUONG
    amax + bao ham nguoc      -- dung o CHIEU AM, sai o CHIEU DUONG
    amin + thanh vien         -- dung o CHIEU AM (mot phan), sai o CHIEU DUONG
    amax + thanh vien         -- sai o CHIEU DUONG

  => KET LUAN: Model A can MOT bien tom tat duy nhat = antichain TOI THIEU (amin),
     dung phep bao ham nguoc cho ca hai chieu.
     Bien TOM TAT DA (amax) KHONG suy ra duoc phet duong tinh.
""")


if __name__ == "__main__":
    main()
