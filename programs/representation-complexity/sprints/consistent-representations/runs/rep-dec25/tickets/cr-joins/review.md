# Exact compatible squares on a tree with bounded bond and log range

CHECK · `rep-dec25/cr-joins` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Confirmed** for [`cr-branch/branch.md`, claim (1)](https://github.com/amcnamara/research-complexity/blob/15030761e84f113d3be7feee1a8abc3260b38286/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-branch/branch.md#exact-compatible-squares-at-branching-joins). The [independent construction](construction.md) uses first powers in the child coordinates and propagates a different list of squares. I also checked the pinned proof, including its increasing powers.

Let $`n\ge2`$ bits be the leaves of any rooted full binary tree. Put one hidden label of dimension at most $r$ on each edge, a nonnegative real tensor at each vertex and the observed bit at each leaf. Sum the products of local entries over all hidden assignments to obtain $P$. Positive entries within each table have ratio at most $`2^B`$, for integral $`B\ge0`$, with a separate comparison per bit value at leaves. Zeros are unrestricted. Under these assumptions one can achieve

```math
 P(x)=\sum_{j=1}^J f_j(x)^2
 \quad\text{for every }x,\qquad
 \text{total edges}\ \le [nr(1+B)]^{O(r^2)}
```

with an absolute implied constant. All amplitudes have signed real unary tables and weights, equal scopes at sums, binary products on disjoint scopes and a **single common** possibly redesigned decomposition tree. The cost includes explicitly compiling each self-product separately and the final sum. No sampling, approximation, mantissa bound, running time or depth requirement enters. In particular fixed bond and polynomial log range suffice for polynomial size.

## Review boundary

I froze my exposure and first test before opening this assignment's proof. The same session had earlier checks and had seen program summaries about common witnesses and tree comparisons. The [record](../../results/cr-joins.json) gives that exposure and the adverse tests. Before opening the proof I recorded the separator, downward rounding and product-list derivation in a checkpoint. The completed parent handoff on main is `15030761e84f113d3be7feee1a8abc3260b38286`. Its `branch.md`, `branch.py` and `Join.lean` are byte-identical to the first [branching publication](https://github.com/amcnamara/research-complexity/commit/b1f6802aa2719e2b7f62adfcf693e49af95a8e5a). The default pin includes other files. This verdict covers only the assigned inequality, with no verdict on the extensions concerning reachable directions or bounded spans of gates.

## Audit of the pinned proof

**Balanced contraction.** With $s$ active vertices and $u$ of degree three, suppressing degree-two chains leaves $`2u+1`$ edges. For $`s\ge3`$ the $`u+2`$ distinct leaf edges plus degree-two pairs give at least $`\max(u+2,s-3u-1)\ge s/4`$ eligible edges. The case $`s=2`$ ends in one merge. In a maximal matching each chosen edge accounts for at most five eligible edges even by the degree-three bound. A matched pair exposes at most two edges because its endpoint degrees sum to at most four. An untouched degree-three vertex holds a constant tensor until its first merge. Pruning empty observed scopes and composing unary steps leaves a single binary scope tree of depth $`D=O(\ln n)`$ and retained dimension at most $`R=r^2`$. This controls the **same** partial contractions that the rounding step uses.

**Scales and zeros.** Remove positive normalizers per internal table and per leaf bit, choosing one for an empty support. Let $`m=2n-1`$. A normalized positive partial contraction has at least one summand of size $`2^{-mB}`$ or larger and at most $`r^m`$ summands of size at most one. Absorbing constant pieces preserves this interpretation. When rounding upwards the child overestimates multiply. Charging a factor $`1+1/M`$ per rounded vertex bounds the whole error by $`(1+1/M)^m\le2`$ and preserves the support exactly. Leaf coordinates can take only two values at their site. These facts give the claimed finite vector count without rounding the exact computation.

**Local weights.** In the parent's notation, $`p=2^{d+1}`$, $`A_d=\lceil R^{1/p}\rceil`$ and $`h_{d+1}=h_d/(8A_d)`$. The reciprocal powers sum to one over all depths, so $`\prod_{j\lt d}A_j\le2^dR`$ and $`h_d\ge16^{-d}/R`$. At every internal node $`h_{d+1}\ge1/M`$. For a positive coordinate $`s'_i`$ lies in $`[1/(1+1/M),1]`$, giving $`0\le d_i\le1/8`$. With $`\ell=h_d/(64A_d)`$, the observations $`1,x_j,y_k,-x_jy_k`$ use at most $`1/8+1/4+1/64`$ mass. For a zero coordinate the relative ratio is defined as one, so its error vanishes. It is represented by the zero observation alone. Replacing that ratio by zero would spoil the identity.

**Squares at a join.** Expanding the average of $`(t^q-u^q)^2`$ at mean $u$ gives the gap recurrence of the parent. For $`q=1`$ its residual gap is zero. At later doublings the multiplier $`2u^q`$ is a square even for negative $u$. The product observation has a minus sign before taking the even moment. Afterwards, completing the mixed term with $`\ell(a-b)^2/2`$ eliminates $`\ell ab`$, and the two $`(a-1)^2/16`$, $`(b-1)^2/16`$ terms cancel the linear contributions. This leaves constant $`1/8`$ and coefficient $`c=1/16+\ell/2`$ on each pure square. Because $`A_d^{-p}R\le1`$, the total constant after scaling is at most $`1/4`$ and every column charge is at most $`c\lt1/4`$. Thus every completion weight is nonnegative and the two child deficits each have coefficient $`1/4`$. Propagation multiplies a local amplitude at depth $d$ by $`2^{-d}`$. At the root $`z^2+1-(1-z)^2=2z`$, including the zero-output case after multiplication by the rounded factor.

**One witness and total edges.** Each local amplitude has degree at most $p$ in each child separately. At a fixed rounded label, substituting a bilinear map into a monomial of total degree $K$ uses total degree at most $K$ on either side. Reuse the masked monomials in each amplitude DAG. If $H$ bounds the number of rounded coordinate values, then $`W=H^R(2^{D+1}+1)^R`$ bounds basis size. Each parent quantity needs at most $`W^2`$ products of child quantities. The indicator is already the masked empty monomial. Carrying a selected amplitude upward uses sibling indicators, so every product has disjoint child scopes. The list uses $`O(nR^3(D+1))`$ slots, since a dyadic gap adds a bounded number of squares per observation per doubling. Weights may depend on the active case. They are fixed coefficients inside the circuit, with zeros in unused slots.

The $`O(nW^3)`$ edges for a single amplitude therefore suffice. The [ordered pair count](construction.md#edge-count-with-separate-self-products) also covers sums paired with products. It gives $`O(n^2W^6+1)`$ per compiled square and its edge into the final sum. All factors except the powers of $W$ are polynomial in $`n,r,1+B`$, and $H$ and $`2^D`$ are bounded by fixed polynomials. I found no exponent depending on input depth, mantissa size or a hidden sequence of labels.

## Independent check and failed alternatives

The [second proof](construction.md) chooses separators instead of a matching and rounds down. For each coordinate it transports an exact scalar $z$ and a list of squared norm $`1-z^2`$. Concatenating the first child's list with the second child's list scaled by the first scalar handles a product. One centered square per observation handles an average. The list size grows by a factor $`O(r^3)`$ per level, which is affordable at logarithmic height.

A decisive distinction is between adding over labels and adding over hidden assignments. At a fixed input exactly one tuple of rounded labels is active, so its slots can be added to the same slots of the other cases. Two hidden assignments of weight one on the same input instead contribute two, whereas adding unit amplitudes before squaring gives four. The construction keeps these weights in the average. Merely keeping the labels also fails. In the varying example below, $`61/64`$ and $`123/128`$ round to the same $`53/56`$ while their deviations differ. Overlap and arbitrarily small differences between real mantissas are both allowed.

## Verification and its limits

[check.py](check.py) checks the eligible matching in two orders and a separator recursion on all 2,055 ordered full binary shapes with two through nine leaves. The largest respective depths were six and five. With 128 leaves, the comb took eight matching rounds and the balanced tree fourteen in the tested order. Both had eight separator levels. These are finite tests of shape, independent of weights.

The circuit portion builds six four-bit examples with two trivalent tensors and an identity at the original root. It absorbs the identity, then uses a binary and a ternary join. It checks the active cases, the scope of each sum and product, one split per scope, each compiled square and the final sum against direct contraction on all 16 assignments per example. It uses rational coefficients times square roots of rationals, verifying rational simplifications with integer square roots. The first bit restores amplitude factors $`2^{512}`$ and $`2^{-512}`$. The gaps case includes an all-zero leaf row and a positive ratio $`2^{256}`$. The parity case uses only zeros and ones before the allowed per-bit rescaling.

| Example | Zero inputs | Largest number of cases per label | Squares | Shared amplitude edges | Shared compiled edges | Separately compiled edges |
|---|---:|---:|---:|---:|---:|---:|
| Varying | 0 | 2 | 337 | 3,388 | 22,114 | 162,123 |
| Parity | 8 | 4 | 55 | 1,106 | 7,595 | 22,255 |
| Gaps | 8 | 4 | 107 | 2,064 | 19,981 | 84,041 |
| Bond one | 0 | 1 | 55 | 344 | 1,001 | 2,658 |
| Empty | 16 | 8 | 1 | 45 | 220 | 220 |
| Three states | 0 | 1 | 166 | 1,085 | 5,804 | 41,001 |

Both compiled columns include the outside sum. The shape tests and the circuit examples are separate. This code does not compile arbitrary large trees. The [parent replay](https://github.com/amcnamara/research-complexity/blob/15030761e84f113d3be7feee1a8abc3260b38286/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-branch/branch.py) reproduced 400 local cases with 104 zero rows and two more four-bit compilations with 672 and 336 squares. Its examples separate some disjoint cases to simplify rational arithmetic. The independent examples exercise actual slot reuse.

[Residual.lean](Residual.lean) verifies the affine weights given the coefficient cap, the explicit product and average lists, overlay given a unique active case, and recovery of the original scalar. The [six printed results of the parent](https://github.com/amcnamara/research-complexity/blob/15030761e84f113d3be7feee1a8abc3260b38286/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-branch/Join.lean) cover the positive-row substitution, dyadic gap, square multiplier, mixed-term row algebra, aggregate identity and root equation. All eleven report only `propext`, `Classical.choice` and `Quot.sound`. The global tree constructions, grid count, derivation of the coefficient bounds, common-tree compilation and asymptotics are hand proofs.

## Prior work and remaining question

The published benchmark is [Loconte, Mengel and Vergari, AAAI 2025, Definitions 1–4](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=2) and [Open Question 1](https://arxiv.org/pdf/2408.11778v3#page=6). I checked the final text in the academic index and the third preprint version. Binary input tables make the required same-variable integration finite. The [memoized product](https://arxiv.org/pdf/2408.11778v3#page=11) motivates the edge accounting above, which directly includes mixed pairs. [Honghua Zhang et al., Theorem 5.1](https://arxiv.org/pdf/2411.12256v2#page=8) already reduce tree depth with bounded label cardinality. That theorem does not supply the exact square lists. [The earlier path argument](https://github.com/amcnamara/research-complexity/blob/eda58162255407edd832231d67d923a100fa4992/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-words/words.md) rounds messages for linear updates. The branching step must handle simultaneous changes in both children.

I checked [Aitian Zhang, version of 25 December 2026, Theorem 4.3 and Corollary 5.3](https://zenodo.org/records/25632540) in the local full text. That tree example tests mixtures of chains, with permutations allowed. The target here permits a branching tree, so the stated separation does not contradict this result. See also the [same-run scope comparison](https://github.com/amcnamara/research-complexity/blob/ac3ec6a93c4782a325561964ef29d2cc8df898f1/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/projection.md). I make no independent judgment on that paper's lower bounds.

I used the local history and program indexes, lexical and semantic searches on monotone circuits, compatible squares and tree networks, primary texts, and citation lookups for both `arxiv:2408.11778` and `doi:10.1609/aaai.v39i18.34100`. Coverage included July 2026 Crossref, 10 November S2AG computer science, arXiv metadata through 25 December and selected Semantic Scholar and OpenAlex updates on 23 and 26 December. There were 59 S2AG references for the preprint and no separate S2AG corpus ID for the final DOI. OpenAlex listed 33 citing records on each lookup, with overlap. Unindexed work, changes of identifier and incomplete citation coverage leave priority open.

The result narrows where to look for an obstruction. A family admitting fixed bond and polynomial log range on some source tree cannot refute the Boolean simulation question. The exponent still depends on bond, and arbitrary real tables need not have polynomial log range. No implication here provides a bound polynomial in the size of every monotone structured circuit. Testing that dependence requires a further argument.

## Replay

From the repository root, with Lean 4.19.0 and the sibling Mathlib dependency built at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-joins"
pin=15030761e84f113d3be7feee1a8abc3260b38286
src="$pin:$base/cr-branch"
git diff --exit-code b1f6802aa2719e2b7f62adfcf693e49af95a8e5a "$pin" -- "$base/cr-branch/branch.md" "$base/cr-branch/branch.py" "$base/cr-branch/Join.lean"
git show "$src/branch.py" | python3 -B -Werror -
python3 -B -Werror "$dir/check.py"
file="$PWD/$dir/Residual.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
  git show "$src/Join.lean" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```
