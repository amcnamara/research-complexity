# A rank bound independent of ordinary width

**Candidate theorem.** In the exact substitution model on the lifted switched count chain, let $A$ be total absolute mass, $r$ the common affine rank, $K$ the number of joint settings and $S$ the number of switches on the first link. For $`K=\lceil\log_2 n\rceil`$ we have

```math
A=O(S)\quad\Longrightarrow\quad
r=\Omega\!\left(\frac{S}{K(\log_2 K)^2}\right).
\qquad (12)
```

The bound allows arbitrary extra ordinary literals and even allows failure sources in any link. It uses the earlier signed moment and folding lemmas below. The new ingredient is the [projection](projection.md) and [two-cut](cuts.md) argument, applied **before** any substitution in the chain. In particular there is no approximation of the list by bounded-width terms.

## Model and finite bound

Use [the generator](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/cost.py#L8-L57) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e` and [the joint setting model](../bit-joint-helpers/products.md#model) at `8add699f30d268900e5fb960ce4c8911220ca79c`. Put $`m=\lceil\log_2(8n)\rceil`$, $`M=2^m`$ and $`S=512(2m-1)M/2`$. Each raw wire or activity site is the XOR of two original bits. The first link starts with $`2n+1`$ ones padded by zeros. It compares its final word with two copies of each activity followed by zeros.

On all original bits $x$ let $`T_i=C_i H_i`$. The ordinary conjunction $`C_i`$ fixes a complete forbidden lifted pattern of a switch or comparison and any further original bits. The conjunction $`H_i`$ tests affine readings whose linear parts over the whole list span a space $U$ of dimension $r$. Both polarities are allowed. Term $i$ has coefficient $`c_i\in\mathbb R`$ and a fixed subset $`E_i\subseteq[K]`$ of settings where its register tests pass. Even arbitrary subsets are allowed. For one deterministic register $`z(x)\in[K]`$ of unrestricted computation require

```math
A=\sum_i |c_i|,\qquad
F_a(x)=\sum_{i:a\in E_i} c_i T_i(x),\qquad
F_{z(x)}(x)=1\quad\text{for every }x.
```

The following equality of functions uses all settings together and the same affine readings at every occurrence.

```math
1=1-\prod_{a=1}^K(1-F_a)
=\sum_{\varnothing\ne J\subseteq[K]}(-1)^{|J|+1}\prod_{a\in J} F_a .
\qquad (13)
```

For the finite estimate allow any $`K\ge1`$. Choose an integer $`t\ge\max\{8K,K\lceil\log_2(K+1)\rceil\}`$, and $N$ the least power of two at least $`2^{24}t`$. Require $`4096N\le n`$. Set

```math
\begin{aligned}
D_0&=\lfloor N/(64\cdot4097)\rfloor,\quad q=\lfloor D_0/8\rfloor,\quad \eta=2^{-90D_0},\\[0pt]
h&=\log_2 N+14,\qquad W=\lfloor m/h\rfloor\,M/(16384N).
\end{aligned}
```

In particular $`q\ge7t`$. We will show

```math
r\le 2^{-90} W\quad\Longrightarrow\quad
A\ge \frac{W}{1024K}\,2^{t/(2K)} .
\qquad (14)
```

This replaces the loss $`\min\{1,2^{-80}t/(K^2\lceil\log_2(K+1)\rceil^2)\}`$ in the [old rank condition (10)](../bit-joint-helpers/products.md#finite-bound) by a constant, with the lower threshold on $t$ stated above.

## Signed test data

We use [the window fold (10)](../bit-even-violations/fold.md) and [the activity parity estimate (7)](../bit-even-violations/activities.md) at `b769f6445c7f50a804bccb5646451211723359c2`, with the following precise guarantees.

* There are $W$ disjoint sets $`P_j`$ of physical bits, each containing both lifts of the sites of one chosen window per link in the first $`N+1`$ links. Each choice separately gives a normalized signed functional $`\rho_j`$. A physical site becomes a constant or one logical site, possibly complemented. Only the chosen windows can carry logical wires of the corresponding link. Outside, only constants and logical activities occur. Conditional on the raw values, every physical site gets an independent uniform pair with the given XOR.
* On the signed support all logical switches are correct. The only possible physical failure is at the row immediately following a chosen window. A full forbidden pattern there fixes a logical comparison mismatch, since inverting the fixed switch permutation on the two prescribed outputs recovers the intended inputs. A change of magnitude two suffices as well. In particular a term with $`C_i`$ fixing no bit of $`P_j`$ vanishes on this support, even when multiplied by any function.
* A product of signs and literals making at most $q$ observations per logical link, including any tested activity literals at their incoming links, may be multiplied by an arbitrary activity parity. The absolute moment is at most four and at most $`4\eta`$ when a comparison mismatch is fixed. In particular a physical Walsh sign $`\chi_w(x)=(-1)^{w\cdot x}`$ has moment zero if its mask uses just one bit at a site, and absolute moment at most four if it touches at most $q$ sites per chosen window.

These are candidate inputs from earlier work. The window choice and the signed test can depend on the list. They must work simultaneously for every factor and every summand in (13).

## Select one test

Follow [the mixed-product proof (11)–(14)](../bit-joint-helpers/products.md#one-distance-and-one-representative-rule) with the following changes of space and scale. Let $`D_i`$ be the fixed ordinary bits of $`C_i`$, on $`b_i`$ distinct physical sites, after deleting contradictory terms. Define

```math
\mu_\ell=\sum_{i:\ell\in D_i}|c_i|2^{-b_i/(4K)},\qquad
H=\{\ell:\mu_\ell\le128 KA/W\}.
```

The sum of these incidences is at most $`16KA`$ by $`|D_i|\le2b_i`$ and $`2b\,2^{-b/(4K)}\le16K`$. Hence at most $`W/8`$ bits lie outside $H$. Use (1)–(7) on $`U_0=U|_H`$, obtaining $`H',V,w_{p\ell}`$. Mark just the complement $L$ of $H'$ in the original coordinates. Under the rank hypothesis in (14),

```math
|L|\le W/8+16r/\delta\le W/8+tW/64 .
\qquad (15)
```

At least half the choices are good, meaning $`|P_j\cap L|\le q-t`$, by disjointness. For a physical mask $w$ let $`\pi(w)`$ be the unique closest word of $V$ to $`w|_{H'}`$ in weighted Hamming distance with costs $`1+2^{-\ell}`$ at positive distinct integer labels $`\ell`$. All subset costs are distinct. Put

```math
\begin{aligned}
G_j(w)&={\bf1}\{\pi(w)|_{P_j\cap H'}=0\},\\[0pt]
B_j(w)&={\bf1}\{w\text{ touches at most }q\text{ sites per chosen window}\},\\[0pt]
\nu_j(\chi_w)&=G_j(w) B_j(w)\rho_j(\chi_w).
\end{aligned}
```

Extend on the Walsh basis by linearity. We have $`\nu_j(1)=1`$. The second cutoff sees the **whole** physical mask, including marked bits. Price terms by

```math
\begin{aligned}
\lambda_{ji}&=\sum_{\substack{p\in P_j\cap H',\ \ell\in D_i\cap H'\\[0pt]p\ne\ell}}w_{p\ell},\\[0pt]
p_{ji}&=2^{-b_i/(4K)}
\left({\bf1}\{D_i\cap P_j\ne\varnothing\}+\lambda_{ji}\right),
\qquad A_j=\sum_i |c_i|p_{ji}.
\end{aligned}
```

Summing over good choices, the indicators cost at most $`16KA`$ by disjointness. Interchanging the other sums gives at most $`(128KA/W)\sum_{p\ne\ell} w_{p\ell}\le8KAr/W`$ since $`H'\subseteq H`$. Thus fix a good $j$ with $`A_j\le64KA/W`$.

## Every factor pays, including repetitions

For $`1\le s\le K`$ and arbitrary indices with repetitions, we claim

```math
\left|\nu_j\left(\prod_{a=1}^s T_{i_a}\right)\right|
\le4\cdot 2^s\,2^{-t/2}\prod_{a=1}^s p_{j i_a}.
\qquad (16)
```

Expand the affine tests as character half-sums with their signs. Their absolute coefficient sum is at most one and their combined mask $u$ belongs to $U$. It suffices to handle each $`\chi_u`$ times the ordinary cubes. Let $d$ count distinct sites of the union of these cubes. Then $`\sum_a b_{i_a}\le Kd`$. Every full or partial frequency $`w=u+e`$ in their expansion uses $`|e|\le2d`$. The candidate $`u|_{H'}\in V`$ costs at most $`4d`$ from the received mask, so

```math
\left|\pi(w)+(u|_{H'})\right|\le 6d .
```

Here the outer bars count the support of the difference between $`\pi(w)`$ and the restriction of $u$.

**Small union.** For $`d\le t`$, (2) forces $`\pi(w)=u|_{H'}`$ throughout. If $`G_j`$ is one, $u$ touches at most $`q-t`$ sites in the chosen windows together, so $`B_j`$ stays one and we can evaluate the original signed product under $`\rho_j`$. Otherwise the value is zero. Any exterior factor, meaning $`D_{i_a}\cap P_j=\varnothing`$, forces zero under $`\rho_j`$. With no such factor, average the private lifts. A fully fixed pair gives a half times the raw literal and a sign, a single fixed bit gives a half times a constant sign or a raw sign, and untouched pairs give zero or a sign. Contradictions vanish. Full failure patterns still fix their logical mismatch when possible. The new observations add at most $t$ per link, and remaining exterior signs are activity parities. The moment bound is $`4\eta`$. This gives (16) since $`\prod_a p_{j i_a}\ge2^{-d/4}`$ here and $`\eta\le2^{-t}`$.

**Large union.** For $`d\gt t`$ expand the ordinary factors separately. The absolute coefficients correspond to independent uniform masks $`e_a\subseteq D_{i_a}`$, with the actual signs retained until the cancellation below. In the full frequency $`w=u+\sum_a e_a`$, equality of the two mask bits of each occupied site imposes one independent equation. At each such site there is a free mask bit, and different sites use disjoint variables. The fraction surviving the private lifts is at most $`2^{-d}`$. We charge a repeated site just once.

Let $E$ be the exterior factor positions. Replace the first multiplier $`G_j(w)`$ inside the signed sum by

```math
\sum_{Q\subseteq E}(-1)^{|Q|}
G_j\left(u+\sum_{a\notin Q}e_a\right).
\qquad (17)
```

Keep $`B_j(w)\rho_j(\chi_w)`$ at the **full** frequency. Every nonempty $Q$ contributes zero after summing the masks. Indeed for $`a\in Q`$ the new first multiplier and the cutoff ignore $`e_a`$. Sum in $`e_a`$ with its literal signs, restoring the whole exterior cube against the other character under $`\rho_j`$. This gives zero even when supports overlap.

If (17) is nonzero, for each $`a\in E`$ some edge in direction $a$ changes $`G_j`$, by pairing the subsets differing there. The corresponding representatives differ on at most $`12d`$ positions by the distance estimate above. Their difference is a disjoint union of minimal supports of $V$, by repeatedly removing a contained minimal support. Every such piece must meet $`D_{i_a}\cap H'`$. Otherwise toggling it at the first representative strictly increases distance by uniqueness, and at the second has the opposite cost change because the received masks agree there. This contradicts optimality. A piece that changes a tested bit in $`P_j\cap H'`$ therefore meets a **distinct** bit of $`D_{i_a}\cap H'`$. Equation (7) gives $`\lambda_{j i_a}\ge e^{-12\epsilon d}`$.

Thus (17) is bounded in absolute value by $`2^s`$, and every exterior price before the factor $`2^{-b_i/(4K)}`$ is at least $`e^{-12\epsilon d}`$. Every other price before that factor is at least one. The hard cutoff bounds the moment by four. Now

```math
2^{-d}\exp(12\epsilon s d)
\le 2^{-3d/4}
\le 2^{-t/2}\prod_a 2^{-b_{i_a}/(4K)} .
```

This proves (16). No step conditions on the register or discards wide cubes.

## Sum and specialize

Apply $`\nu_j`$ to (13). Each ordered choice of indices contributes with the sign in (13) and coefficient $`\prod_{a\in J}c_{i_a}`$. For each setting $a$, $`\sum_{i:a\in E_i}|c_i|p_{ji}\le A_j`$. Summing (16) after the signed cancellations therefore gives

```math
1\le 4\cdot 2^{-t/2}\big((1+2A_j)^K-1\big).
\qquad (18)
```

Consequently $`1+2A_j\ge2^{t/(2K)-2/K}`$ and $`A_j\ge 2^{t/(2K)}/16`$ since $`t\ge8K`$. The chosen bound on $`A_j`$ proves (14).

For $`K=\lceil\log_2 n\rceil`$ take $`t=64K\lceil\log_2(K+1)\rceil`$. Eventually $`4096N\le n`$. We have $`h\le39+\log_2 t`$, $`\lfloor m/h\rfloor\ge m/(2h)`$ and $`S\lt512mM`$. Thus

```math
W\ge \frac{S}{2^{49}t(39+\log_2 t)} .
```

Since $`2^{t/(2K)}\ge(K+1)^{32}`$, the mass forced in (14) divided by $S$ tends to infinity. So at any fixed linear budget we must have $`r\gt 2^{-90}W`$, proving (12).
