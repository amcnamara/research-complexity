# A full weight interval limits what arbitrary padding can force

**Decision.** Even allowing the exterior to depend on every input, the padding below cannot turn the restricted hardness in [Kardeş, Theorem 6.1](https://arxiv.org/pdf/2612.00464v1#page=12) into hardness at $F(N)-1$ while ordinary circuits stay small. The same conclusion holds for every monotone core of at least two bits. The restriction here is that the core computes the answer throughout a specified interval of total weights. An arbitrary embedding as a restriction is a weaker hypothesis.

Use the exact [circuit model](padding.md). Set $`N=2^p-1`$ and $`M=2^{p-1}`$ with $p\ge1$. Take $m$ data bits $x$, $N-m$ control bits $z$, and $`0\le a\le N-m`$. Require

```math
G(x,z)=f(x)\quad\text{if}\quad a\le |x|+|z|\le a+m.
```

Outside those layers $G$ is arbitrary. Define $H$ by keeping this exterior and replacing $f(x)$ in the interval by $`[a+|x|\text{ is even}]`$. Both $H$ and $f$ have ordinary circuits of size at most the ordinary size of $G$ plus $`O((N+1)^2)`$, by a weight test and restriction to any fixed $`|z|=a`$ respectively.

## A comparison that charges circuit size

For a table $g$ define $`V_a(g)`$ by retaining just the points $x$ where $`g(x)=[a+|x|\text{ is even}]`$. Use directed cube covers between retained vertices. Let $`T_a(g)`$ be the minimum ordinary circuit size of a Boolean label on the input cube that is nondecreasing on these edges, one at the bottom if retained, and zero at the top if retained. Values elsewhere are free. Put $`T_a(g)=\infty`$ if impossible. This occurs exactly when the retained graph contains a bottom-to-top path, since otherwise reachability from the bottom provides a label.

**Slab lemma.** The following quantities are infinite together, and otherwise differ by at most $`O((N+1)^2)`$.

```math
T_0(G),\qquad \min\{T_a(f),T_0(H)\}.
```

Consequently the minimum size for $G$ with at most $p-1$ NOTs is polynomial in $N$ exactly when ordinary size for $G$ and this minimum of label sizes are polynomial. The smaller term can vary with length. Without size bounds, $G$ is feasible at this NOT budget exactly when the core has a label or $H$ is feasible there. No assumption about the complexity of finding a label is needed.

**Geometry.** In the interval a retained edge cannot change a control bit. Doing so changes weight parity without changing the output. An edge there must therefore keep $z$ fixed. When $`|z|\lt a`$ the part with this $z$ cannot reach weight $a+m$. When $`|z|\gt a`$ it cannot meet weight $a$. Give these two parts constant labels one and zero respectively. They respect all possible incoming and outgoing exterior constraints. This leaves exactly the copies with $`|z|=a`$, each extending from $`(0^m,z)`$ to $`(1^m,z)`$. For $G$ their retained graph is $`V_a(f)`$. For $H$ it is the entire data cube.

**Upper bound.** A core label works in every such copy simultaneously. Label the whole exterior below the interval one and above it zero. Alternatively, a label for $H$ works unchanged on the exterior and on the copies with $`|z|=a`$, because there the retained vertices for $G$ form a subset. Use the two constants from the geometry argument on all other interior points in both constructions. Weight tests and multiplexing cost $`O((N+1)^2)`$ ordinary gates with a single copy of the supplied circuit.

**Reverse bound.** Given any label $J$ for $G$, a missing bottom or top of $`V_a(f)`$ permits a constant core label. Otherwise consider all $`|z|=a`$. If one has $`J(0^m,z)=1`$ and $`J(1^m,z)=0`$, fixing that $z$ gives a core label. In the remaining case

```math
J(0^m,z)\le J(1^m,z)\qquad (|z|=a).
```

Keep the exterior labels and give each such entire copy in $H$ the constant value $`J(0^m,z)`$. Incoming constraints are unchanged and the label at the upper boundary only decreased, so outgoing constraints still hold. Both endpoints were retained in $G$. The same reasoning preserves any global endpoint condition when the interval touches a corner. Use the two constants elsewhere in the interval. Route the data wires of **one** copy of $J$ to zero inside and to their original values outside. This costs $`O((N+1)^2)`$ extra gates. Selecting a favorable $z$ in the other case is nonuniform. We have not constructed an efficient procedure that decides which case applies.

## Why this is the exact gate threshold

Here is the input from [Fathi v1, Theorem 46, p. 32](https://zenodo.org/records/25582128), restated with costs. Given a $p-1$ NOT circuit for $g$ of size $s$ on $N$ bits, use its numerical score $S=2u+g$ as in the [padding proof](padding.md), allowing leading zeros. On $`V_0(g)`$ take the label $`[S\gt |x|]`$. It is one at a retained bottom and zero at a retained top since $`0\le S\le N`$. The score on a retained vertex has parity opposite to its weight. A nondecreasing score thus propagates a high label along each retained cover. Ordinary comparison costs $`O((N+1)^2)`$ extra gates.

Conversely, given a label $J$ and an ordinary circuit for $g$, use the score

```math
S(x)=
\begin{cases}
|x|+2J(x)-1 & x\in V_0(g),\\[0pt]
|x| & x\notin V_0(g).
\end{cases}
```

The corner constraints keep it in $`[0,N]`$, its parity is $g$, and the only possible decrease would be a forbidden high-to-low edge. The cut at $k$ varies only at weights $`k-1,k`$.

For clarity, a monotone cut $D$ zero below $k-1$ and one above $k$ can be computed monotonically from its ordinary circuit. In a version with negations pushed to literals, substitute for each $`\neg x_i`$ the monotone function

```math
D|_{x_i=0}\ \lor\ [|x_{-i}|\ge k].
```

It lies between the zero and one restrictions of $D$. Every true negative literal on a yes input stays true and every false negative literal on a no input stays false. The substitution varies only at residual weight $k-1$, so the [single-layer construction](controls.md) applies. Share each substitution. This is the two-layer case of [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). With combined ordinary size $s$ for $`g,J`$, all cuts and bisection cost $`O((N+1)^2(s+(N+1)^3))`$ gates, using at most $p-1$ actual NOTs. These arguments concern one chosen label, with no requirement to compute reachability.

## Reading the residual budget

Return to the two fixed-tail constructions in [the padding law](padding.md). With $`l=f(0^m)`$, $`h=f(1^m)`$ write $C=\lceil(m+l-h)/2\rceil$. Padding with $K$ falls leaves $`M-K\ge C`$ slots.

* If $m+l-h$ is odd, rounding $`|x|+l`$ down to parity $f(x)$ gives a nondecreasing score with top value $m+l-1$, hence at most $C$ slots. Its cuts use one layer. In the even case the same construction uses $C+1$ slots. Thus slack of one slot always suffices given small ordinary circuits.
* The only remaining case has $m+l-h$ even and $M-K=C$. Put $`a_0=1-l`$. Both corners belong to $`V_{a_0}(f)`$. From any core score with $C$ slots extract the label $`[S\ge |x|+l]`$ there. It propagates because the score has parity $`|x|+l`$ on these vertices. Its bottom is high and its top is low since $2C-2+h=m+l-2$. Conversely use $`|x|+l`$ on retained high vertices, $`|x|+l-2`$ on retained low ones and $`|x|+l-1`$ elsewhere. The same cover and two-layer argument realizes the required cuts. Monotonicity and the two corner values bound the score between $l$ and $2C-2+h$. If $C=0$ the budget is impossible and the core has a retained path, either a single point or the one-bit identity.

This yields an efficient-size criterion for every fixed-tail instance at the exceptional budget. The slab lemma covers arbitrary exteriors in the total-weight model even when counting exterior falls alone would miss constraints.

## Consequences and a boundary test

* On the hard lengths in Kardeş, Theorem 6.1, the core has odd dimension and takes value one at both ends. For either phase at least one corner is absent, so the core label is constant. The same reasoning applies whenever $m+l-h$ is odd. With the entire interval present, polynomial ordinary size for $G$ already suffices at $F(N)-1$. The lower bound at $F(m)-2$ does not supply ordinary hardness.
* For an increasing core on $m\ge2$ bits a retained fall would be impossible. Among the first two data steps one phase transition demands such a fall. Give label one up to and including the lower layer of that transition and zero above it. This rules out this whole padding method for increasing cores, even if the exterior reads all the data.
* Shortening the required interval by one layer can break the conclusion. On three bits take $a=1$, $m=2$ and $`f(x)=x_1\lor x_2`$. Keep $f$ only at total weights one and two. Answer one at the bottom and zero at the top. Setting the control bit first and then the data bits gives $`1,0,1,0`$, impossible with one NOT. Restoring the last required layer makes the top one and one NOT suffices.

## Which shorter intervals suffice against every exterior?

For a fixed total-weight interval $`[a,b]`$ with $`0\le a\le b\le N`$, let $`G^*`$ return $f(x)$ there and even parity everywhere else. This exterior maximizes the required label size. Any other choice deletes vertices from its retained graph, preserving the validity of every label. For $c$ between zero and $N-m$ put $i=a-c$, $j=b-c$. When $`0\le i\le j\le m`$, let $`U_c`$ be the minimum ordinary size of a label on data bits, nondecreasing on retained covers of $`V_c(f)`$ within weights $`[i,j]`$, one on retained weight $i$ and zero on retained weight $j$. Allow infinity as before. Otherwise put $`U_c=0`$. Then

```math
\max_c U_c\ \le\ T_0(G^*)\ \le\ \sum_c U_c + O((N+1)^2).
```

Fix a control word of weight $c$. Each retained lower boundary vertex must receive one since every earlier layer is entirely retained, and likewise the upper boundary must receive zero. At a global corner this is the endpoint condition itself. Thus restricting any label proves the lower bound. Conversely select the supplied label by control weight. For $i\lt0$ use zero, and otherwise for $`j\gt m`$ use one, since the corresponding lower or upper boundary is missing. If both are missing either choice works. No internal retained edge changes controls. Label the lower exterior one and the upper exterior zero. This proves the upper bound with only one circuit per weight, regardless of the number of control words. For a core with polynomial ordinary size, polynomial bounds on these label sizes characterize efficient realization at $p-1$ NOTs for every completion with polynomial ordinary size. Necessity uses the polynomial-size completion $`G^*`$.

For example, if $f$ is increasing, **one even-weight layer followed by the next odd-weight layer** inside the interval suffices. An internal retained edge there would force a fall. Merely fixing the interval length at two layers without the orientation fails by the three-bit example above.

An arbitrary face or data-dependent changes within a layer need a separate argument. This result supplies no growing saving and no class separation.

## Verification and prior work

[Slab.lean](Slab.lean) checks the parity and boundary arithmetic and the label implications for the copies with $`|z|=a`$ in the abstract label model. For fixed exterior labels, `need` means an incoming edge requires one or the lower endpoint is the global bottom. `allow` permits a high upper endpoint when every outgoing neighbor is high and this point is not the global top. Constraints apply only at retained endpoints. The reduction to these constraints, Boolean circuit sizes and the raw-score construction are hand arguments. Run `(cd lean && lean ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain/Slab.lean)` from the repository root. Lean 4.19.0 reported no axioms for `fromCore` or `fromParity` and only `propext`, `Classical.choice` and `Quot.sound` for `noControlArrow`, `boundaries` and `extract`.

Run `python3 -B slab.py` from this directory. [The finite checks](slab.py) compared label existence to the independent chain recurrence in [padding.py](padding.py). They exercised both directions on all 1,116 choices of dimension, position, table and exterior at one and three bits, including 75,368 valid global labels with arbitrary off-graph values. They also checked 5,616 seven-bit cases with four exterior patterns and the shortened-interval failure. A separate comparison of boundary propagation to the chain recurrence covered all 2,798 choices of data dimension, core and interval at one and three bits with even parity outside. These checks do not measure minimum ordinary size.

[Source ledger at the starting revision](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/2026-12-25-circuits/documents.tsv) matches SHA-256 for both inspected texts. [Kardeş, arXiv v1](https://arxiv.org/abs/2612.00464) was posted November 30, 2026. [Fathi, Zenodo v1](https://doi.org/10.5281/zenodo.25582128) is dated December 23, 2026 and remained the latest API version at inspection. Both were treated as preprints. Fathi's Theorems 46 and 49 give the local criterion and its interpretation as layered implications. The minimum of the two label costs above is a deduction for the stated padding geometry.

The local program and historical searches covered chain decreases, alternating paths and inversion complexity. Academic searches included the November 10 S2AG CS snapshot, arXiv metadata through December 23 and the December 25 [OpenAlex citation pass](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/2026-12-25-circuits/citations.tsv). The latter links five records to Kardeş, including the Fathi concept DOI. The academic graph lacked S2AG citation coverage for both recent texts under the checked identifiers. Semantic search had stale vectors on some collections. Current web searches did not settle priority and the ECCC mirror was unavailable. No independent review or novelty claim.
