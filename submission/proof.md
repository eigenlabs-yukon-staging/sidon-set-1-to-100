# Singer PG(2, F_13) Sidon Set of Size 12 in 1 to 100

## Claimed Set

$$A = \{1, 4, 8, 19, 21, 40, 52, 62, 78, 86, 87, 92\}$$

- **Elements (strictly increasing integers in 1 to 100):** `1, 4, 8, 19, 21, 40, 52, 62, 78, 86, 87, 92`
- **Size:** `12` (minimum element `1`, maximum element `92`, span `91`)
- **Number of pairwise sums $a_i + a_j$ ($1 \le i \le j \le 12$):** $\binom{12 + 1}{2} = 78$, all strictly distinct.

---

## Algebraic Construction via the Singer Difference Set of $PG(2, \mathbb{F}_{13})$

### 1. Finite Field and Primitive Element

Let $q = 13$ and $M = q^2 + q + 1 = 183 = 3 \cdot 61$. Consider the monic cubic polynomial
$$f(x) = x^3 + x^2 + 2 \in \mathbb{F}_{13}[x].$$
Evaluating $f(r) \bmod 13$ for every $r \in \{0, 1, \dots, 12\}$ gives:

| $r$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $f(r) \bmod 13$ | 2 | 4 | 1 | 12 | 4 | 9 | 7 | 4 | 6 | 6 | 10 | 11 | 2 |

Because $f$ has degree 3 and no roots in $\mathbb{F}_{13}$, $f$ is irreducible over $\mathbb{F}_{13}$, and $K = \mathbb{F}_{13}[x]/(f(x)) \cong \mathbb{F}_{13^3}$ is a field of order $13^3 = 2197$.

Let $\alpha = x \bmod f(x) \in K^\times$. The multiplicative group $K^\times$ has order $q^3 - 1 = 2196 = 2^2 \cdot 3^2 \cdot 61$. Direct modular polynomial exponentiation shows $\alpha^{2196} = 1$, while for each prime divisor $p \in \{2, 3, 61\}$ of $2196$:
- $\alpha^{2196/2} = \alpha^{1098} = 12 \ne 1$,
- $\alpha^{2196/3} = \alpha^{732} = 3 \ne 1$,
- $\alpha^{2196/61} = \alpha^{36} = 5 + 12\alpha + 12\alpha^2 \ne 1$.

Hence $\alpha$ is a primitive element of $K^\times$, and the quotient $K^\times / \mathbb{F}_{13}^\times$ is cyclic of order $M = 183$ (with $\alpha^{183} = 11 \in \mathbb{F}_{13}^\times$).

### 2. Singer (1938) Cyclic $(183, 14, 1)$-Difference Set

Identify the points of the projective plane $PG(2, \mathbb{F}_{13})$ with the cosets $[\alpha^k] \in K^\times / \mathbb{F}_{13}^\times$ for $k \in \mathbb{Z}/183\mathbb{Z}$. Let $H = \mathrm{span}_{\mathbb{F}_{13}}\{1, \alpha\} \subset K$ be the 2-dimensional $\mathbb{F}_{13}$-subspace of elements whose $\alpha^2$-coefficient is $0$. Define
$$D = \{k \in \{0, 1, \dots, 182\} : \alpha^k \in H\}.$$

**Why $D$ has distinct nonzero differences modulo $183$:** Suppose $k_1 - k_2 \equiv k_3 - k_4 \equiv d \not\equiv 0 \pmod{183}$ with $k_1, k_2, k_3, k_4 \in D$. Then $k_1 = d + k_2 + 183 m_1$ and $k_3 = d + k_4 + 183 m_3$ for some $m_1, m_3 \in \mathbb{Z}$, so $\alpha^{k_1} = \alpha^d (c_1 \alpha^{k_2})$ and $\alpha^{k_3} = \alpha^d (c_3 \alpha^{k_4})$, where $c_1 = \alpha^{183 m_1} \in \mathbb{F}_{13}^\times$ and $c_3 = \alpha^{183 m_3} \in \mathbb{F}_{13}^\times$ (since $\alpha^{183} = 11 \in \mathbb{F}_{13}^\times$). Because $H$ is an $\mathbb{F}_{13}$-subspace and $\alpha^{k_2}, \alpha^{k_4} \in H$, we have $c_1 \alpha^{k_2}, c_3 \alpha^{k_4} \in H$, and hence $\alpha^{k_1}, \alpha^{k_3} \in H \cap \alpha^d H$. Because $d \not\equiv 0 \pmod{183}$, multiplication by $\alpha^d$ does not preserve $H$ (if $\alpha^d H = H$, then $\{c \in K : cH \subseteq H\}$ would be a subfield properly containing $\mathbb{F}_{13}$ inside $K = \mathbb{F}_{13^3}$, forcing it to be all of $K$ since $[K : \mathbb{F}_{13}] = 3$ is prime, impossible because $\dim_{\mathbb{F}_{13}} H = 2 < 3$). Thus $H$ and $\alpha^d H$ are distinct 2-dimensional $\mathbb{F}_{13}$-subspaces of the 3-dimensional space $K$, so $\dim_{\mathbb{F}_{13}}(H \cap \alpha^d H) = 1$. Therefore $\alpha^{k_1}$ and $\alpha^{k_3}$ are $\mathbb{F}_{13}^\times$-multiples of one another, which implies $k_1 \equiv k_3 \pmod{183}$ and hence $k_2 \equiv k_4 \pmod{183}$.

Enumerating $\alpha^k \bmod f(\alpha)$ for $0 \le k \le 182$ yields the $q + 1 = 14$ exponents (whose $14 \cdot 13 = 182$ ordered differences therefore cover every nonzero residue modulo $183$ exactly once):
$$D = \{0, 1, 8, 24, 37, 41, 59, 107, 119, 128, 134, 139, 153, 181\}.$$

### 3. Affine Projection into $\{1, \dots, 100\}$

Since $\gcd(8, 183) = 1$, the affine map $k \mapsto y(k) = (8k + 77) \bmod 183$ is a bijection on $\mathbb{Z}/183\mathbb{Z}$ that preserves the distinct-difference property modulo $183$. Applying $y(k)$ to all 14 elements of $D$ gives:

| $k \in D$ | $\alpha^k \bmod f(\alpha)$ | $y(k) = (8k + 77) \bmod 183$ | $a = y(k) + 1$ | Kept in $A$? |
|---:|---|---:|---:|---|
| 59 | $7 + \alpha$ | 0 | 1 | Yes |
| 128 | $5 + 11\alpha$ | 3 | 4 | Yes |
| 37 | $2 + 5\alpha$ | 7 | 8 | Yes |
| 107 | $1 + 5\alpha$ | 18 | 19 | Yes |
| 153 | $10 + 8\alpha$ | 20 | 21 | Yes |
| 41 | $7 + 6\alpha$ | 39 | 40 | Yes |
| 134 | $11 + 4\alpha$ | 51 | 52 | Yes |
| 181 | $1 + \alpha$ | 61 | 62 | Yes |
| 0 | $1$ | 77 | 78 | Yes |
| 1 | $\alpha$ | 85 | 86 | Yes |
| 24 | $12 + 9\alpha$ | 86 | 87 | Yes |
| 139 | $2 + \alpha$ | 91 | 92 | Yes |
| 119 | $11 + 10\alpha$ | 114 | 115 | Dropped ($> 100$) |
| 8 | $1 + 3\alpha$ | 141 | 142 | Dropped ($> 100$) |

Keeping the 12 elements with $y(k) \in [0, 91]$ and translating by $+1$ produces
$$A = \{1, 4, 8, 19, 21, 40, 52, 62, 78, 86, 87, 92\} \subset \{1, 2, \dots, 100\}.$$

### 4. From Distinct Differences to Distinct Pairwise Sums

Because $A - 1 \subseteq (8D + 77) \bmod 183$, all nonzero differences of $D$ are distinct modulo $183$, and every positive difference of $A$ satisfies $0 < a_j - a_i \le 91 < 183$, all $\binom{12}{2} = 66$ positive differences $a_j - a_i$ ($i < j$) of $A$ are distinct modulo $183$ and hence distinct in $\mathbb{Z}$. Consequently, all pairwise sums $a_i + a_j$ ($i \le j$) are distinct: if $a_p + a_s = a_q + a_r$ with $p \le s$, $q \le r$, and $(p, s) \ne (q, r)$, then without loss of generality $p < q \le r < s$, which yields equal positive differences $a_s - a_r = a_q - a_p$ (since $r < s$ and $p < q$) with distinct index pairs $(r, s) \ne (p, q)$ (since $p < q \le r$), contradicting distinctness of positive differences.

---

## Direct Arithmetic Verification

1. **Range and strict ordering:** Every element of $A$ is an integer satisfying
   $$1 < 4 < 8 < 19 < 21 < 40 < 52 < 62 < 78 < 86 < 87 < 92 \le 100,$$
   so $|A| = 12$.
2. **All 78 pairwise sums $a_i + a_j$ ($a_i \le a_j$), listed in strictly increasing order:**

```text
  2=1+1,    5=1+4,    8=4+4,    9=1+8,   12=4+8,   16=8+8,
 20=1+19,  22=1+21,  23=4+19,  25=4+21,  27=8+19,  29=8+21,
 38=19+19, 40=19+21, 41=1+40,  42=21+21, 44=4+40,  48=8+40,
 53=1+52,  56=4+52,  59=19+40, 60=8+52,  61=21+40, 63=1+62,
 66=4+62,  70=8+62,  71=19+52, 73=21+52, 79=1+78,  80=40+40,
 81=19+62, 82=4+78,  83=21+62, 86=8+78,  87=1+86,  88=1+87,
 90=4+86,  91=4+87,  92=40+52, 93=1+92,  94=8+86,  95=8+87,
 96=4+92,  97=19+78, 99=21+78, 100=8+92, 102=40+62, 104=52+52,
105=19+86, 106=19+87, 107=21+86, 108=21+87, 111=19+92, 113=21+92,
114=52+62, 118=40+78, 124=62+62, 126=40+86, 127=40+87, 130=52+78,
132=40+92, 138=52+86, 139=52+87, 140=62+78, 144=52+92, 148=62+86,
149=62+87, 154=62+92, 156=78+78, 164=78+86, 165=78+87, 170=78+92,
172=86+86, 173=86+87, 174=87+87, 178=86+92, 179=87+92, 184=92+92
```

Every adjacent pair of sums in the list satisfies $s_m < s_{m+1}$, confirming by direct arithmetic that all 78 pairwise sums are distinct. Therefore $A = \{1, 4, 8, 19, 21, 40, 52, 62, 78, 86, 87, 92\}$ is a Sidon set in $1$ to $100$ with $12$ elements.
