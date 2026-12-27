# An exit to a faster component

A positive cycle in the containing false-answer component was
one sufficient test in [walks.md](walks.md). Here is a test
even for a positive cycle reached through an **irreversible**
exit. The required hypothesis is a strict inequality, and has
a finite witness.

Use the same smaller component $F$ and order $`U,V,W`$.
Let $C$ be any strongly connected component of the larger
false-answer graph reachable from $F$. Give a walk weight
equal to the advance of $W$ minus the advance of $U$. Use the
two labels consisting of the new bits read on $`U,V`$ and give
$W$ free choices on its moves. Consider the following test.

* At one vertex of $C$ take a finite set of return walks, each
  gaining at least the same integer $`J\ge1`$. Require the two label
  lengths to be fixed across the set, say $`x,y`$. Count **distinct**
  label pairs, writing their number as $D$.
* Require $`D\,2^{-x-y}\gt 2^{-J}`$.

For example a fixed cycle with advances $`u,v,w`$ passes when
$`w\gt2u+v`$. A choice of many possible readings can pass with
much smaller relative speeds. This is a positive certificate.
No claim of a decision procedure for failure of the test is
needed.

**Claim.** This suffices in place of condition 1 in
[walks.md](walks.md) for that order. Thus one obtains the
logarithmic lower bound if all cases are covered. In particular
a candidate for a saving must have an order where **every**
positive-cycle component accessible with false answers fails
the test, including those one can never return from.

## A rate characterization of the certificate

For any fixed initial vertex in $F$, first take a bounded
route to the chosen vertex. The probability cost is bounded
below by a positive constant uniformly over that finite set of
starts. Use independent fair streams for the two old labels.
After the route, each repetition succeeds on a fraction
$`p=D2^{-x-y}`$ of the next label blocks. Since the lengths are
fixed these events are independent. Choose one witness per
pair. The route loses at most a constant weight. Hence for any
large gain $j$ it suffices to use at most $j/J+O(1)$ repetitions.
The probability of a successful path of length $O(j)$ is at
least

```math
c\,\exp(-\beta j),\qquad
\beta=-\ln(p)/J\lt\ln 2 . \qquad (1)
```

Taking the initial vertex inside $C$ shows its rate $`\lambda`$
from [estimate (A)](../logic-syntax-three/critical.md#a-preserve-the-exponential-rate-at-a-linear-horizon)
at `d68e9910d951af4f923ad27930edfe81718a9a8e` is less than $`\ln 2`$.

Conversely, if $C$ has a positive cycle and $`\lambda\lt\ln 2`$,
choose $`\beta`$ strictly between them. From one fixed start in
$C$, (A) supplies walks gaining at least $j$ in $O(j)$ steps
on a fraction at least $`\exp(-\beta j)`$ of the pairs of old
streams for all large $j$. Group by the two label lengths
and the endpoint. There are $`O_C(j^2)`$ groups. Some group
covers at least $`c'\exp(-\beta j)/j^2`$ of the stream pairs.
For fixed lengths its measure is exactly the number of
distinct labels times the individual pair probability. Close
back to the start by a fixed route of bounded cost and bounded
weight loss. All resulting label pairs remain different and
have fixed lengths. For fixed sufficiently large $b$, every
closed walk has gain at least $`J=j-b`$ and the resulting
fraction exceeds $`2^{-J}`$ for large $j$. This proves the
equivalence.

## Transfer without any upper rate on the exit

Apply the [separated median estimate](../logic-syntax-probes/stretch.md#separated-median-advances-in-a-positive-component)
at `4138697421cef8ecc47f9fc40b47a1170d1c0caf` in the epoch
of [walks.md](walks.md). For smaller gap in $`[R,2R)`$, with
$R$ dyadic, choose $`\alpha`$ and $`\epsilon\gt0`$ so that

```math
\alpha\ln 2\gt1,\qquad \alpha\beta\lt1-2\epsilon .
```

This is possible also for $`\beta=0`$. Take $`j=\lceil\alpha\ln R\rceil`$,
the horizon $`B=O(j)`$ in (1), and the same length
$`\lfloor R/4\rfloor`$ for searching for equal-extreme marks.
The actual path inside $F$ supplies the marks. The forbidden
set after a mark now consists of pairs enabling (1) from the
chosen endpoint, leaving $F$ if needed. No position can meet
another during either part for large $R$, so all requests in
the replacement really are false. All chosen leader bits are
fresh. Although the larger graph allows independent symbols,
this particular path is realizable on the old closed window
by the two prefix checks and the separated horizons.

The discards of low spans and of the last occurrences in
each block, the exceptional solo readings, and the matching
estimate of that proof carry over unchanged. Indeed the
no-hit estimate uses only the lower bound on the forbidden
fraction. Here it is at least $`c\exp(-\beta j)`$, which times
the matching size of order $`R^{1-\epsilon}/\log R`$ still
grows at least as a constant times $`R^\epsilon/\log R`$.
The median estimate before the hit count therefore has the
same summable error on dyadic scales.

A hit implies $`g+j\le D_0`$ where $g$ is the original span and
$`D_0`$ the epoch ceiling. The mark had zero signed gain. Counting
**all** words of the permitted spans, with $O(R)$ placements
per span, now costs at most

```math
O_A(R\,2^{D_0-j})=O_A(T R^{1-\alpha\ln 2})
```

for epoch scale $T$ with $`2^{D_0}=O_A(T)`$. This too is summable
on powers of two. This proves the claim.

A route from $F$ might wait a long time before trying the exit,
using that time to choose a particularly favorable pair of
prefixes. An upper bound on the success probability from $C$
would therefore give no automatic upper bound on success from
$F$. The strict inequality in (1) makes that upper bound
unnecessary. Equality at $`\ln 2`$ remains outside this extension.
