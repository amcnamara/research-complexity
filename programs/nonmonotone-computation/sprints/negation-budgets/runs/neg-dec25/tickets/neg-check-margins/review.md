# One family for all margins

**CHECK verdict. Confirmed under the stated premise.** Fix $`a\gt1`$. Assume increasing seeds of ordinary polynomial size and exponential monotone size at **every sufficiently large** input count, with common exponents as specified below. For this $a$ there is a single total increasing family essential on all $N$ bits. Write $`C_p`$ for the minimum exact nonuniform size with at most $p$ NOTs, and set

```math
p_c(N)=\lfloor\log_2 N\rfloor-\lfloor\log_2\lfloor\log_2 N\rfloor\rfloor-c.
```

| After the family has been fixed | What holds at every sufficiently large length |
| --- | --- |
| Baseline | $`C_{p_0(N)}(f_N)\le N^a`$ |
| Each fixed integer $c$ | Some fixed $`B_c`$ gives $`C_{p_c(N)}(f_N)\le N^{B_c}`$ |
| Each fixed real $B$ | Some fixed integer $`c_B`$ gives $`C_{p_{c_B}(N)}(f_N)\gt N^B`$ |
| Each integer $`c(N)\to\infty`$ with $`p_{c(N)}(N)\ge0`$ eventually | For every fixed $B$, $`C_{p_{c(N)}(N)}(f_N)\gt N^B`$ eventually |

The polynomial degree can grow with the fixed margin. A fixed margin that rules out every polynomial would contradict the second row. The lower bounds allow arbitrary sharing and redesign. Length thresholds can depend on the fixed parameters and, in the last row, on the schedule.

**Scope and exposure.** This checks the [assigned family](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/family.md) from `neg-synth-margin` for the [reuse obligation](../../../../../../OBLIGATIONS.md). The [review record](../../results/neg-check-margins.json) preserves the exact test, exposure and all nine file hashes at the [approved revision](https://github.com/amcnamara/research-complexity/blob/fc6cb3d241e44843ce4e99409f71c15058569e6d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-hour-04.md#L84) `c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9`. No verdict on alternate seed sources, other transfers, uniformity, randomized receivers or priority.

I froze the statement-first test at 08:22:50 UTC on 26 December 2026. Thirteen earlier reviews here exposed me to central bands, extraction from disjoint copies, joint inversion, padding, deletion schedules and the uniform EVEN construction. I had also seen related supervisor reports and allocation titles. I did not recall a complete proof of this simultaneous claim. The test targeted a possible hidden dependence of the family on the exponent request or margin. I checked both ends of dyadic intervals, thin bands, support, the cost as $a$ approaches one, and the difference between eventual and subsequential growth. The following independent construction uses a different allocation and an inverter for the band boundaries. The pinned allocation is checked separately below.

## Independent construction

All logs below are binary. Let $M$ denote minimum exact monotone size. Fix $`a\gt1`$. The only hardness assumption I need is a choice $`g_m`$ at **every** sufficiently large integer $m$, increasing and total, with ordinary circuit size at most $`m^A`$ and $`M(g_m)\ge2^{\lambda m}`$ for fixed $`A,\lambda\gt0`$. Depth and fan-out are unrestricted. All circuits below are deterministic and nonuniform with one output unless describing a subcircuit. Wires, inputs and constants are free. Count each binary AND and OR and every unary NOT, including input negations.

Choose positive integers $K,q$ once so that $`2/K\lt a-1`$ and $`2^q\ge8K^2`$. For each large $N$ set

```math
L=\lfloor\log_2 N\rfloor,\quad r=\lfloor\log_2 L\rfloor,\quad
H=L-r,\quad P=2^H,\quad h=\lfloor L/K\rfloor,\quad J=\lfloor\sqrt h\rfloor .
```

At each stage $`1\le j\le J`$ include $`t_j`$ disjoint copies of $`g_{m_j}`$, where

```math
b_j=Kj,\qquad m_j=b_jh,\qquad
t_j=2^{H-q-3j},\qquad w_j=\lfloor h/b_j\rfloor .
```

Take the OR of **all** stages. There is no offset parameter in this definition. Eventually $`H\ge q+3J`$ and $`h\ge2KJ`$, so the numbers of copies are integers and all widths are positive. The smallest seed length tends to infinity. Only the eventual regime is needed. On initial lengths use OR.

**Input budget and support.** We have $`P L\lt 2N`$ throughout the dyadic interval, including its lower endpoint, since $`L\lt2^{r+1}`$. Thus

```math
\sum_{j=1}^{J}t_j m_j\le
2^{-q}PL\sum_{j\ge1}j\,2^{-3j}
\le2^{-q}PL\lt N .
```

Each seed is nonconstant by hardness. It preserves both endpoints. Fix all its inessential coordinates to zero and discard them. Any original sensitivity witness projects to a valid one since changing inessential bits one by one preserves values. OR in fresh independent bits to reach exactly $N$. Each retained bit is pivotal with every other block and fresh bit zero, and each fresh bit is pivotal with all others zero. The result is a total increasing bit $`f_N`$. A target on the reduced support lifts back to the original variables by ignoring the discarded coordinates, with no extra gates. Support discovery needs no algorithm in this model.

## Why the sum of band costs fits

A recursion tree branching over ordered lists of erasures can lose a factor of order $`\log L`$ in the exponent. The needed count is of **sets**. Here is a construction independent of the parent evidence.

For a stage write $`b=b_j`$, $`m=bh`$, $`w=w_j`$. Make the ordinary DAG signed by evaluating both polarities of each gate via De Morgan duality. A NOT swaps wires. The positive DAG $`D(x,y)`$ on direct and complementary literal banks is increasing in $y$ and equals the seed on consistent signs. The DAG has size $`O(m^A+1)`$. For each interval starting at $l$, compute the seed clipped to zero below $l$ and to one from $l+w$ upward.

For a set $S$ of cleared coordinates of size at most $w$ use **one** table entry for the clip on the cleared input $X$ at the same lower endpoint with remaining width $`d=w-|S|`$. At $d=0$ the entry is the threshold at $l$. For an internal node use $D$ on $X$ with negative literals set to one for indices already in $S$. For a free position $i$, use the child at $`S\cup\{i\}`$ as its negative literal. Use weight thresholds to enforce the two exterior regions. The child cannot refer back to the same entry.

In the active band, if the seed accepts, clearing any zero leaves its value one, so all needed true negative literals are supplied. If the seed rejects, clearing a one keeps it false and reduces weight strictly below $l+d-1$. Every negative literal that should be false is then false. Monotonicity in the second bank proves equality in either case. This works when the top band overruns $m$ as well. Every entry costs $`O(m^A+m^2+1)`$ gates including the weight tests. For these, initialize threshold zero to true and impossible thresholds to false. The test for at least $k$ among the first $i$ coordinates ORs the previous test at $k$ with the AND of coordinate $i$ and the previous test at $k-1$. This uses at most two binary gates per internal table position.

For the number of entries, $`bw\le h`$ and

```math
\begin{aligned}
(2b)^{m-w}\sum_{i=0}^{w}\binom{m}{i} &\le (1+2b)^m,\\[0pt]
(1+2b)^b &\le 2(2b)^b,\\[0pt]
\sum_{i=0}^{w}\binom{m}{i} &\le 2^h (2b)^w\le 2^{h+bw}\le 2^{2h}.
\end{aligned}
```

The first line keeps terms of the binomial expansion, the second follows by bounding the difference of the two powers with exponent $b$ by $`b(1+2b)^{b-1}`$, and the last uses $`2b\le2^b`$. In particular $`2^{2h}\le N^{2/K}`$ regardless of $j$. All stage parameters other than copy counts are bounded by fixed powers of $L$.

## Spending the NOT budget across all stages

Use consecutive bands starting at multiples of $w$ up to $m$. AND each clip with the complement of its upper weight test, and OR the results. The final test above $m$ is constant. Each copy needs at most

```math
\left\lfloor m/w\right\rfloor\le 2b^2
```

internal threshold complements because $`w\ge h/(2b)`$. Take an integer $`c\ge0`$. Pay for all stages $`j\le c`$ directly by positive DNFs. On the other stages the number of thresholds per stage satisfies

```math
4t_j\,2b_j^2
=2^{H-q-3j}\,8K^2 j^2
\le 2^{H-j}
```

by $`j\le2^j`$. The sum over $`c\lt j\le J`$ is at most $`2^{H-c}-2^{H-J}`$ after the factor four. Thus for $`0\le c\lt J`$ fewer than $`2^{H-c}`$ signals need inversion. With an empty tail use no inverter.


**Joint inverter.** To handle $a$ arbitrarily close to one, the following circuit spends only a polylogarithmic factor above linear size. With $`p=H-c`$, pad the list by zeros to $`n=2^p`$, including at least one zero, and sort into descending order by a bitonic network. A comparator costs one AND and one OR. On Boolean inputs, a bitonic sequence has a cyclic interval of ones. Comparing opposite positions puts a constant half at one end and leaves a bitonic sequence in the other half. Indeed if there are at most half ones no opposite pair has two ones, and the surviving ones project to a cyclic interval. Otherwise argue with the zeros. Thus a merge takes $p$ layers. Recursively sorting opposite ways before merging uses $`np(p+1)/4`$ comparators in total.

The sorted wires test each possible positive threshold of the count $`s\in[0,n-1]`$. Do a binary search with one active prefix. At depth $d$ OR together the $`2^d`$ midpoint tests gated by their prefixes. Use one NOT on that answer and propagate both signs through the parent indicators. This uses $`4\cdot2^d+1`$ gates. After $p$ rounds the unique active leaf is $s$. Prefix ORs of the leaves give the complemented sorted wires in at most $n$ more gates. Now reverse the network. If a comparator received $x,y$ and output $`l=x\land y`$, $`u=x\lor y`$, then

```math
\neg x=\neg u\lor(y\land\neg l),\qquad
\neg y=\neg u\lor(x\land\neg l).
```

This costs four positive gates using the saved input wires at each comparator. The total is at most $`6np(p+1)/4+4(n-1)+p+n`$, including $p$ NOTs. Fan-out is used explicitly. There is no inversion per stage.

**Total price.** At $c=0$ there is no DNF prefix. The tail costs at most $`N\,\mathrm{poly}(L)2^{2h}`$ gates including the inverter, all ORs and padding. There are fewer than $N$ copies, and the band count per copy, signed seed size and cost of weight tests per entry are bounded by fixed powers of $L$. This gives $`N^{1+2/K+o(1)}\le N^a`$ eventually. At fixed positive $c$ every prefix seed has at most $cL$ inputs. OR the positive conjunctions of the one positions of each accepting assignment. Monotonicity makes this DNF exact, at cost $`O((cL+1)2^{cL})`$ per copy. The tail cost is still bounded as above. For instance $`B_c=a+\max(c,0)+3`$ works. Negative offsets simply allow the baseline circuit. Every threshold for eventuality here may depend on the fixed parameters.

## Lower bound against a shared redesign

Choose a positive integer $j$ with $`\lambda j\gt2(\max(B,0)+1)`$ and take $`c_B=q+3j`$. Eventually the family includes this stage and $`p=H-c_B\ge0`$. Project by setting every other input to zero and restoring ignored variables. This exposes the OR of **exactly** $`t_j=2^p`$ independent copies of the seed. No multiplication of the target size occurs.

For any exact circuit of size $u$ with at most $p$ NOTs, take the word of inputs to those gates in topological order, padded with leading zeros up to $p$. Its integer value $R$ is in $`[0,2^p-1]`$. Write $y$ for the output. Every threshold of $2R+y$ has a positive circuit of size at most $u+p$. For a threshold $`2l+e`$ in range with $`e\in\{0,1\}`$, fix each NOT output to the complement of the corresponding bit of $l$. Sweep backward over the frozen NOT inputs using OR at comparison bit zero and AND at one, starting with the frozen output for $e=1$ and one for $e=0$. The first differing input was evaluated correctly because all previous frozen answers agree. That bit decides the comparison. At equality the terminal case is correct. Even thresholds show that $R$ is increasing.

Start all blocks at zero. Keep earlier blocks at rejecting inputs. With rank $`R_0`$ before varying the fresh block, use the cut $`2R+y\ge2R_0+1`$. Every accepting input passes. A passing rejecting input increases the rank by at least one if fixed into the prefix. Failure on all blocks would use $`2^p`$ strict increases, impossible. At the successful block every passing input accepts. Fix the earlier rejecting inputs and leave the later ones zero. The cut now computes the original seed. Hence

```math
u+p\ge M(g_{m_j})\ge 2^{\lambda Kj h}
\ge 2^{\lambda jL/2}
```

eventually, since $`K h\ge L/2`$. With $`N\lt2^{L+1}`$ and $`p\le L`$ this forces $`u\gt N^B`$. The argument fixes $j$ **after** the exponent request, using a stage already present in the family. The exact nonuniform receiver need not respect any block boundaries.

For any divergent integer sequence $c(N)$ with eventually nonnegative remaining budget, fix $B$ first. Eventually $`c(N)\ge c_B`$, whence $`C_{p_{c(N)}(N)}(f_N)\ge C_{p_{c_B}(N)}(f_N)\gt N^B`$. No monotonicity of the offsets or common onset for all powers is required.

## Check of the pinned construction

The parent uses different group sizes and a different way of assembling the source. Here $P$ is its $K$. For $`i_0\le i\le r`$ with a fixed $`i_0\ge2`$, take

```math
T_i=P/2^{4i},\quad b_i=2^{3i},\quad D_i=\lfloor L/2^i\rfloor,\quad m_i=b_iD_i-1.
```

**Rounding and support.** Eventually $`L\ge5r`$ makes all copy counts positive integers even at $i=r$, where $`D_i=1`$. Using $`\lfloor x\rfloor\ge x/2`$ for $`x\ge1`$ gives $`4^i L/2\le m_i+1\le4^i L\le L^3`$. All lengths of seeds therefore clear the premise threshold together. Also

```math
\sum_i T_i m_i\le PL\sum_{i\ge i_0}4^{-i}\le N/2,\qquad
\sum_i T_i b_i\le P\sum_{i\ge i_0}2^{-i}\le P/2 .
```

For the OR $F$ of all ballots on the raw data $x$, the [guard](https://github.com/amcnamara/research-complexity/blob/5da21bb09ab0ea735d3a211359f6f3da68001f0e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/inputs.md) is $`F(x)\lor(z\land(\bigvee x\lor\bigvee y))`$, with at least one spare bit in $y$. Its additional gate count is $`N-2+1+1=N`$. At $z=1$ the function is OR on every other coordinate because $F(0)=0$. One high spare bit and zero data expose $z$. At $z=0$ the entire vote is recovered.

**Cost of a local cut.** Use the same shared table proof with $`b=b_i`$, $`D=D_i`$ and width $D$. Enlarging the ground set by one only increases the count. The weighted binomial inequality and power bound give

```math
\sum_{s=0}^D\binom{bD-1}{s}\le
\sum_{s=0}^D\binom{bD}{s}\le
2^D(2b)^D=2^{(3i+2)D}.
```

Thus a cut costs at most $`2^{(3i+2)L/2^i+O_A(\log L)}`$ gates including threshold and sign conversion. This independently supplies (4), including a band of one weight. Choose $`i_0`$ with $`(3i+2)/2^i\lt (a-1)/4`$ for all $`i\ge i_0`$. Uniformly for large $N$ the cost is at most $`N^{(a-1)/2}`$.

**Unequal widths.** In the [two sorts](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/copies.md#transfer-at-individual-lengths), a copy $u$ in group $i$ has rank $`r_u=\lfloor |x_u|/D_i\rfloor`$ from zero through $`b_i-1`$. Its score is $`2r_u+g_{m_i}(x_u)`$. Use thresholds one through $`2b_i-1`$. The even thresholds of the score are weight tests and the odd ones are the clipped bits. The numbers of true cuts in the two lists are exactly $`S=\sum_u r_u`$ and $`S+Y`$ with $Y$ the number of accepting copies. Sort the two lists separately in descending order, padding with zeros. The first list locates $S$ by the active-prefix search above, using one NOT per depth. For each possible leaf $s$, gate the second list's threshold at $s+1$ by that leaf and OR the results. This tests $`Y\ge1`$, even for the largest $S$.

There are at most $`2\sum_i T_i b_i\le P`$ cuts. The possible values of $S$ number at most $`1+\sum_i T_i(b_i-1)\le P`$, so $H$ NOTs suffice. The sorts, search and output cost $`O(P\log^2(2P))`$ gates. Adding the cuts and guard gives at most $`P N^{(a-1)/2}+O(P\log^2(2P))+N\le N^a`$ eventually.

**Margin dependence.** For fixed $`c\gt0`$ set $`j=\max(i_0,c+2)`$. Direct DNFs for the ballots with $`i\lt j`$ cost at most $`O(N(4^j L+1)2^{4^j L})`$ in total. The remaining sum has at most $`1+P/2^{c+1}\le 2^{H-c}`$ values eventually. Use the same two sorts on that tail, OR with the prefix, then use the same guard. For $`c\le0`$ keep the baseline.

Conversely choose fixed $`i\ge i_0`$ with $`\lambda4^i\gt B`$ and set $`c_B=4i`$. Eventually the group is present and setting the guard, spares and other groups low exposes exactly $`2^{H-c_B}`$ disjoint copies. For fixed $i$, the floor changes $`m_i`$ by at most $`2^{3i}+1`$ from $`4^iL`$. Hence $`m_i/\log_2 N\to4^i`$. The previous one-cut proof gives $`u+p_{c_B}(N)\ge2^{\lambda m_i}`$, sufficient for the strict inequality. Even the lossless bound used in the parent follows here. For a circuit with $k$ actual NOTs, delete those $k$ gates in the frozen circuit and add only $k$ comparison gates. Leading constant zeros in both the rank and the comparison word at the successful cut agree and need no gates. This leaves cost at most $u$. The same budget monotonicity proves the last row of the table.

## Independent verification and its limits

**External input.** Existence of the seeds with common $`A,\lambda`$ is assumed throughout. Neither the argument nor the checks establish that premise. Sparse sequences of lengths would leave a gap at the all-length selection step. The independent proof above does not require importing the cited band or rank inequalities.

**Lean.** I reran the parent's [Groups.lean](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/Groups.lean) on the pinned bytes. Its `series`, `per_group`, `space` and `tail` give finite geometric and allocation inequalities with explicit arithmetic hypotheses. Axiom reports use `propext` and `Quot.sound`. The following separate checks use Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All nine listed declarations report `propext`, `Classical.choice` and `Quot.sound`.

| File | What Lean checks |
| --- | --- |
| [Clearing.lean](Clearing.lean) | `shared` proves the table recurrence realizes the clip for each cleared set, assuming the leaf and node equations, increasing seed, monotone second bank and correct signs. |
| [Subsets.lean](Subsets.lean) | `weighted`, `power`, `count` and `pinned` prove the binomial estimates for both choices of parameters. |
| [Tail.lean](Tail.lean) | `boundaries`, `stage` and `capacity` prove the boundary count and the scaled finite sum including the slack at the last stage. |
| [Ranks.lean](Ranks.lean) | `recover` extracts one successful cut given a bounded rank, its monotonicity on fresh blocks and the OR specification there. |

Sign conversion, circuit realization and gate counts, the sorting and search networks, support, the construction of rank cuts from a target, asymptotics and the order of quantifiers are hand arguments. There is no end-to-end Lean claim.

**Finite controls.** [controls.py](controls.py) tested the inverter and gate accounting on 32,907 assignments with $`0\le p\le4`$, the table on 42,082 band rows using all increasing tables on one through four bits, and 20,688 binomial sums. It checked 194 length endpoints around changes in $r$, 4,122 tail budgets, all 166 nonconstant increasing four-bit tables for support reduction, and 1,023 block steps in abstract examples where only the last cut succeeds. [pinned.py](pinned.py) verified nine digests and ran only `groups()` from the pinned [check.py](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/check.py) for 1,380 lengths and 9,242 tails. It also tested 193 guard cases, 24,672 unequal-width score tuples and 160 rectangular binomial sums. These are checks of finite identities and implementations.

From the repository root use Python 3.10 or later, elan with Lean 4.19.0 in the default location, and a built Mathlib project at that revision. Set `mathlib_project` to that project's path.

```sh
d="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins"
python3 -B "$d/controls.py"
python3 -B "$d/pinned.py"
(cd "$mathlib_project" && for f in Clearing Subsets Tail Ranks; do
  lake env lean --trust=0 -DwarningAsError=true "$d/$f.lean" || exit 1
done)
```

## Relationship to earlier results

* [Artsemyeu v1, Theorem 1.6(ii), p. 4](https://hexagonmath.org/pdf/2612.06086#page=4) is the general band estimate used in the parent. For endpoint difference $`e=D_i-1\ge1`$ and upper endpoint $`v\le m_i`$, one has $`v/e\le2b_i`$. The factor $`(18(\lfloor v/e\rfloor+1)^2)^e`$ costs $`O((1+i)D_i)`$ in the logarithm, with the remaining polynomial overhead absorbed after signed normalization. This check uses the general estimate only for $`D_i\ge2`$. The direct subset bound also handles $`D_i=1`$.
* [Fathi v1, Lemma 7, Theorem 9 and Proposition 11, pp. 8–11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) supply transcript cuts, disjoint vote width and rank addition. At $`T=2^p`$ copies they give $`T w_u(g)\le T-1`$, where $`w_u`$ is integer width at positive cut cost $u$, forcing width zero. [Lemma 29, p. 21](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) is related interval control. [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) also gives an additive gate estimate for exact disjoint OR. The check above only needs one recoverable copy.
* [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) treat fixed savings near full inversion. Here the saving from $`L+1`$ is $`r+c+1`$, already unbounded at $c=0$. The inverter count above uses [Batcher's bitonic construction](https://doi.org/10.1145/1468075.1468121). The [Beals, Nishino and Tanaka abstract](https://doi.org/10.1137/S0097539794275136) reports a sharper $`O(n\log n)`$ inverter with minimum NOT count.
* The [earlier program comparison](https://github.com/amcnamara/research-complexity/blob/ab2962fe672f5ee2fd5f305389c277c4a36ca3fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-eventual.md#choose-the-length-first) already uses subset sharing and two sorts. The extra issue in the assigned claim is to pay simultaneously for all groups of a single family while allowing a different implementation at each fixed margin.

**Priority remains open.** I compared program history, public and semantic results, and the academic graph for inversion, bands, ranks and disjoint replication, including preprint and DOI reference and citation checks where indexed. Coverage included the 10 November 2026 S2AG computer science snapshot with citing years from 2020, July 2026 Crossref-to-arXiv links and arXiv metadata through 25 December. Vector and DOI coverage of recent papers is incomplete. I used the indexed Fathi PDF where live access was incomplete, and only the abstract for the sharper inverter claim. No priority inference follows from a missing hit.

For reuse, the family separates the two orders of quantification. To rule out polynomial size at one fixed margin would require an obstruction that survives paying monotonically for every fixed initial segment. The assigned claim supplies no such obstruction.
