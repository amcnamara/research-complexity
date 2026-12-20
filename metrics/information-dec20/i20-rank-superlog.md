# The sharp nonnegative rank threshold for polynomial quantum generation

RANK · `i20-rank-superlog` · 20 December 2026 · start `cf6ba9129` · [logarithmic upper](i20-rank-lifts-nonnegative.md) at `98af541fc` · [linear recovery estimate](i20-rank-log.md) at `67922f1b0` · [deferred observation](i20-rank-lifts.md) at `bb8bc6534`

## Result

A ceiling of order $`(\log N)^2`$ on nonnegative ranks at every full prefix cut **does not suffice** for polynomial paid quantum dimension at fixed whole-word TV. More generally, for horizon-dependent binary laws the rank ceilings guaranteeing polynomial dimension uniformly at any fixed TV tolerance strictly between zero and one are exactly $`O(\log N)`$.

Here are quantitative parameters for the lower bound. Let $n$ run through multiples of 1024, $`t=n/1024`$, and let $`2\le m\le n`$ be powers of two tending to infinity, arbitrarily slowly. For all sufficiently large parameters there are binary laws of length $`N=2^{64n}\,\mathrm{poly}(n)`$ with

- nonnegative rank at most $`12nm^2+1`$ at every full prefix cut,
- TV from **every** sequential quantum generator of dimension $`d\le m^{t/32}`$ at least $`1-\exp(-2^{8n-1})`$.

The generators may use complex instruments varying with time and horizon, arbitrary initial states and fresh local randomness. All persistent classical and quantum information counts in the dimension. There is no external shared seed or access to past outputs. TV is half the absolute sum of the observed word discrepancies.

The law uses two paths on the same vertices. Each segment emits random transformations of a sign array, with one row per edge of its path. At a single cut only one path is partly observed. The parity of a prefix of its vertex signs then needs just **one** partly known edge. But the two paths together have many edges crossing every balanced partition. This prevents a joint sum-of-squares representation of the terminal readout by functions involving few edge signs. Long random transformations in the two segments force just such a representation in any sufficiently accurate small quantum simulator.

Two other approaches to this question have distinct limitations. [The noisy Choi test](i20-rank-superlog-cones.md) at `f8d6663be` is too expensive in nonnegative rank at the precision of the previous separation. [Large canonical amplitude tails](i20-rank-superlog-root.md) at `8f7d6765a` already occur for superlogarithmic ranks with small exact classical memory. The argument below deals directly with arbitrary instruments.

## Two paths and their signs

Use two Hamilton paths on the same $n$ vertices, counting parallel edges separately. Choose them so that in the union every vertex set $S$ of size between $`n/4`$ and $`n/2`$ has edge boundary $`\delta S`$ of size greater than $`n/128`$.

For existence fix the first order and permute the second uniformly. In any order there are at most

```math
B=2\sum_{i\le n/128}\binom{n-1}{i}\le 2\cdot2^{n H_2(1/128)}
```

sets cutting at most $`n/128`$ path edges, by encoding the first membership bit and the positions of changes. Here $H_2$ is binary entropy, with $`H_2(1/128)\lt 1/10`$. The binomial bound follows by summing the corresponding terms in the binomial distribution at probability $`1/128`$, each string having mass at least $`2^{-nH_2(1/128)}`$. For $`n/4\le k\le n/2`$, $`\binom nk\ge(n/k)^k\ge 2^{n/4}`$. Thus the expected number of balanced sets with both path cuts small is at most $`B^2 2^{-n/4}\lt1`$ for large $n$. This proves the choice exists. Connectivity holds already on the first path.

Let $E$ be the disjoint list of the $`2(n-1)`$ edges of the two paths. Fix vertex signs $`\tau_v`$ with product $-1$. For a vector $z$ of edge signs, define

```math
b_v(z)=\tau_v\prod_{e\ni v} z_e,\qquad
F(z)=\frac{\#\{v:b_v(z)=-1\}-1}{n}.
\qquad (1)
```

The vertex signs have product $-1$ because each edge is used twice. Hence $`0\le F\le1`$.

## The finite bit law

Set

```math
a=\log_2 m,\qquad T=2^{24n},\qquad J=2^{40n}.
```

Each of $J$ independent copies has two independent segments of fair bits, followed by one terminal bit. In segment $i$ maintain a sign array in

```math
\Omega=\{-1,1\}^{(n-1)\times m}
```

starting all positive, indexed by that path's edges and cyclic slots. Emit $`T+1`$ independent uniform group elements $`g_0,\ldots,g_T`$. Each acts on the current array by independently shifting every row cyclically and then multiplying every slot by an independently chosen sign. This is a finite group $G$ with independent uniform shifts and signs in the uniform law. Encode each row's shift by $a$ fair bits and each sign by one fair bit. The rows are processed in fixed order. Every emitted bit acts immediately by one of two fixed transformations, a shift by the digit contribution or a slot sign multiplication. Thus even partial words act by signed permutations within each row. A group element uses $`b=(n-1)(a+m)`$ bits.

In each segment take slot zero of every row of the final array as its edge signs. Together these give $z$ in (1). The terminal probability of one is $F(z)$. The length is

```math
N=J\big(2(T+1)b+1\big).
```

The sign arrays specify the law. No generator is given the transformations as external inputs. They are computed from its own output bits.

## Nonnegative factorizations at every bit cut

Fix a cut during a segment, including a cut inside any group element. Write the vertices in the order of this active path. For each active edge $e$, its final sign is of the form

```math
z_e=\sigma_e(w) X_{e,j_e(w)}(u),
```

where $u$ is the prefix, $w$ the suffix, $X$ the current array, and $`\sigma_e,j_e`$ the sign and index determined by the remaining signed permutation. Each edge of the other path is entirely determined by one side. For $`0\le i\le n`$ let $B_i$ be the product of the first $i$ vertex signs in this path order. Then $B_0=1$ and $B_n=-1$. For $`1\le i\lt n`$ the only crossing active edge $e$ is the one after vertex $i$. All active internal edges cancel. Therefore

```math
B_i=A_i(u)C_i(w) X_{e,j_e(w)}(u)
```

for signs $A_i,C_i$. For either choice $`s=\pm1`$, the indicator $`[B_i=s]`$ has nonnegative rank at most $`2m`$. Sum over the $m$ possible queried slots and the two possible values of $C_i$, using a column indicator for that pair and a row indicator for the resulting desired sign. The endpoint indicators are constant.

Negative vertex signs are exactly the changes of the path sequence $B_i$. Since it starts positive and ends negative, their number minus one is twice the number of changes from negative to positive. Hence

```math
F=\frac2n\sum_{i=1}^n [B_{i-1}=-1][B_i=1],
\qquad
1-F=\frac1n\left(1+\sum_{i=1}^n\sum_{s=\pm1}[B_{i-1}=s][B_i=s]\right).
```

Nonnegative rank is subadditive and submultiplicative under entrywise products by expanding separated terms. The two bit values together thus cost at most $`12nm^2+1`$, including their suffix indicators. The fair bit masses are row and column scalars. Cuts at a segment boundary use either adjacent description, and cuts just before a terminal bit also satisfy the bound. Complete independent copies multiply by row or column scalars, with a product cut between copies. No factor in this calculation depends on the number of transformations in a segment.

## A finite-group consequence of near-lossless memory transfer

Here we give the transfer argument for the group in this construction. It uses [the linear recovery inequality, equation (1)](i20-rank-log.md#linear-recovery-of-complex-half-powers) and its [independent verification](i20-check-log.md). The spectral part below is a finite sign calculation. For context, [Fawzi, Saunderson and Parrilo](https://arxiv.org/pdf/1312.6662#page=5) study invariant spaces of sums of squares in equivariant PSD lifts. We assume no symmetry of the competing simulator.

For a subset $A$ of array entries let $`\chi_A(x)=\prod_{(e,j)\in A}x_{e,j}`$ be its character. These form an orthonormal basis for uniform probability on $\Omega$. In each row the subset has a cyclic period, its orbit size under shifts. Say a row has full period if that size is $m$. Call a character low if at most $t$ rows have full period. Write $P$ for the orthogonal projection onto the other characters, applied entrywise to matrix functions. Both spaces are invariant under $G$.

For a subspace $V$ of dimension at most $`q^2`$ in the range of $P$ and any scalar function $h$ in that range,

```math
\mathbb E_g \|\Pi_V h(g\,\cdot)\|_2^2
\le \frac{q^2}{m^t}\|h\|_2^2 .
\qquad (2)
```

Indeed average the rotated projector over uniform $G$. Averaging the independent coordinate signs makes it diagonal in the character basis by orthogonality. Averaging shifts makes the diagonal constant on each orbit of subsets. Each high orbit has size at least $`m^{t+1}`$ by independent shifts. The average is positive and its trace is at most $`q^2`$, proving (2). We only need the weaker denominator $`m^t`$.

Consider any simulator with memory dimension $q$ producing one segment from an arbitrary initial state. Suppose each of its transformation marginals has TV at most $\epsilon$ from uniform. After emitting $`g_0,\ldots,g_j`$ compute the current array from these bits, retaining it only for the analysis. Let $`R_j(x)`$ be the simulator memory density relative to **uniform** probability on $\Omega$, so its trace is the actual density of the array. Let $`S_j=\mathbb E_x R_j(x)`$ and

```math
I_j=\mathbb E_x D(R_j(x)\Vert S_j),\qquad
D(R\Vert S)=\mathrm{Tr}\,R(\log R-\log S).
```

Support inclusion holds by positivity. These quantities are nonnegative by monotonicity, and $`I_0\le\log q+\log|\Omega|`$ by the density bound $`\mathrm{Tr}\,R_0(x)\le|\Omega|`$ and the entropy bound on $S_0$. The subscript zero here means after the first transformation.

We detail the step from the recovery inequality to the needed array approximation. Write $`R,S,R',S'`$ for successive densities and means. For the next transformation let $`\mathcal C_g`$ be the simulator's composed outcome maps, whose sum is trace preserving. Put

```math
A_g(x)=|G|\,\mathcal C_g(R(x)),\qquad B_g=|G|\,\mathcal C_g(S),
\qquad R'(y)=\mathbb E_g A_g(g^{-1}y),\qquad S'=\mathbb E_g B_g .
```

All unmarked expectations use uniform reference measures. The array before the step is fixed by the observed past, and the simulator acts only on its memory. This gives the displayed formula for the next density without assuming conditional uniformity of the emitted transformation. The quantity $`\mathbb E_{x,g}D(A_g(x)\Vert B_g)`$ lies between $I_j$ and $I_{j+1}$. The first decrease is the loss in reporting a classical outcome with the updated memory. The second is the loss in averaging over $g$ after changing coordinates to $`y=gx`$. Uniform measure is preserved separately by each $g$ and $B_g$ is independent of $x$.

Some step has total loss at most $`(\log q+\log|\Omega|)/T`$. Applying [the two recovery directions at this step](i20-rank-log.md#a-step-with-small-loss) yields a common $`\zeta=1/2+iu`$, linear maps $L_g$ independent of $x$, and $`C_g H=B_g^\zeta(S')^{-\zeta}H`$ such that, with $`Y=R^\zeta`$, $`Y'=(R')^\zeta`$ and $`Z_g=A_g^\zeta`$,

```math
\mathbb E_{x,g}
\left(\|Z_g(x)-L_g Y(x)\|_{\mathrm{HS}}^2+
\|Z_g(x)-C_gY'(gx)\|_{\mathrm{HS}}^2\right)
\le \Delta=\frac{2(\log q+\log|\Omega|)}{T}.
\qquad (3)
```

Specifically the first loss gives the forward maps by taking the output blocks and scaling by $`|G|^\zeta`$, whose squared modulus cancels uniform averaging. The second gives the displayed $C_g$ by linear recovery for erasure of a classical variable. Both estimates integrate against the same distribution of $u$, so one choice meets twice their combined mean. Powers vanish on kernels. On the Hilbert–Schmidt matrix space, $`\mathbb E_g C_g^*C_g`$ is the projection onto matrices with range in the support of $S'$ by direct multiplication. In particular this projection fixes $`PY'`$ pointwise.

Take $`\gamma=2^{-16n}`$. Call $g$ bad when $`\|C_g\|_{\rm op}^2\gt q^2/\gamma`$. Its uniform probability is at most $`\gamma`$ by taking the trace of the last projection. Also

```math
\mathbb E_{x,g}[g\ {\rm bad}]\|Z_g(x)\|_{\mathrm{HS}}^2\le \gamma+\epsilon
```

since the inner average over $x$ equals the simulated density of $g$. Project (3) onto high characters. The integrated squared norm of $`C_g(PY')(gx)`$ is $`\|PY'\|_2^2`$, using the projection identity and changing coordinates. On bad $g$ this costs at most $`2\Delta+2(\gamma+\epsilon)`$ by comparison with $Z_g$. On good $g$ its component perpendicular to the span $V$ of the entries of $PY$ costs at most $`2\Delta`$ by comparison with $`L_g(PY)`$. Its component in $V$ costs at most $`q^4/(\gamma m^t)`$ by (2) on every entry, the good bound on $C_g$ and $`\|Y'\|_2^2=1`$. Here the function and matrix projections commute. Hence

```math
\|PY'\|_2^2\le 4\Delta+2(\gamma+\epsilon)+\frac{q^4}{\gamma m^t}.
```

For $`q\le d^2\le m^{t/16}`$ the last term is at most $`2^{16n}m^{-3t/4}\le\gamma`$ eventually, since $m$ tends to infinity. Also $`\Delta=O(n^2 2^{-24n})`$. Consequently at the boundary just after this step there exists an amplitude $U$ with only low characters satisfying

```math
\mathbb E_x \mathrm{Tr}\,U(x)U(x)^*\le1,\qquad
\mathbb E_x\|R'(x)-U(x)U(x)^*\|_1=O(\sqrt{\gamma+\epsilon}).
\qquad (4)
```

Indeed take $`U=(I-P)Y'`$ and use $`Y'(Y')^*=R'`$. The integrated trace norm cost is at most $`2\|PY'\|_2`$ by factoring the difference and applying Cauchy–Schwarz. No final measurement was used to select this step. In particular the statement holds when the memory contains an untouched reference.

## A joint low-character test

Assume a simulator of the claimed dimension from some initial state has TV at most $`\gamma`$ on one copy. Apply (4) to the first segment with $`q=d`$, $`\epsilon=\gamma`$. Globally normalize $U$ by its integrated Hilbert–Schmidt norm. Its squared norm had differed from one by at most the trace error, so the cost is still $`O(2^{-8n})`$. Write $`\sigma(x)=U(x)U(x)^*`$ for the resulting density and $`\omega=\mathbb E_x\sigma(x)`$.

As in [the two-segment PSD construction](i20-rank-lifts.md#first-segment-and-deferred-observation), purify $`\omega`$ on the original memory and a reference of dimension at most $d$. In the eigenbasis on its support write $`C(x)=\omega^{-1/2}U(x)`$ with rows on that support. The POVM density on the reference for observing $x$ is

```math
D(x)=\overline{C(x)}\,C(x)^\top.
```

Indeed $`\mathbb E_x D(x)=I`$ and $`\omega^{1/2}D(x)^\top\omega^{1/2}=\sigma(x)`$. Columns of $U$ lie on that support by positivity. The inverse is only on the support. This observation can be delayed until after the second segment, since subsequent simulator maps act on the memory alone. It is a device for comparing laws. No additional reference is assumed available to the original simulator.

By trace contraction, the new joint law of $x$, the list $g$ of remaining first transformations, the entire second segment and the terminal bit is within $`O(2^{-8n})`$ of the target on these variables. In the target $x$ is uniform because the first transformation randomized all signs. It is independent of both lists of future transformations. Fix a remaining first list $g$ with positive simulated probability for which the corresponding conditional laws differ by $`O(2^{-8n})`$. Such a list exists because the conditional TV averaged against the simulated marginal is at most joint TV plus marginal TV. This includes the case of an empty list. Write $`k_g`$ for its product in action order.

Conditioning on $g$ before the delayed measurement gives a normalized state on memory and reference of dimension at most $`d^2`$. Apply (4) to the second segment with $`\epsilon=O(2^{-8n})`$, using the conditional marginal bound on forgetting $x$. Write $y$ for the new current array and $V(y)$ for the resulting amplitude. Its trace approximation costs $`O(2^{-4n})`$. Write $h$ for the remaining second transformations, $k_h$ for their product, and $E_{h,1}$ for the remaining simulator's effect density on the memory for this list and bit one, relative to uniform list probability. Together with the bit-zero effects these average to identity when summed over the bit. Use the delayed observation on the reference. Measurement contraction gives

```math
\mathbb E_{x,y,h}
\left|
\left\|(E_{h,1}^{1/2}\otimes C(x)^\top)V(y)\right\|_{\mathrm{HS}}^2
-F\big((k_g x)_{\cdot,0},(k_h y)_{\cdot,0}\big)
\right|=O(2^{-4n}).
\qquad (5)
```

The target density on the right uses both uniform arrays and the uniform remaining list. The terminal function takes the concatenation of the slot-zero signs. The factor $`C(x)^\top`$ has adjoint times itself equal to $D(x)$ and has only low characters. Using a positive square root of $D(x)$ directly could destroy that property. All trace costs are integrated under complete measurements, so the coefficients of $C$ require no size bound.

Choose a fixed $h$ by averaging (5). Change variables by $k_g,k_h$ on the two arrays, which preserves uniformity and the low character spaces. The resulting squared norm is a sum of squares of real functions after separating real and imaginary parts. In each amplitude the Fourier support consists of pairs of masks with at most $t$ full-period rows **per segment**.

### Removing unobserved slots

Average these squares over all signs except slot zero in every row. For an amplitude $A$ write

```math
A(z,w)=\sum_B A_B(z)\chi_B(w)
```

where $w$ lists all slots other than zero in both arrays. Parseval gives $`\mathbb E_w A(z,w)^2=\sum_B A_B(z)^2`$. For fixed $B$ each row of the full mask is determined except for membership of slot zero. At most one of the two choices fails to have full period. Indeed every proper period divides $`m/2`$ because $m$ is a power of two, so a non-full-period mask agrees at slots zero and $`m/2`$. One may always take as baseline the choice that agrees with slot $`m/2`$. Every deviation from this baseline has full period, regardless of other slots.

Let $D_B$ be the set of rows where this baseline includes slot zero. Multiplying $A_B$ by $`\chi_{D_B}(z)`$ preserves its square and replaces each frequency by the set of deviations. This has size at most $`2t`$ across both segments. The averaged expression is therefore a sum $H(z)$ of squares of polynomials of degree at most $`2t`$ in the ordinary edge signs. Jensen's inequality in (5) gives

```math
\mathbb E_z |H(z)-F(z)|=O(2^{-4n}).
\qquad (6)
```

## The combined graph rules out these squares

Here is the finite moment argument. For an edge set $A$ write $`\chi_A(z)=\prod_{e\in A}z_e`$. Define a linear functional $\Lambda$ on this character basis as follows. If $`A=\delta S`$ for a vertex set of size strictly below $`n/4`$, put $`\Lambda(\chi_A)=\prod_{v\in S}\tau_v`$. Otherwise put it equal to zero. Connectivity implies uniqueness of the small shore because two sets with identical boundary are equal or complementary. In particular $`\Lambda(1)=1`$.

For edge sets $A,B$ of size at most $`2t`$, put them in the same class if $`A\mathbin{\triangle} B`$ is an edge boundary. Boundaries form a group under symmetric difference, so this is an equivalence relation. Every such boundary difference has size at most $`4t=n/256`$. The expansion choice forces a shore of size below $`n/4`$, by taking the smaller shore. For three members of one class, the three small shores for the pairwise differences have symmetric difference with empty boundary. Their union has size below $`3n/4`$, so this symmetric difference must be empty. Thus the three functional values on the pairwise products multiply to one.

Fix one representative per class. The matrix $`\Lambda(\chi_A\chi_B)`$ on the indicated low-degree sets vanishes between classes. Within a class it is the outer product of the signs obtained by pairing each member with the representative. Therefore $`\Lambda(H)\ge0`$ for every such sum of squares. On the other hand $`\Lambda(b_v)=1`$ at every vertex by its singleton shore. Equation (1) gives $`\Lambda(F)=-1/n`$.

Every Fourier coefficient of $H-F$ is bounded by its absolute mean and every functional value on a character is bounded by one. There are $`2^{2(n-1)}`$ characters. Hence

```math
\frac1n\le \Lambda(H-F)\le 2^{2(n-1)}\mathbb E_z|H(z)-F(z)| .
```

This contradicts (6) for large $n$. The averaging over unused slots was important here. No factor exponential in the original array length occurs in this last estimate.

## Amplification and the threshold

Every simulator of the stated dimension must have one-copy TV greater than $`\gamma`$ from **every** initial state. By Cauchy–Schwarz its affinity with the target on that copy is at most $`1-\gamma^2/2`$. At every earlier complete-copy history with positive mass under both distributions, the target starts independently and the simulator has some normalized state on the same memory. Iterating the conditional affinity bound, with zero common histories contributing zero, gives

```math
1-\mathrm{TV}(P_N,Q_N)\le(1-\gamma^2/2)^J
\le\exp(-2^{8n-1}).
```

For a rank allowance $r_L$ on binary horizons $L$ with $`r_L/\log L`$ unbounded, choose a subsequence along which this ratio tends to infinity. Set

```math
n=1024\left\lfloor\frac{\log_2 L}{66\cdot1024}\right\rfloor ,
\qquad
m=2^{\left\lfloor\log_2\min\{n,\sqrt{(r_L-1)/(12n)}\}\right\rfloor}.
```

Both diverge. The constructed length is eventually below $L$ and the rank fits the allowance. Pad with independent bits, preserving the rank bound. Any simulator restricts to a simulator of the unpadded law with no greater error. The required log dimension grows at least as

```math
\Omega\left(\log L\cdot\log\min\{ \log L,\ r_L/\log L\}\right)
```

along this subsequence for any fixed tolerance below one. In particular $`r_L=\lceil(\log_2 L)^2\rceil`$ forces $`\Omega(\log L\log\log L)`$ bits or qubits of paid storage in the worst case. Conversely the [triangular multiplier theorem](i20-rank-lifts-nonnegative.md), [independently checked](i20-check-nonnegative.md), gives polynomial dimension for every $`O(\log L)`$ nonnegative rank allowance at fixed positive TV tolerance. This proves the stated threshold. The upper and lower dimension rates above that threshold need not match.

## Verification status

The derivation is handwritten. It uses the recovery estimate reviewed at `b7744dfb3`, with the finite character and graph arguments given here. No independent check of this full construction is assumed.

[Lean](i20-rank-superlog.lean) proves `RankSuperlog.pathCost` for the telescoping transition count, `deviations` from the half-period agreement, `shores` from connectivity and the support inclusion, and `moment` for positivity given the class decomposition. These report `propext`, `Classical.choice` and `Quot.sound`. The rotation transfer, expansion choice and complete approximation argument are not formalized.

[Python](i20-rank-superlog.py) tests the nonnegative decompositions on two paths covering the edges of the complete graph on four vertices. With one group element per segment and two slots it checks all 524,288 words at each of nineteen transformation-bit boundaries, first from the prescribed state and then from a nonconstant initial row to test shifts. It checks cyclic masks through sixteen slots, and all 12,544 low character pairs at four slots, two rows per segment and one allowed full-period row per segment. The maximum selected degree drops from four to two after modulation. On a separate 24-vertex graph it enumerates 10,903 candidate first-path cuts of size at most four and checks the small-shore property for the union. The moment matrix on 1,082 masks splits into 1,006 signed blocks and gives $`n\Lambda(F)=-1`$. These examples exercise the finite identities at small sizes. They do not simulate the asymptotic horizon.

```sh
python3.13 -B metrics/information-dec20/i20-rank-superlog.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-superlog.lean)
```
