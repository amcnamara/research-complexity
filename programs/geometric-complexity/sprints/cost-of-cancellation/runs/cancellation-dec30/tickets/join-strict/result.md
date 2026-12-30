# One comparison between two independently priced modes

**QUERY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate.** For ordinary matching let $X$ be the polytope of a square, with the empty matching allowed. The join of two products $`X^k,X^\ell`$ has dimension $`4(k+\ell)+1`$. Exactly **$`5(k+\ell)+1`$ physical binary maxima** are necessary and sufficient. That many comparisons must also be strict on some single input of any graph, even if the designer chooses a common addition. The two surpluses add. The general ordinary join question remains open here.

## Costs and the source of the bound

For nonempty polytopes $P,B$ and all independent real prices the graph owes just

```math
                   \max\{h_P(u),t+h_B(v)\}=h_{J(P,B)}(u,v,t).
```

Use one fixed deterministic acyclic graph of free signed real affine gates and binary maxima. Inputs are fully available. Allow arbitrary depth, biases, sharing, cancellation and redesign, with no free nonlinear processing. Count each physical maximum once in $G$ and each unequal comparison on one input once in the worst strict count $S$. Both denote separate minima. For $`G^+,S^+`$ minimize also over all polytopes $Q$ added to the target, chosen once before prices and possibly coupling the blocks and offset. The exact values of the minima persist under finite uniform absolute error over the entire real space by the homogeneous limit. This gives no finite price radius.

Let $T(B)$ be the minimum worst strict count on the surface $`t=-h_B(v)`$ in a homogeneous graph computing $`\max(0,t+h_B(v))+h_Q(v,t)`$ **everywhere**, minimizing over the addition too. The graph must represent the actual kink between the modes. For any $C$ among $`S,G,S^+,G^+`$ the main inequalities are

```math
\begin{aligned}
 C(J(P,B))&\ge C(P)+1+T(B),\\[0pt]
 T(B_1\times B_2)&\ge T(B_1)+T(B_2),\\[0pt]
 \max\{\dim B,\lceil\log_2\lvert\mathrm{vert}(B)\rvert\rceil\}
   &\le T(B)\le S(B).
\end{aligned}
```

They apply with the modes exchanged. Set the first prices to zero and make the charge on a mode tie. The full exposed face still contains the first mode and a competitor. Directional evaluation freezes strict comparisons and leaves the other original indices to pay for an offset and the first mode. A small perturbation realizes all strict charges together. Physical residual budgets count remaining slots even if those slots are never all strict together. Every support restriction uses the entire exposed face, with no access to a chosen optimizer.

**Two sharp equality cases.** If $b$ is the dimension, or $B$ has exactly $`2^b`$ vertices, then $T(B)=b$ forces $G(B)=b$ **without** addition. In particular if $`S(B)\le b+1`$ for either such $b$, then $T(B)=S(B)$. Also $T(B)=S(B)$ whenever the ordinary strict minimum meets the rounded vertex bound. Take products of any of these factors in one mode. Against every opposite $P$ this proves

```math
 S(J(P,B))=S(P)+S(B)+1,\qquad
 G(J(P,B))\ge G(P)+S(B)+1.
```

If $G(B)=S(B)$ then the latter is equality too. On two square products all four optima agree by direct evaluation. At zero there are $`7^k+7^\ell`$ tied labels. Identifying the price tuples when $`k=\ell`$ lowers the cost to $5k+1$. The same argument gives arbitrarily large surpluses in the two-price matching stars below.

## Proofs and adverse cases

| Evidence | Scope |
|---|---|
| [Cycle and square proof (1)–(4)](rays.md) | An injective comparison vector forces two simultaneous strict tests on one offset tie. With $m$ edges and $p$ disjoint long cycles across the two matching graphs the lower bound is $m+p+1$. The square upper graph has maximum depth three counting maxima. |
| [Boundary rigidity (5)–(7)](boundary.md) | At the dimension bound, triangular coordinates constrain the signs of the losing cone. The surviving vertical walls above the surface force a consistent normalization. This also covers a quadrilateral with no parallel edges where the ray test fails. |
| [Tie budget, products and face counts (8)–(10)](packing.md) | A one-sided comparison at first supporting contact gives a vertex bound with no loss. The weighted bound for other faces retains their full preimages. Parabolic stars attain the rounded vertex bound. |
| [Opposite offset tests (11)–(12)](offset.md) | A sufficient condition on directional tests gives the requested lower bounds for arbitrary factors. In an exact graph on two parabolic stars the same $k$ tests can genuinely switch inputs on the winning branch, with only six tests strict at both offset rays. The graph costs $3k+8$, above the optimum $2k+1$. Thus the small-defect premise fails even on useful tests. |
| [Two-level transfer (13)](transfer.md) | The common exposure is a genuine join. For the reserve exposure quotient by directions along the retained face $E$. A mode tie in the quotient still retains all of $E$ upstairs. Conditional on the stated face families this preserves the $`D\log D`$ scale on correlation, with the opposite optimum still to pay. No reversal count is used. |
| [Failure of positive equality (14)](addition.md) | Rational polygons at fixed edge directions have individually cheap additions. Each base vertex reappears as an offset comparison plane under **every** new addition. The direct physical lower bound uses only test coefficients. |
| [Independent rescaling argument (15)–(16)](amplify.md) | An earlier product proof of a growing strict gap. Before the first raw offset test saturation separates the two blocks. |
| [Positive lifts (17)](lift.md) | An independent parameter bound recovers the vertices from edge directions of the positive term alone. It allows arbitrary affine projections, free equations and unbounded fibers. |
| [Saturated histories (18)–(19)](saturation.md) | Equality at a power of two forces ordinary physical equality by comparing histories differing in one sign. The proof covers a final split and a one-sided contact separately. Moving the last point of a parabolic star gives exact cost $k+1$ at $`2^k`$ vertices. |

**Common additions change the upper bound.** For each $`k\ge6`$ take the joint existence choice of rational $m$-gon $Y$ from (14) and (17), with $`m=2^k`$. For $`C=S^+,G^+`$ the strongest strict result is

```math
 C(Y^r)=rk,\qquad
 C(J(P,Y^r))\ge C(P)+1+rk+r.
```

The gap grows even for a fixed polygon and a segment as $P$. For a single pyramid over $Y$, physical positive cost $g$ satisfies $`3g+\binom g2\ge m-2`$. The positive lift budget grows from at most $2k$ to at least $`2\sqrt{m+1}-4`$. The coordinates have $`O(m^{3/2})`$ bits. These are existential matching price images with $m-1$ explicit edges per star. They do not give cheap *pairs* of lifts for the base. Joining separately enlarged supports can move the switching price. These examples refute additive **upper** bounds after minimization, leaving the general positive lower bounds open.

## Inputs and attribution

* The starting revision is `bd35f2206199c96d4af925470c20409b7a681876`. [Full reading](../full-reading/strict.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` already supplies strict additivity for independent sums, directional freezing and [square costs](../full-reading/matching.md). The difference here is forcing work on an offset tie where **both** branches remain available. Compare the [cube join](../merged-fan/join.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a`, [shared parabolic chain](../path-overlap/chain.md) at `31334b76b48a81bc975402d7b1da71891239b2e1` and [line saturation](../identified-inputs/saturation.md) at `0059f1a93ca12626918f6bd6e4d718405bc6d2db`. The last already forces every earlier interval to split at optimal physical size. Here the physical budget is unrestricted and strict work is bounded only on the offset tie. [The transfer note](transfer.md) pins both motivating exposures and the numerical premises. No independent verdict on those inputs is assumed.
* [Tiwary, Introduction to Extended Formulations, PDF pp. 34–37](https://kam.mff.cuni.cz/~tancer/Rynartice/hans_raj_tiwary.pdf#page=34) gives ordinary extension complexity additivity for the free join of positive-dimensional polytopes via block diagonal slack. Compare [Grande, dissertation, p. 101](https://d-nb.info/1080171061/34#page=121). That argument does not partition signed comparisons. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) gives a virtual size upper bound from maxout size. Its conversion supplies no converse or strict-work join rule.
* [Yao and Rivest, Theorem 1](https://people.csail.mit.edu/rivest/pubs/YR80.pdf#page=2) ([journal](https://doi.org/10.1137/0209028)) counts faces under a budget on comparisons for polyhedral membership. The binomial counting mechanism is prior. Here a tie is free for the strict count, and the bound must retain the subsequent cost in the original graph. The [parabolic reflection](https://arxiv.org/pdf/1401.8138v2#page=3) of Bogomolov et al., v2, Lemma 1 ([journal](https://doi.org/10.1007/s00454-015-9682-1)) is prior for the star and its lift.
* [Fiorini, Rothvoß and Tiwary, v2, Theorem 3](https://arxiv.org/pdf/1107.0371v2#page=5) ([journal](https://doi.org/10.1007/s00454-012-9421-9)) supplies the generic polygon parameter precedent. [Black, Hertrich, Kober and Loho, v1, Section 4.2](https://arxiv.org/pdf/2610.15909v1#page=14) use both virtual terms in the proof of the lower bound in Theorem 1.3. The positive-only recovery, fixed directions and rational avoidance are the distinctions in (14) and (17).

I compared the [sprint prior work](../../../../PRIOR-ART.md), the [marked-cover](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) and [cancellation](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) closeouts at the starting revision. As in [the earlier search](../full-reading/prior.md), free processing after reading all prices loses the gate cost. On 30 December 2026 I used lexical and semantic retrieval in the program and cumulative indexes, checked the linked primary statements and sampled references and citing records by preprint and available publication identifiers. Coverage includes arXiv release 316 with changes through 29 December, S2AG CS v2 from 10 November with citing years from 2020 and abstracts from 2018, and July Crossref–arXiv links. The slides are undated. Older citation coverage is incomplete, and the local incoming search for arXiv 2610.15909 was empty. The citation request for `doi:10.17169/refubium-17593` was pending at the last check. Priority remains open.

## Replay and review boundary

From the repository root with Lean 4.19.0 and adjacent Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict
python3 -B "$d/verify.py"
```

[Replay](verify.py) checks the bytes of the imported [Strict.lean](../full-reading/Strict.lean) at the full-reading revision above and compiles it in a temporary directory. Lean uses trust zero and warnings as errors.

* [Join.lean](Join.lean) verifies the ordinary homogeneous pyramid, join and product strict transfers under the stated functional and tie premises and the rescaling implication in (15). [Packing.lean](Packing.lean) verifies the three abstract counting inductions. [Histories.lean](Histories.lean) verifies substitution at a single flip, opposition of contact signs, connected propagation given overlapping sign sets and equality of neighboring ratios. Printed declarations use only `propext`, `Classical.choice` and `Quot.sound`, with `Classical.choice` absent from the three packing declarations. Constructing the trees, the polytope and additional-summand arguments, the full saturation proofs, physical accounting, rational avoidance and lift claims remain hand proofs.
* [Exact tests](checks.py) check 22,330 cycle incidence pairs, 20,169 square probes including 6,723 mode ties, 220 full strict counts in the direct graph and a largest simultaneous label set of 392. The square tests include an addition mixing the modes and offset. There are 5,184 ordinary and 2,432 perturbed star probes, 18,750 switched probes and directional tests through $k=40$. The sign overlap test accepts 788 families through three prefix bits and excludes 5,866 with opposite contacts. The four-vertex example in the code has nonparallel edges but fails the ray criterion. The earlier parallel-facet obstruction and a three-maximum upper bound put it in (6).
* [Polygon tests](polygons.py) check 4,749 pyramid probes, including 2,134 tied target faces, reflection endpoints and parallel added edges through $m=256$. Physical and lift thresholds were checked for $`6\le k\le64`$. These finite tests do not show any sampled polygon avoids the exceptional algebraic sets.

**First gap and next decision.** For the ordinary problem define $`T_0`$ by permitting only the zero addition in the tie test. Then $`T\le T_0\le S`$ and the proof of (8) for ordinary costs uses only $`T_0`$. Test $`T_0(B)=S(B)`$ first on polygons with fixed normal fan and strict cost above the equality cases. A counterexample there would defeat this sufficient condition. To beat the join inequalities a redesigned graph would still have to satisfy both offset restrictions in (11) and the full mixed face restrictions together. There is no transfer here to unrestricted processing, general simulation, a correlation lower bound beyond $`D\log D`$, or a resolution of the program obligation. Independent review is pending.
