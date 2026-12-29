# Uniform settings on a batch

Use the [model and generator](../bit-wide-signed-lists/rank.md#model-and-finite-bound) at `64b9b69fc18c118f21e810e06dc91f4b2013f531`. The first link has $`S=512(2m-1)M/2`$ switches, where $`m=\lceil\log_2(8n)\rceil`$ and $`M=2^m`$. Each raw site has a private pair of original bits with that XOR. Each ordinary conjunction in the list fixes a complete lifted failure in any link and may include arbitrary extra original literals. Affine tests share one binary span. Write $`F_a`$ for the sum with the single deterministic register frozen at setting $a$, retaining the affine tests. Thus $`F_{z(x)}(x)=1`$ for every original assignment $x$. Let $T$ count the actual terms. Charge all absolute coefficients once, including terms active on multiple settings.

## Claim

Put $`K=\lceil\log_2 n\rceil`$, $`k=\lfloor\log_2 K\rfloor`$. Use the [first-link layout (10)](../bit-long-refinements/list.md#input-and-selection) at `7ed41e7ad2a186c4881d25972f2838e57361580c` with $`\ell=k+\lfloor\log_2 k\rfloor-5`$ and $`b=2^\ell=\Theta(Kk)`$ for large $k$. Each sweep in each copy is split into slabs of $`\ell`$ directions with a possibly shorter final slab. Vary $`\ell`$ label bits including these directions. Each fixed choice of the other bits gives a batch on $b$ positions. Group the comparisons in aligned batches of $b$, keeping target pairs together. There are $`G=\Theta(S/(Kk^2))`$ batches. A batch $B$ has integer change $`D_B`$ equal to its entering weight minus its leaving weight on every assignment. Internal wires cancel. The root total is odd.

Use **any** selection of exactly one odd batch on every assignment by predicates $`P_B`$ on affine profiles $`Y_B`$. Each profile has at most $`K^{O(1)}`$ bits. Charge their joint rank **together with** the affine tests of the list, and assume this is $O(G)$. The usual balanced parity path costs $G-1$ extra rank or less, with $O(K)$ bits per path. Thus it can always be added for the test.

For each profile value $y$ selecting $B$, consider odd $d$ in $[-b/4,b/4]$. Call $d$ covered at $y$ if

```math
\exists a\in[K]\quad\forall x\quad
(Y_B(x)=y,\ D_B(x)=d)\ \Longrightarrow\ F_a(x)=1 .
\qquad (5)
```

An empty class counts as covered. Each count can use a different setting. This asks about all the frozen sums regardless of which one the actual register chooses.

**Candidate obstruction.** Suppose the absolute mass is $O(S)$ and

```math
T\le S\,2^u,\qquad 0\le u=o(k^2).
\qquad (6)
```

Then for a positive fraction of the batches there is a selecting profile value at which only $`O(K(1+u/k))=o(b)`$ counts are covered. In particular for $`T\le S K^{O(1)}`$ there are at most $O(K)$ such counts there. For every other count in the interval the register must use different settings on at least two inputs with that same profile and count. Moreover **no** setting works throughout that class. The fraction is bounded below along the family for fixed resource bounds. This is an existential statement about profiles, with no distributional assertion.

If a setting can always be chosen from the reached profile and count alone, the number of terms is therefore $`S\,2^{\Omega(k^2)}`$. Indeed a subsequence violating that order would satisfy (6) with $`u=\max\{0,\log_2(T/S)\}`$. This conclusion allows arbitrary values at wrong settings, cancellations, gates and registers of unrestricted computation. It does not assume a symmetric response or a particular representation of the powers.

## Restrict the original bits

We argue by contradiction along a subsequence where all but $o(G)$ batches have at least $Kh$ covered counts on **every** selecting profile value, with

```math
h=\lceil 512(1+u/k)\rceil=o(k).
\qquad (7)
```

Keep all raw sites free. At every site independently choose a random one of the two lifts to hold at a fair constant bit. The other lift is that constant XOR the free raw bit. A term touching $s$ sites survives with probability at most $`(3/4)^s`$. A single prescribed lift survives with probability $3/4$, both with probability $1/2$. Any surviving complete failure fixes a complete raw failure. Affine tests stay affine and rank can only decrease. This is a restriction for a proof, with no randomness in the identity.

There is a fixed restriction with the following properties. Discard conflicting terms. We measure sites touched before fixing lifts.

* Every survivor touches at most $`w=16K`$ sites. Indeed $`T(3/4)^w=o(1)`$ since $`\log_2 S=K+O(k)`$.
* For all but $o(G)$ switch batches, at most $`2^u K^6`$ survivors touch either boundary, and each such survivor touches at most $`v=\lceil 64(u+k)\rceil`$ sites in total.

For the second assertion, a site belongs to at most two switch batch boundaries. On the first event the number of incidences is at most $2wT$, so the count cutoff excludes $o(G)$ batches. The expected number of boundary incidences with survivors of size above $v$ is at most $`2T\sup_{s\gt v}s(3/4)^s=o(G)`$. Markov's inequality gives the simultaneous choice. These bounds permit arbitrary concentrations of terms at a single failure and repetitions of any exterior literals.

## Control affine masks at a boundary

On the raw cube let $U$ be the common span of rank $`r=O(G)`$. Repeatedly remove the support of a nonzero word of weight at most $`L=\lceil K\sqrt k\rceil`$ in the current projection, projecting the entire space onto the remaining coordinates. Each removal drops dimension. The deleted set has size at most $`rL=o(Gb)`$. Call the remaining coordinate set $H$ and the projected space $`U'`$. Its nonzero words have weight above $L$.

Except for $o(G)$ batches the boundary loses at most $b/4$ positions. Ignore the initial slab and the comparison batches, another $o(G)$. Every remaining boundary has $2b$ distinct raw sites. Let $`X_B`$ be those in $H$. We claim that for all but $o(G)$ batches

```math
\dim\mathop{\mathrm{span}}\nolimits
\{u'\in U':|u'\setminus X_B|\le 2w\}\lt t,\qquad
t=\lceil k^{1/4}\rceil .
\qquad (8)
```

Identify binary words with supports. Colour successive switch slabs alternately, so the $`X_B`$ in one colour are disjoint. In each batch choose a maximal independent subset of the displayed generators up to $t$ words. The union in one colour is independent. Otherwise group a dependence by its participating batches. Each nonempty group sums to a nonzero word, with at most $2wt$ positions outside its own set, hence more than $L-2wt$ inside. Cancellation of those inside positions needs at least that many exterior incidences from other groups. Summing over the disjoint sets is impossible since $`L\gt4wt`$ eventually. Thus at most $`2r/t=o(G)`$ batches reach $t$. This proves (8).

## Eliminate a register locally

Fix any remaining batch satisfying the coverage assumption. For each selecting $y$, at least $h$ covered counts share a setting $`a=a(B,y)`$ by (7). This choice is made **before** fixing any deleted site. On the restricted raw cube consider

```math
R={\bf1}\{Y_B=y\}(1-F_a).
\qquad (9)
```

Fix all sites outside $H$ arbitrarily. Expand (9) in Walsh characters of the exterior $`H\setminus X_B`$, leaving coefficient functions on $`X_B`$. Every such function has at most

```math
A=2^t(1+2^u K^6 2^v)
\qquad (10)
```

Walsh masks. To see this, every frequency in (9) comes from $`u'+e`$, with $`u'\in U'`$ and $e$ an ordinary mask of size at most $w$. The constant term is included. At a fixed exterior frequency, two possible $`u'`$ differ by at most $2w$ positions outside $`X_B`$. By (8) there are at most $`2^t`$ possibilities once one is fixed. On $`X_B`$ the ordinary masks have either empty support or arise from one of the at most $`2^u K^6`$ terms touching the boundary, each contributing at most $`2^v`$ possibilities. This proves (10) even when all the terms missing the boundary share the same exterior frequency. We make no estimate of the number of exterior frequencies.

Complement the leaving bits of the boundary. This changes only signs of Walsh coefficients. The total weight of the $2b$ boundary bits now equals $`b+D_B`$. For each of the $h$ chosen counts, (9) vanishes on that level for every exterior assignment. Thus each exterior coefficient vanishes there as a function on the remaining $`m'=|X_B|\ge7b/4`$ bits after subtracting the fixed boundary weight. These $h$ levels have the same parity, and distance at least $b/2$ from both extremes.

Apply [the sparse layer lemma (1)](slices.md). We have $`\log_2(2A)\le 80(u+k)=o(k^2)`$ eventually. With $`d'=\lfloor\log_2(2A)\rfloor`$ we have $`m'-2d'\ge b`$ and

```math
\log_2\binom{m'-2d'}h
\ge h\log_2(b/h)\ge hk/2\gt \log_2(2A).
```

Every coefficient therefore vanishes on that whole parity. Reassemble (9) and vary the deleted sites. The same $a(B,y)$ works on the entire profile since selection forces $`D_B`$ odd. A profile absent after restriction does no harm. We have removed the need to select among settings within each profile of each such batch.

It remains to [handle the exceptional batches and contradict the signed estimate](elimination.md). The restriction and the uniform choice just proved are both necessary for that step.
