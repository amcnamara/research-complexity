# An exact column count and the cost of listing multipliers

CLOCK · [Realization](../../../../../../OBLIGATIONS.md) · [Exact computation](schedules.py) · [Rounding lemmas](Round.lean)

**The free digit count admits an exact $`2^{2w+O(w/\log w)}`$ bit-time algorithm on $`1^w`$.** It visits $`4^{w-1}`$ carry vectors per column for each surviving multiplier word. Even listing only the multiplier words of actual decorations takes superpolynomial time. Along an infinite sequence of widths the number of such words is $`2^{\Theta(\sqrt w)}`$. These bounds use elementary estimates. A published irrationality bound gives additional uniform estimates below. Polynomial evaluation of the sum remains open.

## What is counted

Keep the [original square rules](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit) and the fixed one-isolate machine. Write $`D=(2,1)`$ and $`N=(1,3)`$ for doubling and division by three. A schedule specifies one pair $`(p,q)`$ per **nonterminal** row. Each digit lies in $`\{1,\ldots,6\}`$. Across an interface the upper digit $u$, lower digit $v$, left carry $a$ and right carry $b$ obey

```math
pu-qv=b-a,\qquad a,b\in\{-1,0,1,2\}. \qquad (1)
```

Adjacent columns share carries except across the cut. Let $`Z_w`$ count digit squares including their schedule and all its carries. The terminal digits have already been counted in $`Z_w`$. Only the terminal pair and carries are free. By [the earlier factorization, (1)–(2)](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#counting-the-free-fields), the digit factor and the labelled middle coefficient are

```math
A_w=2\cdot4^{w+1} Z_w,\qquad C_n=n!\,A_w H_{w-1},\qquad n=2cw^2. \qquad (2)
```

Here $c$ is the fixed scale and $`H_{w-1}`$ counts indexed accepting histories. The calculation of $`A_w`$ below uses only the digit rules, even when there is no history.

## Exact algorithm

Let $`S_w`$ count schedules admitting a decoration and $`B_w`$ count schedules passing the following test on row totals. Start with all integers in $`[w,6w]`$. At each letter replace the current set by all integers $u$ in that interval for which some previous total $t$ satisfies

```math
|pt-qu|\le3. \qquad (3)
```

Keep each word with a nonempty set. Telescoping (1) proves $`S_w\le B_w`$. The test is only a filter. Enumerate by extending surviving prefixes, retaining a set per prefix, without branching over individual totals. Testing one extension costs polynomial time in $w$. The bound below applies to every prefix length up to $w-1$.

For each surviving word sweep the square by columns, from top to bottom inside each column.

* Initialize every vector of $w-1$ left carries with weight one. Both horizontal ends are open.
* At column start try all six top digits with the current weight. At row $j$ keep the already chosen right carries above $j$, the current and remaining left carries, and the current digit $u$. Try all four new right carries $b$. Equation (1) fixes $`v=(pu+a-b)/q`$. Keep it precisely when integral and in range. Replace $a$ by $b$, advance with digit $v$ and add weights on identical records.
* Sum over the last digit. Use the new vector for the next column. After $w$ columns sum all carry vectors. Sum over schedules and multiply by the terminal factor in (2).

Each path includes all first and last choices once. In particular at $w=1$ the empty vector passes through a single top digit choice and its sum. The result is $`6\cdot2\cdot4^2=192`$. The bound of $`6\cdot4^{w-1}`$ simultaneous records holds inside each column. Sorting and adding the constant number of updates per record costs a polynomial factor even on sequential tapes. All partial counts have $`O(w^2)`$ bits by counting possible assignments to the constant alphabet per cell, including boundaries. The depth-first enumeration needs polynomial space beyond the current sweep. The total space bound in bits is $`4^w w^{O(1)}`$.

## Why few schedules pass the test

Set $`\alpha=\log_6 2`$. For any path of totals set $`y_j=\log_6(t_j/w)\in[0,1]`$, and write $`b_j`$ for the number of letters $N$ before step $j$, starting at zero. Then

```math
y_j=y_0+j\alpha-b_j+e_j,\qquad |e_j|\le 6j/w. \qquad (4)
```

Indeed the log error per step is the difference of the base-six logarithms of two numbers at least $w$ and within three of each other by (3). The loose bound follows by the mean value theorem. Both endpoints of the log interval are allowed. Compare [Siefken, v2, Proposition 3 and equation (2)](https://arxiv.org/pdf/1410.1572v2#page=5) on telescoping and [Proposition 7](https://arxiv.org/pdf/1410.1572v2#page=8) on the rotation, attributed there to Liousse. Here the errors come from finite open rows.

**Block bound.** Consider blocks of length at most $L$, restarting the indices at each block. Suppose the possible starting logs are divided into intervals of length $`\delta`$ (the final interval can be shorter). Assume $`6L/w=O(\delta)`$, with $`\delta=o(1)`$, and take a reference step $`\beta`$ with $`L|\alpha-\beta|=O(\delta)`$. Suppose any arc of length $`O(\delta)`$ contains at most constantly many of the residues $`j\beta\bmod 1`$ for $`1\le j\le L`$, counted with multiplicity.

For one starting interval with left endpoint $x$, the unwrapped value $`y_j+b_j`$ lies within $`O(\delta)`$ of $`x+j\beta`$. Thus $`b_j`$ is forced by taking the floor unless that reference value is near an integer. Only constantly many indices are exceptional. Each admits at most two choices for large $w$, including exact endpoint coincidences. These integers determine all letters by differences. At the end of the block the log lies in a constant number of intervals, using consecutive equal-width buckets starting at zero, with the endpoint one assigned to the last bucket. Hence there are at most

```math
O(1/\delta)\,2^{O(\lceil w/L\rceil)} \qquad (5)
```

possible words of any specified prefix length. Only the first interval is paid for globally. The implicit constants are independent of the width.

Take $`L=\lfloor(\log_2 w)/2\rfloor`$, $`\beta=\alpha`$ and $`\delta=L/w`$ for large $w$. For $`1\le d\le L`$ and the nearest integer $r$ to $`d\alpha`$, the distinct integers $`2^d,6^r`$ differ by at least one and are at most $`\sqrt6\,2^L`$. Thus the distance to the nearest integer, $`\lVert d\alpha\rVert`$, is at least $`1/(\sqrt6\,2^L\ln6)`$, much larger than $`\delta`$. This proves the spacing hypothesis and gives $`B_w\le2^{O(w/\log w)}`$. Paying also for all depths and failed extensions, and then for the column sweeps, proves the stated time bound. The algorithm itself uses integers only.

## Many distinct words really occur

**Lifting small errors.** Suppose a sequence of real slopes $x$ in $`[1,6]`$ has consecutive pairs $x,y$ with letter $`(p,q)`$ satisfying $`|px-qy|\le1/(3w)`$. Put

```math
P_i(x)=\lfloor ix+1/3\rfloor,\qquad c_i=pP_i(x)-qP_i(y)
\qquad (0\le i\le w). \qquad (6)
```

The successive prefix differences lie in the digit range. Each rounding error lies in $`(-2/3,1/3]`$. For $D$ their weighted difference lies strictly between $`-5/3`$ and $`4/3`$, and for $N$ between $`-5/3`$ and $`7/3`$. Adding $`i(px-qy)`$ thus puts the integer $`c_i`$ strictly between $-2$ and $3$. Differencing gives (1). No equality of the two endpoint carries is required.

**A returning block.** Assume $`6\le h\le w-1`$ and an integer $r$ with

```math
|\alpha-r/h|\le 1/(512w). \qquad (7)
```

Start at slope three. Choose either $DN$ via six or $ND$ via one, in both cases reaching two after two letters. To spread the remaining error, put

```math
z=6^r/2^h,\qquad s_j=1+\frac{j-2}{h-2}(z-1)\qquad (2\le j\le h).
```

For each step from $`j=2`$ through $h-1$ form $`u=2x s_{j+1}/s_j`$. Take $D$ with next slope $u$ if $`u\lt6`$, otherwise take $N$ with next slope $u/6$. Indeed $`|\ln z|\le h\ln 6/(512w)`$, so $`|z-1|\le4h/(512w)`$ and $`s_j\ge1/2`$. Therefore

```math
\left|\frac{s_{j+1}}{s_j}-1\right|\le
\frac{8h}{512w(h-2)}\le\frac{12}{512w}.
```

The test keeps slopes in $`[1,6)`$ in this part of the block. The error $`|px-qy|`$ is at most $`12\cdot12/(512w)\lt1/(3w)`$. The final slope is three times an integral power of six, since every step multiplies by two with a possible division by six and the corrections telescope to $z$. In range it must equal three. The two words concatenate independently. Repeat and truncate a fixed continuation for any leftover steps. Equation (6) lifts every word to an actual square, proving

```math
S_w\ge 2^{\lfloor(w-1)/h\rfloor}. \qquad (8)
```

**Matching subsequence.** There are infinitely many reduced fractions $r/h$ within $`1/h^2`$ of the irrational $`\alpha`$. For each integer $Q$ two of the $Q+1$ fractional parts from zero through $`Q\alpha`$ are in the same one of $Q$ equal intervals. Subtract and reduce to get denominator $`h\le Q`$ with error at most $`1/(hQ)`$. Bounded denominators cannot suffice as $Q$ grows. Take $`w=\lfloor h^2/512\rfloor`$. For all sufficiently large such $h$, (7) and (8) apply. For (5) use $`L=h`$, $`\delta=1/h`$, $`\beta=r/h`$. The residues form the entire uniform grid, and both block errors are $`O(1/h)`$. Hence

```math
2^{\Omega(\sqrt w)}\le S_w\le B_w\le 2^{O(\sqrt w)}
```

on these widths. Even a perfect feasibility filter cannot make enumeration of distinct schedules polynomial.

**Optional uniform refinement.** Use only the asymptotic irrationality measure $`\le8.616`$ in [Siefken v2, 29 September 2015, Corollary 32](https://arxiv.org/pdf/1410.1572v2#page=27), derived there from Rhin. Thus $`|\alpha-r/h|\ge h^{-9}`$ for all large $h$. In (5) take $`L=\lfloor w^{1/9}\rfloor`$, $`\delta=L/w`$ and $`\beta=\alpha`$. The spacing is at least $`L^{-8}`$ for large $w$ including the finitely many small denominators by irrationality. For (8) take $`Q=\lceil512w^{8/9}\rceil`$ in the pigeonhole argument. Then $`h^8\ge Q`$, so $`hQ\ge512w`$ and (7) holds. This gives, for all sufficiently large widths,

```math
2^{\Omega(w^{1/9})}\le S_w\le B_w\le 2^{O(w^{8/9})}.
```

The [published article](https://doi.org/10.1017/etds.2015.118) concerns a different tiling system. The corollary as stated in the linked preprint is an external premise for this last refinement only. I did not independently audit [Rhin's original bound](https://doi.org/10.1007/978-1-4757-4267-1_11). The count algorithm and the superpolynomial enumeration obstruction above need neither bound. Priority for these finite schedule results is open.

## Verification and scope

Run `python3 -B schedules.py` in this directory. The counts below include both independent cut ends, the free first and last digits subject to their adjacent constraints, and all terminal fields.

| Side | Total-feasible schedules | Realized schedules | Digit count | Bits |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 192 | 8 |
| 2 | 2 | 2 | 73,728 | 17 |
| 3 | 4 | 4 | 113,906,688 | 27 |
| 4 | 7 | 7 | 786,346,106,880 | 40 |
| 5 | 7 | 7 | 8,256,419,248,537,600 | 53 |

The replay checks all schedules through side four against the filter. It also checks (6) directly for three concatenated blocks with $`h=137`$, $`r=53`$, $`w=412`$, giving eight distinct schedules. For this small test the actual local errors are checked directly, without invoking (7).

[Round.lean](Round.lean) checks the rational version of (6), including the floor rule and both digit and carry bounds after clearing denominators. The constructed cycles use rational slopes. From the repository root run

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Round.lean")
```

Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. The counting algorithm, schedule bounds and asymptotics are hand arguments. These results concern explicit enumeration. They allow other ways of summing schedules together. They imply no lower bound for computing the single number $`A_w`$, the middle coefficient or its positivity.
