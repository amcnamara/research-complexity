# Exact small ranks and checks

[finite.py](finite.py) uses only the Python standard library. Run from the checkout root with

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-square-rank/finite.py
```

These examples test actual ranks and the direction of the constraints. They are finite controls. They do not assert simultaneous polar expansion at growing sizes.

## Two labels and the change to a lift

For one trit and two labels, specify any two directed off-diagonal trits and let both diagonal trits be zero. The [support and opposite minima](compression.md#resources-and-products) here are the same at all block sizes after normalization. If a directed off-diagonal block is forced zero, a block triangular minor gives two. If neither is forced zero, repetition of one identity block gives one. On the lift the opposite minimum is always two. Some distinct pair is reached, giving the triangular lower bound, and equality of the underlying labels alone is a feasible matrix of rank two. Indeed a reached cell with the same underlying label has equal shifts by the zero diagonal. Thus the actual triples of support, opposite and lifted opposite costs, with their numbers of occurrences, are

```math
(1,2,2)\times 1,\qquad(2,2,2)\times4,\qquad(2,1,2)\times4 .
```

For all nine choices the script checks every scalar assignment over four elements. It also gives a generally noninvariant filling for each lifted pattern, checks the reindexed direct sum and verifies the character rank sum and, in the opposite case, the identity decomposition of [formula (3)](compression.md#eliminate-the-shifts-without-losing-a-factor).

## A directed example and all its diagonal choices

On three paths use $`Q(x,y)=\sum_{i=1}^3 x_i(1-y_i)`$ over the ternary field. Products of affine forms can use two squares each, or one can first use a path's enabled switch for the constant one in this pinned example. All diagonal words are reached. The relation is inclusion of supports with one additional ordered pair from the full set to the empty set. The full support minimum is seven. Discarding zero leaves a triangular minor in the natural binary order. Conversely one may join the two extreme labels by an all-ones block and use separate diagonal ones everywhere else. The opposite minimum is four. A maximal chain gives the triangular lower bound, attained by equality of cardinalities alone. These lower bounds work also for normalized block costs.

The script verifies those witnesses and the support minimum on all 255 nonempty subsets. In each case the same lower bound works by deleting zero only when both extremes occur. The best ratio $`K/h`$ is two, attained just on the two extreme words, while the full ratio is $`8/7`$. The presence of every diagonal is insufficient to justify optimizing only the full support matrix.

## Masks and mixed answers

* For every invertible two-by-two ternary matrix and all four-color column assignments, 768 cases in total, the check finds an invertible matching-color mask and checks the average rank moment of [inequality (9)](bias.md#the-rank-retained-by-differences).
* It also tests [inequality (8)](bias.md) for every binary quadratic sign on four bits against those mixed matrices with zero pure terms. The largest squared absolute mean in the 98,304 cases is $`181/256`$. The squared numerator is evaluated exactly by the norm of an integer combination of complex cube roots.
* For [the three-list test](offsets.md#three-sets-of-answers-at-a-fixed-difference) take 12 positions numbered from zero. Write $`e_i(x)=1-2x_i`$. Use the sum of $`e_i(x)e_{i+1}(x)`$ at $`i=0,2,4,6`$ and $`e_i(y)e_{i+1}(x)`$ at $`i=8,10`$. Flip positions $`4,6,8,10`$. The three replies are an invertible ternary linear combination of the sums on the three consecutive groups of four positions. Each group has all three possible sums even with any one bit fixed. All 648 classes defined by a fixed index, a bit value there and the three trits are nonempty. Their sizes are $`32,64,128,256`$. As in the directed example the affine constants can use a pinned switch.
