# An optimal-order physical price for the two-mask benchmark

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate on the [signed grid](../../../../MODEL.md). Write $`k=3r`$, $`d=\binom k2`$, $`W=dJ`$, $`N=2dW`$ and $`H=2^W-1`$.

For the subproblem requiring zero and every mixture on at most two masks, the price with [true shared squares](fold.md) is $`\Theta(N)`$. In fact we accept exactly these arrays, with variable mass, using at most

```math
                    8N+48d+8k+4                                  \qquad (1)
```

physical inequalities. The same upper bound holds when the nonzero mass is fixed. The lower bound needs only the pure masks at any one integer mass between one and $H$. This is the very benchmark forcing exponential cost with shared affine statistics in [the earlier result](../cc-marginal-selected/edge.md) at `444d1c3faa4b2356e69dde18490cc2284ad648cb`.

## Finding one pair of distinguishing labels

Use [the readout](fold.md#recovering-all-the-bits-privately) at `d0faf82aba65b9a986cc34aa05ff2e052a62db39`. All subsequent variables are private in its central block. Make the support graph with adjacency bit $`g_{ij}=\mathbf1[Y_{ij}\gt0]`$ for each pair. A vertex is active if incident to some edge. Put its active bit on the diagonal, making each active neighborhood closed.

Choose the first pair $`i\lt j`$ of active vertices with no edge between them. If none exists choose the first active vertex alone. If that also fails choose nothing. The neighborhoods of the chosen vertices define up to two sets $A,B$, using an empty set at an unused position. For an actual two-mask law with both masses positive, the support graph is exactly the union of the two cliques. Distinct masks of equal size have nonempty differences both ways, so there is such a pair. Each such pair has one vertex exclusive to each mask, in either order. The closed neighborhoods thus recover both masks. With one mask we recover its single clique. This uses no minimum separation between weights.

Write $`f_A,f_B`$ for the two occupancy bits. Require the sizes of the sets to be $`r f_A,r f_B`$. Use two private real variables with $`0\le a\le H f_A`$ and $`0\le b\le H f_B`$. Require

```math
                Y_{ij}=a\mathbf1[i,j\in A]+b\mathbf1[i,j\in B]
                      \quad(i\lt j).                              \qquad (2)
```

The right side uses products of a bounded variable with a forced bit, described below. For a fixed mass $M$ add $`a+b=M f_A`$ to include zero. On a genuine input each positive component weight is at most $H$ by any pair in its mask. Thus the recovered sets work with their true weights. Conversely the cardinalities, bounds and equations give a genuine representation with at most two masks. In particular no choice of fractional weights or auxiliaries can accept a forbidden input. The weights in (2) need not be shared.

## Physical count

Each AND of previously forced bits $x,y$ uses $`0\le z\le x`$, $`z\le y`$, $`z\ge x+y-1`$. OR costs the same by complementation. At binary inputs the output is forced. NOT, constants and copying need affine equations only.

* Edge support uses $`d(W-1)`$ OR gates. Active bits use $`k(k-2)=2d-k`$ OR gates.
* Use two AND gates per pair for its candidate bit. Append the $k$ single active bits after the pair candidates. Prefix ORs cost at most $d+k$ gates. Their consecutive differences, starting at zero, select at most one index. Sum these differences by first or second vertex to get selector bits for each position, with a single candidate contributing only to the first position. Summing each position's selectors gives its occupancy.
* The two neighborhood vectors use $`2k^2=4d+2k`$ AND gates and equations summing the selected rows. In each position at most one row is selected. Within-set products for (2) take $2d$ more AND gates.

Thus at most $`dW+10d+2k`$ such gates are used. For a product $`w=at`$ with a forced membership bit $t$ use $`0\le w\le Ht`$ and $`a-H(1-t)\le w\le a`$. The weight bounds and these products cost $`4+8d`$ inequalities. Including the $6N$ readout cost with its external cube gives (1). There is no enumeration of private branches with uncharged common decisions. The extra coefficients have $`O(W+\log k)`$ bits, including any admissible integer mass, and the sparse arrays can be listed in $`O(N(W+\log N))`$ bit operations given the widths. Each supported fixed mass for two positive components is at most $2H$.

At fixed mass $`1\le M\le H`$, for every edge there is a pure mask missing it. Varying one cancellation bit there gives the equal-bit direction within the two fields. These $dW$ independent directions in the affine hull force at least $`dW+1`$ inequalities by [the bounded projection argument](fold.md#one-copy-of-the-supplied-lift). With variable mass we also have the full $N+1$ lower bound. These are physical prices for real polyhedra.

## Tests and first limit

[switch.py](switch.py) checks all 84 pure three-element masks on nine labels and every distinct pair with four weight choices, 13,944 tests in total. They include $`1:2^{512}-1`$ and 6,972 checks with signed cancellation through the physical fold. Another 3,486 tests keep the support bits fixed but alter one pair weight. They fail the reconstruction equations. Both equal-pair parity laws are genuine and **missed** by this branch. Thus support alone would be unsound, and the branch does not supply full completeness. For example, already the equal mixture of three pairwise disjoint masks has three nonempty support components. The [general simulation](fold.md) still applies to any supplied lift covering them.

[Switch.lean](Switch.lean) checks the exclusivity and neighborhood implications and the real-weight product. Lean 4.19 at trust zero uses no axioms for exclusivity and only `propext`, `Classical.choice` and `Quot.sound` overall. The circuit count and assembly are manual. The two-label criterion is inherited from [the paid union](../cc-marginal-selected/edge.md#the-cost-of-switching). The deterministic choice from the recovered graph and matching size order concern this new interface. No priority or independent review claim.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-quadratic
python3 -B "$D/switch.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Switch.lean")
```
