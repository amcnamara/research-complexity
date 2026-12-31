# Independent check of the section, translation and sampling bounds

**Confirmed on the assigned statements. The unrestricted cubic decision remains open.** I checked the full [sf-mix directory at this revision](https://github.com/amcnamara/research-complexity/tree/32031b539b642659cafae8f62733140832c07f40/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix) against the default pin `32031b539b642659cafae8f62733140832c07f40`. All eight file hashes agree. There was no parent result record at this revision. This review is confined to [the section](https://github.com/amcnamara/research-complexity/blob/32031b539b642659cafae8f62733140832c07f40/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix/sections.md), [the translated slack inequality (7)](https://github.com/amcnamara/research-complexity/blob/32031b539b642659cafae8f62733140832c07f40/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix/recourse.md) and [the probability inequality (13)](https://github.com/amcnamara/research-complexity/blob/32031b539b642659cafae8f62733140832c07f40/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix/nonlinear.md), including the premises needed for these three claims. It gives no verdict on later edits or other applications in the directory.

My test was frozen from the statement. I had checked the starting block rank and mean calculation in this run, read the sprint brief, opening role summaries, program state and earlier grouped review (including subspace selection, moments, orientation and padding), entropy and shifted disjointness arguments, and seen ticket paths. I had not seen this proof or its numerical Fourier claim. I tested subspaces without usable word differences, possible losses at the section maximum, changes of maximizing translation, and isolated and dense high-degree readings. I also rederived the matching estimate by conditional variance and the probability estimate by counting containments.

## 1. The section and its cost

**Confirmed for one absolute constant, for example $`C=2^{29}`$.** For integers $`n,k\ge1`$ let $`N=n+1`$, $`D=\binom N2`$, $`p=k+1`$. Let $`C_n`$ be the hull of the singles and distinct unordered products of binary words. For each real linear subspace $`V\subseteq\mathbb R^D`$ with $`\dim V\ge CNp^7`$, there are $`c_\star,c_B\in C_n`$ for all $`B\subseteq[k]`$ with $`c_B-c_\star\in V`$. There is one $`\lambda\gt0`$ and there are affine scores for all nonempty $`A\subseteq[k]`$ attaining maximum zero at a common point of $`C_n`$, with

```math
\delta_A=\frac{1+|A|}{2p^2},\qquad
-w_A(c_\star)=\lambda\delta_A,\qquad
-w_A(c_B)=\lambda\big((1-|A\cap B|)^2+\delta_A\big).
```

[The independent moment and cost check](section.md) verifies all direction spaces including dense ones, tracks the constants and gives $`\mathrm{xc}(C_n\cap(c_\star+V))\ge 2^{k/16}-1`$. The translate is existential. The common maximizing word may lie outside it. Free equations, arbitrary affine outputs and unbounded fibers are allowed throughout, with every physical real inequality counted.

## 2. The translated slacks

**Confirmed with the same points, before any choice of lift or split.** Fix any nonempty polytope $`Q=\mathrm{conv}\{q_j\}`$ and any one lift of $`R=C_n+Q`$ with $b$ inequalities used at every price. Pick an arbitrary feasible preimage of each $`c_B+q_j`$, fixed across prices. No consistency between different indices with equal outputs is needed. Consider every nonnegative splitting

```math
s_i(B,j)=m_i(B)+e_i(j)+G_{(i,j),B}.
```

Allow more generally a global score loss on the columns $`\lambda((1-|A\cap B|)^2+\eta_A)`$ with $`0\le\eta_A\le1`$ and global maximum score zero. Initially $`\eta_A=\delta_A`$. For the linear part of each score take a maximizing generator $`q_{j_A}`$ in $Q$. Support is additive on the two summands, so the loss at $`c_B+q_{j_A}`$ is precisely the global loss at $`c_B`$. By [the dual identity](section.md#4-charging-the-inequalities-of-this-section), there are nonnegative row multipliers $`d_{Ai}`$, scaled by $`1/\lambda`$, independent of $B$. Set $`\theta_A=\sum_i d_{Ai}e_i(j_A)`$. Then

```math
\sum_i d_{Ai}m_i(B)+\sum_i d_{Ai}G_{(i,j_A),B}
=(1-|A\cap B|)^2+\eta_A-\theta_A .
```

A column hitting $A$ once shows $`0\le\theta_A\le\eta_A`$. The first sum uses at most $b$ nonnegative products. The second uses at most $`\mathrm{rank}_+(G)`$, since the right factors indexed by $B$ remain unchanged and the left factors are nonnegative combinations of the rows indexed by $`(i,j_A)`$. Letting the maximizing generator vary with the row is legitimate precisely on this indexing.

One product with constant column factor and row weights $`1-\eta_A+\theta_A`$ also supplies the empty row with weight two and all other factors zero there. The completed table has entries two and one at zero and one hits. The same shifted disjointness theorem gives

```math
b+\mathrm{rank}_+(G)+1\ge2^{k/16}.
```

A finite generating list suffices throughout. If the stated convex hull uses an infinite generating family, retain its vertices and the specified base index if needed. Each vertex must belong to the family by extremality and the definition of convex hull. Restricting the rows cannot increase nonnegative rank or the joint span below, and it can only enlarge the kernel. This also covers extra or repeated generators.

## 3. Probability of a large pair kernel

**Confirmed at the stated thresholds.** In the same class of lifts start instead from arbitrary fixed preimages of all $`p(x)+q_j`$, with $`p(x)`$ the word image. Write $`S_{(i,j),x}`$ for the slacks. Fix **any** $`0\le E\le S`$ of nonnegative rank at most $T$ on these indices, $`u=S-E`$ and any $`j_0`$. All choices precede the uniform $t$-subset $I$ of the $N$ sign labels. Put $`f_{ij}=u_{(i,j),\cdot}-u_{(i,j_0),\cdot}`$. Let $h$ be the dimension of the joint span of their parts of degree greater than two under $`x_l=(1-\sigma_0\sigma_l)/2`$ on independent uniform signs. Let $`B_I`$ have rows $`(i,j)`$ and entries $`\widehat f_{ij}(e)`$ on the pairs $`e\subseteq I`$. For each integer $`4\le t\le\sqrt N/4`$ and $`b+T+1\lt2^{k/16}`$, the same $C$ gives

```math
\Pr_I[\dim\ker B_I\ge Ct(k+1)^7]\le 64\,t^6\sqrt h/N^2 .
```

### A deterministic implication

Write $P$ for orthogonal projection onto that joint span under the uniform inner product. Characters $`\chi_S`$ are products of the signs in $S$, orthonormal by independence and complete by counting. All the readings are even under global reversal. Thus $`P f_{ij}=(f_{ij})_{\gt2}`$, and $P$ kills the constant, pairs and all odd characters. For each even $S$ of size at least four put $`a_S=\|P\chi_S\|_2`$, with other weights zero. The trace gives $`\sum_S a_S^2=h`$. Set

```math
W=\sum_{S\subseteq I}|P\chi_S|,\qquad
\kappa=\mathbb E W\le L_I=\sum_{S\subseteq I}a_S .
```

For any local sign law on $I$, extend by independent fair outside signs and symmetrize under global reversal. Its density $d$ relative to uniform has Fourier coefficients bounded by one in absolute value, supported on subsets of $I$. Therefore $`|Pd|\le W`$ pointwise. The same $W$ works for every local law. The corrected density and its effect on each reading are

```math
d'=\frac{d-Pd+W}{1+\kappa},\qquad
(1+\kappa)\langle d',f\rangle=\langle d,f_{\le2}\rangle+\langle W,f\rangle .
```

The numerator is nonnegative and has mean $`1+\kappa`$. The identity uses self-adjointness. It also holds for all affine pair readings since $P$ kills them. High parts can have nonzero corrected expectation, which is **common to all columns**. No coefficient bound on the functions is required.

Suppose the kernel event holds with $`\kappa\le 1/(2t^2)`$. Use Section 1 on $t$ labels, hence on $`C_{t-1}`$, with the inverse image of $`\ker B_I`$ under the linear part of the sign-pair coordinate change. This is invertible with the same dimension for any choice of reference label in $I$, whether or not $`0\in I`$. The section supplies local laws indexed by $B$. Their internal pair expectations differ by vectors in this kernel. Every external pair has mean zero before correction. The displayed identity therefore makes the corrected expectations of every $`f_{ij}`$ independent of $B$.

Average the fixed preimages with these corrected word probabilities, the same ones for all $`i,j`$ at a given $B$. By affinity the averaged slacks are physical slacks at the corrected target point plus $`q_j`$. The averaged remainder $`\bar u_i(B,j)`$ is nonnegative and differs from $`\bar u_i(B,j_0)`$ by a quantity depending only on $`i,j`$. Taking $`m_i(B)=\min_j\bar u_i(B,j)`$ gives $`\bar u_i(B,j)=m_i(B)+e_i(j)`$ with $`e_i(j)\ge0`$ independent of $B$. The averaged $E$ is a product on the right with a nonnegative matrix of probabilities, so it supplies $G$ of nonnegative rank at most $T$ on exactly the required indices.

Pull the local scores back to the full sign-pair space. They still attain zero globally because any local word extends. For the local block size $r$, Section 1 gives $`pr\le t`$, $`\lambda=1/r`$ and $`0\le-w_A\le p^2r`$. After correction, the common scale is $`\lambda/(1+\kappa)`$. The normalized shift satisfies

```math
0\le \delta_A+\frac{\langle W,-w_A\rangle}{\lambda}
\le \frac1{2p}+p^2r^2\kappa\le\frac14+\frac12=\frac34 .
```

This is within Section 2 even though the corrected points need not lie in the original section. It forces $`b+T+1\ge2^{k/16}`$, contradicting the strict budget. Thus every exceptional $I$ satisfies $`L_I\ge\kappa\gt1/(2t^2)`$. At $`h=0`$ no exception is possible.

### Sampling without replacement

For a fixed set $S$ of size $s$, the containment probability $`p_S`$ is zero for $`s\gt t`$ and otherwise the product of $`(t-i)/(N-i)`$ for $`0\le i\lt s`$. Each factor is at most $`t/N`$. Sum squared probabilities over the entire range and apply Cauchy–Schwarz once. With $`16t^2\le N`$,

```math
\begin{aligned}
\sum_{|S|\ge4}p_S^2
&\le \sum_{s=4}^N\binom Ns(t/N)^{2s}
\le \sum_{s=4}^N(t^2/N)^s\le 2(t^2/N)^4,\\[0pt]
\mathbb E L_I&=\sum_{|S|\ge4} a_S p_S
\le\sqrt{2h}\,t^4/N^2\le32 t^4\sqrt h/N^2 .
\end{aligned}
```

Markov at $`1/(2t^2)`$ gives exactly the claimed bound using the last inequality. This includes $`t=4`$ and equality in the size cutoff. The parent's level estimate also works since $`\binom ts\le(et/s)^s`$ and $`\binom Ns\ge(N/s)^s`$ give geometric ratio at most $`2t/\sqrt N\le1/2`$ for $`s\ge4`$. No independence of different containment events is needed. Choosing a new high-degree space after seeing $I$ would invalidate the averaging step. For instance, a single quartic supported inside $I$ gives $`\kappa=1`$, whereas a fixed quartic gives this value with probability $`\binom t4/\binom N4`$ and zero otherwise.

## 4. Verification coverage and replay

* [Matching.lean](Matching.lean) proves `SectionCheck.matchingEnergy` for finite symmetric arrays with zero diagonal and zero row sums. The ordered sum and multiplier are related in [the moment check](section.md#2-an-independent-check-of-the-balanced-moment-radius).
* [Probability.lean](Probability.lean) proves `SectionCheck.probability` for any family of exceptional $t$-subsets. It proves the counting, tail, Cauchy–Schwarz and threshold steps, given nonnegative weights with square sum at most $h$ and the strict lower bound on $`L_I`$ for every exception. The projection trace and deterministic implication above supply these hypotheses by hand.
* [stress.py](stress.py) checks the isolated quartic probabilities and 52 dense cases by exact integer arithmetic on sign-count classes at $`(N,t)=(256,4),(1024,4),(576,6),(1024,8)`$. Each dense span has dimension one, generated by the sum of all quartics or all quartics and sextics. Tests include scaling by $`10^{80}`$, pointwise domination, total mass, a nonzero common high expectation and the exact change of a pair sum.
* I replayed both pinned Lean files. `FailureMix.deletePair` checks deletion of endpoints, `FailureMix.translate` the factor accounting given the scaled identity, and `FailureMix.dominates` and `FailureMix.envelope` the pointwise bound and corrected expectation given the relevant identities. For all six named declarations Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound`.
* The pinned Python replays passed 4, 144 and 900 polarization tests at block sizes 4, 6 and 8, 144 pin choices with orientations, six measured pairs and twelve price-column checks. The second script covered 336 conditional laws on 21 five-subsets of seven with mean correction $`1/3`$. This last size is outside the sampling range. These are finite arithmetic checks. The geometry, convex separation, passage to physical lifts, rank input and Fourier composition remain hand arguments.

Run from the checkout root with the local Lean dependencies available.

```sh
rev=32031b539b642659cafae8f62733140832c07f40
parent=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check-02
python3 -B "$d/stress.py"
for src in moments.py envelope.py; do
  git show "$rev:$parent/$src" | python3 -B -
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for src in Matching.lean Probability.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$src"
  done
  for src in Mixed.lean Envelope.lean; do
    git show "$rev:$parent/$src" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
```

## 5. Premises, comparison and the remaining decision

I found **no additional structural hypothesis** needed for the three statements. In addition to standard finite-dimensional separation and LP strong duality, the specialized external input is [Braun and Pokutta, Theorem 4.4, ECCC revision 5, 23 June 2016](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14), [Algorithmica](https://doi.org/10.1007/s00453-016-0132-0), external published. I checked its full index sets, levels and exponent at $`\rho=2`$. I use that theorem as published. The real sign moment estimate is also a case of the Bonami inequality in [O’Donnell, Chapter 9](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=250), derived directly in the check.

[Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) bound the ordinary full correlation polytope. [Aboulker et al., v2, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=2) use faces and projections for graph minors. Neither statement specifies a hard translate for every sufficiently large real direction space. Locally the [earlier compensation proof](https://github.com/amcnamara/research-complexity/blob/594fd602220e6fbd72ac01eaf55c79ed240f4120/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/mixtures.md) uses a spanning condition on exterior pairs. The [measured pairs test](https://github.com/amcnamara/research-complexity/blob/8647f8ee2d78c23f94331abf62fb4b2fa0730884/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/limits.md) fixes selector readings and exact zeros. Here the scores follow the direction space and the initial shifts can be positive.

I compared program and cumulative records by lexical and semantic search and checked academic references and citations under the preprint and journal identifiers for the two correlation papers ([Kaibel and Weltge journal version](https://doi.org/10.1007/s00454-014-9655-9), [Aboulker et al. journal version](https://doi.org/10.1016/j.orl.2018.12.001)) and the [conference](https://doi.org/10.1109/FOCS.2013.79) and journal identifiers for shifted disjointness. Snapshot coverage on 31 December 2026 included arXiv through 29 December, partial S2AG computer science data of 10 November, July Crossref data and selected 30 December updates. The cumulative index was stale. The CS graph missed the conference and minor-paper journal identifiers and some outgoing references were sparse. The linked primary statements determine the comparisons. Unindexed work and other editions remain possible. **Priority is open.**

At $`k=\lceil24\log_2 D\rceil`$ the rank threshold is at least $`D^{3/2}`$. A single physical inequality can contribute many different rows indexed by translations. The bound on $G$ therefore supplies no corresponding count of physical inequalities by itself. Likewise the dimension of high parts at one translation does not bound the joint dimension by $b$. For $`t=\lfloor N^{1/16}\rfloor`$, a fixed positive fraction of exceptional sets would require $`h=\Omega(N^{29/8})`$ under the strict budget. The missing implication is that a putative subcubic pair admits **one** affordable split with both that positive fraction and $`h=o(N^{29/8})`$, or another charge to the actual inequalities. Neither property follows here. This check leaves the [unrestricted decision](../../../../SPRINT.md) and the [recourse obligation](../../../../../../OBLIGATIONS.md) open.
