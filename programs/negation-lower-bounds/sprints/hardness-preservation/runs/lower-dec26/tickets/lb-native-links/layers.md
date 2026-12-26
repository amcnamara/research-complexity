# What an escape at high prices would imply

The logarithmic **per-component** bound on expected weight gain for arbitrary slack is equivalent, allowing changes of polynomial degree, to a positive upper bound on logarithmic bands for subcubic bipartite matching. This equivalence concerns the local bound. A long list would need much more. In fact nearly its entire forward mass could be coupled at **two close weights with expensive separation**, as made precise below. Intervening links still constrain the same native laws.

## Transport between hard cells

Fix a forward component, with $m$ active flags. Partition its yes support into $u$ cells and its no support into $v_0$ cells. The partitions can be arbitrary. For a pair of cells ask for one positive binary circuit accepting all words of the first and rejecting all words of the second. There is no off-cell specification. Allow completely different circuits for different pairs. Join two cells if **no** such separator of size at most $T$ exists.

Suppose the forward gap at price $s$ is at most $`\epsilon`$ and
```math
s\ \ge\ u v_0(T+1)+u . \qquad (13)
```
Then there is a coupling of the two cell laws placing mass at least $`1-\epsilon`$ on joined pairs.

To prove this, take any set $I$ of yes cells and let $`B(I)`$ be its no neighbors. For each $`i\in I`$, AND the cheap separators against all no cells outside $`B(I)`$, then OR the results over $I$. Empty operations use the appropriate constants. This single circuit fits (13), accepts throughout $I$ and rejects throughout the complement of $`B(I)`$. Hence for the cell weights $`\mu,\nu`$,
```math
\mu(I)\le\nu(B(I))+\epsilon .
```
For completeness maximize mass transported along joined edges with row and column sums at most the prescribed masses. A maximizer exists by compactness. From the unsaturated yes cells follow all joins forward and positive transports backward. Every reached no cell must be saturated, since along a simple path to an unsaturated one we could increase the value. If $I$ is the set of reached yes cells, all transport into $`B(I)`$ is from $I$, and none from $I$ goes elsewhere. Thus all missing mass is $`\mu(I)-\nu(B(I))\le\epsilon`$. Couple the two residual masses arbitrarily. This works also with real probabilities.

One can sample words conditionally inside the paired cells, preserving the two original laws. There is **no** assertion of a small directed gap for the conditional laws. The cost property of a cell pair is about its supports. This distinction permits both the coupling and the minimax step below.

## Two close weights across almost the whole list

Take cells of constant active weight, subdividing further if desired. Let (13) hold for each component, and $`T\ge 2m^2`$ so that every weight threshold fits. A joined pair has yes and no weights $`a\le b`$ since a decreasing pair has a threshold separator. For any integer $`e\ge1`$, call a joined pair far if $`b-a\ge e`$. The component's expected flag gain is at least
```math
e\,\Pr[\text{far}]-m\epsilon .
```
Even on arbitrary subdivisions all decreasing mass is at most $`\epsilon`$, without paying an error per cell. For arbitrary mixture indices, at fixed $N$ the host, projection and cell supports have only finitely many possibilities up to names. One may merge identical such data, averaging both conditional laws and preserving their gap, and work on the finite mixture.

Use the native multiplicity and intervening wire costs from [(4)–(5)](hall.md#total-cost-at-native-length). For the couplings just constructed, sampled over a uniform forward link and its component, this gives
```math
\Pr[\text{joined},\ 0\le b-a\lt e]\ \ge\ 1-\epsilon-\frac{N/K+2N\epsilon}{e} . \qquad (14)
```
The proof never changes an interior native marginal. The couplings need only quantify a property of the forward cells.

For example take $`J\ge1`$, $`A\gt5`$, $`s=\lfloor N^A\rfloor`$ and one cell per weight. Use $`T=\lfloor N^{A-3}\rfloor`$. If $`K/(N/\log N)\to\infty`$, take $`e=\lceil\sqrt{(N/K+2)\log_2 N}\rceil`$. Then $`e=o(\log N)`$ and the lower bound in (14) tends to one. This is stronger than finding one hard interval on one host. It even holds after arbitrary prescribed polynomial subdivisions at a correspondingly higher polynomial price.

At each joined cell pair one can obtain **new** hard laws supported within those cells. For desired price $p$ and gap $`1/z`$ with $`z\ge1`$, it suffices that
```math
R=\lceil8(2m+1)z^2\rceil,\qquad Rp+2R^2\le T. \qquad (15)
```
This is [the two-position specialization of the finite converse (3)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications). Indeed, if every pair of laws has gap at least $`1/z`$, finite minimax gives a random positive test with expected drop at least $`1/z`$ on every point pair. By Hoeffding and a union bound over at most $`2^{2m}`$ pairs, some $R$ tests give strictly more votes to every yes word than to every no word. Thresholding these votes costs at most $`2R^2`$ in addition to their gates, contradicting the join. These new laws need not compose with either neighboring link.

For these new laws a single [profile](profiles.md) of fixed group width and allowance $`C\log_2 N`$ captures at most $`1/z`$ of the corresponding sign if $p$ pays (10) for $`d=\max(1,b-a)`$. Indeed the profile test at $a$ rejects **all** no words at $b$ and accepts the fitting yes words. Dualize for the other sign. Thus for escapes at arbitrarily high fixed price degrees, one can extract close pairs simultaneously avoiding concentration on either sign, even with any prescribed inverse-polynomial error. In the case $`b-a=o(\log N)`$ the exponential factor in (10) is $`N^{o(1)}`$ for fixed $C$.

## An exact criterion for the per-component argument

Consider the following two assertions, both uniform over all sufficiently large lengths. Hosts in both have maximum degree three on both shores, a perfect matching and all flags essential.

1. **Bands.** For some fixed $`c,B\gt0`$, on any such host with $m$ flags every interval of at most $`\lfloor c\log_2 m\rfloor`$ consecutive weights has a single positive circuit of size at most $`m^B`$ agreeing with matching there.
2. **Gain.** For some fixed $`\gamma,A\gt0,\ J\ge1`$, on every native order, every one-component forward pair as in [the model](hall.md) at price $`\lfloor N^A\rfloor`$ and gap $`N^{-J}`$ has expected **native** gain at least $`\gamma\log_2 N`$.

**Bands implies gain.** Enlarge any host with $`m\le N`$ to exactly $N$ flags using disjoint forced single-edge components. These flags are essential. Set them all high to recover the old host with a fixed weight translation. This matters even for hosts much smaller than $N$. Apply (13) to weight cells with $`T=\lceil N^B\rceil+2N^2`$, $`e=\lfloor c\log_2 N\rfloor`$. A pair with $`0\le b-a\lt e`$ is cheap by translating the interval from $a$ to $b$. Every joined pair is far. Hence the native gain is at least $`e(1-\epsilon)-N\epsilon`$, including repeated flags. A sufficiently large fixed $A$ suffices for every fixed $`J\ge1`$. In particular we obtain the ceiling on every list at those prices by summing and charging the intervening wires.

**Gain implies bands.** Given a host with $m$ flags take $`v=8m`$, $`k=4m`$, $`N=\binom{8m}2`$. The star with one selector, a leaf per flag and $`k-h-1`$ universal fillers fits, isolating unused vertices. Leaves are compatible for disjoint host edges. Every flag occurs exactly once, so native gain equals active gain.

Take an interval of at most $`\lfloor\gamma\log_2 m\rfloor`$ weights. For each yes weight $a$ and no weight $b$ in this interval, **every** pair of laws supported there must have directed gap greater than $`N^{-J}`$ at price $`p=\lfloor N^A\rfloor`$. Otherwise its native gain $`b-a\lt\gamma\log_2 N`$ contradicts gain. The star preserves the exact prices by substitution. With $`z=N^J`$, (15) supplies a polynomial separator of the two entire layers, with constants independent of the host. Empty sign classes use constants. AND over no weights for each yes weight, then OR over yes weights as in (13). This gives one polynomial circuit for the interval. The degree absorbs $`N=\Theta(m^2)`$ and the polynomial assembly cost, proving bands.

## Scope of the obstruction

Thus if every fixed sufficiently high degree permitted lists beating $`N/\log N`$ by unbounded factors on subsequences at $`J=1`$, even the matching band assertion would fail. Alternatively select a diagonal sequence with price exponents tending to infinity and length ratios tending to infinity in (14). On that sequence even the separation costs for **two** weights at distance $`o(\log N)`$ exceed every fixed polynomial in $N$. Here the ambient $N$ bounds the number of flags. Padding by forced components as above can make it the actual flag count.

A positive answer to [Fathi's middle-layer question, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) in the [one-coefficient sense (M)](https://github.com/amcnamara/research-complexity/blob/8e48723c868a4b07c5624e113a88686a3a46414c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md) would give bands. Indeed matching has ordinary size polynomial in $m$. Pad to a polynomially large multiple of four at least four times $m$ and at least the ordinary size. Ignore the added bits, then pin enough high to align the desired interval with the middle. This supplies one positive circuit on that interval. Also, a polynomial positive circuit agreeing on logarithmically many even scattered middle weights of native HALF-CLIQUE at every sufficiently large order would suffice by [the internal layer embedding](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit).

The implication from bands to gain is a sufficient route to the list ceiling. Its converse uses **one** component. A failure of bands supplies no long list on its own. It remains open here whether the shared native laws prevent long lists with arbitrary slack even in the absence of this local bound.
