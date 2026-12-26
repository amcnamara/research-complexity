# Uniform error and support on the same minimal triples

[Lower bound](precision.md) · [Sampler and transfer tests](sampling.py) · [Surplus obligation](../../../../../../OBLIGATIONS.md)

**Candidate decision · yes.** Take the very same nonuniform family in [the minimality construction](../ge-surplus-minimal/minimal.md) at `1c113219817c66f7baf3adf3ed6cd6c258c2352d`. Each of its $`N=12795n`$ inputs occurs four times, each clause has three distinct variables, and deleting any one clause makes the formula satisfiable. Charge one entry per distinct nonzero mask after merging. A mask fixes a clause false and can test any other literals jointly. Let $`S(\varepsilon)`$ be the smallest support of one real list within $`\varepsilon`$ of one at **every** input. Both signs, all degrees and arbitrary coefficients are allowed, with no extra variables.

```math
\log S(\varepsilon)=\Theta\big(\log N+\min\{N,\log(1/\varepsilon)\}\big),
\quad 0\lt\varepsilon\le1/3. \qquad (8)
```

The constants are uniform in the error. In particular polynomial support suffices exactly when $`\log(1/\varepsilon)=O(\log N)`$. Every fixed positive error in this range costs **linear** support. Zero error costs $`2^{\Theta(N)}`$.

For $`p=\lceil\log_2(2/\varepsilon)\rceil`$, the following bounds hold simultaneously for a rational upper list. Use the exact option at zero error.

| Resource | Upper bound |
|---|---|
| Merged support | $`O(n\min\{2^n,\min\{n,p^2\}\varepsilon^{-2}\})`$ |
| Absolute mass | $`O(N)`$ |
| Largest absolute merged coefficient | $`1`$ |
| Bits per numerator and common denominator | $`O(\min\{N,\log N+p\})`$ |
| Tests per mask including its violation | At most $N$ |
| Explicit binary length | $`O(N)`$ per entry including its mask |

For example, at $`\varepsilon=N^{-r}`$ for fixed $`r\gt0`$ the list needs at most $`O_r(N^{1+2r}\log^2 N)`$ entries with $`O_r(\log N)`$ bits per coefficient. The exact list still works at every finer precision.

The lower bound [through (7)](precision.md) has no mass or coefficient restrictions. It projects every candidate to the sparse functional board. There one partial matching kills wide masks while preserving expansion. Private-row deletions give consistent signed matching weights on small sets, with absolute sum exponential in their size. The cancellation of all histories with the same local comparisons down to one signed unit removes the factorial loss. Applying these weights to finite differences of the residual on its actual monomials gives (7). The proof at zero error works directly as well.

## What uniform sampling alone buys

Suppose a signed list $F$ on $V$ bits has mass at most $B$, with $`2B`$ a positive integer. Take a draw that returns the signed indicator of mask $i$ multiplied by $B$ with probability $`|c_i|/B`$, using zero for the remaining probability. The mean is $F$. For a positive integer $q$ average

```math
K=4B^2(V+2)4^q \qquad (9)
```

independent draws. At each input, and separately for the coefficient of each merged mask, this is an average of variables in $`[-B,B]`$. By [Hoeffding, 1963, Theorem 2, (2.6)](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf#page=5) applied to both tails, the chance of deviation larger than $`2^{-q}`$ for any one test is at most $`2\exp(-2(V+2))`$. There are at most $`2^V+3^V`$ tests. Their union bound is strictly below one. Fix one successful list once for the entire cube. It has mass at most $B$, support at most $K$, and coefficients that are signed integer counts divided by the integer $`K/B`$, also after merging. Null draws and cancellations only help.

For sampling an exact list take $`q=p-1`$. Compare three choices.

1. Sampling the [exact final vector](../ge-surplus-minimal/verification.md) of mass $`O(N)`$ directly gives $`O(N^3/\varepsilon^2)`$ terms. The coefficient test gives peak at most $`1+\varepsilon`$ for this comparison.
2. Sample the [exact sparse vector](../ge-surplus-short/prices.md) at `836dd4cdfa208ee1641b7ca123adbd87dbaae9e5` **before** lifting. Here $`V=6n`$, $B$ can be the rounded-up mass $`O(\sqrt n)`$, and peak before sampling is $`1/n`$. This gives $`O(n^2/\varepsilon^2)`$ terms.
3. On the same board, truncate the reciprocal first. This gives $`O(np^2/\varepsilon^2)`$ terms, as follows.

## Reducing the mass that must be sampled

Let $`Z_j`$ test that hole $j$ is empty on all six of its bits. Put $`z=\sum_j Z_j`$ and $`u=1-z/n`$. The starting numerator $A$ is the sum of empty-row indicators and hole excesses minus row excesses. On any line with marks, count each mark after the first using the first marked position, its negative prefix and the later mark. This gives $`23n`$ signed masks, with $`2n`$ empty rows, $`15n`$ hole pairs and $`6n`$ row pairs. Subtracting the row pairs uses functionality. Counting all marks first by holes and then by rows gives $`A=n+z`$ on every input. Hence

```math
F_p=\frac{A}{n}\sum_{r=0}^{p-1}\frac{u^r}{2^{r+1}}
=1-(u/2)^p . \qquad (10)
```

The bias is at most $`2^{-p}`$. Already $`2A/(3n)`$ has error at most $`1/3`$ without sampling. Each $`u^r`$ is the average of products of $`1-Z_j`$ for $r$ independent uniform hole choices. Keep one copy per distinct hole in the tuple. Expand into at most $`2^r`$ signed masks and discard contradictions with the numerator. Before merging, the mass cost per level of (10) is at most $`23/2`$. Thus take $`B=23p/2`$ and $`q=p`$ in (9). Including the bias costs at most $`2^{1-p}\le\varepsilon`$.

For the **peak**, consider a fixed subset $H$ of holes. At every level its coefficient in the reciprocal multiplying $A$ has sign $`(-1)^{|H|}`$ when nonzero. Its absolute contribution is the probability that the sampled tuple contains $H$, times $`1/(n2^{r+1})`$. Summing to infinity recovers exactly [the coefficients (8) of the sparse calculation](../ge-surplus-short/prices.md) by uniqueness of multilinear representation in the independent vacancy indicators. The series for each coefficient converges absolutely, and every vacancy pattern occurs. Thus truncation only decreases magnitudes for each $H$. In the product with $A$ identical surviving masks combine with the same sign. Their positive marks identify the type and pair if present. The fully excluded holes identify $H$ because a numerator term by itself can never clear a whole hole, and a specified mark would contradict that hole's exclusion. In particular any duplicate empty-row terms have the same sign. So the truncated peak is at most the exact $`1/n`$. After either board sampler the peak is at most $`1/n+\varepsilon\le1`$ for $`n\ge2`$.

There is also a direct draw for (10). Choose one of the $`23n`$ numerator terms uniformly, choose $r$ uniformly from $`0,\ldots,p-1`$, draw the ordered holes, and flip one fair coin per position to select a subset. If a selected position is a repeated occurrence of a hole, return zero. Otherwise multiply by the selected vacancy tests, returning zero on contradiction. Use the numerator sign times $`(-1)`$ per selected position, with amplitude $`23p/2`$. Each subset of distinct holes is realized by exactly one surviving coin pattern on this tuple before checking contradictions. This gives (10) in expectation, and the same proof of (9) applies. It avoids enumerating the exact vector. All choices are at construction time. No efficient deterministic selection or verification of a good sample is assumed.

## Why the lift does not amplify uniform error

Use the [unit-peak variant](../ge-surplus-minimal/verification.md#keeping-the-merged-peak-at-one) and [first-failure partition (7)](../ge-surplus-minimal/minimal.md) of the pinned parent. Write $F$ for **any** board vector with one chosen source $i$ per merged mask. The following argument is pointwise on the independent inputs, including malformed helpers.

Partition into the eight settings of $`a,b,h`$. On $`a=b=0`$ use the unit failure. For the selector, the signed jumps $`(2y_1-1)(y_i-y_{i+1})`$ with $`y_{m+1}=1-y_1`$ sum to one. Expand differences into the two jump directions and the sign on $`y_1`$.

* At $`a=1,b=0`$, split each jump on $`g_i`$. Use selection when off. When on, use the first mismatch with the old violation or its main clause.
* At $`a=0,b=1`$ split on $`g_i`$ for equality failure or selected agreement. At $`a=b=1,h=0`$ use selection when off and equality failure when on.
* At $`a=b=h=1`$ use each term of $F$, splitting on its own $`g_i`$. The on case gives a main violation and the off case gives an equality failure. Their sum is that term regardless of the guard.

The switched sum is therefore $`1+abh(F-1)`$. All pads and long-clause splits partition individual terms. Let $P$ test success on the three concatenated chains for the triggered signs of $`a,b,h`$, selected according to those representatives. Pay one unit at the first failure, once across the whole list for that case. At success retain the preceding sum. Every remaining short-chain refinement partitions its own term, **retaining its coefficient even at failure**. The padded implications, enforcers and final deficit replacements are also disjoint partitions of their respective contributions. This proves that the final sum on the entire cube is

```math
(1-P)+P\big(1+abh(F-1)\big)=1+Pabh(F-1). \qquad (11)
```

The real error never increases. The reverse filling used for the lower bound is a separate argument.

There are $`O(n)`$ switch and shared failure terms and a bounded number of descendants per other term, since only the source positions need copies. For starting support $J$ and mass $L$, the final costs are $`O(n+J)`$ and $`O(n+L)`$. Split terms in one case retain their preceding tests, including all three representatives. Different jump indices test different guards, and for a fixed index the remaining choices are disjoint. In the all-on case different board masks keep exactly their original board tests. Later refinements use fresh bits, and a shared failure is disjoint from success and every other first failure in its case. These facts prevent mergers between distinct parents. All coefficients are copied up to sign or are signed units, including actual unit entries.

Taking the better of the two board samplers and the exact $`O(n2^n)`$ list gives the table and (8). Concretely one can compare $`2^n`$ with $`\min\{n,p^2\}4^p`$ and choose the smaller bound. For the sampled lists $K$ and $`K/B`$ have $`O(\log N+p)`$ bits. The exact list uses the old common denominator dividing $`\mathrm{lcm}(1,\ldots,2n)`$ and $`O(N)`$ bits. Each mask can be described by a ternary word of length $N$, with a source index if desired. The construction gives existence on the same graphs, with no deterministic polynomial-time construction of expanders or claim about polynomial-time recognition of the error bound.

## Separate prices and adverse controls

* Every private witness needs its own source group of absolute mass at least $`1-\varepsilon`$. Hence the linear mass order is optimal over the whole range. The support proof never uses this upper price. Integer coefficients at any error less than one force exactness, so integer mass and integer support stay exponential.
* If a rational list has common denominator $D$ with $`D\varepsilon\lt1`$, it also has to be exact. In particular at inverse-polynomial error a polynomial-support list needs $`D\ge1/\varepsilon`$ for large $N$. This is a **common** denominator bound. For an individual-entry observation put $`h_*=\min\{N,\log(1/\varepsilon)\}`$, using $N$ at zero. If $`h_*=\omega(\log N)`$, (8) and the exact endpoint give support at least $`\exp(c h_*)`$ for some $`c\gt0`$. At polynomial mass only $`\mathrm{poly}(N)\exp(c h_*/2)`$ entries can have magnitude at least $`\exp(-c h_*/2)`$. Every other nonzero rational entry needs $`\Omega(h_*)`$ denominator bits.
* Dropping the upper error constraint leaves a linear **unit** cover even at target one. Use every bare violation. Dropping uniformity also matters. The clause intersection graph has degree at most nine. Greedily take $t$ pairwise variable-disjoint clauses, possible up to at least $`4N/30`$. On the uniform cube their violations are independent Bernoulli variables of mean $`1/8`$. The list paying $`8/t`$ on each has mean one and root mean square error $`\sqrt{7/t}`$. Even a constant number of masks suffices at fixed positive mean absolute error for large $N$. They can all vanish together.
* A disjoint partial matching alone cannot justify residual expansion. The central row $`\{0,1,2\}`$ and three outer rows $`\{i,3+2i,4+2i\}`$ for $`i=0,1,2`$ pass the starting neighbor inequality on every row subset. Planting the outer rows at their respective central holes strands the center. This local example tests the spacing step alone. The [two-row counterexample](precision.md#closing-the-queried-rows) tests omission of closure.

## Comparison and status

* [Göös, Hollender, Jain, Maystre, Pires, Robere and Tao, FOCS 2022, §§IV-A and IV-B, (4) and Lemma 1](https://ieee-focs.org/FOCS-2022-Papers/pdfs/FOCS2022-4Bu7jGV9xIcveUWYj3oWoi/551900b150/551900b150.pdf#page=8), also [arXiv v3, §§4.1–4.2](https://arxiv.org/pdf/2205.02168v3#page=13), give precisely the all-Boolean-input approximate Nullstellensatz condition for real polynomials. Here the axioms are violations and the charged multiplier basis permits both literal polarities. Their lower bound concerns **degree for SoPL**. They also give error squaring by $`x(2-x)`$. Iterating it on $`2A/(3n)`$ to this precision gives a raw expansion bound $`(1+23n)^{O(p)}`$ by multiplying out the masks. This count alone misses polynomial support at inverse-polynomial error. Equation (9) avoids this expansion cost. The separate [CCC 2026 approximate polynomial satisfiability problem](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2026.19) concerns approximative solutions of algebraic systems.
* [Potechin and Zhang, ICALP 2024, §4 questions 1 and 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) ask about exact surplus and mass versus size. The excess identity comes from [Tripodo v1, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6). The sparse specialization and minimal transfer are the two pinned project antecedents. Our error result concerns those specific functional graphs and their transformed formulas. It leaves the general surplus question and the cost of a missing functionality premise open.
* [Mikša and Nordström, JACM 2024, Definition 4.22](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=27) already use a union over small sets with controlled boundary. Their [Theorem 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) concerns exact calculus on graph functional pigeonhole. The earlier support route through [Braulov, Filmus and Smal v1, Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10) requires exact vanishing. Here the closure is on rows with private holes. What matters for (7) is the absolute sum of the consistent weights after restricting wide masks. The alternating order count within each comparison record is a special case of [Stanley's reciprocity for order polynomials](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Stanley/msrilecture4.pdf#page=3). The proof rederives it directly.
* **Priority remains open.** I checked the shared program and literature indexes, including citation leads for the approximate model, graph calculus and exact formalization, and compared the above primary statements. I did not locate the full uniform support interpolation or this quantitative matching argument there. The definition, error reduction, excess identity, general support idea, order count and concentration estimate have antecedents as indicated.

I wrote the sparse and minimal parents. The first checkpoint predicted (8), flagged a possible extra logarithm in the signed norm, and selected one-sided coverage and average error as controls. Grouping histories by comparisons on the bounded-degree overlap graph resolves the norm issue. The sharp fixed-error endpoint uses the subsequent truncation refinement. This is an author calculation, pending independent review.

## Checks and next decision

* [Lower proof and local checks](precision.md) at `d2d7d505f855e1d2b35cceda367a587f8dbbd4c5`. [Enumeration](marginal.py) tests $`868`$ small graphs admitting private deletions and $`45384`$ nested closure pairs. It finds $`2923`$ mismatches before closure on deletions that need not be private. Four independent overlapping pairs give $`545835`$ histories but only $`81`$ records. Seven disjoint rows give $`47293`$ histories and one record. All $`45`$ pairs on the ten triples of five holes pass local consistency with maximum absolute sum three. All $`256`$ sign patterns of a residual on three bits pass finite differences and coefficient recovery.
* [Sampling checks](sampling.py) use the cyclic board at $`n=3`$ with $`259`$ seed terms of mass $`357/10`$. For target $`1/4`$, exact-list and truncated-list sampling give errors $`1619/46080`$ and $`4279/29440`$ on all $`262144`$ inputs, respectively. The test checks (10) separately before sampling and tests coefficient domination. It verifies the switched identity after subtracting $`abh(F-1)`$ by an exact sum of squares via intersections. Counting the split and chain refinements of the truncated sample gives $`796768`$ entries, mass $`126920123593/176640`$, peak one and degree $`1009`$ on $`38385`$ inputs. The code tests shared first failure on short words and checks the spacing control and $`1176`$ intervals of a triangle path. This small board tests algebra. It supplies no asymptotic expansion evidence or truth table on the final cube.
* [Lean](Marginal.lean) checks the powerset sign pairing, the marginal sum given matching of the lifted entries, and the alternating first-block recurrence given the smaller values. All three declarations use only `propext`, `Classical.choice` and `Quot.sound`. Graph restriction, construction of the measures, comparison classes and their consistency, norm estimate, sampling and the global transfer remain hand proofs.

Replay from the repository root with Python 3, Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The comparisons pin the imported Python files.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-precision
(
  set -e
  t="$(dirname "$d")"
  git diff --exit-code 6a9daa7b5e29d9ffd791c66f6cf7daa9588540e0 -- "$t/ge-unary-minimal/guard.py"
  git diff --exit-code 836dd4cdfa208ee1641b7ca123adbd87dbaae9e5 -- "$t/ge-surplus-short/prices.py"
  git diff --exit-code 1c113219817c66f7baf3adf3ed6cd6c258c2352d -- "$t/ge-surplus-minimal/peak.py" "$t/ge-surplus-minimal/minimal.py"
  python3 -B "$d/marginal.py"
  python3 -B "$d/sampling.py"
  (
    cd lean
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Marginal.lean"
  )
  node graph/github_math.cjs "$d/"*.md
  node --test graph/test_markdown_math.cjs
)
```

**Next decision.** Prioritize an independent challenge to (7). In particular try to change the matching within a fixed comparison record, or to break private deletion between two nested closures under the spaced restriction. The optimal dependence on $`1/\varepsilon`$ as the error decreases and efficient deterministic choice of a small list remain open here.
