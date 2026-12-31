# Even every bounded integer price can miss the generic obstruction

**Failure test.** Fix $`N\ge2`$ price coordinates and a budget $`B\ge0`$ before choosing the graph. There is a single collection of $`O(N^2(B+1)^2)`$ allowed binary gates with the following properties.

* At every nonzero integral price $w$ with $`\lVert w\rVert_\infty\le2^B`$, the sum of exposed direction spaces of the physical maxima is exactly $`w^\perp`$. At zero it is the full space. The same applies on the corresponding rays.
* For the projected signed faces, it therefore meets **all** the required ranks at those prices, including dense prices. Yet it fails at **every generic center of every sign** at the assigned scale. Every maximum depends on at most two price coordinates.
* On the [smaller apex test](sections.md) one can even select, at each bounded apex contact, two vertices exposed by opposite perturbations. One admits all downward unit moves and the other all upward unit moves for the tied words. The first admits downward moves for **all** words. Taking $B$ polynomial in $N$ includes every extreme ray of the apex cone. The selected tangent cones together recover the entire ordinary base by intersection. The actual whole-wall requirement still fails.

The budget here can be **any prescribed polynomial in dimension**. This does not handle a budget required to exceed a polynomial of the resulting graph size. It does not refute the all-price lower bound. The graph measures directions only. To make its contribution invisible to parity, sum the maximum wires and double the sum, with no further maximum.

## Pairwise comparisons

For each coordinate include $`\max(Nw_i,0)`$ using sums for the multiple. For every unordered pair use a separate collection of maxima on those coordinates only. Signed expressions are represented by [two allowed slots](contributors.md#disjoint-physical-witnesses-in-one-graph). Negation exchanges the slots, absolute value compares a form and its negative, and a minimum uses a maximum of the negatives. Thus each comparison below is one physical maximum with bounded extra additions. Shared outputs and repeated additions are charged once per physical gate.

Begin with the two absolute values $`a,b`$ of the price pair. Repeat the following **fixed** block $`B+1`$ times. Starting at $`u=a`$ take

```math
               u\longmapsto |u-2^j b|\qquad (j=B-1,\ldots,0).
```

For $`B=0`$ the list is empty. At its end put $`c=\min(u,b-u)`$, include the additional comparison $`\max(c,0)`$, and use $`(b,c)`$ for the next block. The additional comparison is observed and does not alter the next pair. Within the block all powers of two times $b$ share one chain of doublings per slot. This proves the cost bound.

**There is a genuine tie.** An input zero gives one in its absolute value. Otherwise suppose there is no tie. At the start of a block the two integers are strictly positive, bounded by $`2^B`$. In particular $`0\le u\le2^B b`$. At stage $j$, the interval $`[0,2^{j+1}b]`$ goes into $`[0,2^j b]`$. At the end $`0\le u\le b`$ and $`0\le2c\le b`$. Avoiding the additional tie makes $c$ positive. The new second coordinate is at most half its predecessor. This contradicts positivity after $`B+1`$ blocks.

Until the first tie the two chosen signed linear forms have determinant of absolute value one. The initial branches only change signs. Each absolute value replaces the first form by a signed shear of it by the second. Taking the minimum selects either $u$ or $`b-u`$. Interchanging forms only reverses the determinant. Hence at the first tie the compared slopes are distinct, including for the minimum (gap $`2u-b`$) and the additional comparison. The paired representation has exactly this row, with possible overall reversal. This argument uses neither a distinct direction per label nor independent copies for different prices.

**Span.** Write $`f_i`$ for the coordinate vectors, and fix any $r$ with $`w_r\ne0`$. For each $`i\ne r`$, the first tied comparison from that pair has a nonzero integral difference supported on $`\{i,r\}`$ and orthogonal to $w$. It is a nonzero integral multiple of

```math
                  b_i=f_i-\frac{w_i}{w_r}f_r .
```

Indeed its coefficient on $i$ must be nonzero. Those $`N-1`$ directions form a basis of $`w^\perp`$. Every exposed difference is orthogonal to $w$. At zero the single-coordinate maxima suffice. This proves literal rank coverage at the bounded prices, even if the definition of genericity might have omitted them.

## Generic failure in the signed problem

Use the signed partition of the [shared face report](../../reports/shared-face.md) at `324856b5f06d2e90139414ca5830974b421de6bf`, with $`b\ge4`$ and $`t\ge3`$. A vector in $`W_\sigma`$ is a linear combination of $`(1,-p_d(x))`$ on this face. Denote the coefficient sum by $h$, and the corresponding weighted sums of $`\theta_q`$ and $`\theta_q\theta_l`$ by $`v_q`$ and $`v_{ql}`$. We show that every such vector supported on at most two coordinates lies on the apex axis.

The singleton entries are $`-(h+\sigma_i v_q)/2`$. If $`\sigma`$ is nonconstant and $`h\ne0`$, each of the $t$ blocks has a nonzero singleton, which is impossible. Otherwise a block with a nonzero singleton has $b$ such entries. Thus all singletons vanish. Within a block each product is a singleton or zero on the face. For two different blocks the entries are

```math
             -\frac{h+\sigma_i v_q+\sigma_j v_l+\sigma_i\sigma_j v_{ql}}4 .
```

For a nonconstant sign all $`v_q`$ and $h$ vanish. For the constant sign all $`v_q=-h`$. In either case a nonzero cross entry gives $`b^2`$ nonzero entries. Spare coordinates vanish. This proves the assertion, including the constant sign case where the apex axis is possible.

By genericity every exposed maximum difference lies in $`W_\sigma`$. Each depends on at most two coordinates, so the whole span has rank at most one. The required $`1+t+\binom t2`$ is larger. Similarly on the smaller $k$-bit pyramid every generic simple wall for a word of weight at least two fails, since the unique required line has support larger than two. Thus a bounded-rational replay can be maximally misleading even with all signs and centers at that precision.

## Common vertices and all extreme rays

Use $P$ for the sum of all the physical maximum polytopes once each, $e$ for the apex, $`H_x=e-c_x`$ for the primitive gaps and $`X=\{w:H_x\cdot w\ge0\ \forall x\}`$ as in [the move criterion](moves.md). Here the dimension is $`N=1+k+\binom k2`$ and the first coordinate is the apex coordinate. For any nonzero tested price $w$ choose a pivot with largest absolute coordinate. Then

```math
                 H_x=\sum_{i\ne r}(H_x)_i b_i+\frac{H_x\cdot w}{w_r}f_r,
                 \qquad \left|\frac{H_x\cdot w}{w_r}\right|\le N .                \qquad (1)
```

Each chosen pair wire has in its exposed face a segment of length at least one in units of $`b_i`$. Its face at $w$ is a segment, since $`w_r\ne0`$ and it depends on just two inputs. Take a small generic perturbation selecting the positive end in the direction $`b_i`$ for the apex index and the negative end for an ordinary index, for every $`i\ne r`$ simultaneously. This is possible by perturbing the nonpivot coordinates with those signs and initially leaving the pivot fixed. The signs are strict, so the remaining ties can be resolved generically. Take a second perturbation selecting the opposite ends. The corresponding vertices $`p_+,p_-`$ of $P$ lie in $`P^w`$.

Each of the $`N-1`$ selected wires is distinct, and the single-coordinate maximum for $r$ can be moved by up to $N$ units opposite to the sign of $`w_r`$. By (1) it follows that

```math
 \begin{aligned}
        p_+-H_x&\in P &&\text{for all }x\text{ with }H_x\cdot w\ge0,\\[0pt]
        p_-+H_x&\in P &&\text{for all }x\text{ with }H_x\cdot w\le0 .
 \end{aligned}                                                                  \qquad (2)
```

The two sign choices use that the apex coefficient is positive and the other coefficients are zero or negative, independent of the word. The moves for different words are alternatives at the **same** vertex. Minkowski addition permits the stated changes of summands and the [load identity](moves.md#exact-load-accounting) realizes each displacement with actual shared predecessors. For equality in (2) both moves stay on the exposed face. Even doubling all input coordinates first preserves these unit inclusions by convexity and rules out odd slopes on every maximum.

Take now $`w\in X`$. The vertex $`p_+`$ has closed normal cone contained in $X$, because it admits every downward move. If $w$ lies on the boundary, $`p_-`$ is uniquely exposed only outside $X$ because at least one upward move is available. Both closed cones contain $w$. This handles a choice of two approaching chambers. The full test controls **every** approaching chamber.

The apex cone $X$ is full dimensional and pointed since the word gaps span. Each extreme ray has a nonzero integer representative bounded in absolute value by $`(N-1)!`$, by cofactors of $`N-1`$ independent active word gaps. Take $`B=N^2`$, for example. Choose one such $`p_+`$ per extreme ray. For these selected vertices alone,

```math
 C=\bigcap_{p_+}\{c:\ c\text{ has height zero and }c-e\in\mathrm{cone}(P-p_+)\}.       \qquad (3)
```

Inclusion of the base follows from (2). Conversely each such move pairs nonpositively with the corresponding ray. The rays generate $X$, so $`c\cdot w\le e\cdot w`$ for all $`w\in X`$, exactly membership of a height-zero point in the base. Equation (3) does not require that the selected normal cones **cover** $X$. Their conic hull suffices. The missing coverage of the interiors is precisely where this family fails. In particular even a proof of high complexity for the intersection in (3) cannot by itself charge the shared graph a comparable cost.

## Scope and replay

This rules out replacing the full price quantifier by all prices of any a priori dimension-polynomial bit budget. It is consistent with the [anchor report's integer certificate](../../reports/anchor.md#an-integer-certificate-for-a-missed-patch) at `2de14f5184095ff3a06eb16240f82d47e2ebc864`, whose budget depends on the graph itself. There is no one finite graph here for unbounded precision. The actual signed cost question and the original parity problem remain open.

Compositions of folds giving many linear pieces are classical, compare Telgarsky, [Lemma 3.8 and Corollary 3.9](https://arxiv.org/pdf/1602.04485#page=8), [published edition](https://proceedings.mlr.press/v49/telgarsky16.html). Here the checks concern an equality on **each** ray of a prescribed size, nonzero integral rows, simultaneous selected vertices and failure on generic signed faces. The same [academic snapshot](contributors.md#controls-comparison-and-coverage) was searched for dyadic folds, integer slopes and rational rays, including citations and references under `arXiv:1602.04485` and the preprint DOI. The PMLR edition has a separate locator, and the academic graph is incomplete. No priority or independent verification claim is made.

[Lean](Mirrors.lean) proves the block contraction, finite forced equality, determinant identities, nonzero shears, coordinate decomposition, remainder bound and pair relation. The reported axioms are at most `propext`, `Classical.choice` and `Quot.sound`. The signed implementation, exposure, support-size argument and normal cone geometry are written proofs. [Exact replay](mirrors.py) traces positive slots through the first equality for all signed pairs at budgets $`0,1,3,6`$, including 16,641 pairs in the last case. It checks 12,308 oriented unit moves at all 624 nonzero integral prices in $`[-2,2]^4`$ for a box of coefficient signs including the word gaps.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B "$D/mirrors.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Mirrors.lean")
node graph/github_math.cjs "$D/rays.md"
```
