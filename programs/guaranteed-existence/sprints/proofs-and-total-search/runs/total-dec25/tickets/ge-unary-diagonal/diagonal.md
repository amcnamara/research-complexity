# Sparse integer proofs and small rational mass do not suffice

**Negative answer, candidate for independent review.** There are mixed-width CNFs with polynomial-bit binary integer proofs and polynomial-mass rational proofs at the same logarithmic degree budget $d$, for which **every** unary integer proof has superpolynomial mass, even at unrestricted degree. The rational proof may be very long. The input size for the separation is that of the CNF or the CNF plus a sparse binary proof. This does not give a superpolynomial lower bound in the length of a supplied dense rational list.

## Statement

Take $`h\ge15`$, $`n=2^h`$, $`q=\lfloor n/32\rfloor`$ and $d=4h+2$. Put

```math
r=h-2,\qquad p=\frac{\binom{2r}r}{2^r n(n-1)\binom{n-2}r},\qquad Q=1/p .
```

The formula is $`\widehat A\land B`$ on disjoint bits. Use [the two chains and their XOR encoding](core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` for $`\widehat A`$, with **both** arms, and the raw selector below for $B$. Use the same exact cube convention as there. Let $S$ count distinct nonzero cubes after merging and let $L$ be total absolute coefficient mass. Write $`N=\Theta(n^4)`$ for the variable count.

* There is a binary integer proof of degree at most eight with $`O(n^4)`$ entries and $`O(n^6)`$ bits. There is also a rational proof of degree at most $d$ and mass $`O(n^2)`$, before formal side terms.
* Every real proof at **any degree** has $`S\ge Q`$ or $`L\gt 2^{n^2/4}`$. In particular every integer proof has $`L\ge Q`$.
* More precisely, for all sufficiently large $h$, at any degree budget $`1\le D\le q`$ every real proof of mass at most $`2^{n^2/4}`$ needs at least $Q$ terms charged to $B$ with coefficient magnitude at least $`2^{-6nD}`$. This holds however many other terms are used. It includes $2d+O(1)$.
* The direct integer proof from $B$ alone costs at most $`(4nh)^h`$ units at degree at most $4h$. Since $`Q=2^{h^2-O(h\log h)}`$, the logarithm of minimum unary mass over **all** degrees is $`(1+o(1))h^2`$ in base two. No degree permits polynomial unary size for this family.

Thus the missing polynomial support assumption in [the two-list conversion](../ge-unary-ratio/ceiling.md) cannot in general be recovered by regrouping along shared variables. Any proposed output, with any new consistent refinements of any violations, is subject to the lower bound.

## Dense repair at logarithmic degree

Use [Part B of the density example](../ge-unary-density/density.md) with the new choice $`n=2^h`$. A cut of length $s$ has endpoints $`x_0=1,x_s=0`$, and internal bits. At position $v$ write $`L_v=x_{v-1}(1-x_v)`$ and $`J_v=(1-x_{v-1})x_v`$. Use $h$ selector cuts of length $n$ indexed by $i$ and one hole cut of length $h-1$ for each label $v$. Write primes for the latter. Forbid these cubes after simplifying constants.

```math
J_{iv},\qquad L_{iv}L_{jv}\ (i\lt j),\qquad
L_{iv}J'_{vk},\qquad L_{iv}L_{jw}L'_{vk}L'_{wk}\ (i\lt j,\ v\ne w).
```

Use $O(hn)$ bits and $`O(h^3n^2)`$ clauses of width at most eight. With no assumption of monotonicity, expand

```math
1=\prod_{i=1}^h \left(\sum_{v=1}^n (L_{iv}-J_{iv}) \sum_{k=1}^{h-1}(L'_{vk}-J'_{vk})\right).
\qquad (7)
```

Each inner telescoping sum is one. Each consistent product specifies a selector ascent, repeated selection or hole ascent at a selected label, or gives $h$ distinct labels descents in just $h-1$ holes. In the last case it extends a collision. This proves the competing integer bound in the statement.

Use the lifted first line of [(2)](core.md) unchanged for the binary proof. For the rational proof use the lifted second line. Its residual $`2^{-n}(D_n-n)`$ can be written as $`2^{-n}`$ times at most $5n$ signed units, since each of $2n$ final activities is the sum of two parity patterns and the constant costs $n$. Multiply this residual by (7). Its terms are now legal $B$ terms also testing at most two bits of $`\widehat A`$. The repair has degree at most $4h+2$ and mass at most

```math
5n\,2^{-n}(4nh)^h=o(1).
```

The rest costs $`O(n^2)`$ in mass and $`O(n^3)`$ unmerged entries at width at most eight. The mixed-width formula has $`O(n^4\log n)`$ indexed bits. The formula and binary proof are deterministically printable in polynomial time in $n$. The rational proof can be streamed by enumerating at most $`O(n^3)+5n(4nh)^h`$ choices with polynomial work per choice, including duplicate and conflict handling within each cube and identification of a source. Shared denominators divide $`2^n`$, so each signed numerator and denominator after merging needs $`O(n+h\log(nh))`$ bits. Each term's literal names and source take $`O(d\log n)`$ more bits. Merging can be done in time polynomial in the expanded size by sorting. The lower bound rules out printing an explicit polynomial-length small-mass rational replacement in input-polynomial time.

## A test for every replacement

Assign each cube a single eligible source after merging. Let $a$ be its number of fixed bits on $`\widehat A`$ and $w$ its coefficient. Test the two parts by **independent** random restrictions. Conditional on those restrictions evaluate by the product of two signed laws. Independence refers to the choices of tests. Every identity being tested is allowed to mix both sets of bits in a single term.

**Chain part.** Use the XOR restriction and signed law $`\mu`$ from [the core proof](core.md). The chance the chain part survives is at most $`(3/4)^a`$, including for a term charged to $B$. If $`a\le q`$, a surviving chain part has raw width at most $a$. For a chain source its absolute evaluation is at most $`2^{-n^2/2}`$ by (6). For an arbitrary chain part the same expansion without the defect gives the bound

```math
M_a=(4n+1)^a 2^{2a(n+2)}\le 2^{4na}.
```

Indeed there are at most $2a$ activity factors after taking edge moments. No bound on a surviving chain part of width above $q$ is used.

**Selector part.** Use the pinned-pair estimate of [the supervisor's selector calculation](../../reports/2026-12-26-060558-selector-cost.md) at `6833bd12d4c5f675a07c6555b9a88a8e337b6dbf`, (2). Here is the full argument needed for our parameters. Choose an ordered sample of $h$ distinct labels uniformly, with set $H$, and give the selector cuts single descents there. Set all internal bits on unselected hole cuts independently and fairly. Even an ascent there is legal since the label is unselected.

For each proper subset $J$ of $H$, give $J$ uniformly injective hole values in $[h-1]$ and use hole one on $`H\setminus J`$. Convert each hole to a single descent. Write $`E_J`$ for that law and use

```math
\nu=\sum_{J\subsetneq H}(-1)^{h-1-|J|} E_J .
```

On any proper subset of the labels the marginal is uniform injection. Pair subsets differing at one omitted label. Their marginals coincide with opposite signs by consistency of uniform injections, except for the positive term missing just that label. In particular $`\nu[1]=1`$ and the total variation is at most $`2^h-1`$. Fixed defaults suffice for this argument.

Every $B$ source except a collision vanishes. A surviving collision fixes **two particular selectors** to two particular distinct labels and requires the same hole there. Its evaluation vanishes on a proper marginal. Thus for any nonzero evaluation the term must read internal hole bits on all $h$ selected labels. If it reads $j$ hole labels in total, the event is impossible for $`j\lt h`$. Otherwise the probability of this event, including both selector requirements and survival of outside tests, is at most

```math
\frac{1}{n(n-1)}\frac{\binom{j-2}r}{\binom{n-2}r}2^{h-j}\le p .
\qquad (8)
```

Indeed each of the $j-h$ outside labels costs a fair-bit test. The ratio of consecutive values of $`\binom ur 2^{-u}`$ is $(u+1)/(2(u+1-r))$, giving the two maxima at $2r-1$ and $2r$. The argument uses $`n\ge 2h`$ and $`h\ge3`$. The stronger parameter restriction in the earlier [integral projection](../../reports/2026-12-26-055058-alignment.md) is unnecessary here. No integral averaging is needed.

**Combine the estimates.** For each fixed pair of restrictions let $`v_i`$ be the evaluated term including its coefficient. Then $`\sum_i v_i=1`$ since the signed laws have mass one. Consequently $`\sum_i\min(1,|v_i|)\ge1`$, either by a single term or by the triangle inequality. Average this last inequality over the restrictions. Define

```math
\beta=2^{h-n^2/2},\qquad \gamma_a=2^h M_a .
```

The following charges sum to at least one. In each cell multiply the displayed charge by $`(3/4)^a`$.

| Chosen source | $`a\le q`$ | $`a\gt q`$ |
|---|---|---|
| $`\widehat A`$ | $`\min(1,\beta \lvert w\rvert)`$ | $1$ |
| $B$ | $`p\min(1,\gamma_a \lvert w\rvert)`$ | $p$ |

For the top row use the selector variation bound. For the bottom row use that bound together with (8) and independence of the restrictions. The cap of one applies **before** averaging, even to an arbitrarily large signed value. In particular none of these estimates requires positivity of the chain law or of its marginals.

To see the all-degree consequences, $`p\ge n^{-h}`$ by $`\binom{2r}r\ge2^r`$ and $`n(n-1)\binom{n-2}r\le n^h`$. Also $`(3/4)^q\le2^{-q/3}\le n^{-h}`$ since $`q/3\ge h^2`$ at $h=15$ and the left side of this last comparison doubles with each increment. Therefore

```math
1\le pS+\beta L.
```

If $`pS\lt1`$, the gap is at least $`1/(2^r n(n-1)\binom{n-2}r)\ge 2^{-h-h^2}`$ since $S$ is an integer. But $`\beta\,2^{n^2/4}=2^{h-n^2/4}\lt2^{-h-h^2}`$. This proves the real tradeoff. The integer conclusion uses $`L\ge S`$ and $`2^{n^2/4}\ge Q`$. Finally $`p^{-1}=2^r h(h-1)\binom nh/\binom{2r}r`$ gives the stated asymptotics.

For the degree-sensitive claim the right column of the table is absent. On $B$ terms we have $`\gamma_a\le2^{5nD}`$. The number of possible distinct cubes is at most $`(1+2N)^D`$. Those with $`|w|\lt2^{-6nD}`$ contribute in total at most $`p(1+2N)^D 2^{-nD}=o(2^{-h-h^2})`$, uniformly for $`1\le D\le q`$. Chain sources contribute at most $`\beta L`$. Apply the same discrete gap to $p$ times the number of remaining $B$ terms. This proves the third assertion.

## Formal conventions and verification

Formal twin identities reduce to these pointwise identities by evaluation at **all degrees**. The converse cost for the stated upper bounds is at most a factor $`2^s`$ at their actual degree $s$, by the complement expansion in [the core proof](core.md). Use $s=8$ for the binary certificate. For the rational repair $s=4h+2$ gives only a polynomial factor and still makes the repair mass $o(1)$. The rest uses $s=8$, so even this accounting gives $`O(n^2)`$ rational mass. Formal side terms for (7) cost a factor at most $`2^{4h}`$ and preserve the leading logarithmic estimate. These charges do not limit the degree of a competing refutation.

[Core.lean](Core.lean) checks the chain identities, slice recurrence, sum over incident ports given the matching inclusion step, and defect under the weighted count hypothesis. It also checks the exponent, mass consequence and the capped inequality with its finite averaging step. The last two cap lemmas work over ordered fields. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The signed laws, counting of free bits, bounds on individual evaluations and probabilities, and CNF applications are hand arguments. [diagonal.py](diagonal.py) uses exact fractions and the earlier [selector generator](../ge-unary-density/density.py). It verifies proper marginals through six labels, tests the repair for one lifted activity minus a constant, and attains (8) on the two full selector lists with 1,116 and 2,908 terms. With four selectors on six labels it tests all hole refinements of a fixed first-hole collision including nonmonotone unselected cuts. The maximum hit rate is $1/120$. Replay from this directory.

```sh
python3 -B moments.py
python3 -B diagonal.py
file="$PWD/Core.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The closest general simulation question and the prior attributed qualitative separation are identified in [the core comparison](core.md). The selector uses the relativized pigeonhole idea of [Atserias, Lauria and Nordström, v1, §3 and Lemmas 3.2 and 4.8](https://arxiv.org/pdf/1409.2731v1). The extra promise here is small rational **mass on this same CNF** at logarithmic degree. No theorem about fractional support alone gives that guarantee.
