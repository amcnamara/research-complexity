# Which prices survive a change of order

## Fixed split and four blocks

Fix the explicit [print split and unique domain](prints.md#domain-and-layout). Consider any acyclic circuit of fan-in at most two with arbitrary Boolean tables and unlimited fan-out. Each pin stays with its holder. Place each gate on one side at will. A crossing producer is a pin or gate used by at least one opposite-side gate. Count it **once**, independently of how many times it is used. Size counts all physical gates, including local preparation and decoding.

Suppose that a fixed topological schedule transmits the distinct crossing values in four successive blocks from the successor side, predecessor side, successor side and predecessor side, with output at the successor. Empty blocks are allowed. At each transmission the sender can compute the entire block from its private print and earlier values. Every opposite use may reuse the received bit. The [lower bound](bound.md) therefore applies to every redesign admitting this schedule. In particular, if $`a,b,c,d`$ are the four numbers of distinct transmitted producers, then

```math
      d\ge\tfrac12 n\log n\qquad\text{or}\qquad
      (m+a+b)(m+c)=\Omega(mN).
```

If the output is already at the predecessor, the last block could convey just the answer bit, giving the product bound as well. Conversely, fixed fields computed by local circuits require at most one crossing producer per bit, adding at most one identity gate per field bit and retaining all earlier values for reuse.

## Matching the bound and accounting for local work

A fourth message carrying the answer after the [three-message batch](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/batch.md) suffices. Here are the relevant assumptions and prices. Take a known maximum length $T$ of the genuine source path. Write $`H=T+1`$, $`u=\lceil\log(H+2)\rceil`$ and $`a_0=N/2`$. For a budget of $K$ marks take

```math
      w=\lfloor a_0/(K+1)\rfloor+1,\qquad
      \ell=\lceil\log(K+1)\rceil .
```

Among successor descriptions agreeing with the orbit so far, mark each first further index where the count falls by a factor of at least $`2^w`$ from its value at the previous mark, starting at zero and continuing to $H$. At least one description survives, so there are at most $K$ marks. Each triple gives an index in $u$ bits and the preceding and current vertices in $m$ bits each.

On the unique domain the [earlier test](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/paths.md#a-test-which-certifies-another-starting-point) accepts precisely the marks up to the true path length. It checks both the incoming mutual edge and first hitting time of zero under the predecessor. The predecessor holder recovers the genuine prefix through the last passing mark by reversing it, with zero as initial sentinel. Up to just before the next mark, using $H+1$ as final sentinel, the actual extension retains more than a $`2^{-w}`$ fraction of the class. Its interval of ranks contains a grid point with denominator $`2^w`$ after normalization. Thus a $w$-bit address identifies that extension. The next mark if present supplies the next vertex. This includes the first failed edge, so the predecessor holder obtains the colour.

Send the count and padded list, the number passing, the address and the answer. The respective fixed widths are

```math
               \ell+K(u+2m),\qquad \ell,\qquad w,\qquad 1 .
```

With $`K=\lfloor\sqrt{\log m}\rfloor`$ and $`T=2^m-1`$ this gives $`O(m\sqrt{\log m})`$. The four-message and four-block optima with unrestricted local work are both $`\Theta(m\sqrt{\log m})`$.

The [explicit gate accounting](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/batch.md#physical-work) gives $`O((T+1)N^6)`$ total size, including address generation, ranking and decoding. Each successor row has $`O(m^2)`$ possible records. Store its consistency flags and multiply the surviving counts across rows to count a prefix or partial symbol. The $`O(m^3)`$ flags, $`O(N)`$-bit arithmetic, multiplexers, transition filtering and counters fit $`O(N^5)`$ gates per vertex per pass with $`O(N)`$ passes. The reply bit adds constant size. Polynomial path horizons give polynomial size, including on the lower-bound family. The unconditional full-domain size bound uses $`T=2^m-1`$. Computing each indexed local field bit takes polynomial space with these registers, so $`\mathsf{PSPACE}\subseteq\mathsf{P/poly}`$ suffices for polynomial full-domain size by copying a circuit per bit. The [earlier position argument](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/cover.md#why-the-earlier-rule-is-included) gives a conditional converse for these literal optimized fields. Their first two messages recover a genuine left position with continuation mass greater than $`2^{-w}`$, where $w=o(N)$. An arbitrary bit decoder need never produce such a position.

## Two budget consequences

With the last reply restricted to at most $`n\log n/3`$ bits and the first two lengths together at most $R$, the optimum third length is

```math
            \Theta\!\left(\frac{mN}{m+R}\right),
            \qquad 0\le R\le c_0 N
```

for a sufficiently small absolute $`c_0\gt0`$. The lower bound follows from [the small first-pair case](bound.md#optimize). Take $`K=\lfloor R/(6m)\rfloor`$ for the upper bound, sending the entire successor half in field three when $K=0$. This fits since $`u\le m+1`$ and $`\ell\le K`$. The fourth field remains one bit.

With only the **second** field capped above by $b$ bits, the optimum total is

```math
           \Theta\!\left(\max\{N/2^b,\ m\sqrt{\log m}\}\right).
```

For the additional lower bound, a two-message simulation sends the first field and a table of the third field for every possible second message. The predecessor sends back its second and fourth fields so the successor can decide. With free boundaries, use at most $`2^{b+1}`$ table entries and encode each field in the worst total length plus one by appending a delimiter and zeros. Pad or default on unused branches. All actual entries fit on promised pairs. The [two-message lower bound](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/decision.md) forces $`\Omega(N)`$ bits, also immediate by taking $C=0$ in (2) of [the present proof](bound.md#a-finite-choice-of-scale) with $k=p$. For the upper bound take $`K=2^j-1`$ for $`j=\min\{b,\lfloor(\log\log m)/2\rfloor\}`$, with the same convention at zero. These budgets apply to the corresponding fixed crossing blocks as well.

## Why a fifth transmission block matters

There is a cheaper order on the **full** unique domain. Put $`r=\lceil(\log m)^{1/3}\rceil`$ and $`K=r^2-1`$. Keep the same marks and address rule. Number the $M$ real marks starting at one and treat a requested rank beyond $M$ as a padded failure. Let $s$ be the number of passing marks.

1. The successor holder sends $M$ and just the triples of ranks $`r,2r,\ldots,(r-1)r`$.
2. The predecessor holder replies with the number passing, $`i=\lfloor s/r\rfloor`$.
3. The successor holder sends ranks $`ir+1,\ldots,ir+r-1`$.
4. The predecessor holder replies with the number passing in this group, $`j=s\bmod r`$.
5. Both now know the adjacent ranks. The predecessor has the passing and following triples, using the two sentinels where appropriate. The successor sends the same $w$-bit address. The predecessor decides.

The [digit calculation](Skip.lean) allows zero real marks and a fully passing last group. With $`d=\lceil\log r\rceil`$, the total is at most

```math
                4d+2(r-1)(u+2m)+w
                 =O(m(\log m)^{1/3}).
```

This leaves the result at the predecessor. A sixth one-bit field returns it to the successor. The sender may retain all marks locally and multiplex the two lists. These selections fit the same gate bound and sufficient polynomial-size premise as above. This is an upper bound only. It rules out charging the four-block cost under arbitrary changes of order, even for polynomial circuits on the very short-path family used to prove the lower bound.

## Unrestricted interaction and central inspection

Use ordinary binary communication, with the next speaker public given the transcript. This prevents an unlimited sequence of free length signals. Making a private output public costs at most one bit. Any acyclic circuit has such a simulation with each crossing producer sent once in fixed topological order.

On the [six-bank family](prints.md) the successor holder can send the preceding marker, current marker, two data rows and guard for any position at cost $`5n`$. The predecessor evaluates the two flags and sends the requested bit. Bisection between opposite sentinel flags finds a change in $`O(n\log p)=O(m\log\log m)`$ bits. Even on the larger monochrome promise inside this family, any change suffices. Central computation can decode each private name by a scan over public possibilities and evaluate all comparisons and the colour by multiplexers and Boolean operations in $`O(N^4)`$ binary gates. The same bound suffices for the bisection schedule using local name decoding and row selection.

This smaller communication order is tight on the family. Fix $D$ publicly balanced, $J=p$ and $`\pi`$ the identity. Every stack target of $p$ bits can be obtained by taking the column zero and the target, using two zero positions for a zero target. Choose $F$ for previous markers. Let the holders have arbitrary sequences of $n$-bit letters $x,y$, with $X=Y=x$ and $H,K$ both producing $y$ from the markers. For odd $j$ use $`R_j=x_j`$ and $`G(D_j)=y_j`$. For even $j$ use $`R_j=x_{j-1}`$ and $`G(D_j)=y_{j-1}`$.

If precisely the first $t$ letters agree and all later ones differ, the first failed exit is at $t+1$ unless all pass. Entry there passes exactly when $t$ is odd. All later guards differ, and if all pass then $p$ is even for large widths. The answer is exactly $`t\bmod 2`$. The [earlier deterministic parity lemma](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md) gives $`\Omega(n\log p)`$ for this restriction, since $p$ is a power of two and $`2^{\lfloor n/4\rfloor}\ge2(2n)^p`$ for large $n$. These encoded arrays need not satisfy the extra balance conditions used to select witnesses in the four-message proof. They belong to the same printed family.

On the full unique domain, the [earlier interactive construction](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md) achieves $`O(m\log\log m)`$ crossings with the same horizon-dependent size and sufficient polynomial-size premise. Thus the order-free crossing optimum with unrestricted gate count is $`\Theta(m\log\log m)`$. In particular there is no requirement on an arbitrary separator to preserve the four-block order. Placing an ordinary polynomial separator wholly on one side gives at most $N/2$ crossing producers. Obtaining polynomial size and sublinear crossings together from that assumption alone remains open.

Any lower bound on unique pairs applies also to the larger promised problem, which includes these inputs. The full-domain upper bounds using the exact position test depend on uniqueness. [order.py](order.py) checks the two-stage schedule, the parity embedding on actual prints and bisection even on flag lists with several changes.
