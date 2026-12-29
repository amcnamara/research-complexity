# Width and probes on truthful physical addresses

## One description before placement

Use [the product realization](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/products.md) with **the auxiliary graph from [the order bound](orders.md#choose-the-wiring)** substituted for its earlier graph. Its core has $`2l`$ vertices, degree $`\Delta`$ and $`E=\Delta l`$ edge positions. With the optional star added let the totals be $n$ vertices and $f$ edge positions. Write $`p(x)_{uv}=x_u x_v`$. The local construction uses only the endpoint names of each edge position, so parallel copies present no problem. The older matching lemma for a single cut is unused.

Use all 26 modes of the [proposal construction](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/products.md#proposal-construction), in the order of the [comparison table](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/Cover.lean). In particular the fields $`(c,g,r,s,U,W,Z,Q,T,h)`$ have lengths

```math
(1,1,5,1,n,f,f,n,f,3),\qquad m=11+2n+3f=\Theta(l).
```

The flag comparisons use products in place of parities. The graph of local proposals has locality eleven. With one bad row prescribed in advance, hardwiring its mode saves five names. The source is valid and all endpoints are blue. Copied zero padding above the payload on the chosen words, with the maps copying that field everywhere, can fill intervening sizes. For example the explicit construction takes $`l=s_0^2`$ for $`s_0`$ a multiple of 16 and successive vertex lengths differ by $`O(\sqrt m)`$.

The two whole-cube involutions change physical fields at the positions of the payload shifted up four bits on each axis. Both use

```math
Y_U^*=Y_U\oplus X_U,\qquad Y_W^*=Y_W\oplus X_W,\qquad Y_Q^*=Y_Q\oplus X_Q .
```

The linear change $`H_2`$ leaves everything else fixed. The other change $`H_3`$ also sets $`Y_T^*=Y_T\oplus p(X_Q)`$. The respective row bounds two and three hold in both directions. Both fix zero, the first bit, the selector and every supplied rim position. Thus each defines a rule before the length or content of that suffix is known. The star makes a single control occur linearly often in $`H_3`$ and is optional.

## Embed the two laws

Choose any fixed placement missing row $r$. On the words below the true 144 observations differ exactly in the positions of that row between the two verdicts. Consequently **all** supplied bits have one fixed simultaneous value for the entire experiment. The [physical realization](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/products.md#physical-word) verifies the corners, signs, arrow tests and directions. Here are the substitutions relevant to the order bound.

* **Diagonal rows** (all except $`2,5,10,13`$). Under either change take equal tile indices, $`U=x`$, $`W=Q=T=0`$ and $Z$ all ones for a moving mate or zero otherwise. On the conditional modes the extra arrow is mutual just at $`p(x)=0`$. On the moving modes a nonzero product shifts the mate out of the window. Only $`X_U=x`$ varies physically. Membership means a selected edge is present for $`r=3,4,11,12,22,23`$, absent otherwise.
* **Crossing rows** $`2,5,10,13`$. Under $`H_3`$ take $`Q=x`$ on both axes. Use $`U=W=Z=0`$ and $`Y_T=X_T\oplus p(x)`$, with $`X_T`$ all zero for the first two rows or all one for the last two. The indices agree just at independence. Any violation separates them by at least eight in the required order. Now $`Y_T^*=X_T`$ and the only varying positions are $`X_Q=x`$. Membership means absence of a selected edge.

In both cases $`x\in\{0,1\}^n`$ ranges freely. The tag absorbs the possible unit carry in the vertical coordinate. No second copy of the data occurs elsewhere in the whole physical address. For this row take the images of $`P_0,P_1`$ under the indicated map. The row and layout determine these images before the coins. This is where a guarantee on every eligible completion is used. The words have genuine corners, selectors and observations. No behaviour on wrongly supplied bits is needed.

For the rows indicated, [(5)](orders.md) therefore forces

```math
\mathbb E D + \mathbb E\log_2 w=\Omega(m).
```

In particular at zero repeats the worst width is $`2^{\Omega(m)}`$. This is tight in the exponent since storing the whole word in one pass and using a final lookup takes $`2^{O(m)}`$ states. That lookup may have exponential description size.

## Probe cost even when the width test does not apply

A separate argument works on **all 26 rows under either change**. Consider a legal base word and legal alternatives with opposite verdicts, each differing from the base in just one distinct physical position. Couple the entire random tape on a pair. If that position is never read on the base, the outputs agree. The probability of the base verdict must fall from at least $`2/3`$ to at most $`1/3`$. Thus on the base the visit probability of each such name is at least $`1/3`$. Summing charges the expected number of distinct probes, even with early stopping.

* For a missed diagonal row take all old right-shore bits one, all other vertex bits zero, including the star centre. Turn on any one of the $l$ old left vertices. A product becomes one. This only flips that vertex's physical bit. Exchanging shores gives a second base.
* For a missed crossing row use $`Q=0`$, making $`H_2`$ and $`H_3`$ identical here. Start at $`Y_T=X_T`$, with the same extreme as above. Flip any single vertical $T$ bit. This gives the required direction and separation for the [band comparison](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md#four-tests-by-crossing-the-diagonal). The arrow just pairs the two bands at a common payload, independently of all flags. The two truthful pictures depend on equality versus this order of the indices. In particular the products do **not** have to supply the flipped bit. The physical word differs only there.

The expected distinct probe counts are therefore at least $`l/3`$ and $`f/3`$, respectively, on at least one word. This includes the affine fourteen-bit placement even when its width is constant. In contrast a placement meeting every row has [a constant-probe test](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md). Counting total probes across a predeclared full pass gives the full length as usual.

[Probes.lean](Probes.lean) proves the finite weighted summation from the coupling inequalities. [probes.py](probes.py) checks the actual one-position changes and every simultaneous rim difference for both changes on a small core with parallel copies and a star.
