# Shortest prefixes with two reading heads

Here is a lower bound without any local condition on missing factors.
The hypothesis concerns **which symbols can affect the instruction**.
In particular the third head can take part in every equality test,
move with the other two or independently, and cross either of them.

Use the model, the simple relative paths and the component stretches
of [stretch.md](../logic-syntax-probes/stretch.md), at revision
`4138697421cef8ecc47f9fc40b47a1170d1c0caf`. There are $q$ control
states. The bound on span at every input length $m$ is
$`\lceil\log_2(m+2)\rceil+b`$ for fixed $`b\ge0`$. We work on bits after
the left marker has been left and before any right marker.

At a request-free instruction say that a name $J$ is **ignored** if
flipping just that symbol in the instruction table leaves the new
state and **all three moves** unchanged. This is tested at the
actual state and actual other two bits. Even at tied positions the
definition uses the indicated table entry. A single interval with
one common ignored name may include every permutation of the heads.

**Claim.** If throughout each request-free component stretch one
common name is ignored then unbounded span requires worst-case
$`\Omega_A(\log m)`$ requests for every sufficiently large $m$.
The same conclusion holds if a bounded number of such intervals
cover each stretch, even with $`O_A(s+1)`$ additional individual
instructions left over on a stretch starting at time $s$.

## Why use shortest prefixes?

Consider paths from the initial vertex in the relative graph,
recording the control, all named offsets, and the entire closed
interval of symbols. At every new position of the leader offer
a bit. For unbounded span the graph has vertices at arbitrarily
large distances. Indeed, a new maximum of span can first occur
no later than the first arrival of a head at the right marker on
a run attaining it. Replace any such final marker by a bit. Each
step increases span by at most one. Take shortest paths to those
vertices. Every prefix is itself shortest to its own endpoint.
By finite branching one can even choose an infinite ray with
that property, taking at each step a child with arbitrarily long
such descendants. Its prefix of length $m$ is realizable on an
input of length $m$ since no head has passed position $m$.

In particular we can change the input to shorten a path. We need
only retain the **ending relative record**. Simplicity alone would
exclude just literal repetitions of the full record, as illustrated
by the [long tour](tour.md).

## Pump the projection, then erase

Write $`l_t,u_t`$ for the extreme positions at cut $t$. Take an interval
of instructions $`[a,z)`$ in a stretch with $J$ ignored. Project to
the control and the two other names, recording their offsets from
their own minimum and the whole bit interval between them inclusive.
Suppose two cuts $`i\lt j`$ in the interval have identical projections
and satisfy

```math
u_a\lt l_i,\qquad u_j\lt l_z. \qquad (1)
```

Let the two retained heads have advanced by $`\delta`$ each,
and $J$ by $`\beta`$. The advances of the two are equal by the
projection. The entire word between the retained heads, including
any part never inspected during the segment, agrees by translation.

One can execute $`[i,j)`$ any number of times from the actual prefix.
Keep the original input through the leading retained position at
$i$. For each copy append in order the $`\delta`$ bits newly reached
by this pair in the original segment. The prefix up to $a$ is
unchanged by (1). Through $`[a,i)`$ only the two retained streams
matter and all their inspected bits are unchanged. In each copy
the same retained positions relative to its start supply the same
readings, including on ties, crossings and stationary steps.
The same instructions follow by the table condition, independently
of the bit seen by $J$. Supply arbitrary bits if $J$ goes beyond
the specified word. One may build the entire finite word before
running. No bit already constrained by a retained reading is
assigned a second time.

After $n$ copies the signed displacement between $J$ and one
retained head has changed by $`n(\beta-\delta)`$. The necessary
word length is at most $`u_i+n(j-i)`$, with no marker needed on
the path. Thus $`\beta=\delta`$ by the all-input logarithmic span
bound, since any nonzero drift gives linear span on these words.

Now omit the segment. Use the same prefix through the leading
retained position at $i$, then append the old suffix strictly
after the leading retained position at $j$. Both retained streams
from $j$ through $z$ are reproduced, translated back by $`\delta`$.
The third head now has the correct translated position too and
its bit is immaterial through the last instruction before $z$.
At $z$ **every** bit of the closed interval is in the pasted suffix
by (1), even when $J$ is last. This produces the original full
relative record at $z$ by a shorter path, impossible. Thus all
cuts satisfying the two margins individually
$`u_a\lt l_t\le u_t\lt l_z`$ have distinct projections.
In particular there is no assumption that $J$ is ignored after $z$.

## Count only the nonpositive orders

Use the orders of [occupancy.md](../logic-syntax-probes/occupancy.md)
at the same revision as above. For a stretch $`S=[s,e)`$ let $N(S)$
be the total number of cuts whose current extreme names have no
positive cycle for front minus rear in that projected component.
The parent scale test gives

```math
e\le C_A(s+1+N(S)). \qquad (2)
```

Indeed take the lower endpoint of the scale interval to be
$`\lceil\log_2(s+1+N(S))\rceil`$. If (2) fails, the interval to
$`\lfloor\log_2 e\rfloor-2`$ has unbounded length. In its upper
half again choose $d$ at diverging distance from the six signed
maxima. At $`T=2^d`$ one has $`s+1=o(T)`$, $`N(S)=o(T)`$ and $`4T\le e`$.
These are exactly the entry and nonpositive estimates needed
for the remaining bounded-gap and separated positive-order tests
of [stretch.md](../logic-syntax-probes/stretch.md). Those tests use
simplicity, the ceiling on alternatives in the epoch and the
ensuing movement through $3T$, all unchanged. Their contradiction
with the median count proves (2).

By the original stretch estimate $`e=O_A((s+1)\log_2(s+2))`$.
Throughout $S$ and at $e$ the span is therefore bounded by
$`D=O_A(\log_2(s+2))`$, using the realization through each cut.
The number of cuts removed for the two margins in an interval
$`[a,z)`$ is $`O_A(D+1)`$. At an early cut with $`l_t\le u_a`$ all
positions lie between $`l_a`$ and $`u_a+D`$. At a late cut with
$`u_t\ge l_z`$ they all lie between $`l_z-D`$ and $`u_z`$. In each
range the sum of positions can increase by at most $6D$.
At most $q$ successive cuts have the same sum, by monotonicity
and simplicity.

At every nonpositive cut, cycle deletion for its two extreme
names bounds the span by $`G_0=\lceil\log_2(s+2)\rceil+b+8q`$.
The distance between the two retained names is at most that span.
The number of their projections over **all** such distances is at most

```math
2q\sum_{g=0}^{G_0}2^{g+1}=O_A(s+1).
```

Take $b$ integral by rounding up. The count includes ties and
requires no bound on changes of order. Together with the margins
this gives $`O_A(s+1)`$ nonpositive cuts per interval.

## Cost of changing the ignored name

On each $S$ choose $`K_S`$ intervals of the indicated kind and let
$`B_S`$ count uncovered instructions. One may choose no intervals.
By (2),

```math
e+1\le C'_A(s+1)
  \left(1+K_S+\frac{B_S}{s+1}\right).
```

For a shortest prefix of $m$ instructions with $p$ requests,
there are at most $8q(p+1)$ stretches. The bounded left-marker
part and the requests contribute at most $`O_A(p+1)`$ to the
logarithm of elapsed time plus one. Multiplication gives

```math
\log_2(m+1)\le C''_A(p+1)+
 \sum_{S=[s,e)} \log_2\left(1+K_S+\frac{B_S}{s+1}\right).
```

This proves the claim, even if the coverings exist only on one
infinite shortest ray. In particular one may grant any two names
full binary readings and use a third for position alone during
all bit instructions between requests. The proof still allows
all bits to be read during requests. The estimate leaves open
the case of repeated effective use of all three symbols.
