# The balanced cut and a second proof of the coverage bound

This record distinguishes checks designed from the statement from the later alternative proof using the pinned projections.

## Before disclosure of the proof

Take a positive guard $G$, ordered cofactors $`A=H(\cdot,0)`$ and $`D=H(\cdot,1)`$, and increasing $`f(x)=H(x,\neg G(x))`$. A pivot has $`A(x)=0,D(x)=1`$. At a pivot $`f(x)=1-G(x)`$. If $f$ has a cheap positive circuit, let every signal equal this same circuit. On true pivots the two replacements are zeros and cannot raise a zero guard. On false pivots they are ones and cannot lower a one guard. This proves perfect success at the price of one shared answer. For fixed $`c\gt0,k\ge2`$ and sufficiently large $N$ this meets the requested bound.

### What is available without an answer circuit

Choose a uniformly random coloring of the $N$ positions with class sizes differing by at most one, with the two colors interchangeable. Let $`C_i`$ be the indicator of the first color. With $`x+i`$ setting coordinate $i$ to one and $`x-i`$ setting it to zero, use

```math
T_i(x)=A(x+i)\lor(D(x-i)\land C_i).
```

The vector is positive, chosen before the input or pair, and costs at most $`N(2B+2)`$ binary gates by separate restrictions of the two cofactors. At a pivot let $y$ be obtained by simultaneously setting the two tested coordinates to the complements of their signals read at $x$.

* If a zero guard rises, $`f(x)=1`$. If only one endpoint $j$ rose, $`y\le x+j`$ would force $`G(x+j)=1`$ and $`f(x+j)=1`$, so $`A(x+j)=1`$. This contradicts the rise of that endpoint. With no rise the guard cannot rise. Thus both original bits were zero and both signals zero. For either endpoint $`D(x-i)=D(x)=1`$, so both colors were zero.
* If a one guard falls, $`f(x)=0`$. A single falling endpoint $j$ gives $`x-j\le y`$, forcing $`G(x-j)=0`$ and $`f(x-j)=0`$. Then $`D(x-j)=0`$ and $`A(x+j)=A(x)=0`$ preclude that fall. Thus both bits were one and both signals one, requiring both colors one.

A given pair splits with probability $`\lfloor N^2/4\rfloor/\binom N2`$. Each specified monochromatic outcome has half the remaining probability. This gives the baseline

```math
b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)}=\frac34+\begin{cases}1/(4N)&N\text{ odd},\\[0pt]1/(4(N-1))&N\text{ even}.\end{cases}
```

For example $`A=G`$ equal to the AND of the two tested bits and $`D=1`$ give a total constant-one answer. At both bits zero the two signals equal their colors and failure has exactly the predicted probability. This is tight for this rule. One can of course broadcast the constant on that example.

The rounding is consequential. If an extraction used only $`N-2`$ positions, for even $`N\ge4`$ it would encounter $`b_{N-2}-b_N=1/(2(N-3)(N-1))`$. This exceeds $`c/N^k`$ eventually for every $`k\gt2`$ and also for $`k=2`$ with $`c\le1/2`$. Comparing only a clique of fresh positions misses the required precision.

## After disclosure of the proof

I use the [pinned projections and estimate (6)](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#L81-L98). The next argument replaces the bounded subset of witnesses and the exponential estimate in [the local charge (9)–(10)](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/coverage.md#L46-L76) by one second moment over all witnesses. It gives the same final bound (7) with a weaker intermediate minority limit.

Fix one seed word and one deterministic positive vector. For each sign, choose a uniform unordered pair and a uniform label of size $`\ell`$ outside that pair, then draw the prescribed projection. A positive mark is an endpoint output one on the low projection. A negative mark is an output zero on the high projection. Coverage means at least one mark. Denote the probabilities by $`R_+,R_-`$. Use

```math
N\ge\ell+2,\qquad \ell\ge1280,\qquad \rho\le1/2048,\qquad \tau=\exp(-\ell/256).
```

At position $i$ choose either sign as the first sign. Write $`a_j`$ for the chance it marks $i$ with partner $j$, and $`b_k`$ for the opposite mark probability with partner $k$. The following proof uses both directions of (6) to permit either ordering of the signs.

### Using all witnesses at once

Let $`S=\{k:b_k\gt\tau\}`$ and $`s=|S|`$. The opposite total is at most $`s+N\tau`$. For each $`k\in S`$, call $j$ witnessed if some opposite realization marking $i$ with partner $k$ has $j$ in its label. At most $`N/128`$ partners are unwitnessed for each $k$, including $k$ itself. Otherwise every marking label avoids more than $`N/128-1`$ of the $`N-2`$ available positions. Sequential sampling without replacement bounds the probability of that avoidance by $`\exp(-\ell(N/128-1)/(N-2))\le\tau`$, a contradiction.

For fixed $j$ let $`W_j\subseteq S`$ be the partners witnessing it. Fix one entire marking realization per member of $`W_j`$. Draw a fresh first-sign test for partner $j$. Write $X$ for its label, $`Z=|W_j\cap X|`$, $M$ for the indicator that the first sign **misses** at $i$ and $`U=\ell s/(N-2)`$. Then

```math
\mu_j=\mathbb E Z=\frac{\ell |W_j|}{N-2}\le U,\qquad \mathbb E Z^2\le\mu_j+\mu_j^2\le(1+U)\mu_j,\qquad \mathbb E[MZ]\ge(1-\rho)\mu_j.
```

The second moment follows by expanding the square. Any two distinct positions have inclusion probability $`\ell(\ell-1)/((N-2)(N-3))\le(\ell/(N-2))^2`$. For the last inequality condition only on the inclusion of one witnessing position $k$ at a time. Opposite marks at $i$ contradict monotonicity on ordered words. The order failure probability against its fixed witness is at most $`\rho`$. Sum over $k$ by linearity, allowing arbitrary dependence among those failures.

Pointwise $`2(1+U)MZ-Z^2\le (1+U)^2M`$ by squaring $`1+U-Z`$ when $`M=1`$. Taking expectations and cancelling one factor $`1+U`$ gives

```math
(1+U)(1-a_j)\ge(1-2\rho)\mu_j.
```

For any set $V$ of partners sum this over $j$ in $V$. Each member of $S$ witnesses at least $`|V|-N/128`$ of them. In particular, writing $`D_V=\sum_{j\in V}(1-a_j)`$, we have

```math
(1+U)D_V\ge\frac{255}{256}U(|V|-N/128). \qquad (A)
```

### From missing marks to the cut

1. At each position, one sign has total weight at most $`N/20`$. For $`s\le N/32`$ the opposite total is at most $`N/32+N\tau\le3N/64`$. Otherwise $`U\ge40`$. For the full partner set, (A) gives missing weight at least $`(255/256)(40/41)(63/64)N\gt19N/20`$ on the first sign.
2. If the opposite sign has total weight at most $`N/20`$ and $`|V|\ge N/4`$, then $`\sum b_k\le D_V+N\tau`$. Indeed (A) gives $`(1+U)D_V\ge UN/5`$. Since $`UN\ge1280s`$, the latter dominates $`(1+U)\min(s,N/20)`$.

At each position designate a sign satisfying step 1 as minority and prefer the other. Write $`u+v=N`$ for the two preference class sizes and $`P=\binom N2`$. Count one unit for each signed pair having a preferring endpoint. There are $`P+uv`$ such units. For each crossing pair and each sign, subtract the probability its unique preferring endpoint misses. Add every minority mark probability on all incidences. This bounds $`P(R_++R_-)`$ from above by the union bound.

If both parts have at least $`N/4`$ positions, step 2 pays for the additions out of the subtractions with at most $`N^2\tau`$ left. Otherwise $`uv\le3N^2/16`$ and even adding $`N^2/20`$ fits under $`\lfloor N^2/4\rfloor`$ for the stated lengths. Hence

```math
\frac{R_++R_-}{2}\le b_N+\frac{N}{N-1}\tau .
```

This count makes no choice of cut in the circuit. It holds separately for each word and vector, so it passes to the mean for any law.

### Why conditioning matters

Here is an adverse control just for the abstract comparison. Keep uniform labels but give all low observations a common bit equal to one. On high observations set that bit to zero with probability $`\rho`$ and to one otherwise. Use identical remaining bits. Half the signals read that bit and half are constant zero. With even $N$, positive coverage is $`b_N`$. Negative coverage is $`b_N+\rho\binom{N/2}{2}/\binom N2`$. The order failure probability averaged over both realizations is only $`\rho`$, even after conditioning on the required label inclusions. Fixing a rare high realization raises it to one. With $`N=16384`$, $`\ell=4096`$ and $`\rho=1/2048`$, the excess of average coverage is $`8191/134209536`$, larger than $`N2^{-16}/(N-1)=1/65532`$, which itself exceeds the allowed tail. This isolates the weakness of an averaged order premise. The pinned construction supplies the stronger conditional premise.

## Verification

* [Pair.lean](Pair.lean) checks positivity of the coloring rule, broadcast, exchange of endpoints and the necessary conditions on one specified endpoint in each failure direction. Exchange gives the other endpoint. [baseline.py](baseline.py) enumerates all increasing cofactor and guard triples with ordered cofactors and increasing answer on two and three bits, 102 and 2,288 respectively. It checks 75,884 updates across them, plus 403,898 pair and balanced-color choices for lengths two through thirteen. It also detects two wrong variants, using the colors without the cofactor tests and recomputing after the first edit.
* [Moment.lean](Moment.lean) proves the pointwise square inequality and its sum with finite nonnegative weights. For (A) take outcomes to be partners in $V$ and their fresh draws, each partner with total weight one. The theorem takes the displayed first moment, second moment and marked-incidence estimates as premises and weakens the constant to $`255/256`$. It checks steps 1 and 2, the cut arithmetic given the incident sums and floor bounds, and the two signs of the predictor advantage. The labels, conditional probabilities, summation of incidences, circuit realization and asymptotic estimates are hand arguments.
* [moment.py](moment.py) tests all mark events on small uniform label spaces, with witness sets taken up to permutation and the worst conditional marking rate computed directly. It checks 11,028 cases, 16,345 possible heavy counts at five lengths and the adverse control above. These finite tests are separate from the proof.

Run each block from the repository root. The trust-zero Lean 4.19.0 runs printed only `propext`, `Classical.choice` and `Quot.sound` among the axioms. `PairTest.positive` uses none.

```sh
set -eo pipefail
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-gain
python3 -B "$d/baseline.py"
python3 -B "$d/moment.py"
dir="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd lean
lean -t0 -DwarningAsError=true -j 2 --root="$dir" "$dir/Pair.lean"
```

The second proof uses the built Mathlib dependency at the checked revision in the sibling checkout.

```sh
set -eo pipefail
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-gain
base=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Moment.lean"
```
