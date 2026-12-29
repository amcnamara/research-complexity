# A common chain for all balanced partitions

The incidences in [the reuse comparison](opposition.md#count-the-same-gates-across-the-choices) can be witnessed on **one** set of task words, with a single choice of the donors, even for all exponentially many balanced partitions into two lists at once. The next lower statement applies to arbitrary circuits with a product as in [the grid proof](grid.md#conditions-on-the-tests). It uses neither the new implementation nor particular equations.

Use $`m=\Theta(P/\ell)`$ tasks and the same $D+1$ bins for all tests. Assume $`\log_2(D+1)=o(m)`$, since otherwise a subsequence already needs order $m$ NOTs. Write
```math
        t=\left\lceil4\log_{7/6}\big(2(m+1)(D+1)\big)\right\rceil .
```
At each sufficiently large order one can choose donors and a single reinstatement chain such that all of the following hold.

1. Every vertex of the chain has a different bin from each neighbor in the whole donor cube. In particular all $m+1$ vertices have distinct bins.
2. In **each** bin visited between ranks $`\lceil m/4\rceil`$ and $`\lfloor 3m/4\rfloor`$, at least $(m-t)/2$ distinct ordinary gates in the clamped prefix first join a singleton task to another component. This counts through the split digit as before. Internal gates can be used again elsewhere. At any cut count those outside the paid set against this same requirement.
3. Use either side of any balanced partition as one axis, with its order inherited from the chain. For all but an $`\exp(-\Omega(m))`$ fraction of the balanced partitions, **in every one of those middle bins** at least $(m-t)/8$ of its indicated gates are mixed with a changing pure input on this grid, counting both axes. Each individual indicated gate in a fixed bin has this property on at least half of all balanced partitions.
4. In the case $D=O(m)$ the common grids give the order of (13) for the joint implementation even with all demands and their realization held fixed. No separate donors, permutation settings or elimination orders are needed to witness reuse across these cuts.

## Find one chain

Draw the donors independently as in [the neighbor argument](grid.md#almost-every-point-has-strict-neighbors). Choose a uniform random permutation of the tasks, independently. The chance of a bad neighbor at any chain point is at most $`2m(m+1)P^{-4}`$ by conditioning on the permutation. This gives the first property with high probability.

Fix the donors for the next estimate. In a bin clamp through its split digit on the whole donor cube. One may drop every function constant there, then discard gates no longer needed. Join components of the remaining wires as in [the component count](grid.md#connected-components-of-the-computation). Use syntactic supports on this reduced DAG. For each axis still isolated, the common prefix and one specified value of the split digit restrict that axis to some subset of its two possible values independent of all other axes. On the lower half, a good member must take the largest allowed value on **every** isolated axis. Otherwise an increase in just this bit keeps the prefix and the split digit, and still meets the lower threshold of the bin. On the upper half take the smallest allowed values. Either argument suffices for a single label.

Thus if at least $t$ isolated axes remain, good points have one of at most two designated patterns on a fixed set of $t$ bits. The patterns and the set may depend on the donors and bin. A uniform middle rank point has probability at most $`(6/7)^t`$ of any particular pattern. Reveal the bits in order, sampling without replacement. At most $3m/4$ of either kind are available and at least $7m/8$ slots remain since $`t\le m/8`$ eventually. Conditional on the donors, each such rank of the random chain is uniform. Union over both patterns, bins and ranks costs at most $`2(m+1)(D+1)(6/7)^t=o(1)`$. Together the two estimates give one choice with the first property and fewer than $t$ isolated axes at every middle bin visited.

## The same physical gates

At a task's first merger one gate input has support consisting of just that task. In the reduced positive circuit that input is nonconstant, hence changes between the two task settings. A gate accounts for at most two such tasks. This proves the second assertion. For each indicated gate select a formerly isolated task on one input and any task from the support of the other input. These pairs form a forest. In order of execution each pair joins two components that are still separate, even when all previous mergers are considered.

The chain occurs in the grid of every partition with the indicated orders. Each restricted grid runs from the common bottom to the common top. Every nonconstant positive wire on the cube therefore remains nonconstant on the grid. The selected singleton input still has a change. Whenever the selected pair is split the gate is mixed by its syntactic paths, with no new simplification required. A uniform ordered partition with one part of size $`\lfloor m/2\rfloor`$ splits any fixed pair with probability at least $1/2$.

First use independent fair colors. On any one forest the cut indicators are independent fair bits because the root colors and edge differences determine the coloring bijectively. For a forest of $g$ pairs with $Z$ cut, Markov's inequality on $`2^{-Z}`$ gives
```math
      \Pr[Z\lt g/4]\le (2^{1/4}\cdot3/4)^g .
```
Conditioning on balanced colors multiplies this upper bound by at most $m+1$, by maximality of the central binomial coefficient. A union over the at most $m+1$ visited bins proves the third assertion. This counts occurrences of changing supplies. Two such supplies might change at the same grid position, so it would be invalid to infer as many different positions.

For the fourth assertion fix the common realization (10) of [the hard product](opposition.md#private-and-shared-solutions), and use $`D_*`$ in place of $D$. The argument also applies to the simpler two opposite lists on identical demands. Use the first axis for the charge in every bin. In each indicated pair the probability the singleton is on that axis and the other task outside it is at least $1/4$. Hence summed over all balanced tests and divided by the bin count, the gate fractions in (4) have total at least
```math
      |\mathcal I|\,
      \frac{(\lfloor 3m/4\rfloor-\lceil m/4\rceil+1)(m-t)}
                   {8(D_*+1)}=\Omega(m|\mathcal I|).
```
The same light-gate calculation as in (13) now gives the claimed number of distinct shared gates. The fixed chain itself can run in either direction. There is no claim that one donor cube gives strict neighbors on every point of every possible grid. Nor must the same gate be charged in different bins. The proof separates reuse across **cuts** from reuse across **labels**.
