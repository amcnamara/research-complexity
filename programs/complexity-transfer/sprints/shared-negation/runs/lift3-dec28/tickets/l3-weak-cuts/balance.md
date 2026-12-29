# A single pair of laws for every positive balance

**Strengthening of [the seven-port construction](host.md).** The laws in this note replace the placement and routing in that construction. All graph parameters, lower premises, charges, closures, filter allowances, the fixed physical weight and prices remain as stated there. The [relative tail proof](margin.md) goes through unchanged with the scale below. This removes the restriction on the constant fraction of ports on either side. It also gives a bound for partitions becoming unbalanced with the order.

Use **one** designated raw port at each socket of the data piece, so there are $n_0=\Theta(P)$ ports of weight one. All other weights are zero. For a pair of physical cuts let $a,b,c,d$ be the fractions of these ports in their four joint side cells in binary order, and put

```math
 z=\max(ad,bc),\qquad B=\frac{Pz^2}{\log_2^2(2/z)} .                    \qquad (3)
```

Use $B=0$ at $z=0$. There are constants $C,c_0,c_1\gt0$ and **one** pair of laws for which, for every two partitions with $B\ge C\ell$, [inequality (1)](margin.md#what-is-measured) holds with $\beta P$ replaced by $c_0 B$ and $e_0\le 2^{-c_1 B}$. No partition or balance parameter enters the laws. The letter $B$ in (3) denotes only the information scale.

If both sides of each cut have fraction at least $\lambda$, the [opposite cells calculation](host.md#a-single-choice-of-two-laws) gives $z\ge\lambda^2/4$. Thus every **fixed** $\lambda\gt0$ gives the same linear-order conclusions. Even the worst alignment at $\lambda=P^{-\xi}$ for fixed $0\lt\xi\lt1/4$ gives scale $\Omega(P^{1-4\xi}/\ell^2)$. For one cut, or two coincident cuts, $z\ge\lambda/2$, allowing $0\lt\xi\lt1/2$ with scale $\Omega(P^{1-2\xi}/\ell^2)$. The scale is measured after allowing actual feedback and conditioning on local raw values. No linear lower bound independent of $\lambda$ could hold down to arbitrarily small fractions by this test alone. Placing only that many raw inputs opposite all gates permits a direct transmission of them.

## Single ports at two sites

Keep the hard pieces, stem, auxiliary settings, supply and sum trees of [the physical installation](host.md#physical-product-and-sum). Add one wire along every edge of the data socket graph, separate from the two tree wires. Give every socket a distinct matched request relay and one **permission** vertex allowing the zero star and, if enabled, the star with just its coefficient wire one. That optional star is the designated raw port.

Use two vertex-disjoint paths in the data socket graph. At the two ends of each path enable just one permission according to the label, choosing the initial end for zero and the far end for one. All other permission bits are off outside such choices. Send the far coefficient to the initial end by equality. Call the local and returned coefficients $u_0,u_1$ there. Use $a=u_0+u_1,b=u_1$ in the sender or receiver relations of the earlier construction. This allows precisely $(a,b)=(0,0)$ and $(1,i)$ at label $i$. Join the two initial ends' matched requests by a core path. This realizes exactly one contribution $txy$ at supplied bit $t$, with two alternative ports at *different* sockets for each label. Distinct products use disjoint data paths and disjoint core paths.

All local wiring is programmable by fixed subcubic graphs. At each socket impose a homogeneous relation on at most seven bits, the three additional wire ends, coefficient, supply, request and contribution. Copy each input into seven by binary equality trees. For each of at most seven equations use one copy of every bit, a two-wire coefficient relation on each copy, six XORs and a zero pin. Pad unused equations by zeros. This imposes exactly the specified relation since each equation can use any binary row. Unused path ends and requests are zero, supply may be ignored and the contribution outside the receiver is zero. Including the separate tree operations, contacts and relays takes fewer than 1024 vertices per socket. The [same subdivision](host.md#embedding-the-local-relations) uses private labels, now with three common labels per edge and the same unused spares. This works at the root too. There is still only one matched contact per socket used for the data paths. Each active path enables exactly one permission for either label. Thus the same proofs give the sign, regional answers and weight. No layout is part of the input to a gate other than through ordinary raw values.

## Walk estimates on the two existing graphs

The data socket graph has constant edge expansion. For a cut with smaller side of size $w$ and $r$ crossing edges, at most $r$ owner cycles split. Rounding each cycle to its representative leaves at least $w/J-r$ owners on both sides for cycle length $J$. The new cut crosses at most $(1+\Delta)r$ links. Apply the induced packing expansion to these owners. The cubic core already has constant edge expansion. Both orders are $\Theta(P)$.

On each graph use the symmetric lazy walk matrix $K=I-\mathcal L/6$ with unnormalized graph Laplacian $\mathcal L$. Thus every incident edge has probability $1/6$ and the rest is a stay. The uniform law is stationary. In uniform mean-square norm $K$ is positive semidefinite and contracts mean-zero vectors by a fixed $\tau\lt1$ common to both graphs. Indeed the edge energy is at most six times the sum of squares by degree three. For nonnegative $f$ supported on at most half the vertices, integrate expansion of level sets of $f^2$ to get

```math
 h\sum_i f_i^2\le\sum_{ij\text{ edge}} |f_i^2-f_j^2|
 \le\sqrt{6\sum_i f_i^2\sum_{ij\text{ edge}}(f_i-f_j)^2}.
```

Here $h\gt0$ is a common expansion bound. Apply to the two parts about a median. Their energies sum to at most the original energy and the centered sum of squares about a median dominates that about the mean. This proves the spectral assertion. In particular each entry after $s$ steps is within $\tau^s$ of uniform by the operator norm bound, and for $[0,1]$-valued functions $f,g$,

```math
 |\langle f,K^s g\rangle-\mathbb Ef\,\mathbb Eg|\le\tau^s.
```

We also use the following elementary form of an [expander walk moment estimate, compare Rao and Regev v3, Theorem 1.1](https://arxiv.org/pdf/1703.10205v3#page=2). There are fixed $a_0,C_0\gt0$ such that for $0\le f\le1$ and an $s$-step walk started uniformly,

```math
 \mathbb E\exp\left(a_0\sum_{i=0}^s f(X_i)\right)
       \le\exp(C_0 a_0(s+1)\mathbb Ef).                              \qquad (4)
```

For completeness put $D=\mathrm{diag}(\exp(a_0f/2))$ and $\delta=1-\tau$. For a unit vector $v$ let $v_0$ be its mean-zero part. For $0\lt a_0\le 1/2$,

```math
\begin{aligned}
 \langle v,DKDv\rangle
 &\le\|Dv\|^2-\delta\|(Dv)_0\|^2\\[0pt]
 &\le 1+(2a_0+\delta a_0^2)\mathbb E[fv^2]-(\delta/2)\|v_0\|^2 .
\end{aligned}
```

Use $`\|(Dv)_0\|^2\ge\|v_0\|^2/2-\|(D-I)v\|^2`$ and the scalar exponential bounds. Since $`\mathbb E[fv^2]\le 2\mathbb Ef+2\|v_0\|^2`$, a small fixed $a_0$ makes the norm at most $1+6a_0\mathbb Ef$ by positivity. The moment is $\langle D1,(DKD)^s D1\rangle$, proving (4). For starting mass at most a constant $K_0\ge1$ times uniform at each vertex, allowing the walk to be absent with the remaining probability, apply this comparison to the exponential minus one. The exponent grows by at most $K_0$, using $1+K_0(e^x-1)\le e^{K_0 x}$.

## Sampling the layout before the cuts

Write $\iota$ for the fixed injection from data sockets into the $n_1=\Theta(P)$ core vertices via their request relays. For every dyadic length $s=1,2,4,\ldots$ up to $A\ell$ draw $\lfloor\varepsilon P/s^2\rfloor$ independent attempts. All attempts are independent, with $A$ a sufficiently large fixed constant and $\varepsilon\gt0$ a sufficiently small fixed constant. Do not confuse this sampling probability scale with the exponent for filter sizes.

1. Pick a uniform socket $i$. Start an $s$-step data walk there and, independently given $i$, an $s$-step core walk at $\iota(i)$.
2. If the core walk ends at some $\iota(j)$, start a fresh $s$-step data walk at $j$. Otherwise the attempt fails. A valid attempt avoids the reserved core, has two disjoint data walks and has distinct endpoints on each data walk. A walk is allowed to revisit itself.
3. Process attempts longest first, with a fixed order within each length. Keep a valid attempt if all its visited vertices avoid the walks of all previously kept attempts on their respective graphs. Erase loops only for installing the simple paths. Orient the product from $i$ to $j$.

In each walk type, **before** enforcing validity, the starting distribution, counting missing walks as zero mass, is bounded by a constant times uniform. For the core and final data walk this follows from the injection and double stochasticity. It persists at every step. The resulting number of products is bounded deterministically by $\sum_s\varepsilon P/s^2\le2\varepsilon P$, within the filter budget by reducing $\varepsilon$.

## A useful length for any two partitions

Take opposite cells $U,V$ whose fractions $p,q$ multiply to $z$. A good attempt is valid with both endpoints of its first data walk in $U$ and both endpoints of its second in $V$. For the **analysis only** choose dyadic $t$ with

```math
 K\log_2(2/z)\le t\lt 2K\log_2(2/z)
```

for a large fixed $K$. Under $B\ge C\ell$ this is in the catalogue with $A$ large enough. Write $g$ for the probability an attempt of length $t$ is good, without the disjointness test against earlier attempts. We claim $g\ge c z^2$ for a fixed $c\gt0$.

On the core define $f_U(\iota(i))=1_U(i)(K_{\rm data}^t1_U)(i)$ and zero elsewhere, with $f_V$ analogous. Here the subscripted letters denote the walk matrices. By positive semidefiniteness the uniform core means are at least $(n_0/n_1)p^2$ and $(n_0/n_1)q^2$. Before validity the favorable endpoint probability is

```math
 \frac{n_1}{n_0}\langle f_U,K_{\rm core}^t f_V\rangle
       \ \ge\ \frac{n_0}{n_1}z^2-\frac{n_1}{n_0}\tau^t.
```

The chance of a return to the initial endpoint on either data walk is at most $2(1/n_0+\tau^t)$. For each pair of times on the two data walks the probability of coincident vertices is at most $1/n_1+\tau^t$. Indeed fix $i$ and the entire first walk. For a specified first-walk vertex and second-walk time, sum the transition probabilities from $j$ to that vertex over $j$, weighting by the core endpoint probabilities at $\iota(j)$. The sum of the unweighted probabilities is one. Finally, visiting the $O(\ell)$ reserved core vertices costs $O((t+1)\ell/P)$. Total losses are

```math
 O\big((t+1)^2(\tau^t+1/P)+(t+1)\ell/P\big).
```

Choose $K$ large enough for the exponential part to be a small fixed fraction of $z^2$ uniformly. Then $B\ge C\ell$ for sufficiently large $C$ controls the remaining terms. This proves the claim.

## Why longer attempts do not block too much

For this fixed $t$ and these cuts give each data or core vertex $x$ a weight

```math
 w(x)=\Pr[\text{one fresh attempt of length }t\text{ is good and visits }x].
```

We have $\sum_x w(x)\le3(t+1)g$ and $w(x)\le C_2 t/P$ from the unconditional per-time marginal bound. On either graph the function $f(x)=Pw(x)/(C_2t)$ takes values in $[0,1]$ and has uniform mean $O(g)$. Sum $w$ over **all** visits by attempts of length at least $t$, including invalid, discarded and repeated visits. Call this random sum $H$. Then

```math
                 \Pr[H\ge g/2]\le 3\exp(-\Omega(gP/t)).                \qquad (5)
```

To see this, separate the three walk types. Within each type the attempts are independent and have at most $\sum_{s\ge t}(s+1)\varepsilon P/s^2\le4\varepsilon P/t$ sampled positions in total, using dyadic lengths. By (4) their combined exponential moment for $f$ is at most $\exp(C_3a_0 g\varepsilon P/t)$. To contribute $g/6$ in weight needs sum of $f$ at least $gP/(6C_2t)$. Markov gives (5) for sufficiently small fixed $\varepsilon$. This step avoids a loss depending on the longest walk in the catalogue. Dependence of the three walks within one attempt causes no problem for the union bound over types.

When an attempt of length $t$ is about to be processed, the previous visits have total weight below $g/2$ unless the running sum has already reached that threshold. Before this stopping time, by a union bound the conditional probability of being good and retained is at least $g/2$. After the stopping time count every trial as successful for this estimate. With $N=\lfloor\varepsilon P/t^2\rfloor$ and $S$ the resulting count, iterated conditioning gives $\mathbb E2^{-S}\le(1-g/4)^N$. The probability of $S\lt gN/4$ is at most $\exp(-(1-\ln2)gN/4)$. Add (5). Thus with exception probability $2^{-\Omega(B)}$ we keep $\Omega(B)$ good products. **No conditioning on future avoidance** was used.

## Conditioning and implications

First condition on a linear total number of products (at least a small fixed multiple of $P$). The estimate for one fixed coincident bisection proves the cost is a bounded factor. Condition on a most frequent layout weight as in [the first law](host.md#a-single-choice-of-two-laws), losing at most $P+1$. Taking $C$ larger absorbs this into $2^{-\Omega(B)}$. The two permission distributions and filter union bound work without changes since the total number of labels was capped deterministically. The auxiliary bits remain independent. Choose labels fair conditional on the full sign within each layout. This completes the law, fixed before either cut. On every retained good product a label varies two raw ports of just one cell, and the partner varies two in its opposite. The [rectangle and prediction estimates](margin.md#proof) now give the claimed replacements in (1).

For example, when $B/\ell\to\infty$, summed incoming entropy $o(B)$ on positive hits forces relative payoff $2^{-\Omega(B)}$. So do records of log range $o(B)$ there. The unconditional estimate becomes $O(I_0/B)+2^{-\Omega(B)}$. A logarithmic signed decision still forces a member with large communication after independent redesign of the two comparisons if each placement is required to have the indicated balance. At every fixed positive balance **all** the [literal degree and saving consequences](margin.md#which-conversions-this-excludes) persist, as do the [two fixed-weight escapes](escapes.md). When balance shrinks, use the displayed scale, with no automatic midpoint conclusion from constant unconditional entropy at sublinear scale. The only changing parameters in the laws are input restrictions used in the proof. No computation or arithmetic on walks is added to the physical decision, and no growing gate degree is used.
