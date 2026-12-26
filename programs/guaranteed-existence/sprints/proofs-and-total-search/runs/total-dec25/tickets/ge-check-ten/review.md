# Checking the simultaneous width-eight construction

**Confirmed.** This review covers the original simultaneous statement in [product.md](https://github.com/amcnamara/research-complexity/blob/0678f4e969e162e882d25e0ae2932376702c2740/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous/product.md), with [blocks.py](https://github.com/amcnamara/research-complexity/blob/0678f4e969e162e882d25e0ae2932376702c2740/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous/blocks.py) and [Product.lean](https://github.com/amcnamara/research-complexity/blob/0678f4e969e162e882d25e0ae2932376702c2740/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous/Product.lean), at `0678f4e969e162e882d25e0ae2932376702c2740`. The three upper proofs use one CNF. The lower bound permits arbitrary mixtures of the blocks in each term.

For every integer $`n\ge32`$ set $`q=\lfloor 2n/3\rfloor`$. The CNF has $`\Theta(n^3)`$ variables and clauses, with width at most eight. Excluding the common input, its proof costs are as follows.

| System | Width or degree | Cost |
|---|---|---|
| Resolution | Width at most six | $`9n(n-1)+3`$ inferences in the trace below |
| Unary Sherali–Adams | Degree at most eight | $`O(n^2)`$ units including slack and twin corrections |
| Binary integer Nullstellensatz | Degree at most eight | $`O(n^4)`$ bits including twin corrections |
| Unary integer Nullstellensatz | Unrestricted | Minimum $`2^{\Theta(n)}`$ units |

In a finite real identity for one on all Boolean assignments, each paid term is a clause violation multiplied by arbitrary further literals of either polarity. There are no proof extensions. Drop conflicts, collapse repeated literals and merge identical cubes. For the number $S$ of nonzero cubes and the absolute coefficient sum $L$ I obtain

```math
S\ge(4/3)^q\qquad\text{or}\qquad L\ge 2^{n-q}/3. \qquad (1)
```

**Independence and exposure.** I froze the test before disclosure of the parent. I had seen the program, shared index and literature and reviewed earlier unary, ordering, communication and pigeonhole results. In particular, [my preceding check](https://github.com/amcnamara/research-complexity/blob/78921004e64a579518434981b28e39893dca9490/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-nine/review.md) already used matching ranks, doubled activities, parities and formal twin corrections on a longer chain. Its coarse cost per literal would lose the bound here. I tested the two extra blocks as possible sources of a cheap exact correction. The checks below use a comparison with ordinary injections, one expansion over all negative literals, a direct path test and a Resolution trace without weakening.

## One set of axioms and three certificates

Work first with raw bits. A link joins two ordered port lists. A port $p$ starts its word at its activity $`X_p`$ (one or a bit) and ends at zero, with one slot per opposite port. Each internal word position is a fresh bit. At the slot for $v$ with adjacent entries $a,b$, let $`D_{pv}=a(1-b)`$ and $`U_{pv}=(1-a)b`$. Forbid each ascent and each full pattern on the two adjacent pairs at $p,v$ giving unequal descents. A forbidden cube gives a clause by negation, simplifying constants. The signed mismatch terms with coefficient $`D_{pv}-D_{vp}`$ for $p$ on the left, minus the left ascents plus the right ascents, equal the left activity sum minus the right one. This follows slot by slot from $`D_{pv}-U_{pv}=a-b`$, even for words with multiple descents.

Use the conjunction of the following three blocks with disjoint input variables.

- **Chain $A$.** Layer $i$ has $`2n`$ bits with sum $`C_i`$ for $`1\le i\le n`$. Start with $`C_0=n+1`$ ones. Link $`C_{i-1}+n`$ to $`2C_i`$ by appending constant ports on the left and repeating the list on the right. Distinct copies of a port share one activity bit. Link $`C_n`$ to $n$ constant ports at the end.
- **Optional link $B$.** Link $`n+1`$ ones to $n$ distinct bits $`z_v`$.
- **Pyramid $P$.** Use all intervals in $`[1,n]`$. Singletons must be true. For every longer interval its two predecessors, formed by dropping one endpoint, jointly imply it. The apex must be false.

Replace **every** bit by the parity of a private pair. For each violation on $r$ distinct bits include the $`2^r`$ clauses forbidding its complete preimages. All cut and activity bits are represented in the input this way. List lengths $a,b$ give $`2ab-a-b`$ internal bits and at most $`18ab`$ raw violations of width at most four. The $`n-1`$ ordinary links of lengths $`3n,4n`$ alone supply $`\Theta(n^3)`$ distinct ascents between successive private bits. This proves both lower counts and the upper counts follow by summing over all links and the pyramid. Lifting uses a constant factor.

**Resolution.** At each vertex derive both clauses forbidding its two parity-zero patterns. For a predecessor pair $`x,y`$ these clauses are $`x\lor y`$ and $`\neg x\lor\neg y`$. When the two parity-one prohibitions with common context $D$ are also available, resolve

```math
\begin{aligned}
(x\lor y),\ (x\lor\neg y\lor D)&\ \longrightarrow\ x\lor D,\\[0pt]
(\neg x\lor y\lor D),\ (\neg x\lor\neg y)&\ \longrightarrow\ \neg x\lor D .
\end{aligned}
```

One further resolution gives $D$. Process intervals by increasing length. For each false child pattern, fix each of the two true patterns of the second predecessor in turn and apply this elimination to the first predecessor using the lifted implication clauses. Eliminate the second predecessor once. This costs nine inferences per false child pattern. Singletons are inputs. At the apex use the false-apex requirement for one last elimination with empty context. The largest context has four literals. Counting input lines used adds only $`O(n^2)`$ steps.

**Algebraic certificates.** Write $`E_i=C_i-n`$. Each shrinking difference is $`E_{i-1}-2E_i`$. Weight it by $`2^{i-1}`$ and the final difference $`E_n`$ by $`2^n`$. The sum is $`E_0=1`$. Separately the signed violation sum on $B$ is

```math
(n+1)-\sum_v z_v=1+\sum_v (1-z_v). \qquad (2)
```

Keep the positive unit slack on the right. The sign convention is important. Replacing the optional bits by constant ones would give an exact unit identity here.

Lift each term by its disjoint preimages, including both parity-zero patterns for each slack literal. For formal twins, move the slack temporarily to the left. For each barred factor in $`cM\bar x`$ add $`-cM(\bar x+x-1)`$ and continue on the two children $`cM,-cMx`$. With $h$ barred factors this costs at most $`2^h-1`$ additional signed multiples of the same magnitude, each product of degree at most eight. The remaining ordinary polynomial is multilinear by distinctness of the input bits. Boolean evaluation fixes all its coefficients by successive differences, so the identity is formal. The conical slack retained in the proof has positive unit coefficients.

There are $`O(n^2)`$ unit records for (2) including sides, and $`O(n^3)`$ records for the chain with signed coefficients of at most $`n+2`$ bits before collection. Indices and any additional collection cost per coefficient are $`O(\log n)`$ bits. Nested enumeration of ports, patterns, pairs and the bounded expansion trees prints the certificates in polynomial time in $n$. Unit expansion of the chain costs $`O(n^3 2^n)`$.

## One restriction for the entire proof

Fix the alleged real identity first. In each pair uniformly choose a coordinate and a value to pin, independently between pairs. Set the other coordinate equal to the raw bit XOR the pin. All raw assignments are realized. A block fixing one coordinate survives three of four choices and one fixing both survives two. The fraction of restrictions preserving a width $w$ cube is at most $`(3/4)^w`$ since $`1/2\le(3/4)^2`$.

If $`S\lt(4/3)^q`$, summing those fractions over all terms wider than $q$ gives less than one. Fix a single restriction killing all of them. A surviving source still fixes both coordinates of each source pair in the original cube and therefore specifies the original raw violation on projection. Each term projects to zero or one raw cube. The mass cannot grow. It remains to find a normalized linear functional on raw Boolean functions bounding each surviving violation refinement in absolute value by $`3\cdot 2^{q-n}`$.

## Positive matching tests

Use $`f_s(h)=\prod_{j=0}^{s-1}(h-j)`$ with $`f_0=1`$. A prescribed sequence of falling moments through rank $d$ can always be realized by signed weights on ranks $`0,\ldots,d`$. Indeed the evaluation matrix of these functions is triangular with diagonal $`s!`$. Give the constant moment value one in every application.

On $A$ average layer $i$ uniformly at every Hamming weight $t$, then interpolate to $`c_i=n+2^{-i}`$. Thus a product of $r$ distinct layer bits has value $`f_r(c_i)/f_r(2n)`$. For $`r\lt 2n`$, multiplying this monomial by an affine function of the layer size before averaging replaces the size by $`c_i`$ after averaging. This follows from $`tf_r(t)=f_{r+1}(t)+rf_r(t)`$. Use the product across layers.

At a fixed activity assignment on $A$ take ordinary uniform matchings of size $t$ on the active ports of each link. With $a,b$ active ports on the two sides, combine ranks through $`d=\min(a,b,q+1)`$ by assigning

```math
f_s(t)\ \longmapsto\ \frac{f_s(a)f_s(b)}{f_s(H)},\qquad 0\le s\le d . \qquad (3)
```

Here $H$ is the formal left total evaluated at the prescribed sizes. It equals the right total except in the last link, where $`H=n+\delta`$ faces $n$ and $`\delta=2^{-n}`$. Each $`H\ge n`$. Multiply the matching averages at fixed activities, **then** average the layers. On $B$ use (3) with both lists fully available, $`a=n+1,b=H=n`$. Define $`z_v`$ by whether right port $v$ is matched. In either block write $`e_{pv}=e_{vp}`$ for the matching indicator and set each internal bit to the sum of its edges in strictly later slots. This defines signed averages on actual Boolean inputs. The edge labels are used only to evaluate the averages.

At rank $t$ a specified compatible matching of $s$ active edges has probability $`f_s(t)/(f_s(a)f_s(b))`$ by counting completions. Hence its value in (3) is $`1/f_s(H)`$. On $A$, a positive product $M$ of at most $`q+1`$ edge and activity factors therefore has value $`m_A(M)`$ obtained by multiplying the reciprocal link denominators and the moments of **distinct** required activity bits, including all endpoints. Conflicts have value zero. Each edge uses at most one activity per layer. All factors are nonnegative at these orders, and adding an activity through this budget can only decrease the value, since a new bit at count $r$ contributes $`(c_i-r)/(2n-r)\in[0,1]`$.

### One port and a marked discrepancy

For a mark $p$ still free of the $s$ required edges in its link, let $K$ be the formal opposite total. For an $A$ monomial of at most $q$ factors,

```math
m_A\left(M\sum_v e_{pv}\right)
=\frac{K-s}{H-s}m_A(MX_p). \qquad (4)
```

Indeed, with activities fixed, an unused opposite port permits an extra edge with factor $`X_pX_v/(H-s)`$. The sum of available opposite activities is their actual total minus $s$ wherever the required edges are active. A pair of copies sharing one activity counts twice if both are used and once if only one is used. The layer rule replaces the actual total by $K$ because $`MX_p`$ with endpoints imposed uses at most $`q+1\lt2n`$ distinct bits per layer. If the mark was already used, summing its incident edges simply returns the original product. The statements include conflicting products by zero evaluation.

On $A$ we have $`K\le H`$, so even a subset of incident edges added to $M$ costs at most $`m_A(M)`$, by nonnegativity and (4). Put $`R_p=X_p-\sum_v e_{pv}`$. The used case has zero discrepancy. The unused case gives $`(H-K)m_A(MX_p)/(H-s)`$. This is zero except possibly at a left port in the final link, and always at most $`\delta m_A(M)`$ in absolute value since $`H-s\ge n-q\ge1`$.

On $B$, every tested product is expanded into edges, including each $`z_v`$. A left mark has $n$ opposite ports. For a free mark in a compatible product, the $`n-s`$ possible extra edges each have factor $`1/(n-s)`$. A used mark is matched already. Thus the left discrepancy integrates to zero against every product through $q$. A right discrepancy vanishes pointwise by definition of $`z_v`$. Meanwhile $`\mu_B[1-z_v]=-1/n`$ from the $`n+1`$ possible incident edges. This is why the slack in (2) does not contradict normalization.

### Comparing all observed partners at once

The large negative tests in the frozen challenge can be handled without a per-literal loss on positive tests. In $B$ compare the signed law to the **ordinary uniform injection** of the $n$ right ports into the $`n+1`$ left ports. For any set of $`s\le q`$ compatible distinct edges its injection probability is $`1/f_s(n+1)`$. The signed inclusion value differs by the ratio

```math
\frac{f_s(n+1)}{f_s(n)}=\frac{n+1}{n+1-s}\le 3 . \qquad (5)
```

The factor applies once to the complete edge set. Repeated observations of an edge from either side leave $s$ unchanged. Incompatible sets have both values zero.

For a positive product of at most $q$ raw bits, keep the pyramid factor separate. Read chain activities as singleton tests. Read each cut or optional bit by listing its allowed incident edges, with one branch per edge. Give a partial choice the weight $`m_A(M)`$ times the injection probability of its required $B$ edges. The starting weight is one. At an $A$ test the child weights sum to at most the parent weight by (4) and the activity ratios. At a $B$ test the possible partners are mutually exclusive under a single actual injection. This remains true with all previous choices imposed, even when the port is already used. Thus the sum over leaves is at most one. No independence of ports is required.

By (5), at each leaf the absolute product value for the matching blocks is at most three times its weight. With an extra $A$ discrepancy inserted it is at most $`3\delta`$ times its weight. With a $B$ discrepancy it is zero. These statements hold for either order of reading, including constraints in adjacent chain links. They bound positive tests prior to expanding any complements.

I also checked the parent's direct estimate. At a free optional right port the full extension ratio is $`(n+1-s)/(n-s)`$ after $s$ edges, whereas a used port costs at most one. Since $`1/(n-q)\le 3/n`$, even adding the constant from a negative literal costs at most $`2+3/n`$ per test. The bound $`(2+3/n)^q\le 2^q\exp(3q/(2n))\le 3\cdot2^q`$ is valid. Equation (5) above gives an independent count that charges the extra factor only when the optional port choices are all known.

## A separate pyramid test

For a set $U$ of marked vertices call an interval **closed** if every path from a singleton to it meets $U$. The recursive rule is to close marked vertices and vertices with both predecessors closed. Define the value of the positive monomial on $U$ to be one if the apex is open and zero otherwise. Extend linearly on the multilinear basis of Boolean functions. This is a normalized signed functional, since the empty set leaves a path open.

Here is the bound needed for source insertions. If adding one singleton newly closes an interval $I$, there are now at least $`|I|`$ marks on subintervals of $I$, counting $I$ itself if marked. For a singleton the claim is immediate. A newly closed longer interval must have a newly closed predecessor $J$. By induction there are at least $`|J|`$ marks inside $J$. Follow a path from the one endpoint in $`I\setminus J`$ to $I$ keeping that endpoint throughout. This path must meet a mark. The mark lies inside $I$ and outside $J$, giving the extra one. This argument works for arbitrary old marks.

An internal vertex with both predecessors present is already closed, so inserting its mark cannot change any closure. The singleton argument shows that a source insertion leaving fewer than $n$ marks cannot newly close the apex. Thus adding any legally insertable vertex preserves the test for the widths at issue. A source or implication violation multiplied by further literals through width $q$ has value zero. Indeed, expand the extra literals after collapsing repetitions and conflicts. Each positive term then yields a difference before and after the legal insertion. A violation of the false-apex requirement contains the apex and has value zero with all refinements.

This argument also verifies the obstruction needed by the pinned reversible pebbling law. Along any reversible sequence of at most $q$ simultaneous marks, the apex stays open by the insertion rule and its reverse. No reachable set contains it. The positive moment that indicates reachability from the empty set therefore also kills the apex violation. Reachability is preserved by each legal toggle within the budget, so it kills the other violations too. The two laws may differ on arbitrary tests. Both have positive-monomial values in $`\{0,1\}`$.

## All sources and both signs

Take the product of the two signed matching averages and either pyramid functional. Inputs of the three blocks are disjoint. For a raw cube $W$ of width at most $q$ extending a pyramid violation, its pyramid factor vanishes. In either matching block the cuts are nonincreasing on the support, so ascents vanish. The descent is the edge indicator except that an unmatched active port descends at its first slot. Thus

```math
D_{pv}=e_{pv}+\mathbf 1_{\{v\text{ first at }p\}}R_p .
```

If $W$ extends a mismatch it fixes the sign of the difference, so $`W=\pm W(D_{pv}-D_{vp})`$. The two copies of the edge cancel. For $B$ both residual contributions integrate to zero. For $A$ at most one mark contributes. This is where the absolute factor $`3\delta`$ suffices without another factor two.

Expand only the negative literals of $W$ in all three blocks by inclusion-exclusion. With $h$ negatives this gives $`2^h`$ signed positive tests of width at most $q$. For each of them use the leaf comparison with the extra mark, and the bound one on the pyramid monomial. Hence on **every** source refinement

```math
|\mu[W]|\le 3\delta 2^h\le 3\cdot 2^{q-n}. \qquad (6)
```

The comparison uses the single budget across all blocks. In particular no positive distribution satisfying one of the contradictory added blocks has been assumed. Applying this normalized product to the common restricted identity gives $`1\le 3\cdot 2^{q-n} L`$. This proves (1). Formal Boolean and twin side terms vanish on Boolean assignments at every degree. For integer proofs, merging gives $`L\ge S`$ and never raises the original unary cost. Since $`q\ge 2n/3-1`$ and $`n-q\ge n/3`$, (1) gives the exponential lower bound. The unit expansion above completes the two-sided size comparison.

## Exact checks

- [upper.py](upper.py) checks both signed identities on one numbering with independent formal twins at $`n=2,3,4`$. For $`n=4`$ the common formula has 2,920 variables and 69,946 clauses. The chain uses 68,680 lifted occurrences and 1,506,089 complement multiples. The unary inequality uses 1,208 occurrences, eight slack terms and 22,529 complement multiples. Its separate Resolution replay checks the presence of both parents and every literal of every resolvent. It verifies 8,931, 9,507 and 10,101 inferences at $`n=32,33,34`$.
- [joint.py](joint.py) uses $`n=32,q=21`$ and the pinned reachability values. It enumerates every absent, positive and negative choice on nine selected chain coordinates, eight optional coordinates and eight pyramid coordinates. It checks all raw violation patterns entirely within that projection. The short pyramid intervals lie under the first three sources and can coexist with six pebbles. The long intervals have length at least 31, so the closure argument applied to their own apex rules them out. The block tables retain counts, nonzero counts and exact peak magnitudes by width and presence of a violation. For each triple of classes the counts multiply and the peak is the product of the peaks, since coordinates are disjoint. This checks 772,015,723,152 masks containing a source and testing all three blocks under the joint budget. Of these 227,991,470 have nonzero value. The peak is $`33/8521215115264`$. Requiring 21 given optional activities gives $`11/4`$, while requiring them all absent gives $`-1/129024480`$. The finite projection supplements the general proof.
- [paths.py](paths.py) compares the two laws on the entire configuration graph for $`2\le n\le6`$ at budgets $q$ and $`n-1`$. At six with five pebbles the two tests agree on the move equalities but differ on 16,938 configurations. At budget $n$, adding the last of all singleton marks changes the path test, illustrating the width requirement.
- **Adverse mixed example.** At $`n=32`$ take the last left port in the final link. Require it active with the first internal bit zero and the last internal bit at the first right port zero. This is a full mismatch pattern. On the support it says the port is active and unmatched, of value $`\delta/(2n)`$ by (4). Require one unused optional hole and both immediate predecessors of the apex false. Each predecessor alone leaves a path open, together they block all paths, and neither is reachable within the budget. Hence their two negative literals have value $`-1`$ under the open-path test and $1$ under reachability. The same six-literal refinement evaluates to $`2^{-43}`$ and $`-2^{-43}`$, respectively. The scripts check the values with rational arithmetic.
- I verified all three pin digests and reran the original Python and Lean checks. [Positive.lean](Positive.lean) proves (5), the leaf estimate, induction on overlapping positive tests given the one-step bounds and the final inclusion-exclusion estimate. [Barrier.lean](Barrier.lean) proves the covering and growth bounds, the small-toggle rule, interval geometry, normalization and the two positive-monomial equalities for violations. The fourteen printed declarations here and the three in the pinned file use at most `propext`, `Classical.choice` and `Quot.sound`. Construction of the signed matching laws, their interpretation, the upper proofs, the restriction argument and assembly of the theorem remain hand arguments.

From the repository root with Python 3.12 or newer, Node and the sibling Lean 4.19.0 workspace, run

```sh
set -e -o pipefail
root="$PWD"
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-ten
rev=0678f4e969e162e882d25e0ae2932376702c2740
src=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous
git show "$rev:$src/blocks.py" | python3 -B -
python3 -B "$d/upper.py"
python3 -B "$d/joint.py"
python3 -B "$d/paths.py"
node graph/github_math.cjs "$d/review.md"
(
  work="$root/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  git -C "$root" show "$rev:$src/Product.lean" | lean -t 0 -DwarningAsError=true -j 3 --stdin
  for name in Positive Barrier
  do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
  done
)
```

## Comparison and decision

[Göös et al., v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) give the unary simulation benchmark. [Filmus et al., v2, Lemma 5.3](https://arxiv.org/pdf/2302.06241v2#page=31) use parity restrictions for a degree obstruction. [De Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) give the reversible pebbling correspondence. [Hubáček, Khaniki and Thapen, ITCS 2024, Theorem 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.63/LIPIcs.ITCS.2024.63.pdf#page=11) combine exact designs on disjoint variables. Here the chain has a low-degree proof. Its nonzero residual necessitates control of arbitrary tests on the two other blocks. Equation (5) supplies this control for the optional link.

[Braulov, Filmus and Smal, v1, Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13) already report the qualitative separation, attributing it to Cavalar, Göös, Riazanov, Sofronova and Sokolov. The proof here is independent of that communication. I compared the scoped index, semantic and historical results, primary texts and local references and citations. The local CS snapshot is dated 2026-11-10, Crossref to arXiv coverage 2026-07 and arXiv metadata through 2026-12-25. Coverage is incomplete.

**Decision for `simulation`.** Accept the simultaneous width-eight statement at this revision. I found no missing premise for the three upper costs or for (1) on arbitrary mixed refinements. The verdict excludes priority, subsequent variants, transfers and changes of proof language. Recheck on changes to the inputs, allowable refinements or equality requirement.
