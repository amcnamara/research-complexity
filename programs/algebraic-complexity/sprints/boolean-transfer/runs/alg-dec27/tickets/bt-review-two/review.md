# Checking the depth-four bound for the addressed Tseitin polynomial

**Confirmed for either output gate.** Let the simple graph have edge connectivity at least three, edge expansion at least $h\gt0$, and $hn\gt2\Delta$. For the assigned collision and vertex terms on $K=N+m\log_2 N$ bits, take the least power of two $N\ge 2m^2$ and $0\lt\epsilon\le1$. A nonnegative formula computing the required formal polynomial at operation depth at most four and arbitrary fan-in has leaf count $S$ satisfying

```math
8S^2\ge \frac{\epsilon}{n-\epsilon}2^{hn/6}.
```

For bounded degree and common positive expansion under the same graph hypotheses, the shared circuit size is $`2^{\Omega(\sqrt K)}`$ throughout $`2^{-b\sqrt K}\le\epsilon\le1`$ for a constant $b\gt0$. The result concerns the exact formal coefficient table. The DNF itself computes the constant Boolean function one.

**Review boundary.** `alg-dec27/bt-review-two` checks `bt-depth` at `c89e257aa0511b5294e99b12158df450b0cb0e93`, specifically [depth.md, lines 5–95](https://github.com/amcnamara/research-complexity/blob/c89e257aa0511b5294e99b12158df450b0cb0e93/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/depth.md#L5-L95) and the two counting lemmas in [Collision.lean](https://github.com/amcnamara/research-complexity/blob/c89e257aa0511b5294e99b12158df450b0cb0e93/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/Collision.lean). I read both using `git show`. Their SHA-256 digests agree with the [review record](../../results/bt-review-two.json). No result file was in the pin. I give no verdict on a particular explicit graph construction, later work, or priority.

I returned from `bt-check` with prior knowledge of the sprint, Part and Lee leads, and general parity and support techniques. Before seeing this proof I froze tests of exponentially many parses, cut characters, address collisions, both roots and shared wires. I recorded the alternative charge before disclosure. Its rank version developed after pinning appears as a [separate candidate](charge.md). The proof of the assigned bound below is independent of it.

## The common tensor

I use edge connectivity at least three in the [usual nontrivial graph sense](https://faculty.etsu.edu/gardnerr/5340/notes-Bondy-Murty-GT/Bondy-Murty-GT-9-3.pdf#page=1). Singleton cuts then give minimum degree at least three, so $n\ge4$. This convention matters if a cut predicate alone is used in a formalization. It would hold vacuously for one vertex, where the denominator could vanish.

Fix distinct data positions for the edges. All collision terms disappear. At each vertex just one injection is compatible with the addresses, and it contributes exactly one term for a wrong parity and zero for a correct parity. Thus every such injection and every setting of unused data give the same tensor $T$ on edge bits in role order, the number of defects minus $\epsilon$. The number of defects is odd since each edge is counted twice and the charge sums to one. Colliding addresses already satisfy a pair term. The all-zero data on an injection have exactly one defect.

The formal polynomial restricts by substitution. In each fixed pair set the selected variable to one and its mate to zero. After pruning every zero branch, extend a monomial at a gate by a fixed monomial from each multiplicative sibling up to the output. All monomials so obtained must contain exactly one variable per bit, by positivity of their coefficients. The extension is the same for all monomials of the gate. Hence each gate uses a fixed set of bits, identical across summands and partitioned across product children. Free nonnegative scalar weights cause no change after deleting zero contributions. This also handles zeros of the output table at $\epsilon=1$.

## Product output tested by a minor

For any nontrivial split of the edge set, connectedness supplies incident edges on opposite sides. Their endpoints occupy exactly three vertices. Start with one defect at a fourth vertex by toggling the edges of a path from the charged vertex to that vertex, allowing the empty path. Independently toggle the two chosen edges. A single toggle creates two defects, and a double toggle flips the two outer endpoints while the common vertex is toggled twice. The resulting minor is

```math
\begin{pmatrix}1-\epsilon&3-\epsilon\\[0pt]3-\epsilon&3-\epsilon\end{pmatrix},
\qquad \det=-2(3-\epsilon)\ne0.
```

A product across that split has determinant zero. Consequently just one root factor can contain live edge bits, even when some coefficients vanish. The other factors are scalars. This independently checks the pinned argument by Walsh supports. There, the nonzero mean lets a star crossing two factors force a nonzero proper substar coefficient, impossible for the listed support.

Flatten like operations and pad shorter paths with identities. The remaining $`\Sigma\Pi\Sigma`$ formula has bottom sums on at most one bit each by the gate support rule. Each product contributes at most one nonnegative product of unary functions. Therefore the nonnegative tensor rank $R(T)$ is at most $S$.

## Sum output and many parses

For $`\Sigma\Pi\Sigma\Pi`$, the number of expanded monomials can be exponential. The [pinned calculation](https://github.com/amcnamara/research-complexity/blob/c89e257aa0511b5294e99b12158df450b0cb0e93/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/depth.md#L18-L62) counts bottom monomial occurrences in wide factors and repeat hits in the remaining products. I checked these costs on one common random injection followed by fair independent unused-bit settings.

Put $`w=2\lceil\log_2(2S)\rceil`$. For one bottom monomial on $b\ge w$ data positions, ignore all its address tests. If the injection hits $j$ of those positions, the residual survival probability is $2^{j-b}$. Counting subsets of hit positions gives

```math
\Pr[\text{survival}]
\le 2^{-b}\sum_{\ell=0}^{\min(b,m)} \binom b\ell
  \frac{\binom m\ell}{\binom N\ell}
\le \left(\frac{1+m/N}{2}\right)^b\le(5/8)^b.
```

There are at most $S$ such monomial occurrences since each uses a distinct leaf occurrence. The chance that **any** survives is at most $S(5/8)^w\le1/2$. Let $H$ be the event that none survives. On $H$, every top product with a wide factor vanishes.

For each other top product let $C$ be the number of repeated hits to factors, counting one for each hit after the first in its factor. Conditional on any prefix of length $i$, at most $iw$ of the $N-i$ remaining locations cause repeats. The current weight doubles exactly on a repeat. Iteration gives

```math
\mathbb E\,2^C
\le\prod_{i=0}^{m-1}\left(1+\frac{iw}{N-i}\right)
\le\exp\left(\frac{wm(m-1)}{2(N-m+1)}\right)
\le e^{w/4}\le 2^{w/2}\le4S.
```

Here $N\ge 2m^2$ and the expectation is **unconditional**. A factor with $j$ hits costs at most $`2^{\max(0,j-1)}`$ unary products by slicing all but one live bit, or one scalar with no hits. Thus $2^C$ bounds the restricted product rank. If $Z$ sums these weights over the at most $S$ narrow products, then $`R(T)\mathbf{1}_H\le Z`$ pointwise, including draws outside $H$. Taking expectations gives $R(T)/2\le4S^2$. Partitions need not coincide. Conditioning the repeat estimate on survival would have required a separate justification.

## Independent signed test on the base

I used **all** cuts, one per complementary pair of shores, to check the exponent. Pick the smaller shore, breaking ties by a fixed vertex ordering. Write $q(U)$ for the charge sum and $`\chi_F(z)=(-1)^{\sum_{e\in F}z_e}`$ for edge bits $z$. On a table $g$ take

```math
\Lambda(g)=\sum_{U\ \mathrm{chosen}}(-1)^{q(U)}
\mathbb E_z\big[g(z)\chi_{\delta(U)}(z)\big],
```

with uniform $z$. Cuts coincide only for equal or complementary shores since the graph is connected. The empty set and all singletons occur. Each defect indicator is one half of one minus its charge-signed star character. Thus $\Lambda(1)=1$ and $`\Lambda(T)=-\epsilon`$.

On a cylinder fixing the edges $F$, only shores with cut contained in $F$ contribute, each with magnitude $`2^{-|F|}`$. These shores are unions of components after deleting $F$. If a component has more than half the vertices, the chosen unions are exactly all unions avoiding that component. Their signs multiply under disjoint union, so summing gives a product of factors one plus a sign. The result is nonnegative.

Otherwise, for $p$ components, adding expansion over them gives $`hn\le 2|F|`$. Each component has boundary at least three, giving $`3p\le 2|F|`$. There are $2^{p-1}$ chosen unions, so

```math
|\Lambda(\text{cylinder})|\le 2^{p-1-|F|}\le 2^{-hn/6}.
```

A nonzero unary product divided by its maximum is a convex mixture of cylinders. Normalize each unary factor to have maximum one, then mix the constant one with its maximizing bit indicator. Each product in a nonnegative decomposition of $T$ has maximum at most $n-\epsilon$ by pointwise domination. Therefore

```math
\epsilon\le R(T)(n-\epsilon)2^{-hn/6}.
```

This also checks the cutoff in the pinned proof. There $`d=\lceil hn/2\rceil-1\ge\Delta`$ follows directly from $hn\gt2\Delta$, including when $hn/2$ is integral. All needed stars survive. Its exponent is at least $(d+1)/3\ge hn/6$. Combining the base estimate with either root calculation proves the displayed leaf bound.

## Shared gates and the shift window

Let $D$ bound the degrees across a family with a common $h\gt0$. Since $3n/2\le m\le Dn/2$, $2m^2\le N\lt4m^2$ and $\log_2 N\le2m$, we have $`n\le\sqrt K\lt2Dn`$. Take $b=h/(24D)$. Then $`\epsilon\ge 2^{-b\sqrt K}\ge 2^{-hn/12}`$, so $`S\ge 2^{hn/24}/\sqrt{8n}`$.

With $W$ wires the unfolded tree has at most $`\max(1,W)^4`$ leaves. With $g$ operation gates, coalesce repeated sum inputs by adding weights and fold constants. A repeated nonconstant product input would repeat a bit in every extension. The support argument rules this out after pruning, even with sharing since it applies to each unfolded occurrence. Each fan-in is therefore at most $g+2K+1$ and unfolding costs at most $`(g+2K+1)^4`$ leaves. Taking fourth roots and removing polynomial overhead preserves $`2^{\Omega(\sqrt K)}`$ in both measures.

## Frozen checks, scope and replay

The [finite audit](slices.py) enumerates compatible DNF terms after fixing addresses. It changes the second address to the first as a control, with the later bit winning a duplicated position. The resulting count differs on 40 of 64 words for the complete graph and 320 of 512 for the bipartite graph. Both graphs meet all hypotheses.

| Graph | Expansion | Unordered nontrivial edge splits | Cylinders | Negative cylinders | Minimum signed value |
|---|---:|---:|---:|---:|---:|
| $K_4$ | $2$ | 31 | 729 | 48 | $-1/16$ |
| $`K_{3,3}`$ | $5/3$ | 255 | 19,683 | 2,384 | $-1/32$ |

The selected minor for every split passed at shifts $1$ and $1/8$. The cylinder test computes exact marginals of the signed density directly. On the bipartite graph a product of four disjoint pair-parity indicators, leaving one edge free, reaches $-1/8$. Each pair indicator is a sum of two monomials. Expanding just the four pair factors gives 16 choices. The value is more negative than that of every cylinder, so one cannot apply the sharp cylinder minimum directly to an entire product of these tables. The script also makes an [independent check of repeated hits](charge.md#finite-and-formal-checks) by subset generating polynomials on 9,133 block profiles.

I replayed the pinned Lean file with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. `PlantedDepth.mass_le_cap` checks a sequential weighted count for each fixed partition. `PlantedDepth.common_rank_bound` checks the finite common-event summation given its rank, event-size and moment premises. The wide-factor survival bound, exponential estimates, decomposition, graph argument and unfolding remain hand proofs. The [separate Lean calculation](BlockCharge.lean) checks the candidate's integer counting steps. All reported declarations use only `propext`, `Classical.choice` and `Quot.sound`.

From the repository root, with the sibling Mathlib dependencies built as in this checkout, run

```sh
run=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27
rev=c89e257aa0511b5294e99b12158df450b0cb0e93
python3 -B "$run/tickets/bt-review-two/slices.py"
export LEAN_PATH="$(python3 -c 'from pathlib import Path; print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
git show "$rev:$run/tickets/bt-depth/Collision.lean" |
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$run/tickets/bt-review-two/BlockCharge.lean")
```

## Prior work and the remaining implication

[Part, arXiv v1, Lemma 2.8 and Corollary 2.9](https://arxiv.org/pdf/2611.01055v1#page=13) give the automatic gate support rule and depth-three conversion. [Section 4.4](https://arxiv.org/pdf/2611.01055v1#page=49) uses planting into a common pool for a flattening bound. The [earlier binary encoding](https://github.com/amcnamara/research-complexity/blob/87b3d50461d99b258750126be583f07d2317bc91/branches/tiny-shifts-on-the-planted-public-activation-rows.md#L39) already charges collisions and selects valid rows. Its flattening alone cannot bound this model without controlling mixed-product depth. The [older local cut calculation](https://github.com/amcnamara/research-complexity/blob/9641bf467cd3f80874340ab28035acefa0aa901c/branches/semantic-walsh-rank.md#L35-L41) addresses a bounded-width cone. [Lee, v1.0.0, Theorem 1.1 and §3](https://zenodo.org/records/24668142/files/Main.pdf?download=1#page=6) supplies the cutoff argument for unary products. I checked its proof on pages 6–7 against the [recorded PDF digest](https://github.com/amcnamara/research-complexity/blob/9641bf467cd3f80874340ab28035acefa0aa901c/programs/2026-12-27-search.md#L188). The all-cuts test above uses the same component count with a different choice of characters.

The pinned restriction answers the model and shift requested in [Part, §5, question 2](https://arxiv.org/pdf/2611.01055v1#page=54) for families in the assignment. The `amc` register can distinguish this from the previous mixed-product condition. No implication to the minimum over all positive shifts, arbitrary depth or Boolean circuit size follows. A further test would have to control the number or cost of surviving terms when a factor is itself represented compactly by another product layer.

**Priority open.** I compared the program and historical indexes, semantic and title searches, Part's October 2026 preprint and Lee's November 2026 deposit. The historical index reported staleness. Local coverage included arXiv changes through December 25, 2026, CS citations from the November 10 snapshot and Crossref through July. The latter searches missed Lee. OpenAlex linked Lee to Part in the references, but its citing-list query was rate-limited. These checks do not establish priority.
