# Independent check of parity of optimization

**Confirmed in the stated scope.** This checks the four opening paragraphs of `po-check` linked to `po-transfer` against [the pinned transfer note](https://github.com/amcnamara/research-complexity/blob/235c0a28b5758bd3e0cb4f40f2bb7885599692ee/programs/geometric-complexity/sprints/parity-of-optimization/TRANSFER.md) alone. The verdict excludes subsequent ticket work.

| Assertion | Verdict | Decisive condition |
|---|---|---|
| $P=NP$ implies a polynomial-time generator of polynomial-size valid graphs, §1 | Confirmed conditional on V3 | The compiler supplies a signed circuit per length. The local identities preserve sharing. |
| Such a generator implies $P=NP$, §1 | Confirmed without V3 | The pinned score has binary optimum. Generation is uniform and intermediate values retain full precision. |
| Validity is equivalent to $`P=C_n+2Q`$, §2 | Confirmed both ways | A change of binary label costs at least one primitive step. Half the residual is a lattice support function. |
| First eligible gate, §3 | Confirmed | In any topological order the first reached wire of odd length is a tied maximum with two even children. |
| Distinct pairs, §3 | Confirmed | The residue difference identifies an unordered pair of words. Distinct signatures do not establish a gate count. |

For $`n\ge 1`$, write $`p(x)`$ for the singles and all distinct unordered products of a binary word, $`D=n(n+1)/2`$, $`C_n=\mathrm{conv}\{p(x)\}`$ and $`h_n=h_{C_n}`$ for maximum support. Validity concerns one acyclic graph per length on the price inputs and zero, with binary maximum and addition, unrestricted reuse and each physical gate paid once. Only the final value is compared modulo two, on **every** signed integer price.

## The two implications have different premises

**Forward.** In the pinned threshold argument the certificate has $n$ bits. If $`M=\sum_i |w_i|`$, then the inclusive interval has $`2M+1`$ integer values. Its logarithmic length and the cost of each certificate check are polynomial in the unary index and binary data, including $`M=0`$. Under $P=NP$ this meets the deterministic value hypothesis with a fixed polynomial clock. The family is nonempty and integral with binary vertices and polynomial dimension.

The only external compilation premise here is Kolman, Koreček and Tiwary, [V3, v1, 13 December 2026, Corollary 1.5, items 1 and 4](https://arxiv.org/pdf/2612.21167v1#page=5), specifically the implication from item 1 to item 4 for integral families. [Theorem 1.1](https://arxiv.org/pdf/2612.21167v1#page=4) gives the uniform time bound. [Section 2.3](https://arxiv.org/pdf/2612.21167v1#page=8) uses ordered binary children, permits repetitions and has no extra constants. The optional removal of fixed additive constants in the note is unnecessary here. Its limit commutes with each of the three operations by continuity after positive rescaling. I checked the statement and model, leaving the preprint proof external.

In the table in §1, subtracting the second component from the first gives the asserted value in each row. In particular, the maximum row compares both candidate values after adding the *same* offset $`B+E`$. A single stored pair per signed wire suffices at every consumer. For $s$ signed gates the table costs at most $`4s+1`$ gates including readout. Its fixed local records and polynomially many wire indices preserve polynomial generation time on $`1^n`$. The last sum differs from the required difference by $`2B`$, also for negative prices. This proves the implication with the stated assumption.

**Converse.** Check the two subtracted terms in the pinned score separately. The squared integer residual vanishes precisely at the required cardinality when the indicator is one. The nonedge count is nonnegative and vanishes precisely on a clique, allowing the empty selection. A score of one requires that indicator and both equalities. Conversely they suffice. The all-zero choice gives zero, so there is no ambiguity between optima of the same parity. A clique of size at least $k$ contains one of size $k$. The stated range $`1\le k\le n`$ omits only trivial thresholds.

On bits, the diagonal squares reduce to singles and every remaining monomial is allowed. The largest absolute coefficient is at most $`\max\{3,2k,k^2\}`$, hence $`O(\log(n+1))`$ bits per coordinate at index $`n+1`$. With initial magnitudes at most $`B_0\ge 1`$, after $j$ gates the bound is $`2^j B_0`$, including doubled inputs. This costs at most $j$ extra magnitude bits. Reducing intermediate values modulo two would fail already for $`\max(-1,0)`$. These checks validate the pinned implication by [Karp's completeness theorem for CLIQUE](https://link.springer.com/chapter/10.1007/978-1-4684-2001-2_9).

**Uniformity matters.** A polynomial-time generator gives the stated $P=NP$ implication. Mere polynomial size gives only a nonuniform consequence here, $`\mathrm{NP}\subseteq\mathrm{P}/\mathrm{poly}`$. Under ordinary explicit graph encodings the advice for each input length can cover all relevant vertex counts with polynomial total bits. No generation procedure follows from a size bound.

## Lattice test using edges of the output polytope

Leaf supports, support additivity and the support of a convex hull of a union give the output lattice polytope $P$ by induction on wires. This argument counts no paths. I checked the potentially nonconvex residual by working directly with the vertices and edges of $P$. This avoids a generic-line approximation in the proof of sufficiency.

**One label per output vertex.** Fix any vertex $v$ of $P$. Inside its open price cone, away from the target tie hyperplanes, write $`c=p(x)`$ for the unique target winner. In any such common open cone, dilate an interior rational price first to an integer point and then far enough that adding any unit coordinate vector stays inside. Subtracting the two parity tests gives $`v_i\equiv c_i\pmod 2`$ for every coordinate. Since $c$ is binary, the label $`c_v`$ is unique across *all* these regions of the cone. By density and continuity, $`c_v`$ wins wherever $v$ wins, including all ties. Put $`q_v=(v-c_v)/2`$, an integer vector.

**Edge test.** For an edge $`[v,u]`$, both labels win throughout its normal cone. This cone spans $`(u-v)^\perp`$ since the edge has dimension one. Thus the labels are equal or their difference $`d=c_u-c_v`$ is parallel to $`u-v`$. In the latter case a price strictly selecting $u$ and its label fixes the positive orientation. A signed coordinate taking value one on $d$ reads off the factor $`\lambda`$ in $`u-v=\lambda d`$. It is an odd integer by the vertex residues, hence at least one. Consequently

```math
q_u-q_v = \begin{cases}(u-v)/2 & c_u=c_v,\\[0pt](\lambda-1)d/2 & c_u\ne c_v .\end{cases}
```

For any fixed integer price, an edge with strictly increasing vertex value therefore has nondecreasing residual value, even if the label stays fixed or the step has length one.

**Global comparison.** A nonmaximal vertex has an improving incident edge. Indeed, cut off just that vertex by a sufficiently close parallel translate of a strictly exposing hyperplane. The section meets the segment to a better vertex, and its vertices are on the incident edges. At least one of them has higher value. Thus the largest residual value is attained at a maximizing vertex of $P$ as well. Otherwise a vertex with largest residual, breaking ties by largest original value, would have an improving edge contradicting that choice. Every maximizing vertex has a maximizing label. With $`Q=\mathrm{conv}\{q_v\}`$ this proves

```math
h_P(w)=h_n(w)+2h_Q(w).
```

The equality extends from integer to rational prices by homogeneity and to real prices by continuity. Supports determine compact convex sets, giving $`P=C_n+2Q`$. Conversely, any such nonempty lattice $Q$ has integer support at integer prices, which immediately gives validity. No implementation or size bound on $Q$ is used.

**Adverse control.** On the line the segments $`[0,1]`$ and $`[0,3]`$ have congruent supports on all integer prices. If the longer one is the target, the half-difference is $`-\max(0,w)`$. Its values at opposite unit prices sum to $-1$, violating subadditivity at zero. This is precisely the insufficient bend in the frozen test. A changing binary coordinate excludes it here.

## Which tie is forced

For distinct words $`x,y`$, the negative product of the two Hamming distances vanishes exactly there and is negative elsewhere. Each distance on the bit cube is affine. After reducing the diagonal terms the product is a linear form in the specified coordinates plus a constant. Thus $`[p(x),p(y)]`$ is exposed. Its direction $`d=p(y)-p(x)`$ has a signed unit coordinate and is primitive.

The edge cone spans $`d^\perp`$. Within its relative interior exclude the finitely many wire vertex comparisons whose equality hyperplanes do not contain the cone. Every difference of coexposed wire vertices must then be parallel to $d$. This includes $`n=1`$, where the cone is just zero and there are no exclusions. Projection to a coordinate oriented to take value one on $d$ measures lengths exactly. The output face is the sum of the unit target segment and twice the exposed face of $Q$. The latter face before dilation must itself be a point or a parallel segment, since a translate of its dilation lies in the output face. Its lattice length $t$ is integral. The output length is $`1+2t`$.

Fix any topological order and use the prescribed reachability rule. An earliest reached odd wire exists and cannot be a leaf. At a sum, lengths add even if both wires reference the same input. An odd sum would have an earlier reached odd input. A strict maximum inherits an earlier reached face. Only a tied maximum remains, and both reached children have even length. In the projected intervals, neither child can include both outer endpoints, or the hull would have its even length. This also excludes shared outer endpoints. The two extremes therefore come from opposite children even when the intervals overlap. These arguments allow point children and ignore inactive branches.

## What the endpoint residues identify

An odd length in direction $d$ gives endpoint difference $`d\bmod 2`$. It is nonzero in a single-bit coordinate $j$. Orient the two candidate words with bit $j$ equal to one in the first word. For $`i\ne j`$, the product coordinate indexed by $`\{i,j\}`$ in the difference is the first word's bit $i$. The single-bit residues then fix the second word. With one bit, the orientation already determines both. In the adverse case using only singles, the two diagonals of the two-bit square collide. Their product residues differ.

This establishes distinct requests. The two exposed child faces at a given gate may vary with the price. The proof supplies no bound on how many requests one gate serves, and hence no size separation.

## Independence, attribution and replay

The review record in `../../results/po-check.json` preserves the exposure declaration, first test and sole pin. Before the freeze I had the statement, workflow and general mathematical background, with no earlier proof exposure. The test challenged a missing bend, hidden odd lengths under sharing and collisions after fixing one changed bit. The shifted-price and pivot checks overlap the pinned proof. The edge comparison above checks the global step directly on the output polytope.

**Prior work.** [V3, Proposition 6.4](https://arxiv.org/pdf/2612.21167v1#page=36) already uses a difference of monotone support computations. The four-gate count and last parity step here were checked directly in the narrower gate model. The geometric comparison is related to [Shephard's summand criterion, as stated in Theorem 2.2 of Jochemko and Ravichandran](https://doi.org/10.1112/mtk.12122). The parity probes additionally explain the required integral half-differences. The local academic snapshot included arXiv updates through 29 December 2026 and seven OpenAlex citation entries for V3 on 30 December. The arXiv and arXiv DOI lookups coincide, with incomplete reference coverage. The semantic search covered Minkowski summands and edge deformations. No priority finding follows from this check.

**Exact tests.** [The replay](replay.py) verifies the source bytes from Git, then uses only integer arithmetic. It checks 2,401 signed wire quadruples, 182 scalar penalty triples, opposite segment controls, 343 three-dimensional prices and 720 shifted probes. In the fixed tetrahedron plus doubled segment the observed edge lengths were six ones, two twos and one three. Of 2,025 interval pairs, 200 had even children and odd hull, including 60 with overlapping interiors. All 2,667 unordered pairs across lengths one through six were distinct within their lengths. The distance expansion passed 147,066 word tests. These are bounded checks of the stated identities.

**Formal coverage.** [Audit.lean](Audit.lean) checks the wire identities, one-step bit bound, scalar equality case, shifted probes, unit jump, support comparison at integer prices, reverse parity, exposed length, split extremes, earliest reached odd tie and unordered injectivity. `supportIdentity` uses label alignment and an improving incident edge satisfying `Crossing` at every nonwinner. `firstEligible` assumes the reached face rules and an odd output. The cone and face arguments establishing these hypotheses, continuity, the complexity implications and V3 remain outside Lean. The twelve `#print axioms` reports use only subsets of `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0.

Run from the repository root with the pinned Lean toolchain available.

```sh
ticket=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check
python3 -B "$ticket/replay.py"
(cd lean && lean "../$ticket/Audit.lean")
node graph/github_math.cjs "$ticket/review.md"
```

The review is tied to commit `235c0a28b5758bd3e0cb4f40f2bb7885599692ee` and SHA-256 `6a2155137005c94f6ad7012e19a14547a82abc04849eb1d78ff369c3b9007c1c` of `TRANSFER.md`.
