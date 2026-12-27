# How much each CLOCK field can cost in the natural order

DECIDE · [Time and accuracy](scale.md) · ordinary CLOCK syntax, with no advice

Use $`h=\log_2 X`$ and the fixed constants of the [ordered sequence](scale.md#quantifiers). Put $`k=|e|`$, $`r=|w|`$. The length of the word following the leading one is exactly

```math
 \ell=2k+2r+a+2. \qquad (6)
```

The elementary bound ignoring table validity is $`O((\ell+1)2^{\ell/2})`$. We can remove the polynomial factor using the [actual row grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language).

## A summable description tail

Let $`n_k`$ count valid descriptions of length $k$. Weight a word of length $k$ by $`z^k`$, with $`z=101/200`$. The mass of one unrestricted unary number $`1^i0`$ is $`u=z/(1-z)`$. For a move index the mass is just $`v=z+z^2+z^3`$. A row with $t$ tapes, $`t\ge1`$, has two state names and $t$ triples of two symbols and a move. Its mass ignoring index consistency is at most

```math
 u^2(u^2 v)^t\le u^4v\lt1,
 \qquad u^2v\lt1.
```

For each specific header the row count and tape count are fixed. All the row strings together therefore have mass at most one, including zero rows. The header has four unary fields. Hence for $`\tau=1/(2z)=100/101`$,

```math
 \sum_{k\ge0} n_k z^k\le u^4,\qquad n_k2^{-k}\le u^4\tau^k. \qquad (7)
```

No bound on the number of states, tapes, symbols or joint rows other than the syntax was used. In particular treating all $k$-bit fields as possible tables would lose this decay.

For given $`\ell,k,a`$ with nonnegative integral $r$ in (6), the number of valid words is $`n_k2^r`$. Otherwise it is zero. Including **all** word fields, the bound is

```math
 n_k2^r\le (u^4/2)2^{\ell/2}\tau^k 2^{-a/2}. \qquad (8)
```

As $`S(j)\ge j^p`$, let $`b=\lfloor h/p\rfloor`$ and sum up to $`\ell=b`$. Any partial final bin is bounded by the full one. The cumulative count at every argument below $X$ is $`O(2^{\rho h})`$. The contribution at any argument of the union $`k\ge K`$ or $`a\ge A`$ or $`\ell\le b-B`$, for nonnegative integer cutoffs, is at most

```math
 C_*2^{\rho h}\left(\tau^K+2^{-A/2}+2^{-B/2}\right), \qquad (9)
```

where $`C_*`$ is an absolute constant from three geometric sums. This uses the monotonicity of the counts of the omitted **sizes**, irrespective of the order of the accepting words.

## A polynomial size bound on all short histories

Consider the part with $`(k+1)2^a\le h`$. At most $k$ rows are listed. A capped history is specified by at most $`2^a`$ row choices including a possible stop, with fewer than $`2^{k+1}`$ options at a step. Padding after a stop, there are at most $`2^h`$ such descriptions per word. Verification of a specified history here has polynomial cost in $h+1$ because there are at most $h$ steps, with table, tape count and original word all of length or size $`O(h+1)`$. Even the entire history relation in this region costs polynomial in $X$, since the number of indices is at most $X$. Counting a size once on nonempty acceptance and accumulating the resulting prefix counts has the same cost scale. This bound charges all computation and output. It also holds with charged membership probes in the oracle comparison.

Ignore the complementary region. At each fixed $k$ the sum of $`2^{-a/2}`$ over $`2^a\gt h/(k+1)`$ is at most $`(1-2^{-1/2})^{-1}\sqrt{(k+1)/h}`$. Apply (8) and sum the convergent series $`\sum_{k\ge0}\tau^k\sqrt{k+1}`$. The resulting truncation error is bounded **pointwise** by

```math
 O\left(2^{\rho h}/\sqrt h\right). \qquad (10)
```

Even averaging cannot improve the order for this particular truncation. Take the valid fixed table with a single initially accepting state, one tape, three symbols and zero rows. For $`\ell=\lfloor(h-h_0-1)/p\rfloor`$, the whole band of indices has sizes at most $`X/2`$. Choose $a$ equal to $`\lceil\log_2 h\rceil+1`$ or one more for parity. All its $`2^r=\Theta(2^{\rho h}/\sqrt h)`$ words are omitted successes, each contributing to at least half the arguments. All omitted errors have the same sign. With $`a=0`$ or $1$ instead the same table shows that the **zero** estimate has mean error $`\Theta(2^{\rho h})`$. This is a test of two truncations, with no lower bound on arbitrary procedures for ordinary CLOCK.

## The remaining region

Take the target in (1). To spend at most an arbitrarily small fixed fraction of that budget on the union in (9), it suffices to take

```math
 K=\left\lceil\frac{h^\alpha+C}{\log_2(101/100)}\right\rceil,\qquad
 A=B=\lceil2(h^\alpha+C)\rceil ,
```

with a sufficiently large fixed $C$. These cutoffs describe a mass bound, without access to a real number at run time. For example when $`\alpha`$ is rational integer upper bounds within fixed factors suffice. In the remaining region,

```math
 \ell=h/p-O(h^\alpha+1),\qquad
 k+a=O(h^\alpha+1),\qquad
 r=h/(2p)-O(h^\alpha+1).
```

In particular all data words of the indicated length must be accounted for. A binary time bound based on the total input length raised to $`1/\alpha`$ yields only $`2^{O(h^{1/\alpha})}`$ on such words. The desired total is $`2^{O(h)}`$. The syntax and rejection of invalid codes do not close that difference. A short **description plus deadline** cannot be substituted for the entire binary input length. The converse would need a uniform bound on aggregates of these long data words or a different source of accuracy.

[Finite arithmetic checks](weights.py) use exact rational weights and integer counts. They do not interpret machines or test graphs.
