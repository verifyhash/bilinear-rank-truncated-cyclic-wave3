#!/usr/bin/env python3
"""
Standalone Zero-Dependency Verifier for VerifyHash Release 161:
Explicit Bilinear Multiplication Tensors over F_2, F_3, and F_5 (Wave 3).

For every tensor listed in tensors/index.json, this script verifies:
  1. File SHA-256 integrity against tensors/index.json
  2. Exact rank, dimension, symmetry (U = V), nnz(U), nnz(V), nnz(W), and zero dead terms
  3. Exhaustive verification over all d^3 structure constants in F_q
     (which proves exactness on all q^(2d) input pairs by F_q-bilinearity)
  4. 256 deterministic pseudorandom polynomial multiplications modulo M(x)
  5. Mandatory last-term mutation control that MUST fail verification
"""
import hashlib
import json
import pathlib
import random
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent


def poly_mod(a, m, q):
    a = [x % q for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    inv_m = pow(m[-1], -1, q)
    while len(a) >= len(m) and not (len(a) == 1 and a[0] == 0):
        c = (a[-1] * inv_m) % q
        sh = len(a) - len(m)
        for i, mc in enumerate(m):
            a[sh + i] = (a[sh + i] - c * mc) % q
        while len(a) > 1 and a[-1] == 0:
            a.pop()
    return (a + [0] * (len(m) - 1))[:len(m) - 1]


def poly_mul_mod(a, b, m, q):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    r[i + j] = (r[i + j] + x * y) % q
    return poly_mod(r, m, q)


def parse_tensor(path, d, q):
    terms = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split()
        if len(parts) != 3 or any(len(p) != d for p in parts):
            raise ValueError(f"Malformed line in {path.name}: {s}")
        u = [int(ch) for ch in parts[0]]
        v = [int(ch) for ch in parts[1]]
        w = [int(ch) for ch in parts[2]]
        if any(x < 0 or x >= q for x in u + v + w):
            raise ValueError(f"Entry out of range for F_{q} in {path.name}")
        terms.append((u, v, w))
    return terms


def eval_tensor_pair(terms, a, b, d, q):
    out = [0] * d
    for u, v, w in terms:
        su = sum(u[i] * a[i] for i in range(d)) % q
        if su == 0:
            continue
        sv = sum(v[j] * b[j] for j in range(d)) % q
        if sv == 0:
            continue
        prod = (su * sv) % q
        for k in range(d):
            if w[k]:
                out[k] = (out[k] + prod * w[k]) % q
    return out


def check_all_d3(terms, mod_poly, q):
    d = len(mod_poly) - 1
    xpow = []
    cur = [1]
    for _ in range(2 * d - 1):
        xpow.append(poly_mod(cur, mod_poly, q))
        cur = [0] + cur
    W_nz = [[(k, w[k]) for k in range(d) if w[k] != 0] for (_, _, w) in terms]
    U_nz = [[] for _ in range(d)]
    for r, (u, _, _) in enumerate(terms):
        for i in range(d):
            if u[i]:
                U_nz[i].append((r, u[i]))
    V_mat = [v for (_, v, _) in terms]
    for i in range(d):
        ul = U_nz[i]
        for j in range(d):
            acc = [0] * d
            for r, ui in ul:
                vj = V_mat[r][j]
                if vj:
                    c = (ui * vj) % q
                    for k, wk in W_nz[r]:
                        acc[k] += c * wk
            exp = xpow[i + j]
            for k in range(d):
                if acc[k] % q != exp[k]:
                    return False, (i, j, k, acc[k] % q, exp[k])
    return True, None


def main():
    t0 = time.time()
    idx_path = ROOT / "tensors" / "index.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8"))
    entries = idx["tensors"]
    assert idx["total_tensors"] == len(entries)
    assert idx["symmetric_tensors"] == sum(1 for e in entries if e["symmetric"])

    rng = random.Random(20261213)
    for e in entries:
        fpath = ROOT / e["file"]
        raw = fpath.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        if sha != e["sha256"]:
            raise AssertionError(f"SHA-256 mismatch for {e['file']}")

        q = e["field_q"]
        d = e["dim"]
        R = e["rank"]
        mod_poly = e["modulus"]
        assert len(mod_poly) == d + 1 and mod_poly[-1] == 1

        terms = parse_tensor(fpath, d, q)
        assert len(terms) == R, f"Rank mismatch for {e['file']}: {len(terms)} vs {R}"

        # Zero dead terms & exact nnz/symmetry check
        sym = True
        nnz_U = nnz_V = nnz_W = 0
        for r, (u, v, w) in enumerate(terms):
            nu = sum(1 for x in u if x != 0)
            nv = sum(1 for x in v if x != 0)
            nw = sum(1 for x in w if x != 0)
            assert nu > 0 and nv > 0 and nw > 0, f"Dead term {r} in {e['file']}"
            nnz_U += nu; nnz_V += nv; nnz_W += nw
            if u != v:
                sym = False
        assert sym == e["symmetric"], f"Symmetry mismatch for {e['file']}"
        assert (nnz_U, nnz_V, nnz_W) == (e["nnz_U"], e["nnz_V"], e["nnz_W"]), f"nnz mismatch for {e['file']}"

        # Exhaustive d^3 structure-constant proof
        ok, err = check_all_d3(terms, mod_poly, q)
        if not ok:
            raise AssertionError(f"d^3 structure-constant failure in {e['file']}: {err}")

        # 256 deterministic pseudorandom polynomial multiplication checks
        for _ in range(256):
            a = [rng.randrange(q) for _ in range(d)]
            b = [rng.randrange(q) for _ in range(d)]
            got = eval_tensor_pair(terms, a, b, d, q)
            exp = poly_mul_mod(a, b, mod_poly, q)
            if got != exp:
                raise AssertionError(f"Random polynomial check failed in {e['file']}")

        # Mandatory last-term mutation control (must fail!)
        mutated = list(terms)
        lu, lv, lw = mutated[-1]
        lw_bad = list(lw)
        # Flip first nonzero entry of w in the last term
        nz_k = next(k for k in range(d) if lw_bad[k] != 0)
        lw_bad[nz_k] = (lw_bad[nz_k] + 1) % q
        mutated[-1] = (lu, lv, lw_bad)
        ok_mut, _ = check_all_d3(mutated, mod_poly, q)
        if ok_mut:
            raise AssertionError(f"Mutation control unexpectedly passed for {e['file']}!")

        print(f"  [PASS] {e['file']:36s} F_{q} dim={d:2d} R={R:3d} sym={'Y' if sym else 'N'} d^3={d**3:6d} + 256 KATs + mutation FAIL")

    print(f"\nALL {len(entries)} TENSORS VERIFIED EXACTLY ({idx['symmetric_tensors']} symmetric) in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
