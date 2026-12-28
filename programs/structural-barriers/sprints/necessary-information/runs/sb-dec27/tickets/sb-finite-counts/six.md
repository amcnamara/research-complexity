# Recovering the sign for six omissions

**Computer-assisted candidate theorem.** The [five-omission comparison](omissions.md) extends to six. In the fixed-count binary model,

```math
\#\{i:m_i\lt N-6\}\le1\quad\Longrightarrow\quad T\ge R .
```

In particular this settles every count list at $N-K\le6$, with no limits on $N,K,L$ beyond feasibility and the stated redundancy. It allows an exceptional receiver of count $K$ even for $N-K\gt6$.

Use the notation and proof through (3) of [the preceding argument](omissions.md). A negative group in (4) prevents the direct proof. Two modifications suffice.

## When two fresh rows remain

At $r=2$, after averaging the coloop bits of $y$, remove all terms omitting at least two coloops from each score. They are constants. Omitting more than two fails. With exactly two, success requires both fresh rows to be sampled, their projections on the two coloop coordinates to span, and the sampled fixed rows to span the complementary subspace. The projections are averaged and the last test is fixed. Thus all removed terms are nonnegative constants and the expansion over sublists applies again. Keeping a fixed basis is still possible and gives strictly positive scores at zero.

Equivalently, throughout all comparisons at $r=2$ set $B_d(V)=0$ if $V$ contains two or more coloop positions. No surviving numerator changes. Indeed $S$ containing $W$ and two coloops would give $h(S)\ge3$ from the three independent supported words. The coloop positions inside a union are exactly the unit words of the subspace on that union, since such a word has no support outside it. At $r=1$ use the original reduction to no coloops. At $r\ge3$ use the original comparison unchanged.

## Which groups can lose

For every fixed $W$ work in a common vector space of column labels. Use as label of each position its coordinate vector modulo the image of the fixed matrix $X$. Then $h(S)$ equals $`|S|`$ minus the rank of its labels. Within any union $U$, the relations among the labels are precisely the subspace $C$ tested in (4). Hence tests on the labels involving just linear relations make sense in the entire prefix even when computed using only $C$.

[omit.cpp](omit.cpp), run with `3 6`, tests (4) for $3\le d\le6$ below the threshold (3), with the preceding change at $r=2$. A negative sum is accepted only after the test `special` described below. The [enumeration proof](omissions.md#small-unions-suffice-for-the-rest) still applies. There are at most eleven positions. With $r\le6$ the common integer scale is at most $`2^{21}`$ and both tables have entries bounded by $`2^{21+6+6}`$. Each side has at most $`4^{11}`$ products, so signed 128-bit accumulation is sufficient.

No negative group remains at $d\le5$. The additional coverage at $d=6$ is as follows. Presentations include repetitions. The exclusion column counts those containing unit words outside $W$, omitted only at $r=1$.

| $w$ | Last $r$ | Presentations | Exclusions | Negative groups at $r=1$ | Negative groups at $r\ge2$ |
|---|---|---|---|---|---|
| 2 | 6 | 78726 | 14825 | 12 | 0 |
| 3 | 5 | 187402 | 32370 | 25 | 0 |
| 4 | 5 | 380206 | 60119 | 0 | 0 |
| 5 | 5 | 582211 | 78574 | 0 | 0 |

The test accepts a negative group only for $d=6,r=1,n=11$. There must be two independent labels $x,e$ with plane $E=\langle x,e\rangle$. The distinguished positions in $W$ and the **other positions of the union with labels in this plane** have one of the following forms, up to order. The last column is a scale used below.

| Labels on $W$ | Other labels in the plane | $c$ |
|---|---|---|
| $x,x$ | $e,e,e$ | 24 |
| $x,x$ | $e,e,e+x$ | 8 |
| $x,e,e+x$ | $e,e$ | 8 |

The remaining six positions must come in pairs from three linearly independent cosets modulo $E$. Inside each coset divide its positions into two colors according to their coset modulo $\langle e\rangle$. Each of the three pairs must have different colors.

In `special` the minimum binary integer in each coset modulo $C$ is a linear representative. Indeed row reduce a basis with highest set bits as pivots. Clearing those bits is linear and gives the minimum since the highest differing bit upon adding any nonzero codeword goes from zero to one. The same holds for reduction modulo $E$. The zero test, two generators of the plane, the labels in it and the color tests can therefore use bitwise exclusive-or. Three distinct nonzero reduced cosets are independent exactly when their sum is nonzero.

## Include the neighboring unions

Fix $W$. For each pattern in the table, fix the additional positions in the plane and an unordered triple of independent cosets in the entire prefix modulo that plane. Include all unions obtained by taking **one or two** positions in each of the three cosets. This defines disjoint families of unions for that $W$.

* When $w=2$, the label $x$ is fixed by $W$. Among the other chosen positions there is a unique class of size three modulo $\langle x\rangle$. It consists of the three extra plane positions. Each outside class has at most two since this quotient refines reduction modulo $E$. Within the class of size three the majority label determines $e$.
* When $w=3$, the plane is determined by $W$. The two extra positions in that plane determine $e$. The two choices of $x$ from the other labels of $W$ differ by $e$ and specify the same family. Use a single choice, for example the first label unequal to $e$ in a fixed ordering of $W$.

Thus from a union we recover the plane, the extra positions there and the three cosets. No positive group can be spent twice in the comparison for a fixed coefficient. Every negative group is covered by the test above.

Write $q$ for the number of singleton choices and $b$ for the number of pairs of different colors. In the units of (4) with both tables scaled by two, the individual sum is at least

```math
c\,2^{-q}(2-b). \qquad (5)
```

[balance.py](balance.py) checks the local table (5) with the independent kernel calculation in [omit.py](omit.py). Take $x=1,e=2$ in bit encoding. One chosen label per coset can be made $4,8,16$ by changing basis since these are independent modulo the plane. Each slot now has five possibilities, a singleton or a second label differing from the first by $0,1,2,3$. Differences one and three are mixed. Permuting the slots leaves 35 tests for each row of the table. This verifies (5) for all required unions including the smaller ones.

Within a single coset with $u,v$ positions of the two colors give each singleton weight $1/2$ and each unordered pair weight one. The total is

```math
(u+v)/2+\binom{u+v}2=(u+v)^2/2 .
```

The mixed weight is $uv\le(u+v)^2/4$. Under these weights normalized independently in the three cosets, the expectation of $b$ is at most $3/2$. Consequently (5) sums to at least $c/2$ times the product of the three total weights. Empty families contribute zero. Every other union already had nonnegative sign. This proves the adjacent coefficient order after summing the unions and finishes the proof by [the reciprocal step](omissions.md#the-coefficient-test).

## Checks

[Thin.lean](Thin.lean) checks the scalar mixed-weight bound and the resulting three-term inequality, as well as the long-tail double-count implication. The classification of the negative groups, the local table, their disjoint allocation and the probability reduction are not formalized. In addition to the table check, [balance.py](balance.py) directly sums 3375 examples for each row, independently allowing each of the four labels per coset zero or one occurrence and requiring a nonempty choice of available positions per coset. All 10125 sums are positive.

For replay from this directory run

```sh
set -e
out="$(mktemp -d)/omit"
clang++ -std=c++20 -O3 -Wall -Wextra -Werror omit.cpp -o "$out"
"$out" 3 6
python3 -B balance.py
```

An upper endpoint of five replays the original certificate. An upper endpoint of six enables both the two-coloop separation for all tested omission counts and the classification of negative groups. No empirical extrapolation to seven omissions is used.
