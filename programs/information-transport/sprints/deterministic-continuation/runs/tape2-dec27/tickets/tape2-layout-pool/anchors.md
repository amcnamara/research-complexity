# How to count arbitrary codes without listing a code table

Here is the finite step used to cover multiple eligible cuts on a run. One configuration at marker arrival is the simplest case. The complication for a menu is that, in order to witness compatibility with a given target, a different configuration of the **same** comparison input may be used for each target.

## Statement

Use $`32Z\le M\le33Z`$. Let $C$ be a set of distinct $M$-bit masks with
$`|C|\ge2^{M-Z/16}`$. Index a common collection of physical sites by $j$. Site $j$ has an assigned coordinate $`i(j)`$. Repeated coordinates are allowed, as are extra coordinates constant throughout $C$. At each $x\in C$ let $`f_{x,j}`$ be an arbitrary function taking a bit to a symbol. Each $y\in C$ supplies a menu of at most $`2^{Z/4096}`$ symbol arrays on these sites. Assume that for every $x,y$ **one array** in the menu of $y$ has entries

```math
f_{x,j}(y_{i(j)})\quad\text{for every site }j .
```

Then, for large $Z$, there is a subfamily $`C'\subseteq C`$ of size at least

```math
|C|\,2^{-Z/12-65Z/4096}
```

such that for $`x,z\in C'`$ and every site $j$,

```math
f_{x,j}(z_{i(j)})=f_{z,j}(z_{i(j)}). \qquad (3)
```

This is agreement on **used values**. A site can have arbitrary tags, with no short description. The menu can be chosen differently at each input. The array indexed by one menu entry must be determined there before choosing which target it witnesses.

## Proof

Choose 64 words of $C$ that show both bit values on all but fewer than $`e=\lceil Z/12\rceil`$ coordinates. To see that this is possible, for a specified set of $e$ coordinates the number of ordered 64-tuples from the **full cube** constant across the tuple on these coordinates is

```math
2^e (2^{M-e})^{64}.
```

Choose the common bits once and all other bits in every word. Summing over sets and dividing by $`|C|^{64}`$ gives an upper bound

```math
\binom Me 2^{4Z-63e}
\ \le\ 2^{4Z-(63-11)e}\lt1.
```

Indeed $`\mathrm e M/e\le 396\mathrm e\lt2^{11}`$, with $`\mathrm e`$ the base of natural logs. Repetition among the 64 words is harmless. Let $E$ be the exceptional coordinates.

Keep a most frequent assignment on $E$, losing a factor at most $`2^{Z/12}`$. Add **one** word of that subfamily to the original sample. Every coordinate value still present is now seen on at least one of these 65 words, even if at some exceptional position the most frequent assignment is opposite to the original sample. Coordinates constant throughout $C$ were already covered.

For each remaining target $x$ choose a witnessing menu index on each of those words, one index serving all the sites of that word. Keep a most frequent vector of indices. This loses a factor at most $`2^{65Z/4096}`$. Given $`x,z`$ retained and site $j$, take a sampled word displaying $`z_{i(j)}`$. Both targets specify the same array for that word. Its entry at $j$ proves (3). Neither the selected sample words nor their entire arrays have to be communicated to a machine. The pigeonhole argument only needs the indices.

With a **single** possible array per input, (3) holds directly on all of $C$ by taking $y=z$. Even allowing a target-dependent interpretation, every promised value at $y$ was already fixed by that one array. With multiple arrays, using different indices for different sites could cost the full table description and is excluded.

[Anchors.lean](Anchors.lean) proves the finite union count and existence of samples under the strict numeric inequality for arbitrary finite injectively named words. Its `code_at` proves the used-value transfer with the extra sample and equal menu choices. In Lean 4.19.0 all three lemmas report `propext`, `Classical.choice` and `Quot.sound`. The exponential estimates and the choice of large subfamilies by averaging are hand deductions.
