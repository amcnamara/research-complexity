# A hard set of inputs sharing almost all their ones

The [earlier request count](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/menu.md) used arbitrary dense inputs of one weight. A circuit may change the address of its residual as the input changes. Here the entire count takes place **after** fixing all but $t$ of the low word's ones. The available states can depend on these common pins. We also allow steps with contradictory signs, subject to a precise rule for what shortens the interval.

## The claim

Use the [same fixed seed and binary gates](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/requests.md#setup-and-exact-scope) of [Kardeş v1, Section 3](https://arxiv.org/pdf/2612.00464v1#page=6). Logs are binary. At ambient length $n$ write

```math
L=\log n,\quad m=\Theta(L^2(\log L)^3),\quad
\lambda=\log m,\quad \tau=\log\lambda .
```

The seed $h$ accepts supersets of images of at least $k/2$ distinct points from evaluating a polynomial of degree below $c$ on $`1,\ldots,k`$ over the prime field of order $m$. Use $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\lambda)=\Theta(L\sqrt\lambda)`$ and $`k/2-c\lambda=\Omega(k)`$. The random image $Y$ uses independent uniform coefficients.

Take any sufficiently small fixed $`a\gt0`$, weight $`2am\le p\le3am`$, and depth $`1\le d\le K L`$ for any fixed $`K\gt0`$. Take $`\omega\to\infty`$ with $`\omega\le\sqrt\lambda`$. Put

```math
t=\lfloor m2^{-\omega}\rfloor,\quad
|F|=p-t,\quad
\mathcal X_F=\{X:F\subseteq X,\ |X|=p,\ h(X)=1\}.
```

For a $`1-o(1)`$ fraction of such $F$ the following statement holds for **any** fixed lists chosen after seeing $F$. Let $`2^H\ge n`$ bound the number of cumulative deletion sets $W$, the number of signed implementations per set and the size of each. If every $`X\in\mathcal X_F`$ admits the explanation below, then for a constant $`\epsilon\gt0`$,

```math
\omega H 2^{H/d}\gt\epsilon c .
\qquad (1)
```

At $`H\le CL`$ this requires $`H/d\ge\tau/2-\log\omega-O_C(1)`$. In particular for $`\omega\le\lambda^{1/2-\nu}`$ with fixed $`0\lt\nu\lt1/2`$, the depth remains $`O_{C,\nu}(L/\tau)`$. In that smaller range, at depth $`\Theta(L)`$ we need $`H=\Omega_{\nu,K}(L\tau)`$ with the constant also depending on the lower bound for $d/L$. These statements do not assume an ordinary size upper bound.

## What counts as a step

Start at $`W=\varnothing`$ with data $`z=X\setminus W`$ on $`B=[m]\setminus W`$. All later sets are cumulative supersets. The starting pins $F$ can be deleted within the proof. Use any paid positive DAG $P$ on both signs with

```math
P(x,[m]\setminus x)=0
\quad\text{if }x\subseteq B,\quad |x|\ge m/1024,\quad h(x)=0 .
\qquad (2)
```

In particular any exact implementation of the residual seed on true signs works. Equation (2) concerns the source before substitution. The positive output need only reject the no words at $p+d$.

* For an ordinary step there is a true proof $`P(z,T)=1`$ with $`T\subseteq[m]\setminus z`$. As in [the proof semantics](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/requests.md#setup-and-exact-scope), set precisely the negative inputs in $T$ high. Each requested $`i\in T\cap B`$ has a child whose set includes $`W\cup\{i\}`$, except that $`\lfloor\zeta c/\log(2\omega)\rfloor`$ distinct requests can be excused for sufficiently small fixed $`\zeta\gt0`$. Count this step toward depth on each such branch.
* We allow any additional transitions to supersets that contribute **zero** toward depth. These include following an inconsistent request $`i\in z`$ to a child that deletes it. They can even skip signed computation. The explanation must be finite. For a mixed proof that works after removing the inconsistent requests, follow the truthful subproof if it has the ordinary responses. Otherwise a zero-credit continuation suffices.
* Stop after $d$ counted steps or at an ordinary step with no unexcused request. At the terminal set require $h(z)=1$ or that **every** extension inside $B$ to some feasible weight between $`|z|`$ and $`|z|+d`$ is a yes. The latter follows if a positive signal on the remaining bits accepts $z$ and rejects all residual no words just at that weight.

The distinction is used when an interval is shortened by the extra one lost on the rejecting side. An absent low bit that is present on the rejecting side supplies this difference. A bit already present on both sides does not. For a mask removing $j$ low ones, decreasing both weight targets by $j$ preserves their gap. Charging an additional unit of progress needs a separate justification. This proof makes no inference from an arbitrary circuit's correctness to the existence of these steps.

## A fixed choice of pins

Let $N$ be an independent uniform ambient word. Independently include each coordinate in $R$ with probability $`3t/(m-|F|)`$. For uniform $F$ of the stated size, each prescribed support of size $l$ lies in $`F\cup R\cup N`$ with probability at most

```math
\left(\frac{1+3t/(m-|F|)}{2}+\frac{|F|}{m}\right)^l .
```

Expand by the subset assigned to $F$ and bound sampling without replacement by the corresponding powers. The seed margin and a union over $m^c$ polynomials show that, except for a $`2^{-\Omega(k)}`$ fraction of $F$, the conditional probability of seed acceptance is at most $`2^{-\gamma k}`$ for fixed $`\gamma\gt0`$ by Markov's inequality. This estimate remains valid with a smaller filler density. For any set of $j$ further forced positions chosen independently of these coins, the probability increases by at most a factor $2^j$, by conditioning $N$ to contain them.

Also, for a uniform $2t$-set $`R_*`$ outside $F$, except with joint probability at most

```math
m^c 2^k(4a)^{k/8}=2^{-\Omega(k)},
```

every witness meets $`F\cup R_*`$ in fewer than $k/8$ places. This union is uniform at its size. Require the conditional failure probability given $F$ to be $o(1)$, again by Markov. Fix a good $F$ for both estimates. They precede all lists.

## The request estimate with sparse noise

Fix a domain $B$, $`D\subseteq B\setminus F`$ with $`|D|\ge m/128`$, and extra ones $`E\subseteq B\setminus(D\cup F)`$ of size $o(k)$. For $R$ a uniform subset of $`[m]\setminus F`$ of any size $`r\in[t/2,2t]`$, form

```math
z=(Y\cap D)\cup((F\cup R)\cap B)\cup E .
```

If $`A\subseteq D`$ has size at most $`\delta m/\omega`$, then for signed $P$ satisfying (2) of size at most $`2^{\xi c}`$,

```math
\Pr\left[\exists T\subseteq[m]\setminus z:\quad
P(z,T)=1,\quad |T\cap(D\setminus A)|\le
\frac{\zeta c}{\log(2\omega)}\right]\le 2^{-\zeta c}
\qquad (3)
```

for small fixed $`\delta,\xi,\zeta\gt0`$. No randomness is required of the pins after the two preceding estimates.

Here are details of the change to [the likelihood calculation (5)–(11)](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/requests.md#why-disclosing-the-pool-does-not-identify-the-image). First use independent fillers outside $F$ of density $`\rho=r/(m-|F|)`$. Conditioning on $r$ costs at most $m+1$. Disclose $`O=(Y\cup R)\cap A`$ and fillers outside $A$. To allow a doubled pool, truncate at $`|Y\cap A|\le b k/\omega`$ with $b$ small and $`\delta`$ much smaller. Failure costs at most $`(4\delta/b)^c`$ by the factorial moment at order $c$, since $`k/\omega\gg c`$. Put $`V=D\setminus A`$.

Use an even cutoff $`u=\Theta(c)\le c/4`$, $`J=C_0u\lambda`$ and $`q=\lceil\tau\rceil`$. For $`u/2\le\ell\le u`$, a list of at most $`J^\ell`$ sets of size $`\ell`$ in $V$ can depend on the disclosure. For one fixed $`\ell`$-set $S$, the planted likelihood relative to independent bits of density $`\rho`$ on $A$ is averaged over $Y$ with the indicators of truncation and $`S\subseteq Y`$. Each image contributes $`{\bf1}[Y\cap A\subseteq O]\rho^{-|Y\cap A|}`$. In the $q$-th moment take independent images. Integrating the product charges each image $`\rho^{-|Y\cap U|}`$ where $U$ is the union of earlier traces on $A$, of size at most $qk$.

Condition on those earlier images and integrate from last to first. Put $`r_0=\lfloor c/2\rfloor`$. Below $`r_0`$ hits, expand the charge in powers of $`\rho^{-1}-1`$ and use joint containment of $S$ and each chosen subset of $U$. It costs at most $`(k/m)^\ell\exp(O(q/\rho))`$ since $`\ell+r_0\le c`$ and $`k^2/m=O(1)`$. On the tail the factorial moment at $`r_0`$ gives a bound of $`(k/m)^\ell`$ times

```math
\rho^{-bk/\omega}
\left(\frac{\mathrm e q k^2}{m r_0}\right)^{r_0}
=2^{-\Omega(k)} .
```

Indeed $`\log(1/\rho)=\omega+O(1)`$, so a small enough fixed $b$ suffices. Hölder on the reference observation and counting measure on $S$ now gives the same list bound as before with prefactor $`\exp(O(q/\rho))`$,

```math
\exp(O(q/\rho))
\left[J\frac{k}{m}
\left(\frac{\mathrm e m}{\ell J}\right)^{1/q}\right]^\ell
=2^{-\Omega(c)} .
```

Here $`q/\rho=m^{o(1)}=o(c)`$, $`m/(\ell J)=O(\lambda)`$ and we choose $u/c$ sufficiently small after fixing $`C_0`$.

To apply the list estimate, first allow no requests in $V$. Set all negative wires in $V$ to zero, their positive inputs to the variable bits ORed with fillers, and all other positions to their disclosed true signs. This is a positive circuit. On uniform bits of $V$ its acceptance probability jointly with truncation is $`2^{-\Omega(k)}`$. Indeed its output is dominated by the full signed evaluation. The weight exceeds $m/1024$ except with exponentially small probability. For the seed test use the fixed-pin estimate with the forced positions $`(Y\cap A)\cup E`$, averaging over fillers **before** conditioning on any disclosure.

Apply [Cavalar, Kumar and Rossman v2, Section 2](https://arxiv.org/pdf/2012.03883v2#page=8) as in [the earlier positive test](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/requests.md#turning-a-short-proof-into-a-positive-test). On uniform bits, closure adds at most $`|V|^{-u}`$ error per gate. A nonzero final approximant accepts at least $`2^{-u/2}`$. Thus its chance of being nonzero with truncation is $`2^{-\Omega(k)}`$. Each gate losing a positive by trimming has a list as just bounded, for an absolute $`C_0`$. Union over gates and sizes with small enough $`\xi`$. Finally a uniform enlargement of $A$ by $`\lfloor\delta m/\omega\rfloor`$ positions catches any one fixed proof with $j$ extra requests with probability at least $`(\delta/(2\omega))^j`$ in the range of (3). The zero-extra estimate for each enlarged pool gives (3) on reducing $`\zeta`$.

## Repeated proofs inside the same set of inputs

Suppose (1) fails. Set $`b_*=\lceil 2^{H/d}\rceil`$ and $`s=\lceil b_*\omega/\delta\rceil`$. Then $`sH=O_\delta(\epsilon c)`$ and $`sc=o(k)`$ since $`s=O(c/L)=O(\sqrt\lambda)`$. Sample a permutation of the positions outside $F$ and a random $Y$ independently. Let $`R_*`$ be its first $2t$ positions and $`R_J`$ the positions at indices $J$ within that prefix. For fixed $J$ this gives uniform fillers of size $`|J|`$.

Start with $`U=E=\varnothing`$. In each of at most $s$ invocations the word is

```math
X=F\cup(Y\setminus U)\cup R_J\cup E,\qquad |X|=p .
\qquad (4)
```

Require $`t/2\le |J|\le 2t`$. $U$ is the union of earlier terminal sets, and $E$ contains at most $4c$ extra positions per invocation. Initially use a prefix bringing the weight to $p$, possible since $`k=o(t)`$. A valid image ensures truth at the start.

Continue while the complement of $U$ has more than $m/32$ positions. A set $W$ is small if $`|W\setminus U|\le \delta m/(\omega b_*)`$. For a small current $W$, take all small list members containing it. The positions outside $U$ belonging to at least a $`1/b_*`$ fraction of these candidates number at most $`\delta m/\omega`$ by incidence counting. Intersect that pool with

```math
D=[m]\setminus(U\cup W\cup F\cup E).
```

Eventually $`|D|\ge m/128`$ by smallness of $a$. Apply (3) with $`B=[m]\setminus W`$ and extra ones $`E\setminus(W\cup F)`$. It applies to exactly $`X\setminus W`$. Outside the exceptional event, at an ordinary step an unexcused request outside the pool in $D$ exists. Follow its response. If still small, the number of candidates drops by a factor strictly greater than $`b_*`$. On a zero-credit transition the count cannot increase. The [earlier incidence and path proof](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/Menu.lean) applies after contracting these transitions. No small ordinary step can end early, and $d$ strict drops would leave fewer than $`2^H/b_*^d\le1`$ candidates. Thus the terminal set $W$ adds more than $`\delta m/(\omega b_*)`$ positions to $U$.

Set $`U'=U\cup W`$. Add to $E$ the first $4c$ coordinates outside $`W\cup E\cup F`$ in fixed order, or all if fewer, obtaining $E'$. If the batch has size $4c$, require fewer than $c$ hits by $Y$ and fewer than $2c$ by $`R_*`$. For a fixed batch failure is at most

```math
\binom{4c}c(k/m)^c+\binom{4c}{2c}(2t/(m-|F|))^{2c}=2^{-\Omega(c)} .
```

The new temporary word in (4), keeping $J$ for now, contains $`X\setminus W`$. The batch supplies at least $c$ new positions for a terminal extension or the temporary word contains all of $B$. Thus the word is true and has weight at most $p+4c$.

If too light, add missing indices in increasing order until reaching $p$. If too heavy, protect a fixed witness of the temporary word, $Y$ and $E'$, together at most $3k$ positions. Remove the excess in pieces of size at most $`h_0=\lfloor t/(16k)\rfloor`$. Each piece can be removed by deleting a consecutive block of that many indices in the current ordered list $J$ whose positions miss the protected set. Indeed, while overweight there are at least $t/2$ indices by (4), hence more than $3k$ disjoint candidate blocks. The removed positions are outside $F$ and the weight drops by exactly the block size. At the end $`|J|\ge t-k-4cs\ge t/2`$. This repair uses at most

```math
1+4c/h_0=O(1+2^\omega)=m^{o(1)}
```

blocks. A single block for the entire excess need not exist at this density.

For the simultaneous estimates specify all ordered lists of at most $s$ terminal sets, and all possible index edits above. Each edit costs $O(\log m)$ bits. Including the current $W$ and source, the log count is at most

```math
(s+O(1))H+O((s+1)(1+2^\omega)\log m)=O_\delta(\epsilon c).
\qquad (5)
```

All events used for (3) and the batch estimates are now over fixed choices. Also require $`|Y\setminus U|\lt k/4`$ for each final union whose complement has size at most $m/32$. Failure costs at most $`4^{-c}`$ per union by the factorial moment at $c$ on the evaluation points. Take $`\epsilon`$ small. By (5), all these events hold with probability $`1-o(1)`$ together with image validity and the witness bound on $`F\cup R_*`$. There was no charge per proof or history within one invocation.

After at most $s$ invocations we reach such a final union. A witness inside (4) then has size less than $`k/4+k/8+4cs\lt k/2`$, a contradiction. This proves (1).

## Keeping every invocation inside one larger word

For $`\omega=A_0\tau`$ with any fixed $`A_0\gt0`$ the following stronger property will be useful. For any fixed lists violating (1), with probability $`1-o(1)`$ over the same image and permutation there is a word in $`\mathcal X_F`$ contained in

```math
M=F\cup Y\cup R_*
\qquad (6)
```

without an explanation in those lists. For honest true terminals omit all extra positions. For the extension version, make these changes.

Use the first $`\lfloor3t/2\rfloor`$ indices for $J$, reserving the rest through $2t$ for extensions. For each possible terminal $W$ use a fixed batch of $`\lceil 40c m/t\rceil=o(k)`$ positions outside $`W\cup F`$. If unavailable the terminal test is impossible on the witness event for $`F\cup R_*`$, since even $B$ cannot contain a witness. In every such batch there are at least $4c$ reserved positions and fewer than $c$ image positions except with probability $`2^{-\Omega(c)}`$ per batch. For the first estimate, sample independent bits with the reserved fraction as density, use a binomial lower tail with mean at least $20c$ and condition on the modal total count. The second uses interpolation at $c$ as before. Choose the batch also outside the previous $E$, as a function of the sequence so far. Its size is still available for every feasible terminal, since $`|E|\le sd=o(k)`$. Add just $d$ fresh reserved positions outside $Y$ from this batch. The same proof works and all words (4) lie in $M$. To keep (3) unconditional, count all candidate $d$-subsets of each specified batch **before** the permutation, with log cost per invocation at most $`d\log(\mathrm e\lceil40cm/t\rceil/d)`$.

This increases (5) by at most $`O_\delta(\epsilon c)+o(c)`$. Indeed $`d\log(\mathrm e\lceil40cm/t\rceil/d)=O(d\tau+L)`$ for $`d\le KL`$. When $`H/d\ge\tau/8`$ this is $O(H)$. Otherwise $`s=O(\tau\lambda^{1/8})`$ and $`sL\tau=o(c)`$. All constants are fixed before choosing $`\epsilon`$. This proves (6) with the same order of bound.

## Verification

Run `python3 -B cap.py` here. [Exact checks](cap.py) compare 5,760 likelihood identities and 2,880 repeated-intersection moments on the prime fields of orders five and seven, after fixing a coordinate to one. Three filler densities include $1/17$. A separate deterministic replay exercises 900 weight repairs, of which 821 need multiple blocks using the stated block cap. It skips 3,867 first blocks to protect a witness, image or extra position. These tests check local accounting. The asymptotic and probability arguments are hand proofs.
