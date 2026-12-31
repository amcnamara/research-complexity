# Independent check of strict links, prescribed lists and row incidence

**Confirmed under the assigned hypotheses.** The review covers the following statements of [po-sum-links](https://github.com/amcnamara/research-complexity/blob/a26e48e62af5f5ad6736d319aa60dae345e6cdfc/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/result.md) at `a26e48e62af5f5ad6736d319aa60dae345e6cdfc`. The review record fixes the source files, the first adverse tests and the exposure declaration.

| Claim | Decision and rate |
| --- | --- |
| [Stabilization](https://github.com/amcnamara/research-complexity/blob/a26e48e62af5f5ad6736d319aa60dae345e6cdfc/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/stability.md) | Confirmed. The original graph can stay. A coarse bound for the extra physical gates is $`O(s^5)`$. All high chambers are included. |
| [Prescribed lists](https://github.com/amcnamara/research-complexity/blob/a26e48e62af5f5ad6736d319aa60dae345e6cdfc/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/lists.md) | Confirmed with unrestricted redesign. The size is $`O(s^5+h)`$. Every other comparison has a constant word set on the selected chambers. |
| [Incidence](https://github.com/amcnamara/research-complexity/blob/a26e48e62af5f5ad6736d319aa60dae345e6cdfc/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/count.md) | Confirmed including the floor and truncation. A subexponential row charge on the middle layer forces at least $`2^{k-o(k)}`$ distinct column sets. |
| Single comparison | Confirmed for each assignment and each simultaneous selection if $`g=2^{o(k)}`$. Some label has at least $`2^{k-o(k)}`$ sets. The label may depend on both choices. Stability is unnecessary. |

I previously reviewed the transfer, walls, flags and accuracy tickets. The accuracy material included high chambers, comparison cones, shared loads and related rectangle counts. I had that context at freeze. The pin was recorded before examining this proof. My tests tried to force incompatible supports at a tie, to preserve hidden coefficients through a singular image, and to reuse a dense family on many row complements. The geometric arguments below are independent checks of the published reasoning. The finite count also has a separate averaging derivation.

## Scope and starting identities

Fix $`k\ge2`$, $`N=1+k+\binom{k}{2}`$, and let $`J(x)`$ index the singles and pairs contained in word $x$. Write $`H_xw=\alpha-\sum_{\ell\in J(x)}y_\ell`$ and $`X=\{w:H_xw\ge0\text{ for all }x\}`$. Prices are exact. The shared DAG starts at the raw coordinates and zero. Count each physical binary sum and maximum once, including unused gates, repeated inputs and any extra copies. Depth and fan-out are unrestricted. There is no output requirement. The common normal fan uses every maximum. A high chamber is a closed full cone whose interior meets the interior of $X$. A strict link uses a shared facet of two high chambers with the specified gap positive on its relative interior. Only the positive coefficient sets must agree there. Coefficients for identically zero gaps are zero. Lists and coefficients have no representation charge. There is no randomness or error in these assertions.

Here is my check of the starting implication from generic simple wall coverage.

1. The support functions of the given polytopes are the wire values by the sum and hull rules. On the interior of a full chamber each maximum exposes one vertex. Every sum wire also has a singleton exposed face, by induction from its two inputs. Thus no difference within any exposed wire face violates the genericity requirement there.
2. If the chamber extends outside $X$, a segment in its interior from a strictly feasible point to a point violating at least one inequality strictly can be chosen to hit a single wall first. Distinct wall forms are nonproportional, so one may avoid their pairwise intersections. At this generic simple wall every maximum still exposes a point, contradicting coverage. Conversely if every high chamber is contained in $X$, a simple wall price with only singleton maximum faces would lie in an open chamber crossing that wall. This proves coverage in the reverse direction as well. Full high chambers cover $X$ by approximation from its interior, which contains the unit apex.
3. Choose winners in an interior point of an old chamber $P$. Each wire then has a reference slope. The $g$ weak winner-minus-other inequalities suffice for all those slopes to remain exposed by induction. Conversely on the closed common normal cone, each reference maximum slope remains exposed, and the reference input slopes still realize both inputs. The inequalities follow, even with coincident arms. Thus the linear rows on $P$ are precisely the old absolute gaps $`r_i`$. The homogeneous Farkas lemma now expresses each $`H_x`$ as a nonnegative combination of these rows on $P$. Remove identically zero terms.

The empty, single and pair words give a triangular basis of the dual. Hence $X$ is pointed and $`N\le g\le s`$, using one full high chamber for the span bound. These facts justify the dimension and size premises used below.

## Stabilization under the most unfavorable old choices

For old high chambers $P,Q$ and $`w\in P\cap Q`$, put

```math
 D=2^{s+1},\qquad C=N!D^N,\qquad K=1+gC+2ND,\qquad M=2g(K+1)^g .
```

Every reference slope grows by at most a doubling per gate, so the integral comparison rows have entries of magnitude at most $D$. The pointed intersection is generated by finitely many extreme rays. One can slice by $`\sum_x H_x=1`$, since the sum is strictly positive on nonzero feasible vectors and has positive minimum on feasible unit vectors. At a ray, active rows have rank $`N-1`$. Lower rank would permit a two-sided perturbation transverse to it, even if the intersection has empty ambient interior. Signed minors give an integral representative with entries bounded by $`(N-1)!D^{N-1}`$. Thus each gap on each representative is zero or between one and $C$. Both chamber descriptions give the same actual gaps on the intersection.

Suppose $`\min_{i\in S}r_i(w)\gt K\max_{j\notin S}r_j(w)`$ for a nonempty group $S$, with empty maximum zero. Fix a word and arbitrary old identities on both chambers. Suppose an index $`i\in S`$ is paid on $P$ while no member of $S$ is paid on $Q$. On each representative with $`r_i\gt0`$ the identity on $P$ forces positive slack. The identity on $Q$ then forces some outside gap to be at least one. Consequently on every representative, including those with $`r_i=0`$,

```math
 r_i\le C\sum_{j\notin S}r_j .
```

Linearity extends the inequality to $w$, contradicting separation since $`K\gt gC`$. Interchange the chambers for the reverse implication. This direct test also works when $P=Q$. It certifies whether **some** coefficient in the group is positive. Individual old supports can disagree.

For the published split, sort the old gaps as $`0=y_0\le y_1\le\cdots\le y_g`$ with a fixed comparison sequence. On a full refined chamber $U$ write

```math
\begin{aligned}
 b_j&=(y_j-Ky_{j-1})_+,& c_{ji}&=\min\{b_j,(r_i-Ky_{j-1})_+\},\\[0pt]
 p_i&=2g r_i-\sum_jc_{ji},&
 F_{ji}&=\min\{p_i,M b_j\},\qquad G_{ji}=M b_j-F_{ji}.
\end{aligned}
```

All branch differences have fixed weak signs throughout $U$. A nonnegative linear gap that vanishes at an interior point vanishes throughout, as checked in [Links.lean](Links.lean). If $`b_j`$ is positive in the interior, the upper labels $`S_j`$ at or above $`y_j`$ are separated from all lower labels throughout the interior. Continuity and connectedness fix membership despite internal ties. Otherwise use the empty group. Thus $`c_{ji}=\mathbf{1}_{i\in S_j}b_j`$ by continuity on the closure. In particular $`g r_i\le p_i\le2g r_i`$.

At an interior point with $`r_i=y_t\gt0`$, set $`q=\max_{j\le t} b_j`$. The recurrence $`y_j\le K y_{j-1}+q`$ implies $`r_i\le(K+1)^t q`$. A maximizing index $`a(i)`$ has $`i\in S_{a(i)}`$ and $`p_i\le M b_{a(i)}`$ there. The minimum comparison propagates this inequality across $U$, including an interior equality. Zero rows have no old weight and may take any index.

For old coefficients $`\lambda_i`$ on the old parent of $U$, take $`\gamma_j=\sum_{i\in S_j}\lambda_i/(gM)`$. The paired weights for the dedicated gaps $`F_{ji},G_{ji}`$, multiplied by $2g$, are $`\gamma_j+\mathbf{1}_{j=a(i)}\lambda_i`$ and $`\gamma_j`$ respectively, dropping identical zeros. The common parts pay $`\sum_j b_j\sum_{i\in S_j}\lambda_i`$. The extras pay $`\sum_i\lambda_i p_i`$. Their sum is $`2gH_xw`$. A positive extra already implies $`\gamma_j\gt0`$. A strict link for either gap implies $`b_j(w)\gt0`$ at the link, hence the same separated group on both sides. The dominance argument fixes its support even through a chain of links. At a gap zero on the facet no equality is required. All other coefficients, including those of old, bypassed and sorting maxima, can be zero.

**Physical rate.** The signed difference of two slots uses only original operations. For $`u=P_1-P_2`$ and $`v=Q_1-Q_2`$, the maximum is $`\max(P_1+Q_2,Q_1+P_2)-(P_2+Q_2)`$ with physical gap $`|u-v|`$. Negation swaps slots. Old gaps use twice the maximum minus the two inputs. The final dedicated maxima compare the slots of nonnegative values. Insertion sorting, all pairs of indices, and binary scaling cost $`O(g^2(1+\log K+\log M))`$ extra gates, counting the sums too. The inequalities $`N\le g\le s`$ give $`\log K=O(s^2)`$ and $`\log M=O(s^3)`$. This gives the conservative polynomial rate in the table. No coefficient or chamber enumeration enters the graph. Retention preserves coverage.

## Lists and zero gaps on an entire chamber

The [coordinate convention and pullback](https://github.com/amcnamara/research-complexity/blob/a26e48e62af5f5ad6736d319aa60dae345e6cdfc/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/components.md#two-facts-about-full-chambers) matter here. Put $`q_\ell=1`$ on singles and $`q_\ell=-2`$ on pairs. Check the published map with

```math
\begin{aligned}
 E&=\sum_\ell\min\{|y_\ell|,|y_\ell-q_\ell\alpha|\},&
 \beta&=(\alpha-4E)_+,\\[0pt]
 t_\ell&=4y_\ell/q_\ell-2\alpha,&
 c_\ell&=\min\{\alpha_+,(t_\ell)_+\},\\[0pt]
 d_\ell&=q_\ell c_\ell-y_\ell,&
 L&=\sum_\ell(-d_\ell)_+,\\[0pt]
 \eta&=\min\{2\beta,(\alpha-L)_+\},&
 \xi_\ell&=\min\{\eta,(d_\ell-L)_+\},\\[0pt]
 \Phi(w)&=(\alpha-\eta,(y_\ell-q_\ell\min\{c_\ell,\eta\}+\xi_\ell)_\ell).
\end{aligned}
```

The multiplier $`4/q_\ell`$ is an integer. The clip agrees with the difference of positive parts in the source, including when $`\alpha\le0`$. Use the actual branches of the published expression for the fan. If $`\beta=0`$, the map is the identity and the dedicated gaps vanish. If $`\beta\gt0`$, each coordinate is within $`\alpha/4`$ of a unique endpoint. The thresholds force $`q_\ell c_\ell=\alpha z_\ell`$ for the corresponding code $`z=(1,(z_\ell)_\ell)`$ with $`z_\ell\in\{0,q_\ell\}`$. Then $`E=\sum_\ell|d_\ell|`$, $`L\le E\lt\alpha/4`$, and $`0\lt\eta\le\alpha-L`$. The code is locally constant. It need not correspond to a subset.

For $`w\in X`$, $`m=H_xz`$ is a nonnegative integer because $`|H_xw-\alpha m|\le E`$. Direct substitution gives

```math
 H_x\Phi(w)=(\alpha-\eta)m+\sum_{\ell\in J(x)}(d_\ell-\xi_\ell)
            = H_xw-\eta m-\sum_{\ell\in J(x)}\xi_\ell .
```

Negative terms remain unchanged and cost at most $L$ in total. For $`m\ge1`$ the first term covers that cost. For $`m=0`$ and no removal within $`J(x)`$, the slack is unchanged. Otherwise some positive removal leaves a term at least $L$. This proves $`\Phi(X)\subseteq X`$ also at the transition between the two limits on $`\eta`$.

Copy the stabilized graph on the slots of $`\Phi`$. Each copied maximum has old gap at the image. On a new high chamber $U$, take an interior point in the interior of $X$ and any old high chamber $P$ containing its image. Orient all copied comparisons toward the winners on $P$. These differences are linear on $U$, have fixed weak signs and are nonnegative at the point. They are therefore nonnegative on all of $U$, even when the whole image is on old ties. Induction on the wires gives $`\Phi(U)\subseteq P`$. This argument needs no rank assumption.

Use those old coefficients for the image term. Include separate maxima with gaps $`\xi_\ell`$ and $`i\eta`$ for $`1\le i\le h`$. The former receive unit weight for $`\ell\in J(x)`$. On an active chamber the code is constant on its interior. At $`z=w_A`$ the sets $`B_i(z)=B_{Ai}`$ have union exactly the words with $`m\gt0`$, by the evaluation below. For any other active code in $X$, give that union to the first label and leave all others empty. For $`m\gt0`$ give each supplying label the weight

```math
 \frac{m}{\sum_{p:\,x\in B_p(z)}p}.
```

The denominator is positive and the total payment is $`m\eta`$, including overlaps. All unspecified or identically zero terms receive zero. On inactive chambers the inherited terms suffice. The resulting linear identity on an open part of $U$ extends to $U$, so $`U\subseteq X`$ and the redesigned graph covers.

For a strict inherited link the two old parents contain the common image price and the old gap is positive there. In a small ball around that image the gap stays positive and only incident full chambers occur. Join nearby generic interior points of those two parents in the ball within the interior of $X$. A generic segment avoids faces of codimension at least two. It crosses only high facets with positive gap, so old stability propagates to both parents. A strict $`i\eta`$ link stays in one active code. The coordinate sets on strict links are fixed by $`J(x)`$.

**Simultaneous choice.** Approach each $`z=w_A`$ in the open region $`\alpha\gt0`$, $`y_\ell=\alpha z_\ell-d_\ell`$, $`d_\ell\gt0`$, $`8\sum_\ell d_\ell\lt\alpha`$. This lies in the strict interior of $X$ by the slack formula, including the empty word. Here $`\eta=\alpha`$, $`\xi_\ell=d_\ell`$ and $`\Phi=0`$. By finiteness some full chamber contains interior points of this region tending to the price. Vanishing on its open portion forces every inherited gap to vanish identically. All coordinate gaps are positive in its interior, even though zero at the limiting price. They give one fixed word set per coordinate. The prescribed gaps are positive there as well. Two codes cannot select the same chamber because $`\beta`$ is positive throughout its interior and the code is locally constant. Thus all choices coexist with the single global assignment.

**Cost.** The map and coordinate labels take $`O(N)`$ gates. There is one shared copy of the stabilized graph with constant overhead per old gate. Successive additions of the pair for $`\eta`$ cost $`O(h)`$ in total, including the dedicated comparisons. There is no product of $h$ with graph size. Arbitrary prescriptions enter the free witnesses only. Retaining the original graph in this second assertion is unnecessary.

## Row incidence by averaging marked sets

Let $`C=[k]\setminus A`$ have size $n$. Assume only these rows meet at most $`2^b`$ rectangles each, with $`b\ge0`$, $`1\le r`$ and $`2r\le n\le k`$ integral. Restrict columns to size $r$ and merge equal restrictions. Among those selected on this row, some family $B$ contains at least $`2^{-b}\binom nr`$ subsets of $C$, since they cover all such subsets. Every $`F\in B`$ satisfies $`|F\setminus C|\ne1`$. For $`S\subseteq C`$ define

```math
 D_B(S)=S\cup\{v:\exists F\in B,\ v\in F,\ F\setminus\{v\}\subseteq S\}.
```

Singleton exclusion gives $`D_B(S)\subseteq C`$ even if many members lie partly outside $C$. Also $`D_B`$ is increasing.

For this fixed family choose a uniformly marked member $`F\in B`$ inside $C$, then a uniform $r$-subset $U$ of $`C\setminus F`$. Put $`T=F\cup U`$. The probability of a given $T$ is proportional to $`e(T)`$, its number of internal members. Let $`t(T)`$ count points of $T$ in no such member. Removing one available point at a time from a ground set of size at most $2r$ at least halves the number of possible $r$-sets, down to zero. Hence $`2^{t(T)}e(T)\le\binom{2r}{r}`$. Count supersets of each internal member to obtain

```math
 \sum_{T\in\binom C{2r}}e(T)\ge
 2^{-b}\binom nr\binom{n-r}r
 =2^{-b}\binom n{2r}\binom{2r}r .
```

Under the marked distribution this gives $`\mathbb E[2^{t(T)}]\le2^b`$, so $`\mathbb E[t(T)]\le b`$ by convexity. This weighting avoids any uniformity assumption on the family.

Delete a uniform point $`v\in U`$ and put $`S=T\setminus\{v\}`$. Given $F,U$, the chance that $v$ is isolated in $T$ is $`t(T)/r`$ because no point of $F$ is isolated. Given $F,S$, each $`v\in C\setminus S`$ has the same probability, since each choice completes one equally likely triple. Isolation is equivalent to $`v\notin D_B(S)`$. Thus

```math
 \mathbb E[|C\setminus D_B(S)|]=(n-2r+1)\mathbb E[t(T)]/r
 \le b(n-2r+1)/r .
```

Some $S$ misses at most the floor of this last quantity. Adjoin the missed points to $S$ to get $R$. By monotonicity and exclusion $`D_B(R)=C`$. A fixed pair $`(B,R)`$ can therefore account for just one complement. Counting all pairs with $M$ distinct restricted families gives

```math
 d=2r-1+\left\lfloor b(n-2r+1)/r\right\rfloor,\qquad
 M\sum_{j=0}^{\min(k,d)}\binom kj\ge\binom kn .
```

For $`b=0`$ the expected miss is zero. When $`r=1`$ the marked set has one point. With $`n=2r`$ the final conditional choice has one possible value. None of these cases loses a factor. If $`d\gt k`$, the extra binomial coefficients vanish. Repeated restrictions, overlaps and unrestricted column incidence require no modification.

**Rate on the middle layer.** Set $`n=\lfloor k/2\rfloor`$ and round the base-two logarithm of the maximum layer charge up to $`b=o(k)`$. Let $`r=\lfloor\sqrt{n(b+1)}\rfloor`$. Eventually $`1\le2r\le n`$, and $`d=O(\sqrt{n(b+1)})=o(k)`$ since $r$ is at least half the square root. For $`1\le d\le k`$, multiplying the binomial prefix by $`(d/k)^d`$ bounds it by $`(1+d/k)^k\le e^d`$. Hence its logarithm is $`O(d\log(ek/d))=o(k)`$. The middle coefficient is at least $`2^k/(k+1)`$. This proves the exponent for the restrictions and therefore for the original sets.

**Graph consequence.** Fix all coefficients and one simultaneous chamber selection first. At $`w_A`$ the slack for $`t=|A\cap x|`$ is $`1-t+2\binom t2=(1-t)^2`$. For each label and each full coefficient support use just the rows selecting this support with strictly positive gap at their price. Cross those rows with that support. Evaluation covers disjoint pairs and excludes every singleton intersection by nonnegativity. Each row uses at most $g$ rectangles. Ignoring zero price gaps here leaves their sets in the cost. For $`Q_i`$ distinct full sets at label $i$, including empty ones when present, $`M\le\sum_i Q_i\le g\max_i Q_i`$. Taking $`b=\lceil\log_2 g\rceil=o(k)`$ proves the single-label statement. The maximizing index is chosen after the witnesses and chambers. This reasoning also permits the same chamber at several prices.

## Verification and deviations

From the repository root run

```sh
python3 -B programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-links/replay.py
```

The pin covers the whole linked directory and result. All 24 file hashes matched Git objects read by `git show`. [replay.py](replay.py) stages only the relevant parent modules in temporary storage from that revision. The separate `--incidence-only` option checks the imported counting result and the new implication. The run used Lean 4.19.0 with `--trust=0` and warnings as errors, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The 29 parent and six additional `#print axioms` reports used at most `propext`, `Classical.choice` and `Quot.sound`.

* The pinned `Separation`, `Weights`, `LocalMask`, `Propagation`, `Residual` and `Lists` files checked the indicated scalar, finite sum, support and propagation steps. [Links.lean](Links.lean) independently checks the domination contradiction given bounded ray data, and extends interior ties and simultaneous weak orientations over a set with that interior point.
* The pinned [Counts.lean](https://github.com/amcnamara/research-complexity/blob/a26e48e62af5f5ad6736d319aa60dae345e6cdfc/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/Counts.lean) proves the finite uniform-family inequality by integer double counting. [Incidence.lean](Incidence.lean) imports its exact bytes as `PinnedCounts`, verifies the price polynomial, merges duplicate restrictions, truncates the prefix and derives the one-label inequality from the simultaneous evaluated nonnegative identities. It needs no link hypothesis. The averaging proof above is a separate written check.
* The scoped parent replays passed. `paths.py` gave 1,200 ambient identities over 300 intervals and 9,358 strict comparisons. Its direct fixture bound uses $`D=32`$ and $`K=1+gC`$, still strictly above $gC$. The extra $2ND$ margin in the general proof is unnecessary for support transfer. `lists.py` checked 539,648 active scalar identities, including 41,196 exact zeros, and 128 selected identities. `counts.py` passed 32,767 nonempty pair families on six internal points, six triple families on ten points and the example with $`k=65536`$ and lower exponent $48707$.
* [controls.py](controls.py) fixes a two-bit tie with duplicate, bypassed and identical-arm comparisons. The two old assignments disagree 72 times on strict labels. All 610 sampled positive split channels agreed across the tie. The list tests cover 6,000 coordinate perturbations, four independent price vectors per open approach, the unique one-label table, all $`3^{10}=59049`$ simultaneous two-label tables and an alternating five-label case with an unused label. They check the scalar splits for every local supplier mask with positive mass. On six points the test varies the row complement for each nonempty family of singles or pairs. There were 659 and 40,795 eligible family-row pairs respectively, including 945 with outside members and 18,353 with a nonintegral miss bound for pairs.
* The full fan geometry, Farkas step, ray normalization, graph implementation, rates and asymptotic estimates are written proofs. The finite controls sample scalar consequences and do not enumerate a complete graph fan. The pin is wider than the assigned propositions. This verdict does not cover separate fixed-graph examples, alternative restrictions, other results in the directory or later revisions.

## Attribution and first missing implication

The earlier published [load identities](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/moves.md#exact-load-accounting) and [subset observations](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/levels.md#which-observation-is-being-charged) supply the setting. The signed arithmetic has a precedent in [Zhang, Naitzat and Lim, Proposition 5.1](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6). That proposition gives tropical rational propagation. The physical gap and support accounting are additional checks here. [Kaibel and Weltge, proof of Theorem 1 and remark on page 3](https://arxiv.org/pdf/1307.3543v6#page=3) give the unrestricted rectangle lower bound $`(3/2)^k`$. [Pinto, introduction](https://arxiv.org/pdf/1307.6363#page=1) charges biclique incidence at vertices on both sides. The present finite claim charges one row layer only and counts distinct restricted columns.

The comparison used published program evidence, semantic search and the shared academic index, including preprint and DOI citation and reference lookups for these three works. Coverage included arXiv through 2026-12-29, the 2026-11-10 S2AG CS slice with citing years from 2020, July 2026 Crossref and selected OpenAlex records through 2026-12-30. Some outgoing lists were empty, edition links incomplete and the proceedings lookup had only the preprint DOI. These comparisons do not settle priority.

**First missing implication.** To turn the incidence rate into a physical cost obstruction one still needs an upper bound on attainable distinct supports from the charged size, compatible with one simultaneous selection and the same predecessors covering entire walls. For example a subexponential bound at every label for one such selection would conflict with the proved rate when $`g=2^{o(k)}`$. Stability by itself leaves the list choices free under redesign. Existence of a small covering graph is not assumed as a fact. There is no exclusion, output or class conclusion in this review.
