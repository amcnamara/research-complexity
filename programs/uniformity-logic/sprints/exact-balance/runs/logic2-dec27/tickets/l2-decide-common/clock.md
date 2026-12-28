# Recovering a block under the simultaneous length guarantee

DECIDE · [Finite proof](positions.md) · [Loader](loader.md) · [Critical width](width.md) · [Decision obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Result.** The common set of exceptional lengths suffices to attain the [sharp finite exponent](positions.md) by literal CLOCK tables whenever the source and index fit (17) and the target deadline exponent is smaller. This is the [simultaneous premise supplied by the prefix comparison](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers). We assume it directly here. We need neither a graph premise nor a list of the exceptions.

## Machine quantifiers

For a valid [one-sided joint table](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) $v$, let $`p_v^\zeta(\ell)`$ be the fraction of binary words of length $\ell$ with some legal accepting path through

```math
 D_\zeta(\ell)=2^{\lfloor(1+\zeta)\log_2(\ell+1)\rfloor}. \qquad (18)
```

Include time zero and the last tick. Count words once irrespective of path multiplicity. Write $`I_W=[W,2W)\cap\mathbb Z`$ for a dyadic block.

Assume $`G^{\rm all}_{\eta,\gamma}`$. One deterministic procedure on separated $`1^\ell,v`$ runs on every input in common time $`2^{O(\ell+1)}`$. For every sufficiently large dyadic $W$ there is one set $`\mathcal E_W\subseteq I_W`$ of size at most $`A W^{1-\gamma}`$ for a fixed finite $A$. For every valid table $v$ of length $`|v|\le\eta\log_2 W`$ and every $`\ell\in I_W\setminus\mathcal E_W`$ the reply is zero at $`p_v^\eta(\ell)\le1/3`$ and one at $`p_v^\eta(\ell)\ge2/3`$. Inside the gap either reply is allowed. At a bad length any subset of the tables can have wrong replies.

Fix $`1/2\le\theta\lt2/3`$ and positive rational exponents satisfying

```math
 \gamma\lt1/2,\quad \sigma\lt1-\gamma,\quad
 \kappa=\min\{\gamma+\sigma,(1+\sigma)/2\},\quad
 \xi\lt\eta,\quad
 \sigma+\lambda\beta\lt\nu\eta . \qquad (19)
```

Here $`\lambda\simeq0.965760`$ and $`\nu\simeq0.405685`$ are defined by [equation (14)](width.md#counting-the-header-together-with-the-rows) and [equation (8)](loader.md). One deterministic procedure on separated $`1^r,e`$ runs on all inputs in common time $`2^{O(r+1)}`$. On every sufficiently large $`N=2^n`$ and for **every** valid source $e$ of length $`k\le\beta n`$, define

```math
 H=\{i\in I_N:p_e^\xi(i)\ge 2/3\},\qquad
 S=\{i\in I_N:p_e^\xi(i)\gt\theta\}. \qquad (20)
```

When $`|S|\le N^\kappa`$, the outputs on $`I_N`$ form a set containing $H$ and contained in $S$. Thus all high and low bits are recovered on every qualifying block, with a stronger low threshold than the premise and no restrictions on the sets of words realizing the fractions. The whole vector costs $`2^{O(N)}`$ including all calls. Every fixed source eventually fits. The result also covers sources changing from block to block. Only the target deadline in (18) with exponent $\xi$ applies in (20).

## Packing with an actual prime

Take

```math
 s=\lceil\sigma n\rceil,\qquad m=2^s,\qquad D=\lceil 1/\kappa\rceil,\qquad
 U=8D\,2^{\lceil\kappa n\rceil}.
```

Use the first prime $q$ above $U$. By Bertrand's theorem,

```math
 8D N^\kappa\lt q\le 2U\le 32D N^\kappa . \qquad (21)
```

Take a fixed power of two $`c_0\ge\max(4,2048D^2)`$, and if $`\kappa=\gamma+\sigma`$ also require $`c_0^\gamma\ge512DA`$. This latter choice is existential if no coefficient bound is given. Set $`W=c_0N`$. Each of the $m$ tables will be tested at each length $`\ell=W+z`$ with $`0\le z\lt W`$. Use the coordinates [of (5) and (6)](positions.md#packing-a-sweep) with $`b=\lceil q/m\rceil`$, $`R=\lfloor W/(qb)\rfloor`$ and $`w=qR`$. Eventually $`q\ge m`$ since $`\kappa\gt\sigma`$. Then

```math
 qb\le 2q^2/m\le2048 D^2 N^{2\kappa-\sigma}\le W,\qquad
 w\ge \frac{mW}{4q}\ge\frac{c_0}{128D}N^{1+\sigma-\kappa}
 \ge4|\mathcal E_W| . \qquad (22)
```

Indeed a complete sweep fits, so flooring loses at most half the repetitions. In the last comparison $`1+\sigma-\kappa\ge1-\gamma`$. Equality covers $`2\gamma+\sigma\le1`$, including the crossover. With strict inequality the extra power of $N$ absorbs every fixed $A$. Thus the same packing works when there is only a bounded number of full sweeps.

The pool at $`(z,c)`$ is determined as follows. Divide $z$ by $b$, divide the quotient by $q$ to obtain sweep $j$ and point $x$, and take $`y=m(z\bmod b)+c`$. If $`j\ge R`$ or $`y\ge q`$ use an empty pool. Otherwise include exactly those $`i\in I_N`$ for which $`P_i(x)=y`$, taking the $D$ base-$q$ digits of $`i-N`$ as coefficients from degree zero. Equation (21) ensures $`q^D\ge N`$. Distinct labels agree in fewer than $D$ evaluations per sweep by the [polynomial estimate](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/Pools.lean).

Suppose on good lengths that every pool meeting $H$ reports one and every pool avoiding $S$ reports zero. Count ones at the $w$ cells incident to each label and take strict majority. Each label uses **distinct lengths**, even as the table index varies. A mandatory label gets at least $`3w/4`$ ones. A label outside $S$ gets at most

```math
 D|S|R+|\mathcal E_W|\le w/8+w/4\lt w/2 . \qquad (23)
```

The first term bounds all cells shared with a possible label, even one of intermediate fraction. This explains the cap on $S$. The second term is a **single** charge across the tables. The [separate-budget argument](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/attain.md#application-with-literal-clock-charges) permits distinct error locations and gives exponent $`\gamma+\sigma/2`$. At the present parameters both branches of $\kappa$ are strictly larger. Nothing in this comparison identifies the exceptional lengths.

[Reports.lean](Reports.lean) verifies the charge in (23). Use the trial $`p=jq+x`$, value $`f(i,p)=P_i(x)`$ and pair bound $`L=DR`$. Subtract $W$ from the exceptional lengths to obtain the set of bad offsets. The two hypotheses on the replies outside those offsets follow next.

## Why these pools are eligible CLOCK tests

For each $e,c$ list one literal table using the [payload of (17)](width.md#what-fits). Its bit length is at most $`\eta\log_2 W`$ eventually by (19). The same table handles **every** $\ell$ in the shell. The fixed interpreter obtains the actual length by scanning the first tape to blank, computes the largest dyadic $`W\le\ell`$, divides by $`c_0`$ to recover $N$, computes $n$ and checks the fields. It derives all bounds above by integer arithmetic, including the ceilings of rational multiples of $n$. No prime, block, list of labels or row matrix is advice. Invalid data and insufficient space for the indicated seed on small blocks can reject.

**Prime and membership.** Use the [sequential prime computation](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#locating-the-pool). Generate all products $`uv\le2U`$ with $`u,v\ge2`$ by nested increasing scans. There are $`O(U\log(2U))`$ records. Merge sorted runs on a fixed number of tapes by doubling run lengths and rewinding after each round. Scanning the sorted result with repetitions skipped finds the first missing integer in $`(U,2U]`$. This costs $`U(\log N)^{O(1)}`$ ticks even with short counters and all copies. Here $`\kappa\lt1`$. Uncharged prime search by trial division would leave a time issue for some of the larger exponents. The table derives the pool coordinates, guesses $n$ bits for $`i-N`$, and checks the polynomial condition by short integer operations. There is one candidate per branch. An empty pool has no accepting branch.

**Event on words.** Use the [population lemma](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#the-seed-and-the-increments) on the first $`4N`$ input bits. Extra bits are ignored, so uniform counting on all words has precisely the intended seed law. At candidate $i$ use the set of words accepted by $e$ through $`D_\xi(i)`$. Choose fixed rational $`\theta\le u\lt2/3`$, $`\Delta=(2/3-u)/2`$, $`\tau=u+\Delta`$ and $`T=Cn`$ for a fixed integer $`C\ge16/\Delta^2`$. The event for a candidate is that at least $`\lceil\tau T\rceil`$ of the observation indices give accepted prefixes of length $i$. Repeated words count at their own indices.

In detail, start with a uniform $`2N`$-bit word. Between successive observations take **two fresh increments**, each added bitwise modulo two. For $`B=2^{\lceil\log_2(8T)\rceil}`$, $`M=2N/B`$, $`J=M/B`$, each increment concatenates $B$ windows of length $M$ of its own uniform $`2M`$ bits at offsets $`jh`$ for $`0\le j\lt B`$ and its own uniform stride $`0\le h\lt J`$. These integer powers fit eventually and $`2N+2(T-1)(2M+\log_2 J)\le4N`$. The [count comparison](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#a-count-bound-under-dependence) for either threshold tail incurs additive error at most $`2T(T+1)((B-1)/J)^2=o(1/N)`$ from the independent binomial law. Together with the independent error $`\exp(-T\Delta^2/4)`$, the wrong-end probability at each specified low or high candidate is at most $`1/(12N)`$ eventually. This applies to arbitrary sets even of density exactly one half.

The pooled event is the union over member lengths **on the same seed**. It has probability at most $`1/12`$ for a pool avoiding $S$, by summing at most $N$ bounds. It has probability at least $`11/12`$ for a pool meeting $H$, by taking one member. Thus the promised replies suffice. No path probabilities or independence between lengths are used.

**Exact path and time.** A successful load restores the input, and every legal completion of loading supplies the specified data. Use the [inclusive test](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length) for the single chosen candidate. For $`\xi=h/v`$ in positive integers the exact exponent in (18) at $i$ is

```math
 \left\lfloor\frac{\mathrm{bitlength}((i+1)^{h+v})-1}{v}\right\rfloor .
```

Compute this and the threshold by integers. Choose exactly the required number of distinct observation indices during a scan, requiring one successful history for each. For each included prefix write [one joint row list](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) of the source, checking the state sequence from zero through first acceptance with at most $`D_\xi(i)`$ transitions. A success at time zero uses the empty list. Replay that same list for every source tape in turn, starting with the prefix on the first and blanks elsewhere. Check every read, write and head move, including the last move and every left boundary. This enforces simultaneous legal choices by induction over the common rows. Conversely, for every seed passing at some member, a legal branch can choose that member, the qualifying indices and their histories. Multiplicity cannot change the event.

The [sequential sweeps](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps) use $`i+1+D_\xi(i)`$ blocks with $`k+O(1)`$ letters each per simulated tape, reusing space between projections. The simulated head stays at its block between steps. There are at most $k$ tapes. Sequential list access, short buffers and counters cost polynomial time in $`k+\log N`$ per step, with full resets charged once per projection. Window formation may rescan $`2M`$ letters for each of $B$ windows. Including listing data read by the loader, the initial scan, prime calculation, threshold, all resets and failed choices, every branch on these inputs takes

```math
 O\big((N+U+T(N+(2N)^{1+\xi}))(\log N)^{O(1)}\big)
 =o(N^{1+\eta}). \qquad (24)
```

The premise still uses $`D_\eta(\ell)\ge(\ell+1)^{1+\eta}/2`$. Thus the intended event is exact through its actual rounded deadline for every sufficiently large block. This is why the proof uses $`\xi\lt\eta`$. The [delayed powers-of-two example](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#what-can-go-wrong) precludes simply identifying the two deadline predicates.

## Deterministic cost and controls

The outer procedure counts $r$, recovers its dyadic block, and scans at most $`\lfloor\beta n\rfloor+1`$ bits of the source field to detect excess length. Use dummy answers for zero, invalid inputs and failed size checks outside the eventual range. Rank the source, list the $m$ tables and form all $`mW=O(N^{1+\sigma})`$ separated calls at lengths $`\ell\lt 2c_0N`$. Read the returned bits and compute each majority in (23). All operations besides calls cost polynomial time in $N$, including copying unary inputs, listing, storing and scanning replies. The calls together cost $`2^{O(N)}`$ with common constants on every input. Even enumerating all $`O(N^\beta)`$ eligible source strings and repeating this block procedure stays within that bound. The outer computation uses no random bits and performs no search for source histories.

For instance take $`\gamma=1/4`$, $`\sigma=1/8`$, $`\eta=1/2`$, $`\xi=1/8`$ and $`\beta=1/16`$. Equation (19) holds since $`\lambda\lt1`$ and $`\nu\gt2/5`$ by (8). Here $`\eta+\gamma\lt1`$. The support exponent increases from $`5/16`$ under separate budgets to $`3/8`$ under a common budget.

Powers of two can be detected by counting length alone. For the easy square image $`2c(t+1)^2`$ with every nonnegative $t$ permitted and fixed positive integer $c$, check divisibility by $`2c`$ and whether the quotient is a positive square. This uses polynomial unary time with no table family or witness construction. Likewise all the rejecting descriptions used in [the width obstruction](width.md#what-fits) have trivial decisions. The finite converse applies only to the stated fixed observations. It gives no necessary cost for unrestricted algorithms, and the existence of the simultaneous procedure remains a premise.
