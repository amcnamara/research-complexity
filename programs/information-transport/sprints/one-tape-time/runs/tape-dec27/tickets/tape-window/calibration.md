# How tight is the sweep ceiling?

**Decision.** In the [fractional test](ceiling.md), the shortest schedule that passes all choices has order $NH/c$ for integer $`H\ge4c\ge4`$ and $`N\ge8H`$. This identifies a limit of the geometric calculation. At the usual logarithmic switch price a separate example attains this order with **actual** donor records on a family of sparse languages. That example makes no small-circuit claim.

## A converse for the numerical test

Let $`T_{\min}`$ be the minimum number of transitions in a head schedule consuming all $N$ bits that satisfies $`D\le H+cX+V`$ for every permitted test. The sweep gives the right inequality below. For any positive integer tile width $b$, the left inequality holds as well.

```math
\frac{b}{c}\left(N-H-(b+c)\left\lfloor\frac{N}{H}\right\rfloor\right)
\le T_{\min}\le
H\left\lceil\frac{N}{c}\right\rceil .
```

Indeed, take any schedule of length $T$. Average the work boundaries of tiles of width $b$ over their $b$ translates. Each moving step contributes to at most one translate and each stationary step to none. Select a translate with at most $T/b$ crossings. Within each tile change label after every $H$ consumptions there. Use the tile and its local count divided by $H$ and rounded down **before** the step. There are at most $`F=\lfloor N/H\rfloor`$ changes summed over tiles. Use unit weight on the active label and credit all consumed bits to it. This respects the cap and gives $D=N$.

The horizontal count $X$ is at most $T/b+F$. The vertical count $V$ is at most $bF$ since a recoloring can separate successive visits for at most $b$ cells. A label persists during every uncharged stall within a tile, and switches across tiles during stalls are included. Substitution proves the left inequality. This argument borrows the shifted tiles and local counts of the [adaptive proof](comparison.md). It asks only for a numerical test, without asserting that the input distribution attains the credits.

Choose $`b=\lfloor H/2\rfloor`$. Then $`b\ge H/4`$, $`b+c\le3H/4`$ and $`H\le N/8`$. Consequently

```math
\frac{NH}{32c}\le T_{\min}\le H\lceil N/c\rceil .
```

[The finite replay](checks.py) tests both link counts for all 15,552 six-step schedules with arbitrary unit or stationary movements between consecutive steps and binary consumption flags. It also checks 15 longer schedules for which the strict reverse test applies. These are checks on the accounting, separate from the Lean verification of the sweep inequality.

## Attainment with actual local records

Here is a separate finite calibration for $`N=2^n`$, $`n\ge8`$ and integer $`2^{17}n\le H\le N/64`$. There exists a single catalogue $`Y\subseteq\{0,1\}^N`$ of size $`2^H`$ with the following property. For **each** sound machine with at most $N$ states in the [binary model](comparison.md), at most a $1/N$ fraction of **distinct words** of $Y$ have an accepting path by time $L$, where

```math
b=\left\lfloor H/32\right\rfloor,\qquad
k=16b,\qquad L=\left\lfloor Nb/(4096n)\right\rfloor .
```

Sound means that all acceptances at this length are in $Y$. With completeness, every other word of $Y$ requires more than $`NH/(2^{18}n)`$ steps on each accepting path, since $`b\ge H/64`$. The exceptional set depends on the machine.

### Choosing the catalogue

Independently sample $`2^H`$ uniform words. For each fixed coordinate set $J$ of size at most $k$ and pattern on it, the count $Z$ has mean $`m=2^{H-|J|}\ge2^{H/2}`$. By independence,

```math
\Pr[Z\ge2m]\le 4^{-m}\mathbb E[2^Z]
=4^{-m}(1+2^{-|J|})^{2^H}\le(e/4)^m .
```

There are at most $`3^N`$ pairs of coordinate set and pattern. The union bound is below one half since $`2^{H/2}\ge4N`$ and $`3(3/4)^4=243/256`$. The probability of any duplicate is at most $`2^{2H-N-1}\lt1/2`$. Choose a successful sample. Uniform sampling from the resulting set has each required pattern probability at most $`2^{1-|J|}`$. This pays one bit of slack to use small support. It uses no uniformity assumption after conditioning on a machine or a path. For a computable budget sequence, the first successful set in lexicographic order defines a computable family by finite selection. No efficiency or small circuit bound is involved.

### Paying for every field

Use the local replay lemma of [Khanukov v1.0.1, §§2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L57-L127) as an external preprint input. The [comparison](comparison.md) reconstructs the needed port, mark and stalled-symbol matches. This calculation adapts the paper's counting step to one bit of slack. It does not invoke a new circuit source.

Pick one accepting path of length at most $L$ for each fast word, pad to $T=L+N$, and use the width $b$ and local capacity $k$ above. Take $W=3n$, so $`2^W`$ covers the number of states, $T+1$, $N+1$, $b$ and the symbol radix. With $u$ ports and $v$ marks a local record costs $`m=3W+5Wu+(W+b)v`$ bits. Here $m$ denotes the price. At most $`2^m`$ records of that price exist per color. For a fixed, realized record, let $J$ be its common consumed coordinates and $A$ its set of distinct donor projections. The unconditional probability of a fast occurrence is at most $`|A|2^{1-|J|}`$.

Charge $`m+w`$ for each record with nonempty projection, where $`w=3W+n+1`$. A deficient record has $`|A|2^{m+w}\lt2^{|J|}`$, so $m\lt N$ and its occurrence probability is below $`2^{-m-3W-n}`$. The union over prices, records and at most $`(T+1)(N+1)`$ colors has probability at most $`2^{-n}`$, since $`N(T+1)(N+1)\le2^{3W}`$. If the fast fraction were larger, a fast reference with no deficiency would exist. Simultaneous replay accepts every combination of its distinct local tuples. The projections are disjoint and cover the input, so the sum of their log counts is at most $H$.

Put $`U=\lfloor T/b\rfloor`$, $`V_0=\lfloor N/k\rfloor`$. The total number of ports is at most $`2(U+V_0)`$ and marks at most $`2V_0`$. Every charged color is initial or has a port. Summing the nondeficiency inequalities therefore forces

```math
N\le H+B,\qquad
B=19n+1+(68n+2)(U+V_0)+2(3n+b)V_0 .
```

But $`b\ge4096n`$ gives $`4096nU\le2N`$, $`4096nV_0\le N`$, and $`16bV_0\le N`$. Thus

```math
H+B\le (64+20+210+6+512)N/4096\lt N .
```

This contradiction proves the claimed tail. For example $n=32$ and $`H=2^{25}`$ give $L=8N$, $U=36864$, $`V_0=256`$ and $H+B=651322465$ against $`N=4294967296`$. The [price replay](checks.py) verifies this example and the field and bill inequalities on 26,203 admissible parameter pairs, including both ends of the range and adjacent rounding boundaries. These checks use integers and do not enumerate the catalogues.

Here $`k\le H`$, so all local credits fit the sweep test, and the charged records cover its link prices at $c=n$. This matches the scale for the named method on sparse catalogues. There is no matching upper bound here on a machine's true running time.

## Discounts and the first missing deterministic step

Suppose a **joint** code for all interfaces guarantees only an aggregate bill of at least $`cX+\alpha V`$ in the test, for $`0\lt\alpha\le1`$. The accounting need not assign separate fields. Widen the sweep to $`w=\max(c,\lceil H/\alpha\rceil)`$. The least expensive column now satisfies $`HV_a\le HV/w\le\alpha V`$, proving the same ceiling with that width. In particular, for $c=1$ and a cell price at least $`S^{-j}`$ for some fixed $`j\ge0`$, this still gives only $`O(NS^{1+j}\log S)`$ at $`S\ge n`$. The price assumption concerns the numerical bill used by the proof. It can fail for a code exploiting agreement of many stored bits. This scaled variant follows by hand from the column argument.

A candidate use of determinism would couple the actions of **one transition function** on identical observed triples of state, input symbol and scanned work symbol, including revisits after a copy of the input. A locally guessed path can choose different actions on identical triples. Merely requiring one configuration just before two suffixes diverge does less. The guessing control in [the ceiling note](ceiling.md#failure-tests-and-scope) can copy the input deterministically and defer all guesses to the end. It already meets that prefix test. A free transition table on the trie of accepted words also meets it and answers once, with unbounded control. An argument using determinism must still convert action consistency with fixed control into a paid tape event on one path or in one common average. The present ceiling does not supply that implication.

## Research status

The candidate contribution is the simultaneous bound for *all* fractionally packed record choices on one schedule, together with the reverse calibration. The price and replay rules come from the December preprints. The sparse example uses the elementary random sample argument above and their method. The [later comparison](comparison.md#later-version-and-attribution) already accounts for the machine and gate conventions. The [program control](../../../../../../BASELINE.md) supplies the earlier reuse test. Only the fractional grid inequality is formally checked here. The converse, discount variant and sparse example are hand proofs and have no independent verdict.

For attribution I searched the program and historical indexes for simultaneous and adaptive splicing, crossing sequences, donors and sweep costs, including semantic program search. The historical vectors were stale. The academic title searches for `splicing MCSP` and `one-tape MCSP` located the [CHMY journal paper](https://doi.org/10.1007/s00224-022-10113-9) but missed the December works. The offline citation lookup gave nine citing and 41 referenced items in the journal record, with no corresponding match for the conference DOI or either December deposit. Coverage included S2AG CS dated 10 November 2026, Crossref to arXiv from July 2026 and arXiv updates through 25 December 2026. The [program search record](../../../../../../../2026-12-27-uniformity-transport.md) and current web and GitHub checks supplied additional leads. I checked the preprint sources and the later adaptive revision directly. Forward coverage of the deposits and the single-window predecessor cited by Thistlethwaite remains incomplete. Priority is open.

**Next decision.** Park improvements that only rearrange windows or reduce the price to a positive constant. Reopen on a reason a sound deterministic machine cannot share this motion schedule across completions, or on a specific price or projection rule outside the proved scope. The threshold and class obligations remain unchanged.
