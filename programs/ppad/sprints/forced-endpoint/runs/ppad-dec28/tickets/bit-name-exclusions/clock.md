# Canonical inputs, lengths and bit costs

## Domain and premise

Use the [program promise](../../../../../../CONTROL.md) and the [measure](../bit-dense-control/density.md#measure) at `1810e73fdce1ab936d77a7c1bc9b57b61c426e74`. An edge is $`u\to v`$ with $S(u)=v$ and $P(v)=u$. At the distinguished source $`P(0)=P(S(0))=0`$ and $`S(0)\ne0`$. Genuine endpoints have exactly one incident direction, excluding isolated vertices and loops. All genuine endpoints other than the source must have the same first bit. The computation may choose freely when labels mix.

Write $N$ for the full explicit length of an ordinary End-of-Line instance $x$ and a supplied Boolean circuit $`C_0`$, including its wiring. Use the fixed padded relation $`\mathcal R`$ and pair

```math
A_i=\{(x,C_0):\ \forall y,\ \mathcal R(x,y)\Rightarrow C_0(y)=i\},\qquad i\in\{0,1\}.
```

Use the inherited candidate [normalization](../bit-canonical-padding/canonical.md#interface-and-clocks) at `30a50e324c906eee8ae9973c49c3a146d8511704`, based on the [agreement](../bit-source-scope/agreement.md#removing-the-supplied-circuit) and [width](../bit-source-scope/width.md) comparisons at `1810e73fdce1ab936d77a7c1bc9b57b61c426e74`. This includes the conventions for invalid inputs. The normalization incorporates the circuit, makes the first step mutual and preserves the full set of legal answer labels. It uses $`O((N+1)^4)`$ time with linear vertex width.

Take $n$ to be the least power of two at least $`\max\{c(N+1),n_0\}`$ as in [the parent schedule](../bit-variable-names/scope.md#the-full-pair) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. Here $c$ is the fixed normalization constant and $`n_0`$ is one sufficiently late starting dimension. Use $`m=n^d,\ k=m-n`$, for fixed $`0\lt\epsilon\lt1`$ and integer $`d\gt1/\epsilon`$. The threshold absorbs all eventual inequalities. These are existence parameters if the onset is unspecified. The whole schedule is computable from the full length and fixed integers.

For a promised core $X$ and a loop background $Y$, write $`X\otimes Y`$ for the independent product, core first. Each edge is precisely a pair of edges. Since the only background edge is its zero loop, the product preserves every edge of $X$ once, with both suffixes zero. All other vertices are isolated. Both source tests and all endpoint labels, even on disconnected components, are preserved. This also gives the label statement on mixed cores. Reading the separately widened core names and subtracting $n$ from the used background names recovers the two prints.

## Distinct promised mass

Let $`F_j=1+2j+8(j)_2+128(j)_3`$, where the parentheses denote falling factorials. These are all distinct rows zero at zero. Use base-two logs and binary entropy $`h_2`$. The inherited [promised count](../bit-uniform-padding/mass.md) at `7d0f55cf16a49756bae673d3211ac7eade58569a` gives

```math
\gamma=\max_{0\le t\le1}\big(h_2(t)+\log_2(1+(1-t)^3)-1\big),
\qquad B_m=F_m^{2m}2^{\gamma m+O(\log m)} .
```

Here $`B_m`$ counts all distinct promised locality-three prints. The positive direction needs only the upper bound from [the source count](../bit-dense-control/density.md#counting-the-first-and-second-steps). The [adverse sets](adverse.md) also use the lower bound. We keep these candidate inputs separate from the excluded-name loop estimate.

Suppose a single deterministic bit computation has all-input time $`T(l)\le K_0(l+2)^{b_0}`$ for fixed $`K_0,b_0\ge1`$. Eventually on every scheduled dimension suppose it errs on at most the fraction $`2^{-\gamma m-m^\epsilon}`$ of this full promised domain. Also assume at each normalized side core the [positive certificate property](evidence.md#quantified-claim) with fixed $a,w$. The clock gives no such structure by itself.

## Cost of one uniform list

Use [the exact seed counts](printer.md#distinct-prints-and-the-inner-sample). The list supplies $`J_{\star}=A\,2^{Ge}J`$ distinct products of one core. The length of each is

```math
N_m=m+1+2m(2+3(\ell+1)+8),\qquad \ell=\log_2 m .
```

This pays for the unary header $`1^m0`$, both maps, two arity bits, three one-based ordered names with all leading and padding bits and eight lexicographic table slots per record. The core contributes exactly $2n$ rows per copy, including the localized readout. The background contributes $2k$ ternary rows containing $6k$ actual names and $16k$ printed truth bits, of which $`7(2k-p)`$ are free parameters. Every copy includes the entire core. No sharing is deducted. Irrelevant arguments are real printed fields too.

For definiteness here is a loose multitape bit clock. All instructions can be implemented by sequential scans with counters of logarithmic size at fixed parameters. Choose field representations by enumerating monic binary polynomials and trying monic divisors through half the degree. The fields of degrees $`h,\ell,e`$ cost $`O(2^{3e/2}e^2)`$ together. The inner enumeration of degree $t$ costs $`O(Q^{3/2}t^2)`$ in trials. Enumerate the latter in the outermost loop or store the resulting polynomials for sequential replay.

* For a catalog, generate all entries and all triples of indices. Each entry has at most $m$ labels and $r\le m$. Usability, pair intersections, all $m-1$ masks and the lexicographic list of good triples can be checked by exhaustive scans. For example for each of at most $`m^3`$ triples copy the three candidate sets by scanning at most $`m^2`$ labels and compare them pairwise. Generate the fixed $H$ by enumerating its selector and index pairs. A bound $`O_{a,w,d}(m^7)`$ per catalog suffices, including the checks on discarded catalogs.
* Each row selector is computed by polynomial evaluation at cost $`O(Ge^2)`$ by ordinary binary field arithmetic. For a row one may scan the entire list of at most $`m^3`$ triples, the entry labels and the layer lists to retrieve the maps and test position membership. Successive inner powers and inner products cost $`O(N't^2)`$ per seed. The truth-first sequence can be stored and read back in separate sequential passes. The counters, translations, table generation and label computations fit in $`O_{a,w,d}(m^7+N't^2)`$ per product. Repeating the inner field trials per catalog and selector instead is also within the bound below, since $`J\ge Q(Q-1)/(2t)`$.

For example an all-input cost bound, including the assumed bit computation at each copy, is

```math
O_{a,w,d}\left((N+1)^4+2^{3e/2}e^2+Q^{3/2}t^2+m^{2D_0+7}+J_{\star}\big(m^7+N't^2+N_m+T(N_m)\big)\right).
```

Here $`e=4\ell`$, $`G=O_{a,w,d}(1)`$, $`D_0=2t_0+1`$ is fixed, $`N'=O(m\log m)`$ and

```math
Q=O_w\big(m^{6+10t_0+a(1+2^w\log_2 w)}\log m\big),\qquad
J_{\star}\le m^{2D_0+4G}Q^2/t .
```

The displayed exponents are large constants. All $`J_{\star}N_m`$ bits and $`J_{\star}`$ outputs are charged. A running majority tally needs only logarithmic counter space. The list does not require the error terms, their recognition, randomness or any advice dependent on length.

## Implication

At a canonical side input all products are promised on that side. The [term bounds](evidence.md#quantified-claim) give at least $`3J_{\star}/4`$ correct outputs there, so their strict majority separates the canonical pair uniformly. Intersections of the clean index sets at different inputs are unnecessary. The same clock bounds all mixed cases. Conversely, under the [reverse comparison](../bit-canonical-padding/canonical.md#quantifiers-and-converse) an exact canonical separator gives an exact local separator, with empty errors satisfying the enlarged structure. These are conditional structural implications. They supply neither a typical-case computation nor an unrestricted separation.
