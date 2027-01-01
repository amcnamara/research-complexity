# How many copies suffice for one fixed choice?

The [construction and price bound](proof.md) at `5baad2cd23979744cea051a0741156baa94530a1` use $`(d+1)R+1`$ copies. **Replace this by $`m=dR+1`$ throughout (1)–(8).** The price coordinates have a fixed positive sum. This removes the cost of one support-value coordinate from the selection argument. Here $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$.

## A sharp form of the selector

At a fixed physical vertex take all rows with at most $R$ losing components. Suppose their sets of losing indices cover the $m$ indices. Choose a finite minimal subcover, with rows $`w_1,\ldots,w_b`$. Finiteness follows by first picking one witness per index. Each row has a private index, covered by it alone among these rows. Let $`z_i`$ be the component vertex at that index and $`h_i=h_E(w_i)`$. Thus

```math
 h_i-w_i^\top z_i=\Delta_i\gt0,\qquad
 h_j-w_j^\top z_i=0\quad(j\ne i).
```

If $`\sum_i c_i w_i=0`$, taking coordinate sums gives $`\sum_i c_i=0`$. Evaluate the relation at each $`z_i`$ to obtain $`c_i\Delta_i=\sum_j c_j h_j`$. A nonzero common value would make all coefficients strictly of the same sign. A zero value makes every coefficient zero. The rows are therefore independent. Now $`b\le d`$, so the union covers at most $dR$ indices, a contradiction. This proves (5) with the smaller count, even if the qualifying row family is infinite. In particular the radius-one lift costs at most $`(d+1)p`$, and the width is still at most $d+p$ for flags.

[PrivateRows.lean](PrivateRows.lean) proves independence and the complete selection step for an arbitrary normalized linear mass and weak upper bounds. Take the mass functional to be the sum divided by $`\binom r2`$. Both trust-zero axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

## Actual edges can exhaust every candidate

The following adverse case concerns selecting one original component that wins at every required row of a column. It gives no lower bound on comparison width under arbitrary redesign.

For any $`R\ge1`$ take $m=dR$, $`E=\mathrm{conv}\{e_i:1\le i\le d\}`$ the coordinate simplex in pair space, with $`\ell(e_i)=i`$, $`t_j=j`$ and $K=0$ in (3). For each pair $i$ there is a legal price $`w_i`$ exposing exactly the simplex face omitting $`e_i`$. Assign total probability $`2r/(k+1)`$ uniformly to masks hitting that pair once and the rest uniformly to masks missing it. Its coordinate at $i$ is zero. Each crossing pair has frequency

```math
 \frac{2r}{k+1}\frac{1}{2}\frac{r-1}{k-2}
 =\frac{\binom r2}{d-1}.
```

All pairs disjoint from $i$ have that same frequency by symmetry and the fixed coordinate sum.

There is one physical vertex $q$ with $R$ consecutive copies of each basis vertex in increasing order. Indeed, an ambient exposing functional can give copy $j$ the scores $`b_i+ij`$ at $`e_i`$ by negating the intercept vector in the pair block and putting one in the unused slot. Set $`b_1=0`$ and $`b_i-b_{i+1}=\beta_i=iR+1/2`$ for $`1\le i\lt d`$. Consecutive score differences are $`j-\beta_i`$ in the direction of increasing $i$. The ordered breakpoints give exactly those strict winners.

For $`i\lt d`$ slide only $`\beta_i`$ left by $R$ while keeping the other breakpoints fixed. It crosses exactly the $R$ integer positions of block $i$, replacing those copies by $`e_{i+1}`$. For $i=d$ slide $`\beta_{d-1}`$ right by $R$ to replace the last block by $`e_{d-1}`$. At each crossing precisely one copy ties between two adjacent lines. Its segment plus the fixed points in all other copies exposes a physical edge. Breakpoints can coincide at the endpoint only at a half-integer, where no copy ties. The final vertex wins at $`w_i`$. There must be at least $R$ steps to any such winner, since the initial $R$ copies of $`e_i`$ all lose. Thus $q$ is required at distance exactly $R$ for each of the $d$ rows. Whichever component is selected, one of these rows excludes it. Even a single common point of $E$ winning on all these rows is impossible.

The argument tests the physical graph after using the extra slot. It does not infer that the flags body needs that many copies, or that an arbitrary predictor must select a common point.

## Exact finite replay

[check.py](check.py) tests both sides at $n=36$. In the simplex case it checks all 36 laws directly on the masks, with denominator 350. For $R=1$ and $R=2$ it recomputes the maximizing faces at every half step of each of the 36 slides, including the edge exposures.

For a separate test take a square in two active price coordinates $`(2w_{12}-1,2w_{13}-1)`$. These are linear readings because the sum of pair frequencies is fixed. The corresponding two coefficient vectors are independent. In these coordinates with one extra singleton, take segment generators $`(1,0,j)`$ and $`(0,1,2j)`$ for $`0\le j\lt m`$ with $`m=3R+1`$, testing the original bound in dimension two. The extra case adds the segments $`(1,0,0)`$ and $`(1,1,1)`$. One is parallel to a copy generator. Scale the whole sum by $`\lambda=2^{72}`$.

The check enumerates the graph from physical supporting faces. A facet has two independent perpendicular generators, so a signed cross product gives its normal. For each facet and each generator in it, the two in-plane perpendicular directions expose edges parallel to the generator. Resolving the remaining ties toward both endpoints enumerates the graph without presupposing the copy rule. The program identifies endpoints by all three summed coordinates, checks uniqueness of decompositions, and measures distance by simultaneous search from all winners. Each graph has degree above three somewhere and distinct vertices with equal visible projection. Joint edges move both a copy and the extra summand.

The four masks are 145, 135, 124 and 123. Their laws in the replay include ties, different correlations at the same margins and nonzero axis prices as small as $`2^{-59}`$. The 2,048 assignments to all relevant bits reduce to 28 distinct profiles of the four pure losses. Counts include multiplicities. Bits ignored by all objectives are suppressed. Before evaluating the 43 laws, each vertex selects one copy using all nine possible sign patterns.

On this restricted domain take $`H=M+\sigma T_{v_s}`$, with $`\sigma=-1`$ if every pure loss of the word is at least two, zero if all are zero and one otherwise. This is nonnegative because $`0\le T_{v_s}\le 2`$, and tests both signs of prediction error. Formula (7) uses $C=1$. Check its width explicitly with the four probabilities, the positive and negative parts of the two prices, and two analogous slots per extra segment. For the square, the slots for one vertex $v$ have column coefficients $`g(v)=(1-v_1,v_1,1-v_2,v_2)`$. Their combined coefficients are $`\lambda\sum_j g(v_j)-(1-\sigma)g(v_s)\ge0`$. This test of the substitution, including the relative tolerance $`2^{-71}`$, uses integer arithmetic after clearing denominators.

| Radius | Extra segments | Vertices | Edges | Joint edges | Width used | Required losing entries | Of these, with a tie among winners |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 46 | 80 | 0 | 8 | 524,288 | 327,680 |
| 1 | 2 | 60 | 106 | 12 | 12 | 573,440 | 442,368 |
| 2 | 0 | 124 | 224 | 0 | 8 | 1,540,096 | 1,048,576 |
| 2 | 2 | 150 | 274 | 18 | 12 | 1,703,936 | 1,343,488 |

The replay passed on 33,464,320 paired entries counting multiplicities. Each graph also had strictly unpaid distant losses at words with zero word loss. A separate equal-slope parallelogram check exhibits a single edge changing every copy. These are author controls on small examples. The all-law result rests on the proof, and independent review of this transfer remains open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-losers
python3 -B "$d/check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/PrivateRows.lean")
```
