# Extending the two-corner argument to smaller cutoffs

**Candidate at the exact decision endpoint.** For $n$ address bits, let $`N=2^n`$ and let $g$ count physical gates of any deterministic one-output De Morgan DAG for exact MCSP at inner size $s$. Both sizes count AND, OR, NOT and constants, with free input wires, unrestricted reuse and free output selection. For all integers $`n,s\ge1`$ define

```math
B=(s+1)(2\lceil\log_2(n+s+1)\rceil+3),\qquad
w=\lceil s/4\rceil,\qquad h=\lceil n/w\rceil.
```

Then

```math
(336h+1)N\le168h(g+1)+350hB.
```

In particular $`s=n`$ gives $`h\le4`$ and

```math
g\ge (2+1/672)N-(25/12)B-1.
```

This includes the fixed exponent $`k=1`$ outside the two headline ranges in the [comparison](endpoint.md). For each fixed positive $`\alpha`$ the excess is also a positive constant times $N$ at $`s=\lceil\alpha n\rceil`$ for large $n$. Even at $`s=1`$ the excess is $`\Omega(N/n)`$. At $`s=n^2`$ the earlier results are stronger.

## Dependence on the forest construction

Use [Artsemyeu v2, Sections 2–3, equations (4) and (5)](https://hexagonmath.org/pdf/2612.02342v2#page=3) and the **specific** forest in [Appendix A.1](https://hexagonmath.org/pdf/2612.02342v2#page=6). Here the outer input length in that lemma is $N$. The hypotheses hold. Both constant tables are accepted, and a gate list of length at most $s$ uses at most $B$ bits including output selection. For example use $s$ slots with three-bit opcodes including padding and two addresses per slot, then one output address. Hence at most $`2^B`$ tables are accepted. Any partial assignment forcing acceptance fixes at least $`N-B`$ raw bits.

Let $`\delta`$ denote the two-corner deficit. The stop inputs $J$ and the indexed sets of raw inputs $`U_r`$ at the $R$ roots satisfy

```math
\delta\le g+1-2N+2B,\qquad |J|+R\le6B+84\delta.
```

Each root has a polarity $b$, zero for OR and one for AND. For an accepted table $x$ fix the inputs in $J$. In each $`U_r`$ fix just one raw coordinate with value $`1-b`$ when available. Otherwise fix all its raw coordinates. Lemma 3 implies that this forces acceptance, including with reconvergent wiring at the boundary.

**Additional incidence estimate.** At a fixed polarity, each raw input belongs to at most one root's set. Indeed, every eligible reader is outside the stop set and is demanded at the corner $`b^N`$ with nonabsorbing value $b$. It requests **each** operand wire with value $b$. Two distinct eligible readers of the same wire would therefore request the same wire-value pair. Both would be repeated readers and hence stop gates. This proves uniqueness of the eligible reader for any wire, raw or internal.

Starting from a raw input in $`U_r`$, follow this unique reader upward along its membership path until reaching a root. The first root is $r$, because a component traversal never enters a different root. This determines $r$ uniquely. In the pinned source see [membership and input sets](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest.lean#L923-L950), [requests](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest.lean#L961-L973) and [the no-repeat argument](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest.lean#L1014-L1022). Thus

```math
\sum_r |U_r|\le 2N .
```

The factor two allows opposite polarities to share a raw input. This estimate needs the construction. The agreement property alone would survive arbitrary duplication of sets.

## A distribution supported below the cutoff

Partition the $n$ address coordinates into $h$ nonempty blocks of size at most $w$. Pick a uniform block, a uniform subset of that block and a fair independent bit. Evaluate the parity of the chosen coordinates plus this bit on every address to form one table. The empty subset costs one constant gate. For $`\ell\ge1`$ selected inputs use $`\ell-1`$ XORs and at most one NOT. Each XOR is an OR and an AND of the two arguments followed by the conjunction of the OR with the negated AND, costing four. The cost is at most $`4(w-1)+1\le s`$.

For any two distinct rows, choose a block where they differ. Conditional on this block, toggling a differing coordinate pairs subsets giving equal values with ones giving unequal values. Thus separation has probability at least $`1/(2h)`$. The offset equally splits the two outcomes on equal pairs. If $`|U_r|\ge2`$, absence of an absorbing input requires a fixed pair in it to have both values equal to $b$. This occurs with probability at most $`(1-1/(2h))/2`$. For a singleton there is no extra cost beyond one, and an empty set costs zero.

Summing the expected numbers of pins, counting duplicates only for the upper bound, gives

```math
\begin{aligned}
N-B &\le {\mathbb E}|\text{fixed inputs}|\\[0pt]
    &\le |J|+R+\frac{2h-1}{4h}\sum_r |U_r|\\[0pt]
    &\le 6B+84\delta + \left(1-\frac{1}{2h}\right)N.
\end{aligned}
```

Consequently $`N\le 2h(7B+84\delta)`$. Substitution proves the claim. The same argument works for any predicate accepting both constants and all these tables with at most $`2^B`$ accepting inputs. For a gap between inner sizes $s$ and $t$ use $h$ from $s$ and the catalog bound from $t$, provided the decider rejects every table of size greater than $t$.

## Limits and attribution

A test for the probe hypothesis is the predicate accepting only the two constant tables. It has a $`2N`$-gate circuit using the AND of all bits, the negated OR of all bits and one final OR. Sparsity plus both corners cannot give this surplus by themselves. A gate with an arbitrary Boolean truth table also need not provide the nonabsorbing AND or OR requests used above. No probabilistic or full-binary outer lower bound follows here.

The boundary estimate, certification and counting method are Artsemyeu's. This application uses reader uniqueness to sum raw incidence and replaces the quadratic family with short block parities. The new argument is a hand proof using the cited external result. It awaits independent review. No priority claim is made. Even a positive constant excess over twice the input length falls short of the [all-powers premise](endpoint.md).
