# Minimum-Sum Sidon Set of Size 12 in 1 to 100

Elements:

$$A = \{1, 2, 5, 7, 19, 27, 34, 43, 62, 73, 83, 96\}.$$

## How the set was found

We ran an exact branch-and-bound search over Sidon sets of positive integers $\mathbb{Z}_{\ge 1}$ minimizing the element sum $\sum_{a \in A} a$. Let $m(k)$ denote the minimum element sum of any $k$-element Sidon set in $\mathbb{Z}_{\ge 1}$; for $k = 1, \dots, 11$, exact search gives $m(k) = 1, 3, 7, 15, 28, 48, 80, 121, 180, 255, 346$. Any partial Sidon set whose remaining $r$ elements are all at least $x \ge 1$ must contribute at least $r(x - 1) + m(r)$ to the total sum (since shifting those $r$ elements down by $x - 1$ yields a valid $r$-element Sidon set in $\mathbb{Z}_{\ge 1}$). Searching with this lower bound yields $A = \{1, 2, 5, 7, 19, 27, 34, 43, 62, 73, 83, 96\}$ with total sum $452$, span $96 - 1 = 95$, and all 12 elements inside $\{1, \dots, 100\}$.

An independent branch-and-bound enumeration of all Golomb rulers of length at most $99$ also confirms that $12$ is the maximum achievable size inside $\{1, \dots, 100\}$ (no 13-element Sidon set has span $\le 99$; the shortest 13-mark Golomb ruler has length $106$).

## Direct verification of the Sidon property

1. **Cardinality, integrality, bounds, and strict order:** $A$ consists of $12$ integers satisfying
   $$1 \le 1 < 2 < 5 < 7 < 19 < 27 < 34 < 43 < 62 < 73 < 83 < 96 \le 100.$$

2. **All $\binom{12 + 1}{2} = 78$ pairwise sums $a + b$ ($a \le b$) are strictly distinct:** Listed in strictly increasing order, the 78 sums are:

   - $2=1+1$, $3=1+2$, $4=2+2$, $6=1+5$, $7=2+5$, $8=1+7$
   - $9=2+7$, $10=5+5$, $12=5+7$, $14=7+7$, $20=1+19$, $21=2+19$
   - $24=5+19$, $26=7+19$, $28=1+27$, $29=2+27$, $32=5+27$, $34=7+27$
   - $35=1+34$, $36=2+34$, $38=19+19$, $39=5+34$, $41=7+34$, $44=1+43$
   - $45=2+43$, $46=19+27$, $48=5+43$, $50=7+43$, $53=19+34$, $54=27+27$
   - $61=27+34$, $62=19+43$, $63=1+62$, $64=2+62$, $67=5+62$, $68=34+34$
   - $69=7+62$, $70=27+43$, $74=1+73$, $75=2+73$, $77=34+43$, $78=5+73$
   - $80=7+73$, $81=19+62$, $84=1+83$, $85=2+83$, $86=43+43$, $88=5+83$
   - $89=27+62$, $90=7+83$, $92=19+73$, $96=34+62$, $97=1+96$, $98=2+96$
   - $100=27+73$, $101=5+96$, $102=19+83$, $103=7+96$, $105=43+62$, $107=34+73$
   - $110=27+83$, $115=19+96$, $116=43+73$, $117=34+83$, $123=27+96$, $124=62+62$
   - $126=43+83$, $130=34+96$, $135=62+73$, $139=43+96$, $145=62+83$, $146=73+73$
   - $156=73+83$, $158=62+96$, $166=83+83$, $169=73+96$, $179=83+96$, $192=96+96$

   Every entry is strictly larger than the previous one, and there are $13 \times 6 = 78$ entries, accounting for every unordered pair $\{a, b\}$ with $a \le b$ in $A$.

3. **Equivalently, all $\binom{12}{2} = 66$ positive differences $b - a$ ($a < b$) are distinct:** Listed in strictly increasing order, they are $1, 2, 3, \dots, 30$ (covering every integer from $1$ through $30$ consecutively) followed by $32, 33, 34, 35, 36, 38, 39, 40, 41, 42, 43, 46, 49, 53, 54, 55, 56, 57, 60, 61, 62, 64, 66, 68, 69, 71, 72, 76, 77, 78, 81, 82, 89, 91, 94, 95$.

Therefore $A = \{1, 2, 5, 7, 19, 27, 34, 43, 62, 73, 83, 96\}$ is a valid Sidon set in $\{1, \dots, 100\}$ of maximum size $12$.
