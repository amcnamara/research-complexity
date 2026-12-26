# Sharp cost of retaining a rank on one swap

Use the [signed construction (16)–(17)](noise.md) and the [experiment (19)](information.md#experiment) on its program array at fixed opposed branch inputs. Call the predictor $`U_V`$ to distinguish it from the term added in (17). Assume the same signed source and dimensions, with $p$ at least a fixed power of $n$. The test below uses the actual distribution of placements, including the disabled prefix. There is **no** premise about positive circuit hardness.

Fix two ballot words $`y,z`$ of the same weight $l$, with $`g(y)=1`$, $`g(z)=0`$, differing by one swap. Use the point mass at this pair. A mixed weight suffices by connectivity under swaps. For HALF-CLIQUE of threshold $`k\ge4`$ on more than $k$ vertices take the edges of a $k$-clique, then remove one edge and add an edge from the clique to an outside vertex.

Take $E$ equal to the rank of the constructed order after recounting on the entire placed program. One can instead use the global rank, or recount on the corresponding placements within any one central layer, compensating graph weight with ignored pins. All array words occur there and (17) ignores those pins. Require $`B=0`$ for now. Allow any real offset from step 3. Put $`\varepsilon=\mathbb E e_2`$, counting zero on collisions as in (19).

For **any** increasing predictor taking values in $`[0,W]`$, even without a circuit bound, one has
```math
\begin{aligned}
z_0&=\frac{2ap}{b}+\frac{8W}{aH(b-p)},\\[0pt]
\frac{I(\Sigma;V)}H &\ge (1-1/H-\varepsilon)\log_2(1/z_0)-1
\quad (z_0\lt 1).
\end{aligned} \qquad (24)
```
In particular when $`W=n^{1-o(1)}=o(n)`$, the sharp leading cost with vanishing error is
```math
(1+o(1)) H\log_2(n/W) \quad\text{bits}. \qquad (25)
```
The upper bound has polynomial positive cuts. With limiting error at most a constant $`\varepsilon_0\in[0,1)`$ the leading factor becomes $`1-\varepsilon_0`$. Information measures the dependence on the program in this experiment. It is not the size of the signed circuit.

## The lower bound

On a noncollision with $`i\ge2`$, the first block has all its selected bits high except for the enables. The tree has an edge remaining after deletion of the enable vertex, so the trigger in (17) stays high. The branch terms are constant. Raising each enable changes only the answer in the key, from zero to one. Each replacement changes $`\rho`$ by one, taking the answer back to zero at the next address. Thus
```math
E(X^+)-E(X^-)=a . \qquad (26)
```
Indeed we see a fall across each successive address. Even the global list has at most one fall per address step since the two keys there are ordered zero then one. The same reasoning gives positive polynomial cuts of $E$ and $`E+F_\Sigma`$ by selecting suffixes of the original order.

Mark a collision, or a trial with
$`U_V(X^+)-U_V(X^-)\ge a/2`$.
If neither endpoint fails, (26) forces an increase of at least $`3a/4`$ after cancelling the offset. Hence the actual mark probability is at least $`1-1/H-\varepsilon`$. This mark depends just on the setup used in [independent resampling](information.md#comparison-after-independent-resampling), since the pair is deterministic.

In the comparison experiment with an independent measured block, first allow unrestricted injections. The union $`X^-\lor X^+`$ adds exactly two positions to $`X^-`$ in each current cell, the enable and the new one in the swap. Use the nonnegative increase from the start to this union as an upper bound on the positive part of the predictor's gain. This does not require a small test gap.

Conditional on avoiding the reserve, the start and union have uniform subset marginals of sizes $`t'+l`$ and $`t'+l+2`$ in each cell, independently across cells. These fit since $`l\le p-2`$. By [the sweep (15)](cover.md#an-upper-estimate-on-the-same-expectations) the mean increase is at most $`2D_i/(b-p)`$ for the full change $`D_i`$ of the predictor in this turn. Charge $`2/a`$ times that increase to bound the mark off collisions, double to condition on good injections, and add $`2ap/b`$ for collisions. The conditional reserve makes $`\sum_i\mathbb E D_i\le W`$ exactly as in (21). Thus the comparison probability is at most $`z_0`$. [Binary relative entropy](information.md#the-information-cost) gives (24). Since $`aH(b-p)=\Theta(n)`$ and $`ap/b=p^{-2}`$, in the stated regime $`z_0=\Theta(W/n)`$. The additive constant in the logarithm is negligible.

## One disclosed bin per block suffices

Put $`k=\lfloor W/(aH)\rfloor`$. Then $`k=b n^{-o(1)}`$, $`p=o(k)`$ and $`k=o(b)`$. Partition the $b$ positions of a cell into $`d=\lceil b/k\rceil`$ bins with sizes differing by at most one, all between $`\lfloor k/2\rfloor`$ and $k$. For **each** block send just the index of the bin containing the enable of its **first** cell. This costs at most
```math
H\log_2 d = H(\log_2(n/W)+O(1))
```
in mutual information. Let $`U_V`$ equal $a$ times the number of ones in all the disclosed bins of these first cells. Its range is at most $`aHk\le W`$. Its cuts are positive thresholds.

Only the measured first cell affects the change in this count. The enable adds one, and a one can be lost only if the old swapped position also lies in the disclosed bin. The probability of this event is at most $`2k/b`$ by the uniform injection bound and the factor two for good choices. This is an unconditional bound before excluding collisions. The scheme also has collision probability at most
$`p/\lfloor k/2\rfloor+(a-1)p/b=o(1)`$.
Indeed the first enable is uniform within the disclosed bin by symmetry on physical positions before disclosure. The other cells have uniform enables. The reserved copy is independent conditional on the disclosures and past blocks.

Use $`A=E+F_\Sigma`$ with the actual $E$. Choose $`c_0=U_V(X^-)-E(X^-)`$ at setup time. This is possible specifically because the fixed law specifies the start words before the draws. The first endpoint is exact. In every block after the first, off the exceptional event the gain is at least $a$ and (26) gives the second endpoint. Thus $`e_1=0`$ and $`\mathbb E e_2\le 1/H+2k/b=o(1)`$. To allow constant error, independently send a blank with probability $`\varepsilon_0`$ and on that branch use the zero predictor with the same start-offset rule. This costs at most one error there and scales the information by $`1-\varepsilon_0`$.

## Where retaining the rank matters

On this same law **fresh tests need zero information**. For each current cell AND its enable with the bit that is one only in $y$ among the two words. Let $A$ be the OR of these predicates on the current block. With $`E=B=U_V=c_0=0`$ this classifies every pivot and has no endpoint error. All predicates were fixed before sampling the pairs.

Even retaining $E$ while allowing the extra positive term in (19) changes the test. Add $`B=7K`$ times the old swapped bit of the first current cell. It loses $`7K`$ from start to end, covering any possible rise in the supplied rank. With $`A=E+F_\Sigma`$, the zero predictor and an offset making the start exact, both endpoint tests pass. This is one-sided agreement only. Thus (24) is sharp for predicting the supplied rank itself. It does not rule out the supervisor's freedom to change the negative predicates or the use of a new signed order.

## Checks

[Swap.lean](Swap.lean) verifies forced rank changes, the two endpoint inequalities, charging a mark by the union, the two-step boundary identity and the bin payment. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [swap.py](swap.py) checked 504 sweep cases with 99,654 marked comparisons, 442 posterior bin bounds and 7,399 pivot comparisons. In 3,240 seeded placements the predictor covered 2,774, missed 397 and encountered 69 collisions. The general program argument, probability and asymptotics are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Swap.lean")
python3 -B "$dir/swap.py"
node graph/github_math.cjs "$dir/swap.md"
```
