# Uniform random prefixes without a distance promise

Keep the [physical switch template](laws.md). Here is a second height test. It permits **arbitrary** kernels $K$ on the switches. On a uniform permutation stop immediately before the first dependent prefix, or at the end if no such prefix occurs. Allow arbitrary parameters, translations and either fixed sign, including those chosen **after** seeing the permutation for a fixed dependency space and placement.

There is one full sufficient observation of size $`O(P^{29/4})`$ whose expected number of changes through this stop is at most

```math
 O(PL/\ell)=o(P/\sqrt\ell).
```

The assertion holds with probability at least $`1-P^{-c}`$ as well, for any prescribed fixed $`c\ge1`$ by choice of constants. One can even condition on any event of probability at least $`P^{-c}`$ for the expectation bound. The exponent stays fixed. This excludes an average lower bound using the [earlier random order and moving edges](../l3-observation-height/changes.md#one-chain-for-all-the-steps) through the simultaneous-necessity range. The [nested version](nested.md) improves the variation to $`O(P/\ell)`$ with a single common observer. A maximum over arbitrary rare orders without the [all-subsets hypothesis](windows.md) is different.

## A moment inequality

For a monotone integer function $f$ on subsets of a finite set, suppose adding one point raises $f$ by at most one. Use independent inclusion with rates $p,q$ and take $`a\gt1`$ with $`ap(1-q)\le q(1-p)`$. Then

```math
 \mathbb E_p a^f\ \mathbb E_q a^{-f}\le1. \qquad (3)
```

Induct on the number of coordinates, with equality for a constant. After fixing the last bit to $i$, call the corresponding two expectations $`Z_i,W_i`$. Then $`Z_i W_i\le1`$ and $`1\le z=Z_1/Z_0\le a`$. The product up one level is at most

```math
 ((1-p)+pz)((1-q)+q/z)
 =1+(z-1)(p(1-q)-q(1-p)/z)\le1 .
```

For $`0\lt p\le q\lt1`$ this is also an immediate application of [positive association for independent variables](https://stat.cmu.edu/~brian/720/week02/esary-proschan-walkup-1967.pdf#page=3). Write $D$ for the likelihood ratio of the rate-$`q`$ law to the rate-$`p`$ law. Then $`a^f`$ and $`Da^{-f}`$ both increase because the growth factor of $D$ on an edge is at least $a$. The expected product under the first sampling rate $p$ is one. The inequality itself requires no new correlation theorem.

This proof needs neither independence between queried sets in a circuit nor a sign hypothesis on $f$. Equivalently one can compare expectations of a positive function increasing by a factor at most $a$ on each edge and its reciprocal.

## Many tolerated continuations force a small terminal list

Put $`h=\lceil v/\ell\rceil`$ and fix $`B_0=2c+3`$. At a mask $S$ with at least $h$ switches still closed, let $\rho(S)$ be the fraction of uniform $`h`$-subsets of the remaining switches for which the enlarged set is independent. Independence means that no nonzero direction is supported on that set. Call $S$ good when $`\rho(S)\ge P^{-B_0}`$. This is only a guarantee on the input. The circuit does not test goodness. Take

```math
 a=2^{2(B_0+4)},\qquad q=1/(2\ell),\qquad p=q/(2a).
```

For a subset $U$ of the **physical vertices** put

```math
 f(U)=\dim\{w\in K:\mathop{\mathrm{supp}}w\subseteq S\cup (U\cap T)\},
```

using the one-bit permission positions $T$. This function increases by at most one on adding a vertex, by projection onto the new bit. A rate-$`q`$ sample meets at most $h$ of the remaining switches with probability at least one half, by the bound on its mean. Conditional on this count the subset of remaining switches is uniform. Smaller sets are at least as likely to preserve independence by nesting. At a good $S$,

```math
 \mathbb E_q a^{-f}\ge\Pr_q[f=0]\ge P^{-B_0}/2,\qquad
 \Pr_p[2^f\gt\sqrt P]\le 2P^{-4}
```

by (3) and the moment bound at $`f\gt\ell/2`$. For a uniform fixed-size set of at most $`pv/2`$ vertices the last probability is at most $`4P^{-4}`$ eventually. Indeed a rate-$`p`$ sample has at least this many vertices with probability at least one half by its variance and $`pv\to\infty`$. Condition on its size and use monotonicity. If the exterior is matched, any two possible solutions for the [terminal](windows.md#what-is-supplied-at-one-terminal) differ only on $`S\cup (U\cap T)`$. Thus its projected list has size at most $`2^{f(U)}`$.

## A simultaneous observation with no random inputs

Let $`C=\lceil24a\rceil`$, and use the [rank recursion with early stopping](windows.md#stop-at-large-unions) at the single surplus and final bin count

```math
 g=\left\lfloor\ell/(8\log_2(4C\ell))\right\rfloor,\qquad
 b=\lceil C\ell\rceil g.
```

These give $`g=\Theta(\ell/L)`$, $`b=O(\ell^2)`$, $`3gv/b\le pv/2`$ and $`\binom bg\le(e\lceil C\ell\rceil)^g\le P^{1/8}`$. Use this schedule even at small ranks. Randomly permute the physical vertices of its fixed partition tree. Each terminal union separately is uniform of its fixed size. With probability at least one half every terminal at once has small enough list at a given good input, by the union bound. The same unions serve all anchors. For empty $Q$ all matched terminals reject directly.

Fix $`2P`$ such permutations so every good word has a successful one. The probability of missing a specified good input is at most $`2^{-2P}`$, enough for the $`2^P`$ physical words. This uses that $B,T,Q$ and the actual open positions are determined by the physical word. Even if the wiring has several descriptions, success here means the same bound on actual projected lists. Use that success property in the union bound. Fix the choices in the nonuniform circuit. Within each window OR the lower decisions and AND the upper decisions over these trees. On the promise neither one-sided guarantee can fail, and agreement follows from even one successful tree. Use the same saturated raw reports as in [the full observation](windows.md#the-physical-observation). In a gap where the combined bits cross, the decoder may answer arbitrarily. The physical price is $`O(P^{25/4}P)`$ using the count there. No new decoder input is needed.

Goodness is downward closed. If $`S\subseteq S'`$ and $S'$ is good, a uniform permutation of all positions outside $S$ gives its next $h$ new positions. Suppressing positions in $`S'\setminus S`$ gives a uniform continuation outside $S'$. The earlier enlarged mask is contained in the later one. Thus $S$ too is good. For each tested chain the good initial segment has at most $`O(P/g)`$ changes on fixed sign.

Take the first prefix with fewer than $h$ remaining positions or with $`\rho(S)\lt P^{-B_0}`$. In the first case there are fewer than $h$ further positions. In the second, conditional on the entire history to that prefix, the probability of another $h$ steps preserving independence is below $`P^{-B_0}`$. Failure of independence persists under enlargement. Therefore except with this probability the tail through the last independent prefix has at most $`h+1`$ steps, including entry. This also covers an empty good segment. Even conditional on an event of probability $`P^{-c}`$ or larger, the exceptional tail contributes at most $`P^{1+c-B_0}`$ in expectation since all heights are at most $P$. This proves the assertion.

For a fixed positive fraction of $v$ in place of $h$, the same proof with constant rates and $`b=O(g)`$ gives $`O(P/\ell)`$ variation through all masks with the stated probability of that many further independent openings. Its tail estimate then costs a linear number of steps. Charging the short tail above is what yields a uniform sub-midpoint estimate without specifying a stopping rank.

**Signed scope.** Use the [raw-offset selector](selection.md#use-raw-weight-once-even-with-many-data-slices) with this uniform width and the same combination of trees at matched data weights. Now $`O(PL/\ell)`$ selected weights and cuts fit $`\ell-L+\log_2 L+O(1)`$ NOTs. This decides the restriction through every good mask, with gate count $`O(P^{29/4})`$. The coarse and fine fallback [calculation](transcript.md#exact-slack-and-scales) also works with $`t=\Theta(\ell/L)`$ a power of two and $`M=O(PL/\ell)`$. It preserves the reviewed full NOT count and gives the same sub-midpoint transcript variation through the random stop for the selected weights. The circuit handles every order correctly, including the exceptional orders. Randomness pertains only to the height test.
