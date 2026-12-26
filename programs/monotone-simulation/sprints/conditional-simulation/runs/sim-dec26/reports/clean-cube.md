# A permanent restriction for an interval of densities

**Supervisor deduction for obstruction and native.** I combined [SYNTH's spare groups](https://github.com/amcnamara/research-complexity/blob/2b1d77a94d524ac9960345ea21653de0b6d5cb8d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions/projection.md#a-deterministic-supply-of-safe-positions) with [LIMIT's shallow guard conversion](https://github.com/amcnamara/research-complexity/blob/acc0885b623c54bd97973b96640b72b5337c5bef/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/pool.md). A fixed interval of densities lets us keep a linear fraction of the vertices as an **entire native input**, with just constants outside it. This separates removal of exceptional words from any subsequent random restriction.

## Transfer

Write $`N=\binom V2`$ for the labelled edge count and use native HALF-CLIQUE with threshold $`\lceil V/2\rceil`$. Fix an interval $`[a,b]\subseteq[1/3,2/3]`$ of positive length and $`\epsilon\gt 0`$. With binary entropy $`H_2`$, put

```math
I(p)=\tfrac34 H_2((4p-1)/3).
```

At every integer weight $w$ with $`w/N\in[a,b]`$ allow an arbitrary set of at most $`2^{N(I(w/N)-\epsilon)}`$ exceptional words. There exists an integer $C$ depending only on the interval and slack such that, for all large $u$ and $`V=Cu`$, **one restriction** maps every graph on $u$ labelled vertices into the promised weights, skips every exception and preserves the answer. Neither the restriction nor the exceptional sets may depend on a circuit draw.

Use exact nonuniform circuits with binary AND and OR, all unary NOTs charged, free constants, wires and fan-out. A circuit correct outside the exceptions on those layers gives a whole-cube circuit at the smaller length with no increase of size or NOT count. For a finite input-independent law with pointwise success at least $`(1+\gamma)/2`$ there, the same guarantee holds on the smaller cube. Substituting the constants in each draw preserves upper bounds on per-draw and mean size. The restriction by itself gives no amplification.

## Counting disjoint copies

Keep all $`m=\binom u2`$ edges on the data vertices. Add $`h=\lceil V/2\rceil-\lceil u/2\rceil`$ vertices forming a clique joined completely to the data. This costs $`F=\binom h2+hu`$ fixed ones. Split the $`s=V-h-u`$ spare vertices into $`t=\lfloor\sqrt V\rfloor`$ balanced independent groups of sizes $`s_j`$. Omit every edge from them to the same $t$ vertices of the added clique. For fixed large $C$ we have $`t\le\min(s,h)`$ eventually. Permit every other edge touching a spare. The number of choices of position is

```math
J=N-\binom{h+u}2-st-\sum_j\binom{s_j}2 .
```

If the data clique number is $r$, the core clique number is $`h+r`$. A clique meeting any spare uses at most $t$ spares, at most $`h-t`$ added vertices and at most $r$ data vertices. Thus every filling preserves the threshold in both directions.

Set $`p=(a+b)/2`$ and $`A=\lfloor pN-m/2\rfloor-F`$. Use exactly $A$ optional ones. Each filling occupies weights $`F+A`$ through $`F+A+m`$. Different fillings have disjoint images, since the optional positions are constants. A single exceptional word rules out at most **one** filling. It suffices that these weights lie in the interval and

```math
\binom JA \gt (m+1)\max_{F+A\le w\le F+A+m} 2^{N(I(w/N)-\epsilon)}. \qquad (1)
```

To see this, first let $u$ tend to infinity at fixed $C$, then let $C$ increase. The limiting ratios of $`m,F,J`$ to $N$ tend respectively to $`0,1/4,3/4`$, since the omitted spare positions cost $`O(V^{3/2})`$. Thus $`A/J`$ tends in these successive limits to $`(4p-1)/3`$ in the open unit interval. The binary log of the left side divided by $N$ tends to $`I(p)`$ by the binomial entropy estimate. All the densities on the right approach $p$ uniformly, and $`\log_2(m+1)/N`$ vanishes. By continuity choose **one fixed** large $C$ giving the required inclusion and strict slack in (1) for every sufficiently large $u$.

The first-order scale has a simple limitation. At weight $w$ every yes graph contains a specified clique for at least one choice of its vertices. With $`D=\binom{\lceil V/2\rceil}2`$ their total count is at most

```math
\binom V{\lceil V/2\rceil}\binom{N-D}{w-D}
\le 2^{N(I(w/N)+o(1))}
```

uniformly on the interval. Replacing the minus slack by plus slack allows dropping all yes words. The constant zero circuit then passes, and no answer-preserving image avoiding the holes exists. This does not determine the boundary at zero slack.

## Consequence for shallow guards

Suppose the laws above are supplied at every sufficiently large order with polynomial mean binary size, at most one NOT per draw and a polynomial-size monotone constant-depth guard for that NOT. Set $`u=v^2`$, $`M=\binom u2`$, $`n=\binom v2`$. The fixed restriction preserves these hypotheses, including guard depth. Under LIMIT's stated switching and score estimates, if $`N\gamma\to\infty`$ then $`M\gamma\to\infty`$ as $`M/N\to C^{-2}`$. Applying its equation (7) at order $u$ gives an exact positive circuit on any $d$ consecutive weights at order $v$ for

```math
1\le d\le n+1,\qquad d-1\le M\gamma/2048 .
```

The score argument costs $`O(L(S+1)+L^2)`$ with $`L=\lceil 2^{16}(n+1)/\gamma^2\rceil`$ and original mean size $S$. This is one polynomial in $n$. Logarithmic width survives when $`\gamma\ge c\log_2 N/N`$ for fixed $`c\gt 0`$. The standing ordinary polynomial size hypothesis supplies no such law. The deduction needs a fixed density interval and leaves sparse layers to SYNTH.

**Verification.** [Arithmetic replay](clean_cube.py) checks 173,887 clique size comparisons and 204 floating-point log counts at sampled lengths. The latter are diagnostics. The asymptotics and composition are hand arguments. This is a candidate, with no independent verdict on the shallow guard theorem or priority claim.
