# How much randomness must the steps share?

A shared choice means an input-independent random variable with at most $S$ possible values that the transitions can use. Conditional on that choice the scan can also draw fresh independent randomness, carrying any dependence between steps in its state. This includes precomputing a random transition table, taking that table as the shared choice. A prepared table, its selection costs and its live use must be accounted for. We distinguish them because candidate-independent tables can be much bigger than the state carried between reads.

For the class of linear two-input involutions the following bounds match at constant width $w$ with no rereads.

* With fewer than sixteen truthful bits, some graph and change force $`Sw=\Omega(m)`$ even with private coins. The [fourteen-bit placement](fingerprint.md) attains constant width with $`S=O(m)`$. It can therefore use $`\log_2 m+O(1)`$ shared random bits with the larger preparation described below.
* With only fresh independent transitions and all persistent randomness charged to the state, $`S=1`$. Constant width then needs sixteen. If the random index of the prepared table travels inside the state, the fourteen-bit construction uses width $`O(m)`$ including that index, which matches the linear lower bound for this convention. A distribution on transitions coordinated by a shared seed permits a smaller live width.
* For [the general three-input example](products.md), even unlimited shared choices leave an exponential width obstruction. These distinctions about shared preparation do not change that minimum.

## Private transitions and the earlier one-sided splice

Take the [earlier linear two-input graph and involution](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md). For any missed row and any one schedule, [the physical cut construction](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/cuts.md#cutting-even-a-sequence-with-repeated-names) gives $`2^k`$ distinct truthful words of one verdict, $`k=\Omega(m)`$. It uses matching edges with a common variable shore and a free edge bit on each pair. For any two different words, at least one of the two first-visit splices is a genuine word of the opposite verdict. At a band crossing the two integer differences can have opposite signs, so the choice of splice may depend on the pair. This pairwise guarantee suffices here.

If $D$ physical names are read more than once, pass to a set of at least $`2^{k-D}`$ words agreeing on their values. For a prefix of the schedule let $`\mu_x`$ be the distribution of the pair consisting of shared choice and state at this cut, for word $x$. It has at most $`h=Sw`$ coordinates. Fix a pair and orient it so the splice of the front of $x$ and back of $y$ is the truthful one with opposite verdict. Both that splice and $y$ have identical values at every suffix read. The probability of the old verdict is the expectation of the **same** function taking values in $`[0,1]`$, under $`\mu_x`$ and $`\mu_y`$ respectively. The function averages only future private transitions from the given seed and state. These expectations differ by at least $`1/3`$ by the two required error guarantees.

Round each coordinate down after multiplying by $`4h`$. Two distributions with the same integer vector have sum of absolute differences less than $`1/4`$, impossible for this pair. The coordinate sum after rounding is at most $`4h`$. Including a slack coordinate, stars and bars gives at most $`\binom{5h}{h}\le 2^{5h}`$ such vectors. Consequently

```math
D+5Sw\ge k.
```

This argument charges the number of possible shared choices even if each has an arbitrarily complicated table. A generator with $s$ shared bits has $`S\le2^s`$. The lower bound on shared bits is for worst-case seed length. It does not require a uniform distribution over tables.

## A short list of parity pairs

Here is a deterministic polynomial preparation with $`S=O(m)`$ choices. As in [the two-test scan](fingerprint.md#preparing-and-applying-the-two-tests), we need two binary linear forms whose simultaneous vanishing for each fixed nonzero difference has probability at most $`1/3`$. The following construction uses elementary polynomial evaluation and a finite choice of inner parity tests.

Take the least $r$ with $`q r\ge32m`$, $`q=2^r`$, so $`q r\lt128m`$. Work with $q$ symbols in the binary extension field of dimension $r$. Pack the $m$ bits of the difference, padding the end with zeros, as coefficients of a polynomial of degree at most $`\lceil m/r\rceil-1`$. Evaluation at each of the $q$ points is binary-linear. For a nonzero difference the fraction of zero evaluations is less than $`1/32`$ by the root bound.

Build a list of $t$ pairs of parity rows of length $r$, with $t$ the least power of two at least $`512r`$. For each nonzero symbol $y$ let $`c_y`$ count the pairs chosen so far that both vanish on $y$. Use potential

```math
\Phi=\sum_{y\ne0}(5/4)^{c_y}.
```

Appending a uniform pair multiplies the expected potential by $`17/16`$ since each symbol fails with probability $`1/4`$. At each step choose a pair minimizing the new value among the $`q^2`$ options. The minimum is at most the average, so

```math
\Phi_{\rm final}\le(q-1)(17/16)^t\lt(5/4)^{9t/32}.
```

For the strict inequality use $`q=2^r`$, $`t\ge512r`$ and $`2\cdot17^{512}\cdot4^{144}\lt16^{512}\cdot5^{144}`$, checked in [Lean](Fingerprint.lean). Thus every nonzero symbol has failure fraction below $`9/32`$. Choose a uniform point and an independent uniform inner list position. The two resulting forms are linear in the original difference and the error is below $`1/32+9/32=5/16\lt1/3`$. Zero always passes. The number of choices $`S=qt`$ is a power of two and linear in $m$.

## Preparation and use

The two random indices together use $`\log_2 S`$ bits. They choose a pair of already composed physical parity rows. Shared deterministic data include the layout, order, proposals, recoding, label circuit and the $`O(m^2)`$ bits of the full list of physical coefficient pairs. Names and deterministic transitions can be shared across the list. They take $`O(m\log(m+1))`$ bits in the fixed-locality model. Printing a single selected transition tape before the candidate also costs $`O(m\log(m+1))`$ bits. Its coefficient portion is just $`O(m)`$ bits. During a scan, read that tape once with the prescribed physical positions, using the [same live state](fingerprint.md#preparing-and-applying-the-two-tests). If the choice remains internal instead, multiply width by $S$ and address the same stored table with the seed at each step. Reading the step names and accessing the coefficients by that index costs $`O(m\log(m+1))`$ bits of addresses and instructions per scan. The candidate still has only one probe per physical bit.

All generation is polynomial. For example, find a field presentation by enumerating monic polynomials of degree $r$ and testing divisors up through half the degree. Existence of a finite field in each dimension and the polynomial root bound are standard. Since $`r=O(\log(m+1))`$ this enumeration is polynomial. Compare potentials after $j$ steps using integers $`5^{c_y}4^{j-c_y}`$. Searching the inner list takes $`O(tq^3)`$ additions or comparisons on $`O(t+\log q)`$ bits per integer. Compute each composed row on the $m$ basis vectors, then add the named inverse rows. Even direct polynomial evaluation takes $`O(Sm^2)`$ field operations for the list. The generation needs at most quadratic bit storage with the outputs. This preparation processes no candidate data.

The [finite check](fingerprint.py) runs the integer greedy step at four symbol bits. At six bits it also tests every nonzero twelve-bit difference over two coefficients, using the complete inner list of all pairs, which fits the same length there.
