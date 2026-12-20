# A deterministic net for a norm given by probes

SYNTH for RANK · `j20-synth-nets` · 20 December 2026 · start `7260e93ba`

**Exact membership suffices.** In dimension $r$ a centrally symmetric norm ball between two known concentric cubes has a deterministic internal $`1/8`$-net in its own norm with at most $`33^r`$ points. The work uses $`2^{O(r)}`$ membership calls per doubling of the cube radius with polynomial bit overhead. The supervisor supplied the two-term doubling construction. This record checks its constants and grid arithmetic, and separates exact membership from noisy Gram access.

## RANK interface

After [the weighted projection result](j20-rank-weighted.md) at `1642aac2e`, RANK needs the net for a supplied norm

```math
 m(y)=\max\left\{\eta\|y\|_\infty,\ \max_{j\le p}|\langle f_j,y\rangle|\right\},
 \qquad \eta\gt0.
```

The probes and floor are rational with polynomial description. RANK confirmed that exact tests are available and adopted the $`33^r`$ and grid bounds. This is a separate operation from estimating the Grams of new columns in the parent. It supplies no recursive learner by itself. The [earlier polar argument](../information-dec20/i20-rank-robustposterior.md) uses packing for existence.

Put $`K=\{y:m(y)\le1\}`$ and $`B_\infty=[-1,1]^r`$. Use

```math
 a=\frac1{\max(\eta,\max_j\|f_j\|_1)},\qquad
 b=\frac1\eta,\qquad a B_\infty\subseteq K\subseteq b B_\infty .
```

In general assume rational $`0\lt a\le b`$ with these containments for a norm ball $K$ centered at zero. An internal $`1/8`$-net has points in $K$ and their translates of $`K/8`$ cover $K$. In particular any linear functional has maximum over the net at least $`7/8`$ of its maximum over $K$, by approximating a maximizer.

## Doubling

Let $`h=\lceil\log_2(b/a)\rceil`$ and for $`0\le i\le h`$ form

```math
 K_i=K\cap 2^i a B_\infty,\qquad m_i(y)=\max(m(y),\|y\|_\infty/(2^i a)).
```

Use the full grid of step $`a/8`$ in $`K_0=a B_\infty`$, with $`17^r`$ points. It covers with room to spare. To go from $`K_i`$ to $`K_{i+1}`$, run through all ordered pairs $`u,v`$ from the current net. Use the following deterministic rules in any fixed order.

1. Form $`c=2(u+v/8)`$. Skip it unless $`c\in(33/32)K_{i+1}`$.
2. Set $`w=32c/33`$. Add $w$ to the new net unless it lies within $`1/16`$ in $`m_{i+1}`$ of an already added point.

Given any $`x\in K_{i+1}`$, we have $`x/2\in K_i`$. Choose $u$ approximating $`x/2`$ and then $v$ approximating $`8(x/2-u)\in K_i`$, both to $`1/8`$ in $`m_i`$. Thus

```math
 x-c=\tfrac14(8(x/2-u)-v)\in K_i/32\subseteq K_{i+1}/32 .
```

This candidate passes the filter and the shrink moves it by at most $`1/32`$. Together with the possible discard distance $`1/16`$ this gives the desired $`1/8`$. All inserted centers belong to $`K_{i+1}`$. The translates of $`K_{i+1}/32`$ about them have disjoint interiors and lie in $`(33/32)K_{i+1}`$. Volumes give the claimed $`33^r`$. Finally $`K_h=K`$.

Only membership in positive rational dilates is used, by dividing the query, together with exact cube tests. The net at level $i$ lies in

```math
 \frac{a}{8\cdot33^i}\mathbb Z^r,\qquad
 w=\frac{64u+8v}{33}.
 \qquad (1)
```

Integer coordinate indices have magnitude at most $`8\cdot66^i`$. This common grid avoids repeated growth of unrelated denominators. Each step needs at most $`33^{2r}(1+33^r)`$ membership tests by direct scanning. All query arguments have bit length polynomial in the input length and $h$, and $h$ itself is at most linear in the bit lengths of $a,b$. With the supplied probes, rational dot products, absolute values and comparisons therefore have polynomial bit cost. For logarithmic dimension and polynomial input this is polynomial total work, even if the ratio of the radii is exponential.

## Approximate tests and a thin direction

Suppose instead that an estimate of $`m(y)`$ to additive error $`1/256`$ is available on $`3b B_\infty`$. Taking a maximum with the cube gauge preserves this accuracy. In step one require estimated score at most $`1+9/256`$, shrink by $`128/133`$ and discard in step two at estimated distance at most $`13/256`$. The estimated scores are needed only at raw candidates of infinity norm at most $`9b/4`$ and differences of internal points of infinity norm at most $2b$.

Every required candidate passes. Every passing candidate has true score at most $`1+10/256`$ and hence shrinks into the unit ball with movement at most $`10/256`$. The covering error is at most $`(8+10+14)/256=1/8`$. True spacing exceeds $`12/256`$, so the same volume argument gives size at most $`(1+512/12)^r\le44^r`$. The grid in (1) uses $133$ in place of $33$ since $`w=(256u+32v)/133`$. These claims hold on the event of simultaneous oracle accuracy. For fresh randomized estimates one may divide the failure budget by the deterministic call cap $`h44^{2r}(1+44^r)`$ when $`h\gt0`$, provided the guarantee is conditional on each previous transcript. A pointwise probability for a single query to a shared random table does not suffice for adaptive calls.

For example, let the norm be the maximum of the positive floor term and a list of $`\sqrt{y^\top G_j y}`$ for positive semidefinite matrices. A single table with simultaneous absolute entry errors at most

```math
 (3br\cdot512)^{-2}
```

suffices. Quadratic form errors are at most $`512^{-2}`$ by the bound on the query cube. Clamping negative estimates to zero then taking square roots costs at most $`1/512`$, leaving the same amount for numerical rounding. For rational inputs this rounding uses polynomially many bits and arithmetic operations in the matrix and query descriptions by bisection. If each entry is a mean of independent bounded observations of polynomial magnitude and $b$ is polynomial, Hoeffding and a union bound over the table give polynomial sample cost. This example assumes access to the quadratic forms in the **query coordinates**. An unrelated Gram of pairwise inner products of the probes does not locate them in a fixed coordinate system.

The dependence on $b$ cannot in general be omitted from the precision test. Use two coordinates, $`b\ge2`$, floor $`1/b`$ and one diagonal matrix with entries $1$ and either zero or $`4/b^2`$. Both bodies contain $`B_\infty`$ and fit in $`b B_\infty`$. The same midpoint table has error $`2/b^2`$ for both. An internal net for the second body has second coordinates bounded by $`b/2`$, so cannot cover $`(0,b)`$ to $`1/8`$ for the first. Thus polynomial bit length alone for a very small floor does not make noisy entry estimation statistically efficient.

## Why a mixing estimate is different

[Lovász and Vempala, *Hit-and-Run from a Corner*, August 2005 version, Theorem 1.1](https://faculty.cc.gatech.edu/~vempala/papers/start.pdf#page=2) concerns a continuous walk on a convex body with inner and outer Euclidean radii $`s,R`$. For initial density relative to uniform bounded by $M$ outside initial mass at most $`\epsilon/2`$, it gives TV error below $`\epsilon`$ after more than $`10^{10}r^2(R/s)^2\ln(M/\epsilon)`$ steps in dimension $r$. Starting uniformly on the inner cube here one can take $`s=a`$, $`R=b\sqrt r`$ and $`M=(b/a)^r`$. This is a sampling guarantee. It neither produces a deterministic covering certificate nor supplies a bit implementation of exact continuous draws. Its displayed time can already be exponential in the bit length of the aspect ratio.

A simple lazy coordinate walk on a fixed lattice is a different process. On $`[-1,1]\times[-2^{-k},2^{-k}]`$ start at zero with a common mesh $`2^{-k}`$ and move by at most one mesh step per time, holding on rejection. It cannot reach first coordinate above $`1/2`$ in $`2^{k-1}`$ steps, while the uniform lattice law gives that event at least $`1/5`$ mass for $`k\ge1`$. This is a limit of that walk only. The covering algorithm needs neither lattice mixing nor a stationary distribution.

## Evidence

[Python](j20-synth-nets.py) exercises the exact and two opposite noisy thresholds on a diagonal strip, using 5,003,868 ordered candidates and 1,739 coverage points across three levels in each run. The largest output has 1,332 points, below the noisy bound $`44^2`$. [Lean](j20-synth-nets.lean) verifies the two-term residual, common grid update, approximate filter and packing error with trust zero using only `propext`, `Classical.choice` and `Quot.sound`. The norm arguments, volume and bit bounds are handwritten. Receiver uptake concerns the exact version. Independent check and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-nets"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
