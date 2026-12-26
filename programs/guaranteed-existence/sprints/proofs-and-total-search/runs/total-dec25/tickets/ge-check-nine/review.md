# Independent check of the real support and coefficient bounds

**Confirmed for the original claim.** I reviewed [core.md](https://github.com/amcnamara/research-complexity/blob/604a353e62029a5818e4719f4b43290ac5fbd43d/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-diagonal/core.md) and [moments.py](https://github.com/amcnamara/research-complexity/blob/604a353e62029a5818e4719f4b43290ac5fbd43d/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-diagonal/moments.py) from `ge-unary-diagonal` at `604a353e62029a5818e4719f4b43290ac5fbd43d`. This verdict concerns only the formula and bounds below. I had reviewed earlier unary degree, ordering, matching communication and pigeonhole results and seen the program records and related literature. I froze the challenge and exposure before opening these sources for this review.

Fix integers $`n\ge128`$, $`q=\lfloor n/32\rfloor`$ and $`T=n^2`$. The lifted CNF below has $`\Theta(n^4)`$ variables and $`O(n^4)`$ clauses of width at most eight. Its integer Nullstellensatz refutation with twin literals has degree at most eight and can be printed in polynomial time in $n$ using $`O(n^6)`$ binary bits. For **every** finite exact real identity for one on the full Boolean cube, using clause violations multiplied by any further literals on these same variables, the merged support $S$ and absolute mass $L$ satisfy

```math
S\ge (4/3)^q \qquad\text{or}\qquad L\ge B,\qquad B=2^{T/2}. \qquad (1)
```

My first challenge was a sparse high-degree correction of either sign. A single restriction chosen after the support removes all its wide terms if $S$ is small. To test the remaining absolute bound independently I used ordinary averages on fixed-size matchings and Hamming layers, followed by signed interpolation in the two sizes. Counting completions with a marked unused port exposes the effect of repeated activities directly.

## Construction and formal accounting

A list consists of ports with activities $`X_p`$ equal to one or an input bit. Fix orders on both lists of each link. For a port with $b$ opposite ports take a word with endpoints $`y_0=X_p`$, $`y_b=0`$ and fresh internal bits. Its descent and ascent at the position $j$ of port $v$ are

```math
L_{pv}=y_{j-1}(1-y_j),\qquad U_{pv}=(1-y_{j-1})y_j .
```

Forbid each ascent and each **complete** adjacent pattern at a pair with unequal descents. Negate each forbidden pattern to obtain a clause, simplifying constants and removing impossible events. Ascent terms of weight minus one on the left and plus one on the right, together with mismatch terms weighted by $`L_{pv}-L_{vp}`$ for $p$ on the left, give the left activity sum minus the right one. Indeed, the mismatch patterns partition the unequal cases, and summing $`L_{pv}-U_{pv}=y_{j-1}-y_j`$ over a word gives its activity even on nonmonotone words.

Use disjoint layers of $`2n`$ activity bits with sums $`C_i`$ for $`1\le i\le T`$ and $`D_i`$ for $`1\le i\le n`$. Start each chain with $`C_0=D_0=n+1`$ constant ports. In the table addition concatenates lists, doubling repeats ports with the same activity, and $n$ represents that many constant ports.

| Links | Left | Right |
|---|---|---|
| Shrinking, $`1\le i\le T`$ | $`C_{i-1}+n`$ | $`2C_i`$ |
| Terminal | $`C_T`$ | $n$ |
| Growing, $`1\le i\le n`$ | $`2D_{i-1}`$ | $`D_i+n`$ |

For the upper certificate the growing links may have coefficient zero. With $`E_i=C_i-n`$, the shrinking differences are $`E_{i-1}-2E_i`$. The sum weighted by $`2^{i-1}`$ plus the terminal difference weighted by $`2^T`$ is exactly $`E_0=1`$.

Replace each raw bit by the parity of a fresh pair. Each forbidden raw assignment of width $r$ lifts to $`2^r`$ disjoint full pair assignments, each a violation of a lifted clause. The signed identity therefore lifts term by term. Each link with list lengths $a,b$ contributes $`2ab-a-b`$ internal bits and at most $`18ab`$ raw patterns, each of width at most four. Every internal bit occurs in an ascent between successive internal bits, and every activity bit occurs in a first ascent. The $`T-1`$ regular shrinking links alone have lengths $`3n,4n`$. The total variable and clause bounds follow after adding the activity layers, doubling the variables and lifting at most sixteen ways.

In the formal polynomial ring keep each lifted source monomial. For a coefficient $c$, twin $`\bar x`$ and remaining monomial $P$, **add** the side term $`-cP(\bar x+x-1)`$. The running expression $`cP\bar x`$ has thereby become $`cP-cPx`$. Process both children. For $h$ twins the binary tree costs $`2^h-1`$ side terms, at most 255, with every product of degree at most eight. Every source fixes distinct variables, so the final sum of expanded polynomials is multilinear. It evaluates to one, hence is formally one by successive differences at zero and one in each variable. No Boolean reduction is needed in this direction.

Enumerate pairs, patterns, parities and side terms in order. The number of unmerged records is $`O(n^4)`$. Each needs $`O(\log n)`$ bits for names and indices and at most $`T+O(1)`$ for a signed power of two. Combining equal multiplier monomials adds at most $`O(\log n)`$ bits to a coefficient. This gives the claimed total including the sides, with polynomial production time even if grouped by source. All the cut bits belong to the formula.

## Eliminating the competing wide terms

On Boolean evaluation, discard contradictions, collapse repeats and merge by the full partial assignment. For each surviving cube choose any of its sources. Write $`a_j`$ for its nonzero merged coefficient. In each pair independently choose a coordinate and a value to pin, each fairly. Make the other coordinate the raw bit XOR the pinned value. This realizes every raw assignment with the prescribed parities.

A block fixing zero, one or two coordinates admits respectively four, three or two of the four local restrictions. Hence a width $w$ cube survives a fraction at most $`(3/4)^w`$ of all restrictions, even if it fixes only one coordinate in many additional pairs. If $`S\lt(4/3)^q`$, the total fraction counted with multiplicity over all widths greater than $q$ is less than one. There is one restriction killing all of them. Independence between cubes plays no role.

For each surviving source the two coordinates of **every** source pair were specified. Its projection therefore still requires the corresponding raw violation. Other constraints project to a single further conjunction, possibly empty. The resulting raw cubes $`W_j`$ have width at most $q$, equality holds on every raw assignment and the mass has not increased. A linear functional $`\mu`$ of total weight one satisfying $`|\mu[W_j]|\le 1/B`$ gives $`1\le L/B`$ by the triangle inequality. Equivalently, compose this functional with the selected restriction to test the original support.

## An independent construction by two finite interpolations

Write $`f_s(t)=\prod_{j=0}^{s-1}(t-j)`$, including $`f_0=1`$. On integer ranks $`0,\ldots,d`$ the values of $`f_0,\ldots,f_d`$ form a triangular matrix with diagonal $`s!`$. Any target values on these basis functions are realized by a unique signed combination of the rank averages. The weight sum is the target for $`f_0`$. This uses no conditioning on an event of zero signed weight.

**Activity layers.** For $`m=2n`$ average uniformly on assignments of each weight $`t=0,\ldots,m`$. Interpolate the averages at $z$, equivalently sending $`f_s(t)`$ to $`f_s(z)`$ through order $m$. Use the product across layers, with

```math
z(C_i)=n+2^{-i},\qquad z(D_i)=n+2^i .
```

A product of $r$ distinct activity bits averages to $`f_r(t)/f_r(m)`$ on the slice. For $`r\lt m`$, multiplying by the list total $`u+vt`$ before interpolation therefore multiplies its value by $`u+vz`$. This uses $`tf_r(t)=f_{r+1}(t)+rf_r(t)`$, including when $`f_r(z)=0`$. It applies to constants, repeated lists and growing counts above $m$.

**Matchings at fixed activities.** In every link use $H$ equal to its left total evaluated at the prescribed counts. The opposite formal total agrees except in the terminal link. There $`H=n+2^{-T}`$ faces $n$. Always $`H\ge n`$. Freeze an actual activity assignment $X$ and consider the $a$ active ports on one side and $b$ on the other. At each rank $`t=0,\ldots,d`$, $`d=\min(a,b,q+1)`$, take the uniform matching of size $t$ on these active ports. Combine these ordinary averages by the rule

```math
\Lambda[f_s(t)]=\frac{f_s(a)f_s(b)}{f_s(H)}\qquad(0\le s\le d). \qquad (2)
```

Take the product of these signed averages over links **at fixed** $X$, then apply the layer interpolation. Both stages send one to one. The rank law is symmetric in $a,b$ with the original $H$ kept fixed. Its support consists of actual partial matchings. There is no need for a perfect matching on an individual assignment.

With $`e_{pv}=e_{vp}`$ the matching indicators, set each internal bit at position $k$ to the sum of the incident indicators in slots strictly after $k$. This gives Boolean nonincreasing words with the specified endpoints. Let $`R_p`$ indicate an active unmatched port. Every descent agrees with its edge except that an unmatched active port descends at its first slot. Pushing the two averages to these raw assignments defines $`\mu`$. The indicators are used to construct a functional only.

### Counting completions at a marked port

Fix any product $M$ of at most $q$ activity or edge factors, collapsing repeated factors. In a given link suppose it requests $s$ edges. Conflicts and inactive endpoints give zero. For a specified matching on active ports the fraction of rank $t$ matchings containing it is

```math
\frac{f_s(t)}{f_s(a)f_s(b)} .
```

For $`t\ge s`$ this follows by choosing and pairing the $`t-s`$ remaining ports, and below $s$ the event is impossible and the displayed numerator vanishes. Thus (2) gives $`1/f_s(H)`$. For compatible edges across all links the value $`F(X)`$ of $M$ after matching averages is the product of all required activities, including endpoints, divided by the product of these formal denominators. If an endpoint is inactive this formula gives zero as required. Its degree as a Boolean monomial times a scalar is at most $`2q`$.

Mark $p$ on the side counted by $a$. If $p$ is incident to a required edge then $`MR_p=0`$. Otherwise, for an active mark and feasible edges, $`a\gt s`$. The fraction above with the mark unused has the additional factor $`(a-t)/(a-s)`$ by symmetry of the remaining ports. Applying (2) gives

```math
\begin{aligned}
\Lambda\left[\frac{f_s(t)(a-t)}{f_s(a)f_s(b)(a-s)}\right]
&=\frac{(a-s)\Lambda[f_s]-\Lambda[f_{s+1}]}{f_s(a)f_s(b)(a-s)}\\[0pt]
&=\frac{H-b}{f_s(H)(H-s)} . \qquad (3)
\end{aligned}
```

If $`b=s`$, the next basis function vanishes on every rank and $`f_{s+1}(b)=0`$. Otherwise $`s+1\le d`$. The mark may share an activity with a required port. It still occupies a different position in the count $`a-s`$. Inactive marks give zero and need no division by $`a-s`$.

Multiplying by the other links and activity factors, (3) reads $`X_pF(X)(H-b)/(H-s)`$ at fixed $X$. Write $K$ for the formal total opposite $p$. The actual total $b$ is constant or affine in one layer count. The product $`X_pF(X)`$ uses at most $`2q+1\lt 2n`$ distinct bits in any layer, even with tests on adjacent links. The activity rule replaces $b$ by $K$ under the signed sum. This proves, for a mark free of the required edges,

```math
\mu[MR_p]=\frac{H-K}{H-s}\,\mu[MX_p]. \qquad (4)
```

Only a left mark on the terminal link can have a nonzero numerator, namely $`2^{-T}`$. All matching denominator factors and $`H-s`$ are at least one. Each distinct activity contributes at most $`2^{n+2}`$ to the absolute product, since $`|z-j|\le n+2^n+2n`$ and $`m-j\ge1`$ in each falling ratio. Hence for every product and mark, including the zero cases,

```math
|\mu[MR_p]|\le 2^{(n+2)(2q+1)-T}. \qquad (5)
```

### Every narrow refinement

Ascents vanish. A cube $W$ of width at most $q$ extending a mismatch determines its sign $`\sigma\in\{-1,1\}`$ and satisfies $`W=\sigma W(L_{pv}-L_{vp})`$. The common edge cancels pointwise. This leaves at most two signed products of $W$ with a first-slot unmatched indicator. Only $W$ needs to be expanded. Each raw literal contributes at most $`4n+1`$ unit terms, including the constant in a negated cut bit, with at most one edge or activity per term. Thus (5) gives

```math
|\mu[W]|\le 2(4n+1)^q 2^{(n+2)(2q+1)-T}\le 1/B . \qquad (6)
```

Indeed $`4n+1\le 2^n`$ by induction from five. From $`32q\le n`$ we have $`2(1+nq+(n+2)(2q+1))\le 2+3n+3n^2/16\le n^2`$ for $`n\ge128`$. The comparison uses $`B^2=2^T`$ without rounding $`T/2`$. This closes the support test and proves (1).

Every formal Boolean and complement side term evaluates to zero at every degree. A clause multiplier monomial evaluates to at most one cube. For integer coefficients, merging preserves integrality and can only decrease mass, so the original unary cost dominates $`L\ge S`$. Since $`B\ge 2^q\ge (4/3)^q`$, either alternative gives the stated unary lower bound. The argument allows a completely different set of multipliers from that in the upper proof.

## Falsification tests and coverage

- [rank.py](rank.py) uses Lagrange weights on Hamming layers and forward differences on uniform matching ranks. It checks 3,720 completion counts including exhaustion. On a five-bit layer duplicated against five constants at prescribed count $`5/2`$ it checks 17,255 extensions through width four of all mismatch patterns meeting the support. On a single layer of five bits at count six facing six constants it checks 6,439. Both peaks are zero. These counts include the sources and count by source. A third case at count $`41/8`$ facing five constants gives peak $`33/1280`$ on 4,555 tests and net signed imbalance $`1/8`$. Every ascent is excluded by checking monotonicity.
- **Boundary control.** Multiplying the entire link imbalance by the product of all five activity bits gives $`15/256`$ and $`-6`$ in the first two tests. These are outside the degree condition on the slice calculation. A rule substituting the count against arbitrary products would fail.
- [mixed.py](mixed.py) uses two shrinking links and a terminal link with $`n=2`$. It tests a mark against one internal cut in its link and another in a different link. In (4) this means expanding the first cut into its edges and retaining only nonincident ones on the right. The script checks 122,196 entries across the orientations requiring signed cancellation. For the last-slot indicators of one first-link port and the last activity port of the next link, replacing the joint average by the product of averages misses $`3/512`$. After requiring the former edge, removing both copies of its active endpoint would change the predicted defect at another constant port by $`1/32`$.
- [formal.py](formal.py) generates all lifted clauses for $`n=1,2,3`$ and adds the printed side terms in an ordinary monomial dictionary with independent twins and no quotient reduction. Each result is exactly one. At three there are 4,650 variables, 110,688 distinct clauses, 85,624 proof sources counted with multiplicity and 1,860,210 complement multiples. These small examples check the construction. The universal lower bound starts at 128.
- I verified both pinned digests, reviewed the argument and ran the original Python checks, including the 65,232 mixed port tests.

[Restriction.lean](Restriction.lean) checks the local parity section, survival counts, simultaneous pruning and (1) from the small projected bounds and normalization. [Rank.lean](Rank.lean) proves triangular existence, affine substitution and the marked rank identity, including the exhausted case. [Bounds.lean](Bounds.lean) proves the exponent comparison for all indicated integers, aggregation of the two absolute residual estimates given the expansion budget, and the threshold comparison for unary costs. The fifteen printed declarations at trust zero use at most `propext`, `Classical.choice` and `Quot.sound`. The encoding, combinatorial interpretation of rank averages, product construction, reduction of arbitrary violations to the two residuals and assembly of the full theorem are hand arguments. No full Lean formalization is claimed.

From the repository root with Python 3.12 or newer, Node and the sibling Lean 4.19.0 workspace, run

```sh
set -e -o pipefail
root="$PWD"
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-nine
rev=604a353e62029a5818e4719f4b43290ac5fbd43d
src=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-diagonal
git show "$rev:$src/moments.py" | python3 -B -
python3 -B "$d/rank.py"
python3 -B "$d/mixed.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d/review.md"
(
  work="$root/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for name in Restriction Rank Bounds
  do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
  done
)
```

## External comparison and decision

[Göös et al., version 3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) ask about polynomial simulation of integer Nullstellensatz on CNFs by its unary version. Their [Theorem 1](https://arxiv.org/pdf/2205.02168v3#page=3) concerns coefficients in Sherali–Adams. Here arbitrary signed refinements require the two-sided bound (6). The gap in (1) together with the binary upper certificate rules out the stated polynomial simulation, including when the comparison charges coefficient bit lengths. This is a proof-size result.

[Filmus et al., version 2, Lemma 5.3](https://arxiv.org/pdf/2302.06241v2#page=31) use parity restrictions to turn a degree obstruction into a term lower bound. The low-degree identity here precludes applying that premise directly. The surviving mass estimate supplies the necessary extra condition. The layer calculation also agrees with the symmetrized functional of Grigoriev described in [Lee et al., version 2, Appendix C, equation (30)](https://arxiv.org/pdf/1601.02311v2#page=30).

[Braulov, Filmus and Smal, version 1, Definition 2.4 and Lemma 2.5](https://arxiv.org/pdf/2612.37676v1#page=7) give the parity expansion. Their [Theorem 3.4](https://arxiv.org/pdf/2612.37676v1#page=12) relates Signed and Weighted Hitting to unary and binary integer systems with twins. [Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13) already reports the qualitative separation and attributes it to Cavalar, Göös, Riazanov, Sofronova and Sokolov by [personal communication](https://arxiv.org/pdf/2612.37676v1#page=30). This check uses no theorem from that communication.

I checked the program and historical index, lexical and semantic results, the local academic graph, the JACM [citation seed](https://doi.org/10.1145/3663758), public searches and primary preprints. The local CS snapshot is dated 2026-11-10, Crossref to arXiv coverage 2026-07 and arXiv metadata through 2026-12-25. The December preprint lacked a resolved local citation graph. I used the versioned text for the simulation question. The personal communication and any overlap in quantitative parameters or constructions remain unverified. I make no priority claim.

**Decision for `simulation`.** Accept the original support or mass bound and the degree-eight integer comparison at the pinned revision. I found no unsupported implication within this scope. Recheck on changes to the construction, exact equality, allowed variables or cost model. This review gives no verdict on later variants, approximation, extension rules or other computational models.
