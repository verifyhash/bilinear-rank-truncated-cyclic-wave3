# Explicit Bilinear Multiplication Tensors for Truncated, Cyclic, Negacyclic, and Primary Jet Algebras over $\mathbb{F}_2$, $\mathbb{F}_3$, and $\mathbb{F}_5$ (Wave 3)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25151292.svg)](https://doi.org/10.5281/zenodo.25151292)

This release provides **51 explicitly verified bilinear multiplication tensors** (10 over $\mathbb{F}_2$, 30 over $\mathbb{F}_3$, and 11 over $\mathbb{F}_5$ — **50 of 51 symmetric with $U = V$**) for truncated polynomial algebras $\mathrm{T}_n = \mathbb{F}_q[x]/(x^n)$, primary finite-field jet rings $\mathbb{F}_{q^m}[t]/(t^e) \cong \mathbb{F}_q[x]/(p(x)^e)$, and characteristic-$q$ cyclic ($\mathrm{C}_N$) and negacyclic ($\mathrm{C}_N^-$) quotient algebras. All 51 algebras are strictly disjoint from VerifyHash Releases 127, 134, and 141.

### Key Results

1. **Curve Boundary-Jet Theorem over $\mathbb{F}_3$ on the Hermitian Curve $H_3/\mathbb{F}_3 : y^3 + y = x^4$ ($g = 3, N_1 = 4, N_2 = 12, N_3 = 8$):**
   - **Consecutive improvements on $\mathrm{T}_{14} \dots \mathrm{T}_{27}$ over $\mathbb{F}_3$:** Every single truncated algebra $\mathrm{T}_n$ for $14 \le n \le 27$ is realized by an explicit **symmetric ($U = V$)** bilinear tensor of rank $42, 46, 50, 54, 58, 62, 66, 70, 74, 78, 82, 86, 90, 94$, strictly improving the published upper bounds of Pullagurla [Pul26] ($4n - 13$ for $9 \le n \le 24$ and $\lceil (9n - 50)/2 \rceil$ for $24 \le n \le 60$) at all 14 consecutive dimensions (by $-1$ for $14 \le n \le 24$, $-2$ for $n \in \{25, 26\}$, and **$-3$** at $n = 27$).
   - **Characteristic-$3$ cyclic and negacyclic corollaries $\mathrm{C}_{27}, \mathrm{C}_{27}^-$:** Since $x^{27} \mp 1 = (x \mp 1)^{27}$ over $\mathbb{F}_3$, linear transport yields explicit symmetric rank-**$94$** tensors for both $\mathrm{C}_{27}$ and $\mathrm{C}_{27}^-$ (improving $97$ by $-3$).
   - **Odd-degree primary jet rings on $H_3/\mathbb{F}_3$:** Explicit symmetric tensors for $\mathbb{F}_{27}[t]/(t^4)$ (rank **$37$** vs. compositional $48$ and $\mathbb{P}^1/\mathbb{F}_3$ at $40$), $\mathbb{F}_{27}[t]/(t^5)$ (rank **$48$** vs. compositional $66$ and $\mathbb{P}^1/\mathbb{F}_3$ at $52$), and $\mathbb{F}_{243}[t]/(t^3)$ (rank **$48$** vs. compositional $60$ and $\mathbb{P}^1/\mathbb{F}_3$ at $52$).
2. **Maximal Quadratic-Tower Curves over $\mathbb{F}_9$ ($E_{16}/\mathbb{F}_9 : y^2 = x^3 + x$ and $X_{20}/\mathbb{F}_9 : y^2 = x^6 + i x^4 + x^2 + 2i$) and Ternary CRT Corollaries:**
   - **Maximal elliptic curve $E_{16}/\mathbb{F}_9$ ($g = 1, N_1 = 16$):** Yields symmetric tensors for $\mathbb{F}_{729}[t]/(t^2)$ (rank **$36$** vs. compositional $45$ and $H_3/\mathbb{F}_3$ at $37$), $\mathbb{F}_9[t]/(t^8)$ (rank **$48$** vs. compositional $57$), $\mathbb{F}_{81}[t]/(t^4)$ (rank **$48$** vs. compositional $72$), and via the Curve Boundary-Jet Theorem on $E_{16}/\mathbb{F}_9$, **$\mathrm{C}_{18}^- = \mathbb{F}_3[x]/(x^{18} + 1) \cong \mathbb{F}_9[t]/(t^9)$ at symmetric rank $54$** (improving compositional $3 \times 23 = 69$ by **$-15$** and $\mathbb{P}^1/\mathbb{F}_9$ at $60$ by $-6$).
   - **Maximal genus-$2$ curve $X_{20}/\mathbb{F}_9$ ($g = 2, N_1 = 20$):** Yields $\mathbf{R}_{\mathbb{F}_3}^{\mathrm{sym}}(\mathbb{F}_{729}[t]/(t^3)) \le \mathbf{57}$ (19 rational points $\times 3$, improving compositional $75$ by $-18$ and $H_3/\mathbb{F}_3$ at $60$ by $-3$), giving symmetric rank-**$62$** CRT tensors for $\mathrm{C}_{21}$ and $\mathrm{C}_{21}^-$ (vs. compositional $80$ and $\mathbb{P}^1/\mathbb{F}_3$-CRT $71$).
   - **Additional $\mathbb{P}^1/\mathbb{F}_9$ and CRT corollaries:** Symmetric ranks **$27$** for $\mathbb{F}_9[t]/(t^5)$, **$33$** for $\mathbb{F}_9[t]/(t^6)$, **$82$** for $\mathrm{C}_{30}$, and **$86$** for $\mathrm{C}_{30}^-$.
3. **Binary Tower-Curve Primary Jet Rings ($\mathbb{P}^1/\mathbb{F}_4$, $\mathbb{P}^1/\mathbb{F}_8$) and Characteristic-$2$ Cyclic Algebras ($\mathrm{C}_{12}, \mathrm{C}_{18}, \mathrm{C}_{20}, \mathrm{C}_{24}, \mathrm{C}_{28}$):**
   - Explicit symmetric tensors for $\mathbb{F}_4[t]/(t^4)$ (rank **$21$** vs. compositional $24$), $\mathbb{F}_{64}[t]/(t^2)$ (rank **$42$** vs. $45$), $\mathbb{F}_8[t]/(t^4)$ (rank **$42$** vs. $48$), $\mathbb{F}_4[t]/(t^8)$ (rank **$57$** vs. $66$), and $\mathbb{F}_{16}[t]/(t^4)$ (rank **$60$** vs. compositional $72$ and $\mathbb{F}_{16}$-tower $63$).
   - Explicit CRT tensors for $\mathrm{C}_{12}$ (symmetric rank **$29$** vs. $32$), $\mathrm{C}_{18}$ (symmetric rank **$54$** vs. $57$), $\mathrm{C}_{20}$ (symmetric rank **$68$** vs. $80$), $\mathrm{C}_{24}$ (rank **$79$** vs. $88$), and $\mathrm{C}_{28}$ (symmetric rank **$92$** vs. $104$).
4. **Prime-Field ($\mathbb{F}_5$) Elliptic Curve Boundary-Jet ($E_{10}/\mathbb{F}_5$) and Maximal $E_{36}/\mathbb{F}_{25}$ Tower:**
   - **Elliptic Curve Boundary-Jet on $E_{10}/\mathbb{F}_5 : y^2 = x^3 + 3x$ ($g = 1, N_1 = 10, N_2 = 5$):** Explicit symmetric tensors for $\mathrm{T}_6 \dots \mathrm{T}_{11}$ over $\mathbb{F}_5$ at ranks **$12, 15, 18, 21, 24, 27$**, strictly beating $\mathbb{P}^1/\mathbb{F}_5$ boundary-jet ($13, 16, 19, 22, 25, 28$) by $-1$ at every dimension.
   - **Maximal elliptic curve $E_{36}/\mathbb{F}_{25} : y^2 = x^3 + 1$ ($g = 1, N_1 = 36$) and $\mathbb{P}^1/\mathbb{F}_{25}$:** Explicit symmetric tensors for $\mathbb{F}_{625}[t]/(t^5)$ (rank **$57$** vs. compositional $80$ and $\mathbb{P}^1/\mathbb{F}_5$ at $58$), $\mathrm{C}_{40}^-$ (rank **$114$** vs. $160$), $\mathbb{F}_{5^6}[t]/(t^5)$ (rank **$90$** vs. compositional $130$ and $\mathbb{P}^1/\mathbb{F}_{25}$ at $93$), and $\mathrm{C}_{35}, \mathrm{C}_{35}^-$ (rank **$100$** vs. compositional $140$ and $\mathbb{P}^1/\mathbb{F}_{25}$-CRT $103$).

No claim of global optimality is made for any algebra in this release: all exact bilinear complexities remain open within their respective lower- and upper-bound intervals.

---

## 1. Summary of Verified Bilinear Tensors

All tables below are generated programmatically from `tensors/index.json`. Every tensor is independently verified over all $d^3$ structure constants over $\mathbb{F}_q$ (which proves exactness on all $q^{2d}$ input pairs by $\mathbb{F}_q$-bilinearity), with zero dead terms and mandatory last-term mutation controls.

### 1.1 Binary Field ($\mathbb{F}_2$) Primary Jet-Ring and Cyclic Tensors (10 Tensors)

| File | Algebra | Dim $d$ | Baseline / Prior-Art Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f2_f4_t4_sym_r21.txt` | `F_4[t]/(t^4) ~= F_2[x]/((x^2+x+1)^4)` | 8 | Compositional 3x8=24 | **21** | Yes | 72 | 72 | 76 |
| `tensors/f2_c12_sym_r29.txt` | `C_12 = F_2[x]/(x^12 - 1)` | 12 | Compositional CRT 8+24=32 | **29** | Yes | 162 | 162 | 177 |
| `tensors/f2_f64_t2_sym_r42.txt` | `F_64[t]/(t^2) ~= F_2[x]/((x^6+x^3+1)^2)` | 12 | Compositional 15x3=45 | **42** | Yes | 236 | 236 | 259 |
| `tensors/f2_c18_sym_r54.txt` | `C_18 = F_2[x]/(x^18 - 1)` | 18 | Compositional CRT 3+9+45=57 | **54** | Yes | 478 | 478 | 537 |
| `tensors/f2_f8_t4_sym_r42.txt` | `F_8[t]/(t^4) ~= F_2[x]/((x^3+x+1)^4)` | 12 | Compositional 6x8=48 | **42** | Yes | 256 | 256 | 267 |
| `tensors/f2_c28_sym_r92.txt` | `C_28 = F_2[x]/(x^28 - 1)` | 28 | Compositional CRT 8+48+48=104 | **92** | Yes | 1302 | 1302 | 1419 |
| `tensors/f2_f16_t4_sym_r60.txt` | `F_16[t]/(t^4) ~= F_2[x]/((x^4+x^3+x^2+x+1)^4)` | 16 | Compositional 9x8=72; F_16-tower 63 | **60** | Yes | 476 | 476 | 484 |
| `tensors/f2_c20_sym_r68.txt` | `C_20 = F_2[x]/(x^20 - 1)` | 20 | Compositional CRT 8+72=80 | **68** | Yes | 682 | 682 | 705 |
| `tensors/f2_f4_t8_sym_r57.txt` | `F_4[t]/(t^8) ~= F_2[x]/((x^2+x+1)^8)` | 16 | Compositional 3x22=66 | **57** | Yes | 452 | 452 | 488 |
| `tensors/f2_c24_r79.txt` | `C_24 = F_2[x]/(x^24 - 1)` | 24 | Compositional CRT 22+66=88 | **79** | No | 981 | 948 | 1002 |

### 1.2 Ternary Field ($\mathbb{F}_3$) Hermitian Curve $H_3/\mathbb{F}_3$ Truncated, Cyclic/Negacyclic, and Odd-Degree Jet Tensors (19 Tensors)

| File | Algebra | Dim $d$ | Baseline / Prior-Art Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f3_t14_sym_r42.txt` | `T_14 = F_3[x]/(x^14)` | 14 | Pullagurla (2026): 43 | **42** | Yes | 369 | 369 | 359 |
| `tensors/f3_t15_sym_r46.txt` | `T_15 = F_3[x]/(x^15)` | 15 | Pullagurla (2026): 47 | **46** | Yes | 412 | 412 | 393 |
| `tensors/f3_t16_sym_r50.txt` | `T_16 = F_3[x]/(x^16)` | 16 | Pullagurla (2026): 51 | **50** | Yes | 447 | 447 | 427 |
| `tensors/f3_t17_sym_r54.txt` | `T_17 = F_3[x]/(x^17)` | 17 | Pullagurla (2026): 55 | **54** | Yes | 541 | 541 | 523 |
| `tensors/f3_t18_sym_r58.txt` | `T_18 = F_3[x]/(x^18)` | 18 | Pullagurla (2026): 59 | **58** | Yes | 596 | 596 | 564 |
| `tensors/f3_t19_sym_r62.txt` | `T_19 = F_3[x]/(x^19)` | 19 | Pullagurla (2026): 63 | **62** | Yes | 690 | 690 | 668 |
| `tensors/f3_t20_sym_r66.txt` | `T_20 = F_3[x]/(x^20)` | 20 | Pullagurla (2026): 67 | **66** | Yes | 730 | 730 | 717 |
| `tensors/f3_t21_sym_r70.txt` | `T_21 = F_3[x]/(x^21)` | 21 | Pullagurla (2026): 71 | **70** | Yes | 905 | 905 | 903 |
| `tensors/f3_t22_sym_r74.txt` | `T_22 = F_3[x]/(x^22)` | 22 | Pullagurla (2026): 75 | **74** | Yes | 971 | 971 | 954 |
| `tensors/f3_t23_sym_r78.txt` | `T_23 = F_3[x]/(x^23)` | 23 | Pullagurla (2026): 79 | **78** | Yes | 1004 | 1004 | 1003 |
| `tensors/f3_t24_sym_r82.txt` | `T_24 = F_3[x]/(x^24)` | 24 | Pullagurla (2026): 83 | **82** | Yes | 1207 | 1207 | 1226 |
| `tensors/f3_t25_sym_r86.txt` | `T_25 = F_3[x]/(x^25)` | 25 | Pullagurla (2026): 88 | **86** | Yes | 1354 | 1354 | 1425 |
| `tensors/f3_t26_sym_r90.txt` | `T_26 = F_3[x]/(x^26)` | 26 | Pullagurla (2026): 92 | **90** | Yes | 1493 | 1493 | 1485 |
| `tensors/f3_t27_sym_r94.txt` | `T_27 = F_3[x]/(x^27)` | 27 | Pullagurla (2026): 97 | **94** | Yes | 1559 | 1559 | 1552 |
| `tensors/f3_c27_sym_r94.txt` | `C_27 = F_3[x]/(x^27 - 1)` | 27 | Pullagurla (2026) via T_27: 97 | **94** | Yes | 1740 | 1740 | 1704 |
| `tensors/f3_c27_neg_sym_r94.txt` | `C_27^- = F_3[x]/(x^27 + 1)` | 27 | Pullagurla (2026) via T_27: 97 | **94** | Yes | 1685 | 1685 | 1688 |
| `tensors/f3_f27_t4_sym_r37.txt` | `F_27[t]/(t^4) ~= F_3[x]/((x^3+2x+1)^4)` | 12 | Compositional 6x8=48; P^1/F_3 40 | **37** | Yes | 296 | 296 | 303 |
| `tensors/f3_f27_t5_sym_r48.txt` | `F_27[t]/(t^5) ~= F_3[x]/((x^3+2x+1)^5)` | 15 | Compositional 6x11=66; P^1/F_3 52 | **48** | Yes | 489 | 489 | 496 |
| `tensors/f3_f243_t3_sym_r48.txt` | `F_243[t]/(t^3) ~= F_3[x]/((x^5+2x+1)^3)` | 15 | Compositional 12x5=60; P^1/F_3 52 | **48** | Yes | 459 | 459 | 484 |

### 1.3 Ternary Field ($\mathbb{F}_3$) Quadratic-Tower ($\mathbb{F}_9$) Curve and CRT Tensors (11 Tensors)

| File | Algebra | Dim $d$ | Baseline / Prior-Art Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f3_f9_t5_sym_r27.txt` | `F_9[t]/(t^5) ~= F_3[x]/((x^2+1)^5)` | 10 | Compositional 3x11=33; X_{6,7}/F_3 29 | **27** | Yes | 178 | 178 | 156 |
| `tensors/f3_f9_t6_sym_r33.txt` | `F_9[t]/(t^6) ~= F_3[x]/((x^2+1)^6)` | 12 | Compositional 3x13=39; H_3/F_3 37 | **33** | Yes | 242 | 242 | 285 |
| `tensors/f3_f729_t2_sym_r36.txt` | `F_729[t]/(t^2) ~= F_3[x]/((x^6+x^4+2x^2+1)^2)` | 12 | Compositional 15x3=45; H_3/F_3 37 | **36** | Yes | 277 | 277 | 274 |
| `tensors/f3_f81_t4_sym_r48.txt` | `F_81[t]/(t^4) ~= F_3[x]/((x^4+2x^3+x^2+2x+1)^4)` | 16 | Compositional 9x8=72; H_3/F_3 52 | **48** | Yes | 517 | 517 | 483 |
| `tensors/f3_f9_t8_sym_r48.txt` | `F_9[t]/(t^8) ~= F_3[x]/((x^2+1)^8)` | 16 | Compositional 3x19=57; H_3/F_3 52 | **48** | Yes | 490 | 490 | 525 |
| `tensors/f3_c18_neg_sym_r54.txt` | `C_18^- = F_3[x]/(x^18 + 1) ~= F_9[t]/(t^9)` | 18 | Compositional 3x23=69; P^1/F_9 60 | **54** | Yes | 623 | 623 | 686 |
| `tensors/f3_f729_t3_sym_r57.txt` | `F_729[t]/(t^3) ~= F_3[x]/((x^6+x^5+x^4+1)^3)` | 18 | Compositional 15x5=75; H_3/F_3 60 | **57** | Yes | 679 | 679 | 697 |
| `tensors/f3_c21_sym_r62.txt` | `C_21 = F_3[x]/(x^21 - 1)` | 21 | Compositional CRT 80; P^1/F_3-CRT 71 | **62** | Yes | 870 | 870 | 889 |
| `tensors/f3_c21_neg_sym_r62.txt` | `C_21^- = F_3[x]/(x^21 + 1)` | 21 | Compositional CRT 80; P^1/F_3-CRT 71 | **62** | Yes | 870 | 870 | 889 |
| `tensors/f3_c30_sym_r82.txt` | `C_30 = F_3[x]/(x^30 - 1)` | 30 | Compositional CRT 100; P^1/F_3-CRT 88 | **82** | Yes | 1474 | 1474 | 1696 |
| `tensors/f3_c30_neg_sym_r86.txt` | `C_30^- = F_3[x]/(x^30 + 1)` | 30 | Compositional CRT 105; P^1/F_3-CRT 93 | **86** | Yes | 1537 | 1537 | 1609 |

### 1.4 Prime Field ($\mathbb{F}_5$) Elliptic Curve Boundary-Jet and $\mathbb{F}_{25}$-Tower Tensors (11 Tensors)

| File | Algebra | Dim $d$ | Baseline / Prior-Art Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f5_t6_sym_r12.txt` | `T_6 = F_5[x]/(x^6)` | 6 | P^1/F_5 boundary-jet: 13 | **12** | Yes | 44 | 44 | 44 |
| `tensors/f5_t7_sym_r15.txt` | `T_7 = F_5[x]/(x^7)` | 7 | P^1/F_5 boundary-jet: 16 | **15** | Yes | 74 | 74 | 65 |
| `tensors/f5_t8_sym_r18.txt` | `T_8 = F_5[x]/(x^8)` | 8 | P^1/F_5 boundary-jet: 19 | **18** | Yes | 104 | 104 | 90 |
| `tensors/f5_t9_sym_r21.txt` | `T_9 = F_5[x]/(x^9)` | 9 | P^1/F_5 boundary-jet: 22 | **21** | Yes | 130 | 130 | 128 |
| `tensors/f5_t10_sym_r24.txt` | `T_10 = F_5[x]/(x^10)` | 10 | P^1/F_5 boundary-jet: 25 | **24** | Yes | 178 | 178 | 160 |
| `tensors/f5_t11_sym_r27.txt` | `T_11 = F_5[x]/(x^11)` | 11 | P^1/F_5 boundary-jet: 28 | **27** | Yes | 214 | 214 | 203 |
| `tensors/f5_f625_t5_sym_r57.txt` | `F_625[t]/(t^5) ~= F_5[x]/((x^4+2)^5)` | 20 | Compositional 8x10=80; P^1/F_5 58 | **57** | Yes | 823 | 823 | 913 |
| `tensors/f5_c40_neg_sym_r114.txt` | `C_40^- = F_5[x]/(x^40 + 1)` | 40 | Compositional CRT 160 | **114** | Yes | 3406 | 3406 | 3686 |
| `tensors/f5_f15625_t5_sym_r90.txt` | `F_{5^6}[t]/(t^5) ~= F_5[x]/((x^6+x^5+x^4+x^3+x^2+x+1)^5)` | 30 | Compositional 13x10=130; P^1/F_25 93 | **90** | Yes | 2178 | 2178 | 2142 |
| `tensors/f5_c35_sym_r100.txt` | `C_35 = F_5[x]/(x^35 - 1)` | 35 | Compositional CRT 140; P^1/F_25-CRT 103 | **100** | Yes | 2773 | 2773 | 2827 |
| `tensors/f5_c35_neg_sym_r100.txt` | `C_35^- = F_5[x]/(x^35 + 1)` | 35 | Compositional CRT 140; P^1/F_25-CRT 103 | **100** | Yes | 2794 | 2794 | 2876 |

---

## 2. Algebraic-Geometric Constructions

### 2.1 The Symmetric Curve Boundary-Jet Theorem for $\mathrm{T}_n = \mathbb{F}_q[t]/(t^n)$

Let $X/\mathbb{F}_q$ be a smooth projective curve of genus $g$ with a rational place $Q$ (local uniformizer $t$), and split $n = m + s$ with $1 \le s \le m$. Choose a divisor $G'$ of degree $m + g - 1$ such that $\ell(G' - mQ) = 0$, giving an $\mathbb{F}_q$-linear isomorphism $\mathrm{ev}_{mQ} : L(G') \xrightarrow{\sim} \mathbb{F}_q[t]/(t^m)$. For any $A(t) = A_{<m}(t) + t^m A_{\mathrm{hi}}(t)$ and $B(t) = B_{<m}(t) + t^m B_{\mathrm{hi}}(t)$ in $\mathrm{T}_n$, let $f = \mathrm{ev}_{mQ}^{-1}(A_{<m})$ and $g = \mathrm{ev}_{mQ}^{-1}(B_{<m})$ in $L(G')$. Their local Taylor expansions at $Q$ have the form

$$f(t) \equiv A_{<m}(t) + t^m \alpha_{<s}(t) \pmod{t^n}, \qquad g(t) \equiv B_{<m}(t) + t^m \beta_{<s}(t) \pmod{t^n},$$

where $\alpha_{<s}, \beta_{<s} \in \mathbb{F}_q[t]/(t^s)$ are fixed $\mathbb{F}_q$-linear functions of $A_{<m}, B_{<m}$. Setting $\widetilde{A}_{\mathrm{hi}} = A_{\mathrm{hi}} - \alpha_{<s}$ and $\widetilde{B}_{\mathrm{hi}} = B_{\mathrm{hi}} - \beta_{<s}$ and noting that $t^{2m} \equiv 0 \pmod{t^n}$ yields the exact characteristic-free polarization identity:

$$A(t)B(t) \equiv \Bigl[(f(t)g(t) \bmod t^n) - t^m(f(t)g(t) \bmod t^s)\Bigr] + t^m\Bigl[(A_{\mathrm{lo}} + \widetilde{A}_{\mathrm{hi}})(B_{\mathrm{lo}} + \widetilde{B}_{\mathrm{hi}}) \bmod t^s\Bigr] - t^m\Bigl[\widetilde{A}_{\mathrm{hi}} \widetilde{B}_{\mathrm{hi}} \bmod t^s\Bigr] \pmod{t^n}.$$

Because $f g \in L(2G')$ has dimension only **$2m + g - 1$** (rather than $2n + g - 1$), evaluating $f g$ at a non-special effective divisor $S$ of degree $2m + g - 1$ ($\ell(2G' - S) = 0$) recovers $f g \bmod t^n$ completely, while the two rank-$\mathbf{R}^{\mathrm{sym}}(\mathrm{T}_s)$ boundary corrections require no division by $2$ and preserve symmetry ($U = V$) over every finite field $\mathbb{F}_q$:

$$\mathbf{R}_{\mathbb{F}_q}^{\mathrm{sym}}(\mathrm{T}_n) \le C_X(2m + g - 1) + 2\,\mathbf{R}_{\mathbb{F}_q}^{\mathrm{sym}}(\mathrm{T}_s).$$

Instantiations in this release:
- **$H_3/\mathbb{F}_3 : y^3 + y = x^4$** ($g = 3$, $N_1 = 4$, $N_2 = 12$, $N_3 = 8$, $\deg S = 2m + 2$): Using rational jets of order $\le 3$ (costs $1, 3, 5$), degree-$2$ places (cost $3$), and degree-$3$ places (cost $6$), together with a degree-$3$ auxiliary base divisor $E_0$ to avoid the $2$-torsion subgroup of $J(H_3)(\mathbb{F}_3)$, yields symmetric ranks $42, 46, \dots, 94$ for $\mathrm{T}_{14} \dots \mathrm{T}_{27}$ over $\mathbb{F}_3$.
- **$E_{16}/\mathbb{F}_9 : y^2 = x^3 + x$** ($g = 1$, $N_1 = 16$, $m = 8, s = 1$): Yields symmetric rank $16 + 2 = 18$ over $\mathbb{F}_9$, hence $18 \times 3 = \mathbf{54}$ over $\mathbb{F}_3$ for $\mathrm{C}_{18}^- \cong \mathbb{F}_9[t]/(t^9)$.
- **$E_{10}/\mathbb{F}_5 : y^2 = x^3 + 3x$** ($g = 1$, $N_1 = 10$, $N_2 = 5$, $m = n - 1, s = 1$): Yields symmetric ranks $12, 15, 18, 21, 24, 27$ for $\mathrm{T}_6 \dots \mathrm{T}_{11}$ over $\mathbb{F}_5$.

### 2.2 Maximal Curve Towers and Characteristic-$p$ CRT Factorizations

Every primary jet ring $\mathbb{F}_{q^{rm}}[t]/(t^e)$ admits a field-extension tower $\mathbb{F}_q \subset \mathbb{F}_{q^r}$ over which the algebra has reduced dimension $me$, allowing evaluation on curves over $\mathbb{F}_{q^r}$ and symmetric Karatsuba expansion of each $\mathbb{F}_{q^r}$-multiplication ($\times 3$ for $r = 2$, $\times 6$ for $r = 3$ over $\mathbb{F}_2$):
- **Over $\mathbb{F}_2$ ($\mathbb{P}^1/\mathbb{F}_4$ and $\mathbb{P}^1/\mathbb{F}_8$):**
  - $x^{12} - 1 = (x + 1)^4(x^2 + x + 1)^4 \implies \mathrm{C}_{12} \cong \mathrm{T}_4 \times \mathbb{F}_4[t]/(t^4)$ (symmetric rank $8 + 21 = \mathbf{29}$).
  - $x^{18} - 1 = (x + 1)^2(x^2 + x + 1)^2(x^6 + x^3 + 1)^2 \implies \mathrm{C}_{18} \cong \mathrm{T}_2 \times \mathbb{F}_4[t]/(t^2) \times \mathbb{F}_{64}[t]/(t^2)$ (symmetric rank $3 + 9 + 42 = \mathbf{54}$).
  - $x^{20} - 1 = (x + 1)^4(x^4 + x^3 + x^2 + x + 1)^4 \implies \mathrm{C}_{20} \cong \mathrm{T}_4 \times \mathbb{F}_{16}[t]/(t^4)$ (symmetric rank $8 + 60 = \mathbf{68}$).
  - $x^{24} - 1 = (x + 1)^8(x^2 + x + 1)^8 \implies \mathrm{C}_{24} \cong \mathrm{T}_8 \times \mathbb{F}_4[t]/(t^8)$ (rank $22 + 57 = \mathbf{79}$).
  - $x^{28} - 1 = (x + 1)^4(x^3 + x + 1)^4(x^3 + x^2 + 1)^4 \implies \mathrm{C}_{28} \cong \mathrm{T}_4 \times (\mathbb{F}_8[t]/(t^4))^2$ (symmetric rank $8 + 42 + 42 = \mathbf{92}$).
- **Over $\mathbb{F}_3$ ($E_{16}/\mathbb{F}_9$ and $X_{20}/\mathbb{F}_9 : y^2 = x^6 + i x^4 + x^2 + 2i$, $g = 2, N_1 = 20$):**
  - $x^{21} \mp 1 = (x \mp 1)^3(\Phi_7(\pm x))^3 \implies \mathrm{C}_{21}, \mathrm{C}_{21}^- \cong \mathrm{T}_3 \times \mathbb{F}_{729}[t]/(t^3)$ (symmetric rank $5 + 57 = \mathbf{62}$).
  - $x^{27} \mp 1 = (x \mp 1)^{27} \implies \mathrm{C}_{27}, \mathrm{C}_{27}^- \cong \mathrm{T}_{27}$ (symmetric rank **$94$**).
  - $x^{30} - 1 = (x - 1)^3(x + 1)^3\Phi_5(x)^3\Phi_{10}(x)^3 \implies \mathrm{C}_{30} \cong \mathrm{T}_3^2 \times (\mathbb{F}_{81}[t]/(t^3))^2$ (symmetric rank $5 + 5 + 36 + 36 = \mathbf{82}$).
  - $x^{30} + 1 = (x^2 + 1)^3 q_{4,1}(x)^3 q_{4,2}(x)^3 \implies \mathrm{C}_{30}^- \cong \mathbb{F}_9[t]/(t^3) \times (\mathbb{F}_{81}[t]/(t^3))^2$ (symmetric rank $14 + 36 + 36 = \mathbf{86}$).
- **Over $\mathbb{F}_5$ ($\mathbb{P}^1/\mathbb{F}_{25}$ and $E_{36}/\mathbb{F}_{25} : y^2 = x^3 + 1$, $g = 1, N_1 = 36$):**
  - $x^{35} \mp 1 = (x \mp 1)^5(\Phi_7(\pm x))^5 \implies \mathrm{C}_{35}, \mathrm{C}_{35}^- \cong \mathrm{T}_5 \times \mathbb{F}_{5^6}[t]/(t^5)$ (symmetric rank $10 + 90 = \mathbf{100}$).
  - $x^{40} + 1 = (x^4 + 2)^5(x^4 + 3)^5 \implies \mathrm{C}_{40}^- \cong (\mathbb{F}_{625}[t]/(t^5))^2$ (symmetric rank $57 + 57 = \mathbf{114}$).

---

## 3. Sample Explicit Tensors

### 3.1 Symmetric Rank-12 Tensor for $\mathrm{T}_6 = \mathbb{F}_5[x]/(x^6)$ (`tensors/f5_t6_sym_r12.txt`)

```text
# Explicit Bilinear Multiplication Tensor over F_5
# Algebra: T_6 = F_5[x]/(x^6)
# Modulus (c_0..c_6): 0 0 0 0 0 0 1
# Dimension: 6 | Rank: 12 | Symmetric (U=V): Yes
# Format: u_0..u_5 v_0..v_5 w_0..w_5 (entries in F_5)
241200 241200 023230
020110 020110 043313
100000 100000 103242
112310 112310 043210
414020 414020 020200
032140 032140 001310
201010 201010 023422
401330 401330 034144
142430 142430 030222
341340 341340 034311
303001 303001 000001
203001 203001 000004
```

### 3.2 Symmetric Rank-21 Tensor for $\mathbb{F}_4[t]/(t^4) \cong \mathbb{F}_2[x]/((x^2 + x + 1)^4)$ (`tensors/f2_f4_t4_sym_r21.txt`)

```text
# Explicit Bilinear Multiplication Tensor over F_2
# Algebra: F_4[t]/(t^4) ~= F_2[x]/((x^2+x+1)^4)
# Modulus (c_0..c_8): 1 0 0 0 1 0 0 0 1
# Dimension: 8 | Rank: 21 | Symmetric (U=V): Yes
# Format: u_0..u_7 v_0..v_7 w_0..w_7 (entries in F_2)
10110110 10110110 10001000
11011011 11011011 00001000
01101101 01101101 10000000
10010000 10010000 10011001
10011001 10011001 00001001
00001001 00001001 10010000
11000110 11000110 01010011
10101100 10101100 01100101
01101010 01101010 00110110
11100000 11100000 01110111
11101110 11101110 00000111
00001110 00001110 01110000
00100001 00100001 11000100
00110010 00110010 10001100
00010011 00010011 01001000
10100110 10100110 10111101
11001010 11001010 01101011
01101100 01101100 11010110
00010000 00010000 10111101
00010001 00010001 01101011
00000001 00000001 11010110
```

---

## 4. Independent Verification

A standalone zero-dependency Python 3 verifier is bundled. For every tensor in `tensors/index.json`, it checks the SHA-256 digest, verifies exact rank/dimension/symmetry/sparsity and zero dead terms, exhaustively checks all $d^3$ structure constants over $\mathbb{F}_q$, evaluates 256 deterministic pseudorandom polynomial products mod $M(x)$, and executes a mandatory last-term mutation control that must fail:

```bash
sha256sum -c SHA256SUMS
python3 verify_bilinear_wave3.py
```

---

## 5. References

- **[AGW91]** A. Averbuch, Z. Galil, and S. Winograd, *"Classification of all the minimal bilinear algorithms for computing the coefficients of the product of two polynomials modulo a polynomial. Part II: The algebra $G[u]/\langle Q^l\rangle$"*, Theoretical Computer Science 86(2), pp. 143–203, 1991.
- **[BDEZ12]** R. Bărbulescu, J. Detrey, N. Estibals, and P. Zimmermann, *"Finding Optimal Formulae for Bilinear Maps"*, WAIFI 2012, LNCS 7369, pp. 168–186, 2012 (IACR ePrint 2012/110).
- **[Blä05]** M. Bläser, *"A complete characterization of the algebras of minimal bilinear complexity"*, SIAM Journal on Computing 34(2), pp. 277–298, 2005.
- **[CO10]** M. Cenk and F. Özbudak, *"On multiplication in finite fields"*, Journal of Complexity 26(2), pp. 172–186, 2010.
- **[CO11]** M. Cenk and F. Özbudak, *"Multiplication of polynomials modulo $x^n$"*, Theoretical Computer Science 412(29), pp. 3451–3462, 2011.
- **[Pul26]** A. R. Pullagurla, *"Truncated polynomial multiplication over $\mathbb{F}_3$: $R_{\mathbb{F}_3}(\mathbb{F}_3[x]/(x^{10})) \le 27$ and an explicit family of rank $4n-13$"*, decomposition.ai, 2026.
- **[Ran12]** H. Randriambololona, *"Bilinear complexity of algebras and the Chudnovsky–Chudnovsky interpolation method"*, Journal of Complexity 28(4), pp. 489–517, 2012 (arXiv:1107.0336).
- **[Wan26]** C. Wang, *"Automated Lower Bounds for Bilinear Complexity over Finite Fields"*, arXiv:2603.07280, 2026.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T10:40:47Z`
- **Strongest Prior Published Record Checked:** For T_n over F_3 with 14<=n<=27, the strongest prior upper bounds I could locate are the README-cited Pullagurla [Pul26] family, 4n-13 (n<=24) and ceil((9n-50)/2) (24<=n<=60). I could not find that paper independently. No other public source states a bound below 4n-13 in this range. Wang, arXiv:2603.07280, has tables only up to N=11 for F_2 and F_3, with no F_5 entries and no entries for jet rings or for cyclic convolution of length >=12. The best public small-N community bounds are R_F3(T10)<=29 and R_F2(T10)<=30 (GitHub issue wcgbg/tensor-rank-lower-bound #2). I found no published comparable bound for F_{q^m}[t]/(t^e) over the prime field, for F_2 cyclic convolution C_12/C_18/C_20/C_24/C_28, for F_3 C_18^-/C_21/C_27/C_30, for F_5 T_6..T_11, or for F_5 C_35/C_40^-. Nothing found ties or beats any of the 51 claimed ranks.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2603.07280 (C. Wang, Automated Lower Bounds for Bilinear Complexity over Finite Fields, 2026; Table 1 upper bounds: R_F3(T8)<=22, R_F3(T9)<=27, R_F3(T10)<=31, R_F2(T8)<=22, R_F2(T11)<=36)
  - https://github.com/wcgbg/tensor-rank-lower-bound/issues/2 (community upper bounds R_F3(T10)<=29, R_F3(C9)<=26, R_F2(T10)<=30, R_F2(T11)<=35)
  - https://dev.to/slime_scout/a-rank-35-bilinear-algorithm-for-truncated-multiplication-mod-x11-over-gf2-and-rank-30-for-x10-53en
  - https://avesis.metu.edu.tr/yayin/5eebff44-7ffe-4377-a238-c9c95cb5c39b/multiplication-of-polynomials-modulo-xn (Cenk-Ozbudak, TCS 2011)
  - https://avesis.metu.edu.tr/yayin/f52efd8b-1943-44a2-9971-13ef1ac5b43e/on-multiplication-in-finite-fields (Cenk-Ozbudak, J. Complexity 2010)
  - https://arxiv.org/pdf/1705.07728 (Covanov, optimal formulae for bilinear maps)
  - https://arxiv.org/pdf/1303.7082 (elliptic Chudnovsky-type algorithms over F_2/F_3)
  - https://arxiv.org/pdf/2007.16082 (Chudnovsky-type algorithms on the projective line)
<!-- VERIFYHASH_PRIOR_ART_END -->
