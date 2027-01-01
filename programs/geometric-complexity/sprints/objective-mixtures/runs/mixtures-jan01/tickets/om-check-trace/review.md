# A common lift from terminating traces

**Confirmed under the stated geometric hypotheses.** CHECK of [the trace argument](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.md) in `om-switch-outer` at `d1ce277fa2acc517dd8cf9d358d5faa4d649c3df`, for [pin](../../../../../../OBLIGATIONS.md). I verified the digests of all 34 pinned files. The verdict concerns the implications in sections 1–5 for the known-winner family.

| Claim | Verdict |
|---|---|
| Retention and lift cost | Confirmed for every $`1\le\ell\le k-2`$. One $`Z\subseteq Q\subseteq H`$ costs $`k^{O(\ell+h)}`$ inequalities, with $`h=\lceil k\ln(d+2)/(\ell+1)\rceil`$. |
| Clearance | Confirmed. One finite $`\gamma\ge1`$ works for all points of that $Q$ and all words, including at new vertices. |
| Joint width | Confirmed. Fixed column slacks in the scaled outer lift give width at most $p$ for every actual price, including ties and strict losers. |
| Combined cost | Confirmed. Balancing the two parameters gives $`\exp(O(\sqrt r\,\log^{3/2}(r+2)))`$. |

The comparison systems, their contact properties and the successful all-live witnesses are assumptions. I have not audited any external construction of them. Polynomial total cost is open.

**Independence.** I froze the test and prior exposure before the source pin. I had reviewed fifteen earlier assignments in this run, covering mixed cuts, prices, signed rank, patterns, binary arrays, simultaneous ranks, regional redesign, local rank, coefficients, inheritance, lists, edges, counts, clearance and orientations. I knew related residual, cone, contact and common-slack arguments and had seen earlier reports and searches. This includes [the earlier clearance review](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-clearance/review.md). I had opened no revision for this check.

I challenged a long word with a decisive last reading, arbitrarily small probabilities, different stopping times sharing a prefix, both cutoff extremes, and fixed columns under moving ties. My independent checks propagate a negative reading to termination, count all children of a rejected family together, and use explicit primal and infeasibility witnesses for the actual leaf inequalities.

## Live prefixes suffice

Use $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom{k}{2}`$. Actual prices are pair frequencies under arbitrary real probability laws on the $r$-subsets of $`[k]`$. The full-dimensional polytope $H$ has a lift of $p$ inequalities polynomial in $k$. The set $Z$ consists of all vertices winning on a nonempty relatively open set of prices. Write $`M(y)=\sum_{i\lt j}y_{ij}/\binom r2`$ and $`P_i(y)=\sum_{j\ne i}y_{ij}/(r-1)`$.

For [these words](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/menu.md#model-and-first-adverse-tests), counting pairs shows that $`P_i(w)`$ is the probability of label $i$ and $M(w)=1$ on an actual price $w$. For a mask $A$ and $`J=|A\cap V|`$ the loss of $`x=(s,t,V)`$ is $`t(1-s)+(s-t)J+\binom J2`$. All modes have nonnegative integer losses. For mode $01$ write

```math
 g(j)=1-j+\binom j2,\qquad
 F_V(y)=M(y)-\sum_{i\in V}P_i(y)+\sum_{\{i,j\}\subseteq V} y_{ij}.
```

Thus $`F_V(w)=\mathbb E[g(J)]`$, and the other modes are nonnegative on every nonnegative pair array. Put $`b=b_x=r(r-1)a_x`$. Use integrality of $b$, $`\|b\|_1\le H_0`$ and $`C=16H_0+2`$.

Use the assumed polynomial list of polynomial-size systems projecting into $H$. At any facet contact, start at its outward normal $`R_0=u`$. Through the first zero residual the live steps have binary fields with affine decodings $`q_i\ge1`$ and integral $`v_i`$. Write $`A_i=\|R_{i-1}\|_\infty`$. The hypotheses give $`R_i=q_iR_{i-1}-A_i v_i`$, $`C\|R_i\|_\infty\le A_i`$, and termination by the declared length at most $d$. Each required vertex has one preimage obeying the same rules with every declared step live for an actual strict exposure.

At a live prefix ending at step $i$, the target certificate for a word is some array $y$ satisfying

```math
 y=v_i+\sum_{j\lt i}t_j v_j+e,\qquad
 t_j\ge0,\qquad \|e\|_\infty\le1/C,\qquad b^\top y\ge0.       \qquad (1)
```

The array may vary by word and prefix. At a touching facet with normal $u$ put $`f_i=b^\top R_i`$ and $`n_i=b^\top v_i\in\mathbb Z`$ on its live steps. The recurrence and contraction give

```math
 f_0=b^\top u,\qquad
 f_i=q_i f_{i-1}-A_i n_i,\qquad
 |f_i|\le A_i H_0/C\lt A_i .
```

Suppose $`f_0\lt0`$. Inductively let the previous reading be negative and all earlier digits pair to zero. Then (1) and $`|b^\top e|\lt1`$ imply $`n_i\ge0`$. A positive integer would force $`f_i\lt-A_i`$, so $`n_i=0`$ and $`f_i\lt0`$. This contradicts the terminal zero. Equality in the contraction bound causes no issue. The proof uses only positivity of $`q_i`$. It never reads a digit beyond the first zero residual.

For retention take the assumed successful preimage and strict exposure $w$ for each $`z\in Z`$. With $`G_i=\prod_{j\le i}q_j`$, unrolling the residual gives the [prefix identity](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale)

```math
 \frac{G_i}{A_i}w
 =v_i+\sum_{j\lt i}\frac{A_j G_i}{A_i G_j}v_j+\frac{R_i}{A_i}.
```

Every declared step here is live. Thus this scaled actual price is available at every prefix. At a general contact the array in (1) need have no representation by masks.

## One family and its exact feasibility flag

Fix a prefix. For disjoint mandatory labels $U$ and optional labels $D$, use the first three conditions in (1), $`y\ge0`$, and variables $`\lambda_S\ge0`$ for $`S\subseteq D`$ of size at most $`\ell`$. The leaf is feasible if these conditions and the following hold together.

```math
 \begin{aligned}
 \sum_S\lambda_S &\le F_U(y),\\[0pt]
 \sum_{S\ni i}\lambda_S &\ge P_i(y)-\sum_{j\in U}y_{ij} &&(i\in D),\\[0pt]
 \sum_{S\supseteq\{i,j\}}\lambda_S &\le y_{ij} &&(\{i,j\}\subseteq D).
 \end{aligned}                                                  \qquad (2)
```

In particular there is no word inequality assumed in the definition of the leaf. To verify soundness, denote the nonnegative slacks of the three lines, in order, by $`c,d_i,e_{ij}`$. Direct expansion for any $`W\subseteq D`$ gives the exact difference

```math
 F_{U\cup W}(y)-\sum_S\lambda_S g(|S\cap W|)
   = c+\sum_{i\in W}d_i+\sum_{\{i,j\}\subseteq W}e_{ij}\ge0.
```

Since $g$ is nonnegative on integer hits, this proves (1) for the whole family. At a chosen exposure write $`y=\alpha w`$ as above. If every positive mask missing $U$ hits $D$ at most $`\ell`$ times, take

```math
 \lambda_S=\alpha\Pr(A\cap U=\varnothing,\ A\cap D=S).
```

For $`j=|A\cap U|`$, one has $`1-j\le\mathbf1_{j=0}\le g(j)`$. The first comparison after multiplying by the indicator for label $i$ gives the singleton bound. The second gives the mass bound. Restriction to missing masks can only decrease pair mass.

**Forcing both outcomes.** Write out (2) on all small subsets of the full label set. With membership bits $`D_i`$, impose $`(1-D_i)\lambda_S=0`$ for each $`i\in S`$ and multiply the singleton difference by $`D_i`$. Keep all pair inequalities. At binary inputs these are equivalent to (2) since $`y\ge0`$. The set $U$ is fixed at this occurrence. The decoded $`v_j`$ use only the declared variables through the prefix, so even the coefficients on $`t_j`$ are affine in input bits. With signs as rows and equalities split, the system is $`Lz\le b'`$ in free variables. Its dimensions and number of scalar entries are $`k^{O(\ell)}`$.

For output $`0\le a\le1`$ use

```math
 Lz\le a b',\qquad
 \mu\ge0,\qquad L^\top\mu=0,\qquad {b'}^\top\mu\le-(1-a).          \qquad (3)
```

At a fixed binary input, $`a\gt0`$ certifies feasibility by division. If $`a\lt1`$, pairing with any feasible point would give $`0\le{b'}^\top\mu\lt0`$. Conversely if infeasible, $`b'`$ is outside the closed polyhedral cone $`\mathrm{im}(L)+\mathbb R_+^{m}`$ for $m$ rows. Separating and rescaling gives the displayed dual with $a=0$, and one takes $z=0$. When feasible take $a=1$ and $`\mu=0`$. This proves existence and exactness, including equality cases.

For each binary input to a leaf fix one such finite witness and choose a finite common box for the witnesses. Apply the box **after** the alternative, so it cannot create a spurious negative answer. The only products to encode are an input bit times a bounded coordinate, including $a$. For $`0\le t\le B`$ and bit $x$, impose $`0\le v\le t`$, $`t-B(1-x)\le v\le Bx`$. These give $v=xt$ at both endpoints. Translate signed intervals first. The box can be arbitrarily large. It is one real coefficient bound and entails no disjunction over its defining witness list. Fractional inputs elsewhere need no semantics.

## Repeated removals and the depth bound

Let $`B_0(U,D)`$ be the flag from (3). At depth $j+1$ start at $D$. In one round with current set $E$, remove simultaneously every $`i\in E`$ for which $`B_j(U\cup\{i\},E\setminus\{i\})=1`$. After $k$ rounds call the remainder $R$ and return $`B_0(U,R)`$. The set is stable. Every strict change drops its cardinality, and unchanged input reproduces the same child outputs by uniqueness. If all $k$ changes are strict the remainder is empty.

**Soundness.** At an accepting node take $`W\subseteq D`$. If $`W\subseteq R`$, use the final leaf. Otherwise take a member of $W$ removed in its first affected round. At the beginning of that round all of $W$ is still present. The accepting child making this member mandatory covers the desired word by induction, even if other members disappear in the same round. This argument ends at depth zero. It need not produce a common array across distinct children.

**Retention by summing all child counts.** Fix one successful exposure. It has a law supported on at most $d+1$ masks. Indeed, any larger support has an affine dependence in pair space. Vary the weights along it to a first zero without changing the price and repeat. Use this same support at every node of every prefix. Define

```math
 \begin{aligned}
 \mathcal L(U,D)&=\{A\text{ in the support}:A\cap U=\varnothing,\ |A\cap D|\gt\ell\},\\[0pt]
 N(U,D)&=|\mathcal L(U,D)|,\qquad \delta=(\ell+1)/k,\qquad \rho=1-\delta .
 \end{aligned}
```

I prove that rejection at depth $j$ forces $`1\le\rho^j N(U,D)`$. For $j=0$ this follows from the mask witness for (2). At a rejected node of depth $j+1$, its final leaf rejects, so $R$ is nonempty. Each remaining child rejects by stability. Its counted masks are exactly those in $`\mathcal L(U,R)`$ missing the new mandatory label. Thus

```math
 \begin{aligned}
 |R|&\le\rho^j\sum_{i\in R}N(U\cup\{i\},R\setminus\{i\})\\[0pt]
    &=\rho^j\sum_{A\in\mathcal L(U,R)}|R\setminus A|\\[0pt]
    &\le\rho^{j+1}|R|N(U,R)\le\rho^{j+1}|R|N(U,D).
 \end{aligned}
```

Each counted mask hits $R$ at least $`\ell+1\ge\delta|R|`$ times, giving the penultimate step. Divide by $`|R|`$. This uses the final set in both the induction and the count. Counting on the initial set could miss children that become successful after other removals.

At the assigned depth $h$, $`\rho^h(d+1)\le e^{-h\delta}(d+1)\le(d+1)/(d+2)\lt1`$. Rejection is impossible. This proof works through both endpoints of the cutoff range, including when the depth exceeds the label count. This proves acceptance for each required preimage. The sparse support enters only the existence proof.

## Assembly and all costs

Impose the root output one with $`U=\varnothing`$ and $`D=[k]`$ separately at every declared prefix of each supplied system. In each round use a child for every possible label outside the fixed mandatory set, even when currently absent. Its optional input clears that label. Update each current flag by the conjunction of its old value and the complement of the child output. For unit-interval inputs $x,y$, the bounds $`0\le t\le x`$, $`t\le y`$, $`t\ge x+y-1`$ are exact at binary endpoints. A child's mandatory set is fixed by its path. Unused children still admit witnesses on every binary input by (3). Induction on depth and then over the rounds gives both uniqueness of the outputs and simultaneous feasibility at binary prefixes. Only the local leaf uses a primal and dual pair.

Counting all occurrences, $`T_0\le k^{O(\ell)}`$ and $`T_{j+1}\le k^2 T_j+k^{O(\ell)}`$. The recurrence gives $`k^{O(\ell+h)}`$ including the polynomial number of prefixes, original systems and variables per step. No charge is repeated over laws, retained vertices or choices of a subset of labels at a round.

At each required vertex the all-live witness survives every imposed test. At a touching facet every live prefix has forced binary inputs. Soundness supplies (1) for every mode $01$ word. The root's successful final leaf also supplies a nonnegative array for the other three modes. The residual argument therefore gives all word signs on the touching normal. Later tests could remove a point with fractional data after termination. They cannot invalidate this implication for a surviving point or discard the chosen all-live witnesses.

Each projected piece is a bounded polyhedron inside $H$. Omit empty pieces and take their convex hull using homogenized systems with weights summing to one. Charge one nonnegativity constraint per weight. Positive weights divide out. At zero weight a recession direction projects to zero, since each nonempty projected piece is bounded even if its fibers contain lines. This yields a polytope $Q$ at the stated cost. At equality on a facet of $H$ every positive-weight summand belongs to that facet. Consequently every touching normal still reads every word nonnegatively.

**One scale.** For every facet $`u^\top q\le c`$ of $H$, vertex $q$ of $Q$ and word $x$ put $`a=c-u^\top q`$. For $`a\gt0`$ take $`\gamma\ge1`$ above every ratio $`-u^\top a_x/a`$ in this finite list. At $a=0$ the sign already holds. Therefore $`\gamma a+u^\top a_x\ge0`$ everywhere by affinity. Full dimension and the [facet criterion](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/gates.md) give $`\gamma q-a_x\in\gamma H`$ throughout $Q$.

**One factorization.** The closed maximizing cells of the vertices of $H$ cover the price polytope. Fix a price and remove the finitely many cells missing it. The remaining cells cover a relatively open neighborhood. At least one has nonempty relative interior in the price domain, since finitely many closed sets with empty interior cannot cover this neighborhood. A member of $Z$ thus wins at every price, including the boundary, so $`h_Q(w)=h_H(w)`$.

Fix a lift $`Lu\le b',\ Eu=f`$ of $`\gamma H`$ with $p$ inequalities. A scaling and projection equations cost nothing. Choose one preimage $`u_{qx}`$ of each translated vertex column. At each price $w$, nonnegative supporting multipliers $`\lambda_w`$ exist by linear duality. Support is finite and attained since the image is a polytope, even if the lift has lines. Thus the constant slack in a validity certificate must be zero. The equation terms vanish at the chosen columns. The [price identity](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/prefixes.md#what-the-lift-retains) is

```math
 \lambda_w^\top (b'-Lu_{qx})
 =\gamma h_H(w)-w^\top(\gamma q-a_x)
 =w^\top a_x+\gamma\big(h_Q(w)-w^\top q\big).
```

The same $p$ coordinates serve all rows. The extra term vanishes on ties and equals the actual scaled gap on losers.

**Choice of cutoff.** Put $`t=\sqrt{k\ln(d+2)}`$ and $`\ell=\min(k-2,\lceil t\rceil)`$. Eventually the cap does not bind since $`t=o(k)`$, and $`h\le\lceil t\rceil`$. The finitely many smaller sizes fit by increasing the constant. The log of the sum of the lift charge and the factor width is $`O(t\log k)=O(\sqrt r\,\log^{3/2}(r+2))`$. This counts real inequalities with free equations and no bit-length or generation requirement.

## Independent adverse cases

[Exact arithmetic](control.py) uses $r=3$ with labels numbered from zero, $`H_0=432`$ and $C=6914$. The following controls test the implications separately.

**Early stop and a late sign.** Write $`p_A`$ for a mask's pair vector. Use masks $`\{0,6,7\},\{0,1,6\},\{2,3,8\},\{6,7,8\}`$ in that order. With $`m=10^{70}`$, take weights proportional to $`(mC^3,C^2,C,1)`$, or stop at weights $`(mC,1)`$. The first digit is $m$ times the first pair vector and its multiplier is $`m+1/C`$. Later digits are the corresponding pair vectors with unit multipliers. The shared pair in the first two masks makes the first scale exact. Every nonterminal live step saturates contraction. The shorter control leaves two fractional suffix fields unused. For a shared preimage with a longer live normal the longer prefix would still have to be binary.

The word of mode $01$ on labels zero through five has hits $`(1,2,2,0)`$. Removing label zero moves its first nonzero reading from step four to step one. Both actual traces give the correct signs on all 2,048 words. Substituting a single edge $`\{4,7\}`$ for the last triangle preserves contraction and changes the last integer reading of the long word to $-1$. All tests through two labels still pass but 120 words are negative. This altered normal checks the need for full family coverage. It cannot pass all the imposed tests.

**Both sides of (3).** At the first prefix take $`\ell=1,2`$. With $U$ empty or a singleton outside the first mask and $`D=[k]\setminus U`$, total singleton demand is $`3F_U(y)`$. Add the enabled demand rows and $`\ell`$ copies of the mass row, all written as upper bounds. Cancel each remaining weight coefficient with $`\ell-|S\cap D|`$ copies of its nonnegativity row. The result is $`(3-\ell)F_U(y)\le0`$. At the box center $`F_U(v_1)=m`$. Cancel each array coefficient with the opposite box bound. The right side is strictly negative even after the box error. The script checks these cancellations and normalizes the contradiction to $-1$.

For a singleton in the first mask, $`y=v_1`$ and zero weights pass. Thus exactly the first mask's three labels disappear in the first round at depth one, and all other labels disappear together in the next. I checked 14 normalized contradictions and 22 explicit feasible cases, including the maximum cutoff. At prefix four with the full law, cutoff one and optional labels two and three, both labels occur together on the third mask. Yet separate singleton weights of $C$ each work at the exact unnormalized center. This is a feasible leaf beyond the simple support condition for that law.

The sum over all children was checked on 19,683 disjoint mandatory and optional choices at each cutoff $`1,2,7`$. The respective total counts were 23,328, 5,832 and zero.

**Clearance and prices.** Adapting the [previous segment control](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-clearance/review.md#adverse-checks-and-limits), put $`\tau=10^{-71}`$. Use a base with all edge coordinates at least $`-\tau`$ and all triangle sums at most zero. Each coordinate is at most $`2\tau`$. Add the segments from zero to $`e_{78}-e_{47}`$ and $`e_{23}-e_{16}`$. For the inner body keep both segments and replace the base by the segment from zero to $`-\tau e_{28}/2`$. Actual supports agree since each base has support zero. Keep the segment coordinates fixed under translation in the scaled representation, with a free line coordinate set to zero. Edge coefficients of the word vectors are at most two and triangle sums are nonnegative. Hence $`\gamma=4/\tau`$ suffices. A smaller scale fails at the lower bound on edge $`\{2,8\}`$ with coefficient two.

The first segment ties for the early price and has a strictly positive slope for the longer trace. Triangle slacks paired with law weights and segment slacks paired with positive and negative parts of the slopes give 1,425,408 exact identities over 87 prices, eight vertices and all words. These include 292,864 strict losses. This fixture checks clearance and pricing independently of the assumed trace systems.

## Coverage and comparisons

[Audit.lean](Audit.lean) checks the dot-product error, sign propagation on the entire live prefix, the exact child identity and sum bound, rejection induction, logarithmic discount and retention given the sparse support, leaf rejection and stable remainder hypotheses. The physical decoding, derivation of those hypotheses, lift realization, costs, convex hull, clearance and duality are hand arguments. I also replayed [Trace.lean](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/Trace.lean), [Cone.lean](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/Cone.lean) and [trace.py](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.py). The source's stricter mask test had three successive changes in its first fixture, rejected at depth three and accepted at depth fourteen on 84 masks, and passed 1,022 integer depth checks. At trust zero with warnings fatal on Lean 4.19.0, the seven independent and eleven source axiom reports used only `propext`, `Classical.choice` and `Quot.sound`.

The [earlier full list](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/all.md) paid $`2^{2r}n^{O(1)}`$ under its cone assumptions. The [grid comparison](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/grid.md) still has an exponential upper estimate. The [small-intersection bound](https://github.com/amcnamara/research-complexity/blob/d1ce277fa2acc517dd8cf9d358d5faa4d649c3df/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/cone.md#2-the-cone-for-a-partition) already contains the leaf budget. Here the stable remainder can change with each prefix. Exact flags allow the charge to depend on depth and cutoff while retaining all required vertices.

For (3) compare Yang, [§1.4.3, Theorems 1.12–1.13](https://hankyang.seas.harvard.edu/Semidefinite/background.html), specializing the alternative to weak inequalities. For the convex hull compare Conforti, Di Summa and Faenza, [Theorem 1 and proof, v1, pp. 1–2](https://arxiv.org/pdf/1711.00891v1#page=1), recalling Balas for two polytopes. The additional check here is the zero projection of recession directions. For the slack argument compare Braun, Fiorini, Pokutta and Steurer, [Theorem 1 proof, v3, pp. 7–8](https://arxiv.org/pdf/1204.0957v3#page=7). Here pointwise support attainment removes the constant term for every row of a continuum without changing any column.

I searched the program, historical and paper indexes for small intersections, optional labels, binary Farkas witnesses, translations and disjunctive lifts. I sampled references and citations under both preprints and the journal identifiers for [Conforti et al.](https://doi.org/10.1007/s10107-018-01358-9) and [Braun et al.](https://doi.org/10.1287/moor.2014.0694). The November 10, 2026 S2AG CS graph with citing years from 2020 returned 7 and 17 citing records. July 2026 Crossref links gave zero and one. Both had missing outgoing references. December 30 OpenAlex updates gave 9 and 66 citations. The arXiv metadata window ended December 29, 2026. Historical indexing warned of staleness. A current correction search identified no change affecting the geometric comparisons. Journal and preprint texts were not collated in full. Priority remains open.

The first unresolved cost in this construction is the growing pair of parameters in the nested tests. The bound proves no necessity of this growth for other lifts. The external comparison premise remains assumed throughout.

## Replay from the checkout root

```sh
set -eo pipefail
git show d1ce277fa2acc517dd8cf9d358d5faa4d649c3df:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.py | python3 -B -
for source in Trace.lean Cone.lean; do
  git show d1ce277fa2acc517dd8cf9d358d5faa4d649c3df:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/"$source" | (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
done
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-trace/control.py
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-trace/Audit.lean")
```
