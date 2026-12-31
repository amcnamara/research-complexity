# Every small group must import its tied directions

**Supervisor test for [signed reuse](../../../../../OBLIGATIONS.md).** At one true price of a valid graph there are $`\Omega(n^2)`$ distinguished physical comparisons. For **every subset of at most a small constant times** $`n^2`$ physical gates, each distinguished comparison inside costs one independent incoming signal. The set of comparisons works for every resolution of ties, the subset can be chosen afterwards and the graph can have arbitrary size. One can also erase a small constant fraction of all raw mixed coordinates and still connect all the distinguished comparisons to distinct remaining inputs by internally disjoint paths.

Consequently the sum of the required incoming ranks over windows in **every** topological order is $`\Omega(n^4)`$. This is a product bound involving width. **Unrestricted size is Open.** [Ordered residuals](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md#a-block-of-gates) at `73ab94fe21d7abd7bf255eb951a7734bb458527d` already gives this scale of cut sum for signed scalar graphs. Here the mechanism is an integral face constraint in the parity model. It works at one center against every sufficiently small set of actual binary gates, including additions, with no polynomial list of sets required.

## Both banks carry parity constraints

Use $m$ the largest even integer with $`8m+1\le n`$ and consider large $n$. Take two disjoint copies of the matrix and auxiliary fields of [paired fields](paired-fields.md#a-family-with-many-separated-coordinates) at `b1a3839412032648ad18c284c7760fecce47e8f9`. Write $A$ for the $`(m/2)\times m`$ matrix, $V$ for its binary kernel, $`k=\dim V\ge m/2`$ and $`\Delta=\lfloor m/1024\rfloor+1`$ for the lower bound on the weight of every nonzero member. Each column of $A$ sums to four. The cited counting proof uses only independent placements and an elementary union bound.

In each bank put two copies of each of $m$ bit positions and at most $`2m`$ auxiliary bits. In the left bank write $`x_i=x_{i0}+x_{i1}`$, and let $`l_a`$ be the count of the auxiliary bits for check $a$, of which there are $`\lfloor\sum_i A_{ai}/2\rfloor`$. Fix a binary mask $`\sigma`$ of length $m$. The left contribution to the price is

```math
             -\sum_i x_{i,1-\sigma_i}
             -\sum_a\left(\sum_i A_{ai}x_i-2l_a\right)^2 .
```

Add the corresponding right contribution on $`y_{j0},y_{j1}`$ with mask $`\tau`$ and independent auxiliary bits. Penalize every spare bit by one. These are legitimate single and pair prices after replacing squares of bits with the bits themselves. The exposed words have zero score and consist of arbitrary independent members of $V$ on the allowed copies, correct auxiliary counts, and zero spares. In particular the empty word is present. Lowering all singles slightly makes it win strictly.

As always use a graph on the price coordinates and zero with exact addition and binary maximum. Allow every signed integer price, unlimited sharing, depth, fan-out and redesign. Count each physical gate once. Only value parity is required, with no bound on the even lattice summand. Let $s$ be the total number of gates.

### A single generic center

Measure the $`4m^2`$ mixed slope coordinates corresponding to a data bit in each bank. For each data bit $y$ on the right, all tied points $p$ satisfy the integer equations

```math
  p_{x_{i,1-\sigma_i} y}=0,\qquad
  \sum_i A_{ai}(p_{x_{i0} y}+p_{x_{i1} y})
               =2\sum_{\ell\text{ left auxiliary in }a}p_{\ell y}.
```

Use also the equations exchanging banks. Make arbitrarily small generic perturbations along these normals. All stated points stay tied with the empty word, strict losses persist, and every difference of formal slopes attaining the same value satisfies the equations. Indeed a difference violating any equation would avoid equality off one proper hyperplane of perturbations. There are only finitely many such comparisons of formal terms. Rational choices and common positive scaling suffice. Across all mask pairs the auxiliary and data singles and the mixed fields just described may be varied on a common slice.

Every tied comparison's input slope difference now reduces modulo two on the measured coordinates to a matrix in the space $W$ supported on allowed copies, with every column and row in $V$. It is important that the auxiliary coordinates still occur in the integer equations when reducing. On the allowed positions this space consists exactly of

```math
                   B M B^\top,\qquad M\in\mathbb F_2^{k\times k},
```

for a matrix $B$ of basis columns of $V$. For a left inverse $C$ of $B$, left and right multiplication by $BC$ and its transpose fix the matrix. This gives the representation and multiplication by $C$ and its transpose recovers $M$. Thus $`r=\dim W=k^2`$. Furthermore **every nonzero matrix has weight at least** $`D_0=\Delta^2`$. One nonzero column meets at least $`\Delta`$ rows, each containing at least $`\Delta`$ entries.

### Choosing the same physical comparisons

Resolve each maximum to a winning slot at the center, consistently on all uses. At every tied maximum record the difference of its two input slopes with this resolution, projected and reduced as above. For every initial segment of a fixed topological order, the span of these records equals the span of all differences of attaining formal terms at the wires so far. Each record is such a difference. Conversely, to compare a term with the reference, at a sum add its two deviations. A maximum can require the other child's deviation and the fixed record to change slots, possible only at a tie. This also handles repeated inputs. In particular the indices where rank increases are independent of the resolution.

The final span contains every mixed outer product of the two chosen members of $V$. Indeed expose each tied word uniquely nearby using a linear Hamming perturbation, then refine into a full linearity cell. By the [reviewed parity criterion](../tickets/po-check/review.md) the output slope there equals the word point modulo two. All those output terms still attain at the center. Subtract the term from the empty winner. Thus the span is exactly $W$. Fix the $r$ rank-increasing indices $T$ once. Their records form a basis under every resolution. Keep these same physical indices even when examining another order.

## An arbitrary subset after selecting the center

Take any gate subset $I$, counting both additions and maxima. Let $E$ be the set of mixed raw coordinates used **directly** in $I$. An input from a gate outside $I$ is treated as a boundary value. Follow the chosen slots in $I$, using both inputs at additions and tapping both slots separately to measure each requested comparison in $`T\cap I`$. No assumption that $I$ is an interval, connected or closed under ancestry is needed.

Write $R$ for the matrix of the requested records and $F$ for the true projected slopes of the distinct incoming gate outputs. Working over the binary field, linear substitution in the induced order gives

```math
                         R=P+L F ,
```

where $P$ uses only coordinates of $E$ and $L$ gives the path coefficients from the incoming values. A route can leave and reenter the subset. The last entry supplies the boundary value and all its earlier work. If $`|E|\lt D_0`$, deleting the coordinates of $E$ leaves every nonzero combination of the rows of $R$ nonzero. Hence

```math
        |T\cap I|=\mathrm{rank}\, R_{\bar E}
                 =\mathrm{rank}\,(L F_{\bar E})
                 \le\min(\mathrm{rank}\,L,\mathrm{rank}\,F_{\bar E}).            \qquad (1)
```

This holds for **every** such subset. All incoming values retain their actual slopes in $F$. In particular a set of $`H=\lfloor(D_0-1)/2\rfloor`$ gates or fewer satisfies it since each gate has at most two raw input slots. The condition on distinct reads can be much weaker.

**A path consequence.** Erase any fewer than $`D_0`$ raw mixed coordinates from the full table, keeping the original reference choices for the coefficient calculation. Attach one new sink to the two input slots of each member of $T$. The remaining source-to-sink matrix has rank $r$. A nonzero minor gives $r$ vertex-disjoint directed paths from different remaining inputs to the sinks. To see this, each matrix entry is the parity of the paths through both addition arms and the resolved maximum arms. Expand the determinant modulo two. Families with an intersection pair off by swapping the tails of the first intersecting pair at the earliest common vertex in a fixed order, with ties broken by source indices. The preceding portions, including the pair at that vertex, are unchanged and the endpoints are exchanged. Parallel slots count as distinct edges. This proves the assertion even when the same physical value enters several slots. Erasure here is a test of linear dependence, with no reevaluation required.

## Ordered and unordered consequences

Use positions zero through $`s-1`$. For each $i$ take the next $H$ gates starting at $i$, truncated at the end. Let $`w_i`$ count earlier gate outputs directly read in that window, once each. The first window contains no member of $T$ by (1). Every selected gate therefore occurs in exactly $H$ windows, so

```math
                    rH\le\sum_{i=0}^{s-1} w_i\le s\max_i w_i .                   \qquad (2)
```

The same lower bound holds summing the ranks on the right in (1) or the number of live internal outputs, meaning earlier gate outputs with any later use across the cut. The width may be minimized over orders. Since $`r,H=\Omega(n^2)`$, this forces a product of order $`n^4`$. In particular the average live width is at least order $`n^2/\log n`$ at size $`O(n^2\log n)`$. All charges use one price. Repeated contributions to the cut sum are **not** distinct gates.

For an unordered consequence let a tree decomposition of the internal wiring graph have largest bag size $b$, omitting raw inputs. Assign every gate to a bag containing it, attach a leaf for it and split high-degree nodes using copies of the same bag. A tree edge now separates the two sides of a gate partition. Every crossing circuit edge has an endpoint in the separating bag, by connectedness of the bags containing a gate. The directed incoming values across that tree edge number at most $3b$ in either direction. A boundary output in the bag costs one and a recipient there has at most two outside inputs.

For $`H\ge2`$ root the binary tree at a subdivided edge. While more than $H$ gate leaves remain, descend to a subtree with more than $H$ leaves whose children each have at most $H$. Detach the larger child. Each such piece has more than $`H/2`$ leaves. This partitions the gates using at most $`2s/H`$ cuts. Every piece has at most $H$ gates, so (1) applies to it. Its incoming values can be counted through its incident cut edges, including edges to pieces detached earlier. Each cut edge is incident to two pieces. Thus $`r\le12bs/H`$. This adapts the [earlier decomposition count](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md#arbitrary-groups-orientation-and-wiring) to arbitrary groups chosen after the center.

## Controls and first missing step

At any fixed mask pair, arbitrary even additions to the output cannot erase the required projected span modulo two. One comparison alone supplies at most one reference record at the center. Projected independent bits of a matching cube do not give this argument since their full span contains unit vectors. Giving the two banks unrelated copies without the integer equations also loses the minimum weight premise.

**Local failure.** At a patch of every displayed face, a polynomial family of signed gaps already passes the simultaneous basis and erasure tests. Take the $k$ basis members in each bank, fixing allowed auxiliary settings for each. For one member its occupied positions and auxiliary bits are fixed. Only the copies vary. At the original templates a data single has price $`p=-a`$ or $`-a-1`$ according as it is allowed or forbidden, with $a$ the sum of squared column entries in $A$. The negative price $U$ of an auxiliary single is four. Thus $`8p+(2a+1)U`$ is four or minus four. For two requested copies add their tests and subtract $U$. These signs persist on an open neighborhood.

Use the [strict masking test](pivot-cuts.md#rates-and-a-failure-test) on the relevant raw fields. For fixed mask choices the measured gaps equal the scores of the $`k^2`$ pairs of basis members in that neighborhood. More explicitly, within-bank terms for each of the $2k$ members need at most $`O(m^2)`$ masks each. For cross terms first mask each raw field for its two copies. Then sum the selected left fields for each left member and each fixed right bit, and sum these readings for each right member. The same left sums are shared. This uses $`O(n^3\log n)`$ physical gates even allowing separate doublings per mask. All fields are polynomially bounded here, and signed differences use the [two-slot identities](../tickets/po-transfer/audit.md). The comparisons between final slots give the required projected basis at these ties. Every local test above on that basis applies to this graph. Yet no spare field is read, and an even sum can retain all comparisons while being parity invisible. This only tests selected patches. The graph misses generic walls involving a spare bit.

**Gap.** The argument cannot count the cut sum as a lower bound on $s$ alone. In particular long-lived values can serve many windows. Any new inference through (2) must justify a width restriction after costed redesign, or use a different resource. In fact a width ceiling alone on the order of a fixed positive polynomial cannot make this fourth-power product imply superpolynomial growth. Reopen the cut method for a bound that limits how often the **same** independent inputs can supply the different real faces, tested against the shared masking control. No class conclusion or bound on arbitrary real affine graphs or pairs follows.

## Verification

[Lean](BothBanks.lean) checks product weight, the incoming-rank implication under the decomposition, exact window multiplicities and the mask arithmetic. [Exact replay](both_banks.py) checks 65,535 nonzero matrices, all 7,807 erasures of up to three coordinates and a sharp loss at four, 693 overlapping windows, 42,777 triples in a shared trace fixture and 1,024 threshold cases. The integer reduction uses [the preceding proof](PairedFields.lean). Genericity, the graph and path arguments, tree partition, physical counts and asymptotics retain written proofs. The product distance is the elementary row and column bound for a tensor product. Priority and independent verification remain open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/both_banks.py"
node graph/github_math.cjs "$r/both-banks.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/BothBanks.lean"
)
```
