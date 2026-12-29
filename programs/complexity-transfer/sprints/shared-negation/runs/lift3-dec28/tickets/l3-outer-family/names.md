# Even the coverage test can have no witnesses

Keep the [matrix, restrictions and notation of (1)–(6)](obstruction.md). One might drop the outer event and rely directly on many mixed versions. Two obstructions survive. Each applies on **every word** of one smaller problem selected after seeing the whole outer family.

## What must be witnessed

Use [common laws, activation and slots](../l3-common-laws/blocks.md#activation-and-slots) at `0c3d11cfeba262dadb159f21d327160a1b84e977` and [joint operands, ordinary steps](../l3-joint-operands/width.md#ordinary-steps) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe`. Write $C$ for the common matrix of $N$ rows in the trial, $`A_j`$ for the invertible mixing of version $j$ on these coordinates, $E$ for a list of auxiliary columns and $r$ for a proposed rank. Use $`W_i,x_i,\rho_i`$ for the true enabled span, count and rank at the cut. A genuine witness for name $v$ satisfies

```math
  (A_j(CY+Ez))_{[r]}=(A_jv)_{[r]}, \qquad Y\in W_i .                  \qquad (7)
```

Here $z$ is unrestricted. All base units are required, along with zero. Activation requires a single list for which, for **each** name, a majority of maps has some label present. In the intended induction such votes have actual witnesses. Relax this to allow different lists per name, any coefficients from their whole pooled span and arbitrary label behavior, provided each required name has a witness in that span.

An eligible state with count index $w$ satisfies $`0\le x_i-w\lt g`$ and $`\rho_i\le r+x_i-w`$. The second inequality is an invariant proved using membership, branch and index correctness. It need not be a physical test. At the cut of (3) and the preceding $a$ positions these give

```math
                 r\ge M-8g-l-a.                                     \qquad (8)
```

This covers the true state and **all** eligible incorrect slots.

## Every fixed version and every list at once

Use the terminal restriction with $`k=1`$, $`l=0`$, $`d=\lfloor P/64\rfloor`$. Allow $F$ outer trials at $`s=\Theta(\sqrt n)`$, with $J$ fixed mixed systems in total. For the two scans $`J=Fp`$ where $p$ counts versions per trial. Let $`e_j`$ be the total number of auxiliary columns in system $j$, counting **all** its lists, chosen with knowledge of the matrix and mark and with arbitrary correlations. Write $`r_*=M-8g`$ and concatenate the lists as $`E_j`$. Take

```math
 Q_{j,r}=(A_j[C\mid E_j])_{[r]},\qquad N_{j,r}=(A_j)_{[r]} .
```

These are maps on $`m+e_j`$ variables and on the base names respectively. Here we need only consistency under truncation and that each name map has full row rank. Unrelated systems at different ranks are also covered if we count each separately with its own truncation. For the cited scans neither the number of ranks nor the number of labels multiplies $J$.

Suppose $`J\ge1`$ and

```math
 B_0=F(2s+9g)+\sum_{j=1}^J(10g+e_j)\le d/8,\qquad
 R=\lfloor d/(8J)\rfloor\ge1 .                                      \qquad (9)
```

There are exponentially many choices of the normal such that all outer trials fail (2) through the last $s$ cuts and, at the end, **every system misses at least $R$ unit names** in (7) even with pooled lists. Within each system the same names are impossible at all $`r\ge r_*`$ on every lifted mask.

To prove this take the constraints in (4) for the outer trials with $`a_i=s`$. For system $j$ set $`Q=Q_{j,r_*}`$ and $`D_j=r_*-\mathrm{rank}(Q)`$ on the full domain. If $`D_j\ge R`$, at least $R$ names are absent since the unit images span the codomain, hence span its quotient by the full image of $Q$. No constraint is needed. Otherwise require the common normal $x$ extended by zeros, including zeros on the auxiliary slots, to lie in the **actual** row space of $Q$. This costs codimension at most

```math
                 m+e_j-r_*+D_j=10g+e_j+D_j .
```

The remaining space $X$ of common normals has dimension $`h_X\ge d-B_0-JR\ge3d/4`$. For each low-deficiency system lift $X$ linearly to row combinations $`\lambda_j(x)`$ with $`\lambda_j(x)Q=(x,0)`$. Such a section exists by lifting a basis. The map

```math
                     x\longmapsto\lambda_j(x)N_{j,r_*}
```

is injective since the name map is onto and the row combination recovers $x$. Some $`h_X`$ coordinates are therefore independent fair bits under uniform $`x\in X`$. The probability that fewer than $`h_X/4`$ are one is at most $`\exp(-h_X/8)`$ by the binomial tail bound. Union over these systems and exclude zero. For large $n$ at least half the choices remain. For each such $x$ every indicated unit is impossible in (7). Indeed $`x(W_n)=0`$ on the entire restriction and the row combination also kills the pooled auxiliary columns. Any hit at a larger rank truncates to a hit at $`r_*`$. Since $`h_X/4\ge R`$ the assertion follows. In the low-deficiency systems the number missing is even linear in $n$.

Take $`u=\lceil\log_2(n+2)\rceil`$ and $`f=2\lceil\sqrt{48u}\rceil`$. For common laws $`e_j=(32u+1)(f+6)`$. For the [uniform joint calculation](../l3-joint-operands/uniform.md#scaling-the-same-equations) it is $`(16u+1)(2f+6)`$. With $`p=n^{1/2+o(1)}`$, **any** $`F\le n^{1/2-\epsilon}`$ for fixed $`\epsilon\gt0`$ satisfies (9) eventually and $`R=\Omega(n/(Fp))\ge n^{\epsilon-o(1)}`$. The same proof works for any parameters satisfying (9), including smaller block widths. Waiving fewer than $R$ missing names at an eligible slot still cannot activate it honestly. This extends [the test on predetermined representatives](../l3-shared-amplification/pressure.md#predetermined-representatives-of-every-outer-trial) at `29430da2b56417c05437786e7d5366bf33cabd8d` to all systems in this smaller total budget and gives a multiplicity of missed names.

## Arbitrarily many adaptive versions with short inverse bandwidth

There is a second argument when a unit in an early base position can be recovered from the mixed prefix. Suppose each inverse mixing has bandwidth at most $`\Lambda`$, as in the scans with $`\Lambda=8s`$. Each single proposed coverage certificate may use any auxiliary space of dimension at most $b_1$, the same space for all names. Both that space and the mixing can depend on the **entire mask**, even with unlimited alternatives.

Use $`k=b_1+1\le\sqrt n`$ losses in (3). Use the terminal construction if $`k\le g`$. Otherwise use the fixed interior order with $`l=k`$. Take the first $`e=M-8g-l-a-\Lambda`$ rows of each of the $F$ outer trials. The condition from (4) is now

```math
                  F(\Lambda+10g+l+a)\lt \lfloor P/(64k)\rfloor.       \qquad (10)
```

Indeed we have just used $`\Lambda+g`$ as the effective surplus. Assume $`\Lambda+g\ge s`$, increasing the bound on bandwidth if needed. At the chosen cut and the $a$ preceding positions every such early projection loses at least $k$ rows. For every eligible $r$ we have $`e+\Lambda\le r`$. Applying the first $e$ rows of the inverse mixing to (7) gives

```math
                 (CY+Ez)_{[e]}=v_{[e]} .
```

The left side ranges over dimension at most $`e-k+b_1\lt e`$. All early unit names on the right are required. At least one is impossible. This holds for every possible choice of the mixed system, rank, list and labels at that cut. Genuine coverage still fails if a single proposed list is replaced by an entire pool of rank at most $b_1$.

In particular $`a=s`$ is allowed for the following asymptotic conclusions with $`s=\Theta(\sqrt n)`$.

* A single list in the activation rule has width at most $`2f+6`$. Every $`F=o(n/(s\sqrt u))`$ fails even with unlimited adaptive versions and list choice. For $`g\ge2f+7`$ the terminal version allows arbitrary orders. With slower growth of $g$ the stated all-width result uses one prescribed physical order at the interior cut.
* Pooling **all** lists up to dimension $`O(u^{3/2})`$ still fails for $`F=o(n/(s u^{3/2}))`$ in the prescribed order. A different unconstrained auxiliary direction for every name is outside this assertion. For example on an early image of codimension one, just one additional direction chosen outside it would fill the quotient.

## What this implies about an accepting circuit

For (9), on any lifted positive mask, acceptance through the terminal slots of the joint scan under its two majority votes requires at least $`Fp/4`$ accepting version occurrences. In each choose one accepting slot. Either the index interpretation or eligibility fails, or at least $R$ names there pass a presence vote with no actual witness, even in the full pool. If all these slots are eligible and consistently indexed, this costs $`\Omega(FpR)=\Omega(n)`$ false name assertions counted with multiplicity. This counts occurrences of incorrect assertions. A single physical gate may contribute to many of them. For the common-laws terminal test an individual accepting sample reading an active version has the same per-slot alternative. Under (10) an honest activation at the specified cut is impossible in every version. A continuation requiring an incoming active predecessor at each step must already have broken an invariant by that cut to accept later.

These arguments exclude a proof by witness-preserving activation for small families, including a scheme that gives up (2) but still relies on genuine projected preimages at the eligible slots it uses. Neither scan promises trustworthy flags, indices or memberships in its faulty versions. A true positive answer might use such replies, a different decision on the raw mask, or a rule requiring fewer witnesses. The negative masks also lack witnesses and rejection there is appropriate. Thus **no wrong output bit** of an unrestricted circuit follows. The published larger trial counts escape the obstructions.

[Names.lean](Names.lean) checks the injectivity of the name evaluations, persistence under truncation, terminal rank arithmetic, the dimension budget, the small auxiliary-space obstruction and an exponent estimate used in the pricing argument.
