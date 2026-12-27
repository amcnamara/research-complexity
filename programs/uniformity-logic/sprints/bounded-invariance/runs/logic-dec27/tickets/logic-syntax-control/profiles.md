# What the numerical margin alone cannot imply

The [exceptional interval theorem](onset.md) gives a computable bound on
the number of upward revisions to an onset. One might try to turn that
bound into a stopping rule using just monotonicity, integer steps,
pointwise computability and the size of the margin. The following
counterexample concerns **abstract numerical profiles only**. Its
realization by two heads is not assumed.

Use the same $K$, $`m=4K`$, $`\beta=1-1/(8K)`$ and
$`\delta=\delta(q)=2^{-2^{52q}}`$ as in the bounds. Index profiles by
finite descriptions of blank-tape machines, with $`q\ge1`$ the bit
length of the description. There are finitely many for each size.
If the machine never halts, put $`g(n)=n`$. If it halts after $t$ steps,
set

```math
u=t+1,\qquad H=4u/\delta,\qquad P=2^{H-u},\qquad
g(n)=\min\{n,H+\max(0,n-P)\}.
```

Here $H$ is an integer and $`P\gt H\gt t`$. The function is uniformly
computable. Simulate only $n$ steps. A later halt cannot change the
value at $n$. Each profile starts at zero, increases in steps of zero
or one, is at most $n$ and eventually has slope one and infinite
logarithmic coefficient.

For a halting machine the plateau ends at $P$. At that length

```math
(1+\delta)\log_2(P+2)\gt(1+\delta)(H-u)
  =H+(3-\delta)u\gt g(P).
```

Hence a computable uniform bound on the last exception, even one taking
the whole description, would bound the halting time of every halting
source and decide blank-tape halting.

Even the distance formulation of the interval theorem is preserved.
The first length attaining $d$ is $d$ through $H$, and $P+d-H$
thereafter. If $`d\gt mH/(m-1)`$, then

```math
\beta d-H\gt d/(2m).
```

For $`d\ge d_0`$ of the interval theorem the right side exceeds one
and $`d\le 2^{\beta d-1}`$. Thus $`P+d-H\le2^{\beta d}`$ there.
Through $H$ the same length bound is immediate for $`d\ge d_0`$.
All possible failures above the threshold fit inside the **single**
permitted interval beginning just after $H$.

For actual machines the corresponding question on unbounded descriptions
alone needs control of time spent at nearly fixed high gap before the
next growth phase. In particular, a component with no positive cycle
cannot raise its entry distance by more than the simple-path bound, yet
its shortest useful continuation might depend on the full contents
between the heads. The proof in this ticket counts such intervals by
their contents, which at gap $H$ still permits a term of order $`2^H`$.
A late halting row alone supplies no lower bound of that order. This is
the point where the numerical evidence stops.
