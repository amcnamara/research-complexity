# A rank bound at linear absolute mass

**Candidate theorem.** Let $S$ count just the switches in the first link of the switched count chain. In the single-source proof model below, for each fixed $C$ and all sufficiently large $n$, absolute real mass at most $CS$ implies $`r=\Omega_C(S)`$ on original terms. With charged gates and all readings counted it also implies $`a r_{\rm all}=\Omega_C(S)`$, where $a$ bounds direct original inputs to a charged gate. Both orders for bounded arity are achieved with total mass $`O(S)`$ using binary gates. Terms can force arbitrary count failures, including discrepancies of two, anywhere in the chain.

The argument sums tests on disjoint sets of rows. The important point is how to suppress large parity masks in one set without disturbing cancellations in many other sets.

## Exact identity and costs

Use the [fixed generator](https://github.com/amcnamara/research-complexity/tree/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost) and [extension rules](../bit-extensions/projection.md#rules-and-input). Put

```math
m=\lceil\log_2(8n)\rceil,\qquad M=2^m,\qquad
R=512(2m-1),\qquad S=RM/2.
```

There are $n$ main links and one terminal link. Each takes a word through 512 fixed Beneš networks of two-input, two-output count-preserving switches. A main link starts with $n$ ones plus the preceding $2n$ activities, using $`n+1`$ extra ones in place of those activities at the start. It compares the final word to doubled new activities. The last link sends the last activities to $n$ ones. Pad with zeros throughout. Each raw wire or activity **site** is the XOR of a private pair of lifted input bits. There are no switch-setting variables. Each lifted preimage of a bad local pattern is forbidden.

Take one finite list, fixed before seeing the original input $x$ or any helper settings $y$, with the exact real identity

```math
\sum_i \alpha_i C_i(x) H_i(y) + \sum_k\beta_k E_k(x,y)=1.
```

Each $`C_i`$ is a cube fixing a complete forbidden pattern for one original clause, with arbitrary original literal refinements. Each $`H_i`$ fixes any helper literals. Either polarity is allowed everywhere. Each helper is defined once in an acyclic list of Boolean gates. Let $g(x)$ denote its full consistent evaluation in that order.

* Under substitution there are no $`E_k`$ terms. Equality holds at $`(x,g(x))`$ for **every** $x$.
* Under charging each $`E_k`$ fixes the inputs and incorrect output of one gate, with arbitrary further literals. Equality holds on the **entire** augmented cube. At consistency all errors disappear. The total absolute mass is $`A+\sum_k|\beta_k|`$ where $`A=\sum_i|\alpha_i|`$. In fact the lower bounds use only $A$. Identical cubes may be collected with any valid source retained.
* Every helper read on an original term must be affine over $`\mathbb F_2`$ at consistency. Take $U$ to be the joint span of their linear parts and $`r=\dim U`$. There is no restriction on error readings for this bound. For the separate charged bound take **every** read helper to be affine, including parents, outputs and refinements on wrong rows. Write $`r_{\rm all}`$ for that joint rank. A charged source has at most $a$ direct original inputs. Gates never read in a term need no affinity assumption.

Rank does not count the ordinary literals of a cube. The lower bounds impose no limit on definitions, reuse, coefficients or literal count. There is no error allowance, adaptation or randomized witness.

## Disjoint tests

Take integers $`t\ge1`$ and $N$ with $N$ a power of two, $`N\ge2^{24}`$ and $`4096N\le n`$. Use

```math
D=\left\lfloor\frac{N}{64\cdot4097}\right\rfloor,\quad
q=\lfloor D/8\rfloor,\quad t\le q,\quad \eta=2^{-90D},\quad
h=\log_2 N+14,\quad W=\lfloor m/h\rfloor\, M/(16384N).
```

We use two inputs from `bit-even-violations` at `b769f6445c7f50a804bccb5646451211723359c2`.

1. [Folding, (10)](../bit-even-violations/fold.md) supplies $W$ disjoint windows of physical wire sites **per link** in the first $`N+1`$ physical links. Choose one window in each independently and let $P$ be their union. The substitution uses a smaller logical chain of parameter $N$. Sites outside $P$ become constants, logical activities or their complements. Each chosen window can additionally use wires of its corresponding logical link. On legal logical switch routings only a switch in the first row after a chosen window can fail. A compatible complete failed pattern there fixes a logical comparison mismatch. In particular it fixes an actual input from the last row **inside** the window. Indeed the fixed outputs determine the intended inputs by inverting the fixed switch permutation. A count failure needs a differing input, and only actual exit wires can differ. If there are two differences use the first. The price never requires a sum over possible exits.
2. [Activity estimate, (7)](../bit-even-violations/activities.md) supplies one normalized signed law on these logical routings and activities. A product of wire literals and signs with at most $q$ observations per link, counting activity literals on their incoming links, has absolute expectation at most four. If the product fixes a comparison mismatch, the bound is $`4\eta`$. Both estimates allow multiplication by **any** activity character on all layers together.

Push this law through the substitution, then independently lift **each physical pair** uniformly conditional on its raw value, including repeats and constants. Write $`\rho_P`$ for the resulting normalized signed functional. In the original Walsh basis $`\chi_w(x)=(-1)^{w\cdot x}`$ a singleton on any pair gives zero. Otherwise $`|\rho_P(\chi_w)|\le4`$ whenever $w$ touches at most $q$ sites in each chosen window. All exterior signs collapse to an activity character up to a constant sign. A cube with an original violation and no sites in $P$ vanishes pointwise on the support, even against arbitrary characters.

For a lifted mask $w$ let $`T(w)`$ be its touched sites and $`s(w)=|T(w)|`$. Mark the set

```math
J=\bigcup_{u\in U,\ s(u)\le2t} T(u).
```

A basis for the span of these short masks can be chosen from them. Thus $`|J|\le2tr`$, even when no listed helper is short. Call a window good if it meets $J$ in at most $`q-t`$ sites. Let $K$ be the minimum number of good windows in any required link. Pair up $K$ distinct good choices per link in any order, getting pairwise disjoint unions $`P_1,\ldots,P_K`$. The link attaining the minimum alone gives

```math
(W-K)(q-t+1)\le |J|. \qquad (1)
```

## Round the cutoffs together

All masks and distances below refer to the physical lifted cube **before** any substitution. Let $`\pi(w)=w`$ unless some $`u\in U`$ satisfies $`s(w+u)\le t`$, in which case choose one such $u$ for $`\pi(w)`$. Define

```math
B_j(w)={\bf1}\{T(w)\cap(P_j\setminus J)=\varnothing\},\quad
F_j(w)=B_j(\pi(w)),\qquad
\nu_j(\chi_w)=F_j(w)\rho_{P_j}(\chi_w).
```

Extend linearly. The following facts hold for these same functionals on the whole list.

* If $`s(w+u)\le t`$ for $`u\in U`$, then $`s(\pi(w)+u)\le2t`$ and $`\pi(w)+u\in U`$. Therefore $`\pi(w)`$ and $u$ agree off $J$, giving $`F_j(w)=B_j(u)`$ for every $j$. In particular $`\nu_j(1)=1`$.
* If $`F_j(w)=1`$, then $w$ touches at most $`(q-t)+t=q`$ sites in each chosen window, since $`s(w+\pi(w))\le t`$. The same moment bound holds when $`B_j(w)=1`$.
* For **each frequency** $w$, at most $t$ indices have $`F_j(w)\ne B_j(w)`$. Each such $`P_j`$ meets $`T(w+\pi(w))`$, and the sets are disjoint.

## Cost summed over all tests

Fix an original cube $C$ touching $b$ sites in a set $L$, and $`u\in U`$. Discard contradictions. Write $`f=C\chi_u`$. The Fourier support of $f$ is $u$ translated by all masks on the fixed coordinates. The coefficients have equal absolute value and total absolute value one. The part on masks consisting solely of full pairs has absolute weight at most $`2^{-b}`$. Indeed equality of the two mask bits places one independent constraint at each touched site, even if only one coordinate there was fixed.

**Narrow case, $`b\le t`$.** On that entire support $`F_j=B_j(u)`$. If the latter is one, evaluate $f$ directly under $`\rho_{P_j}`$. The mask $u$ uses at most $`q-t`$ sites in each chosen window. At a partially fixed pair the lifted average gives a constant or a raw sign times a signed half. At a fully fixed pair it gives the required raw literal times a signed half. Untouched pairs give constants, signs or zero. The complete forbidden pattern survives. The $b$ ordinary sites add at most $t$ observations per logical link, including any target activity literals. Unrestricted exterior signs cost nothing by (7) of the activity estimate. Thus the value vanishes unless a failed exit is fixed, in which case it has magnitude at most $`4\eta`$. Such an exit requires $`P_j\cap L\ne\varnothing`$. Consequently

```math
\sum_j|\nu_j(f)|\le4b\eta. \qquad (2)
```

**Wide case, $`b\gt t`$.** Put $`c_j=0`$ when $`P_j`$ meets $L$, and $`c_j=B_j(u)`$ otherwise. In both cases $`c_j\rho_{P_j}(f)=0`$. In the second case this uses the pointwise impossibility of the exterior violation. Subtract this zero **before** taking absolute values to get

```math
\nu_j(f)=\sum_w \widehat f(w)\big(F_j(w)-c_j\big)\rho_{P_j}(\chi_w). \qquad (3)
```

For each supported $w$ there are at most $b$ indices touching $L$. On all others $`B_j(w)=B_j(u)=c_j`$, so at most $t$ more indices can contribute by rounding. Whenever a difference is nonzero, either $`F_j(w)=1`$ or $`B_j(w)=1`$. Hence each moment used in (3) is bounded by four and singletons still vanish. Sum first over $j$ at fixed $w$ to obtain

```math
\sum_j|\nu_j(f)|\le4(b+t)2^{-b}. \qquad (4)
```

This bound is independent of $K$. It holds for a parity crossing every window, and for refinements tied to very rare activity settings. Bounding each test separately would introduce a factor of $K$.

A conjunction of affine helper literals expands in characters with masks in $U$ and total absolute coefficient at most one by multiplying their signed half-sums. Equations (2) and (4) therefore apply to whole terms at the same $b$. The larger uniform bound is $`2(2t+1)2^{-t}`$ since $`\eta\le 2^{-t}`$ and $`(b+t)2^{-b}`$ decreases for $`b\ge t+1`$. Apply all $`\nu_j`$ to the one identity at consistency. Each left side has value one, so $`K\le2(2t+1)2^{-t}A`$. Combining with (1) proves

```math
W\le\frac{|J|}{q-t+1}+2(2t+1)2^{-t}A,\qquad |J|\le2tr. \qquad (5)
```

## Charging all readings

Use [local realizability, (5)](../bit-affine-budget/charges.md) at `dd572bdce07315beb6c7348fbb1bd0ec35ca42d5`. Write $`Fx+c`$ for all read helpers at consistency. Let $I$ be the union of the coordinate supports of all vectors of weight at most $a$ in the row space of $F$. A basis from these vectors gives $`|I|\le a r_{\rm all}`$. For each $x$ set the read helpers to $`Fx_I+c`$, where $`x_I`$ zeros the other coordinates. Set unread helpers arbitrarily.

For any charged source let $p$ project onto its direct original inputs. Every common row of $p$ and $F$ has support in $I$, hence agrees on $x$ and $`x_I`$. By annihilating this intersection, $`x-x_I\in\ker p+\ker F`$, so some $z$ satisfies $`pz=px`$ and $`Fz=Fx_I`$. The entire gate row agrees with that at consistency on $z$. This may use different witnesses per gate, but **one** helper assignment makes all charged terms vanish, including their refinements. Exactness on arbitrary assignments leaves an identity on the original terms with readings supported on $I$ and mass at most $A$. Apply (5) afresh to this identity. Its marked sites are covered by the coordinates in $I$, so

```math
W\le\frac{a r_{\rm all}}{q-t+1}+2(2t+1)2^{-t}A. \qquad (6)
```

## Consequences and matching witnesses

Take the least power of two $`N\ge2^{24}t`$. Then $`q-t\ge N/2^{22}`$. For $`4096N\le n`$ we have $`m\ge h`$, so $`\lfloor m/h\rfloor\ge m/(2h)`$. For absolute positive constants this gives

```math
W\ge c_0\,\frac{S}{t\log_2(t+2)},\qquad
(q-t+1)W\ge c_1\,\frac{S}{\log_2(t+2)}. \qquad (7)
```

At $`A\le CS`$ fix $t$ sufficiently large depending only on $C$ to make the mass term at most $`W/2`$. This proves both linear lower bounds. Concentrating the entire original budget on terms using one exit does not change (5) or (6).

More generally, fix $`0\lt\varepsilon\lt1`$ and $`1\le d\le n^{1-\varepsilon}`$. At $`A\le S\,2^{Cd}`$ choose $`t=\lceil C'd\rceil`$ with $`C'`$ sufficiently large depending only on $C$. Indeed $`2(2t+1)2^{-t+Cd}t\log_2(t+2)`$ is uniformly small for $`C'\ge2C`$ sufficiently large, and $`4096N\le n`$ eventually. The resulting minimum orders at budget $`S\,2^{O(d)}`$ are

```math
r=\Theta\!\left(\frac{S}{d\log_2(d+2)}\right),\qquad
r_{\rm all}=\Theta\!\left(\frac{S}{\log_2(d+2)}\right) \quad\text{at bounded arity}. \qquad (8)
```

Here the lower estimates allow any fixed exponent constant and the upper lists use an absolute one. For the upper bounds take [the charged batch construction](../bit-affine-budget/batches.md) with $`k=\max(1,\lfloor\log_2 d\rfloor)`$ consecutive directions and $`2^k`$ positions per batch. The [scale extension following (9)](../bit-affine-budget/result.md#how-the-rank-changes-with-the-mass-budget) allows $`k\le m`$. Its step count includes comparison pairs and is $`S+M/2`$. With $`L'=\Theta(m/k)`$ slabs it reads $`L'M/2^k-1`$ directions on original terms and $`(L'-1)M`$ on all terms. It uses $`O(L'M)`$ binary XOR gates and incidences at depth $`O(\log n)`$, with $`O(d)`$ literal occurrences per signed unit and $`O(S)2^{O(d)}`$ units including all wrong rows. The same lists without error terms at consistency give the substitution upper bounds. This compares minimum resources across proofs and does not convert a given proof while preserving its span.
