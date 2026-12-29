# A uniform bound on the number of predecessor rows in each frequency

Use the [scalar prices](face.md) on the entire [forced-bit promise](../../../../../../CONTROL.md). Fix $K$ and dimension $m$, with $w$ bits in each of the $m$ records of each map. Use the [published fixed-width format](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md), with one-based binary names and zero padding.

```math
w=\lceil\log_2(K+1)\rceil+K\lceil\log_2(m+1)\rceil+2^K,\qquad N=2mw.
```

Thus $`w=O_K(\log(m+1))`$. Fixed dimension fields of $`O(\log(m+1))`$ bits do not affect the leading exponents. Both maps and the full wiring are visible. The following existence bounds do not price time to produce coefficients.

**Claim.** There is a Boolean completion of exact paid mass at most $`2^{N/2+1}`$. For every fixed $`0\lt\eta\lt1/2`$ there is a real approximant of pointwise error at most $`\eta`$ on both sides, with paid mass at most

```math
2^{N/4+O_{K,\eta}(\sqrt m\log^2(m+1))}.
\qquad (1)
```

The approximant is bounded in absolute value by $`1+\eta`$ on **all** binary strings. Its values on mixed inputs are free. For $K=1$ one may omit $N/4$ altogether. All these upper bounds apply also with a free constant.

## Paying for frequencies

Write $`\widehat g(a)=2^{-N}\sum_x g(x)(-1)^{a\cdot x}`$ and $`W(g)=\sum_a|\widehat g(a)|`$. Characters are orthonormal for the uniform measure by pairing on any differing bit. Thus the sum of squared coefficients equals the mean square. Each character is a difference of two affine indicators. A function with at most $H$ nonzero Fourier coefficients and pointwise bound $B$ therefore has a representation of paid mass at most $`2W(g)\le2B\sqrt H`$. Taking $`H=2^N`$ gives the exact claim for any Boolean completion.

Conversely the indicator of $`u+V`$ is the average over $`a\in V^\perp`$ of the characters with signs $`(-1)^{a\cdot u}`$, so pays exactly one in $W$. Thus $W$ is a lower bound on paid mass of a given function, and $`W(g)-|\widehat g(0)|`$ bounds its mass with a free constant from below. This holds with a different system of any rank per term.

## First loss of a mutual edge

Decode invalid records separately as constant zero so that any $N$ bits specify maps. No global promise test will enter the representation. Fix just the successor records. Write $`v_0=0^m`$, $`v_{i+1}=S(v_i)`$, stopping at the first repeat $`v_L`$. For each predecessor row $j$ and possible record $a$, let $`\tau_j(a)`$ be the first index $`0\le i\lt L`$ at which that record evaluated at $`v_{i+1}`$ disagrees with coordinate $j$ of $`v_i`$. Use infinity if it never disagrees.

For any source-valid instance the minimum of these times is finite and positive. The first edge is mutual. A repeated head away from zero would have two distinct predecessors if all edges through the repeat were mutual. At zero this would contradict $`P(0)=0`$ since the closing tail is nonzero. Thus the first failed edge has a tail with an incoming edge and no outgoing edge. It is a genuine endpoint other than zero. Under the promise its colour is the answer, irrespective of any other components.

The sorted list of **distinct finite** candidate times over all records and rows at this fixed $S$ has length $`l\le m2^w`$, even if $L$ is exponential. Write it as $`t_1,\ldots,t_l`$, and $`c_i`$ for the colour of $`v_{t_i}`$. For predecessor records $`a_j`$ let

```math
H_0=1,\qquad
k_i=\sum_{j=1}^m[\tau_j(a_j)\le t_i],\qquad
H_i=[k_i=0],\qquad
g=\sum_{i=1}^{l}c_i(H_{i-1}-H_i).
```

The steps are nested and only the first loss contributes. This defines a Boolean function for every string, returning zero if there is no finite loss. It agrees with the bit on the promise. Computing the list for every $S$ efficiently is unnecessary for a mass upper bound.

## An approximation with restricted support

For $m\ge2$ put $`D=\lceil\sqrt m\ln(4m2^w/\eta)\rceil`$. Let $`T_D`$ be the Chebyshev polynomial satisfying $`T_D(\cos u)=\cos(Du)`$. Replace $`H_i`$ at each positive index by

```math
A(k_i)=\frac{T_D((m+1-2k_i)/(m-1))}{T_D((m+1)/(m-1))}.
```

At zero this equals one. At counts one through $m$ the numerator has magnitude at most one. For $`z=(\sqrt m+1)/(\sqrt m-1)`$, the denominator equals $`(z^D+z^{-D})/2`$ by the Chebyshev recurrence. Since $`\ln z\ge2/\sqrt m`$ by integrating $`2/(1-x^2)`$ from zero to $`1/\sqrt m`$, the error is at most $`2e^{-2D/\sqrt m}\le\eta/(2m2^w)`$. This is the elementary Chebyshev method for conjunctions, compare [Nisan and Szegedy, 1994, Example 3.11](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=11). For $m=1$ use $`A(k)=1-k`$.

Summing the errors costs at most $`2l`$ times the individual bound. Thus the resulting function approximates $g$ everywhere. For fixed $S$ each product in the expansion depends on at most $D$ predecessor records. Each factor can depend on all bits of its own record. The Fourier coefficients outside those blocks vanish by cancellation in unused bits. Importantly, a predecessor frequency touching more than $D$ records is absent **for every** $S$. Fourier transformation over successor bits cannot restore it. This gives one simultaneous Fourier support bound

```math
H\le 2^{mw}\sum_{j=0}^{\min(D,m)}\binom mj(2^w-1)^j
\le 2^{N/2+O_{K,\eta}(\sqrt m\log^2(m+1))}.
```

Apply the first estimate with $`B=1+\eta`$ to get (1). If values everywhere in $[0,1]$ are preferred, first take error $`\delta=\eta/2`$. Replace the approximant $a$ by $`(a+\delta)/(1+2\delta)`$. This keeps the desired error and changes only the scaling and the constant, since the reference $g$ is Boolean everywhere. The exponent argument needs a positive error allowance. The exact first-loss expression can depend jointly on every predecessor record.

## Unary boundary

Here is a consequence of the [three-successor calculation](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md) for this dictionary. At $K=1$ put $`u=S(0),v=S(u),w'=S(v)`$. Define $`I=[P(v)=u]`$, $`J=[P(w')=v]`$. Use $c$ for first bit. A Boolean completion is

```math
(1-I)c(u)+I(1-J)c(v)+IJc(u\oplus v).
```

The first two branches find sinks. In the third, $u,v$ are distinct internal vertices. Because the maps are affine, both mutual-tail and mutual-head sets are closed under threefold XOR. The nonzero $`u\oplus v`$ is a tail by combining $0,u,v$. It cannot be a head, since combining it with $u,v$ would make zero a head. This proves the claim for the full unary promise.

Each coordinate equality defining $I$ or $J$ and each colour test depends adaptively on a bounded number of records by following unary input names through at most four maps. Its indicator is a multilinear polynomial of degree $`O(w)`$ in the printed bits by partitioning into transcripts of these reads. Replace each conjunction by the count polynomial above with individual error $`\delta=\eta/10`$ and degree $`O_\eta(\sqrt m)`$, using $`D=\lceil\sqrt m\ln(2/\delta)\rceil`$. Each replacement is bounded by $`1+\delta`$. Expanding the three differences bounds total error by $`\delta+2(2+\delta)\delta\le\eta`$ on every string. The overall degree is $`O_\eta(w\sqrt m)`$, so its Fourier support has size at most $`2^{O_\eta(\sqrt m\log^2(m+1))}`$ by expanding monomials. This gives the asserted improvement. The three-step shortcut requires affine vertex maps. No such requirement enters (1).
