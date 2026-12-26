# Distributed obstruction with unrestricted reuse

Write $`T(v)=\sqrt{\ln v/\ln\ln v}`$. In the [native placement model](force.md#model-and-range), allow arbitrary positive preprocessing with at most $a$ essential inputs per output, where $a$ can grow with $v$. There is no gate count restriction for the necessity argument. Take any fixed $`C_0\gt0`$. For each sufficiently large physical order $V$ there is a forbidden support of size at most $`C_0V^2/(\ln V)^2`$ such that a successful weight-doubling placement requires

```math
V=\Omega\!\left(v\max\{1,\min\{T(v),v/a\}\}\right). \qquad (6)
```

This holds simultaneously for all sufficiently large old orders $v$, all arities and placements on that support, with correctness on **one old central weight** sufficient. In particular every $`a=o(v)`$ rules out guaranteed linear enlargement. For $`a=O(v/T(v))`$ the worst-case order is exactly $`\Theta(vT(v))`$, including every fixed arity. The same sharp order holds for $`a\le v/2048`$ if correctness includes a block of $`w\ge2a`$ old weights starting at a central weight.

The lower example is about supports, with no assertion about small circuits having those supports. The upper order follows even with two raw copies by the [prior placement](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#matching-upper-bound). Its use for circuits still requires the additional signed source. Bounds for weight laws limited to a promise are given below.

## The pattern obstruction with variable multiplicity

Assume [condition (5)](force.md#two-consequences) for $`m=\lfloor v/3\rfloor`$ old test vertices. For each test pair $e$ there is a list of at most $g$ eligible links. For every subset $S$ of these vertices there is one physical pattern $`W_S`$ such that an entire listed link for $e$ lies inside it **if and only if** $`e\subseteq S`$. We may assume $`v\le V`$, as guaranteed by [raw necessity](force.md#two-consequences) in this application.

Use the [earlier distributed family](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#a-support-obstructing-every-small-enlargement). Each physical pair is independently forbidden with probability $`\rho=c_1(\log_2 V)^{-2}`$, where $`0\lt c_1\le1`$ and $`2c_1(\ln2)^2\lt C_0`$. With probability tending to one the pattern condition forces

```math
gV/v\gt\frac1{4096}\sqrt{\frac{\ln V}{\ln(1/\rho)}}. \qquad (7)
```

We give the changes needed to [the bounded multiplicity proof](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#from-site-sets-to-missing-adjacencies). The key issue is that a single eligible link could now list many old pairs.

Take $S$ uniform. Each pair has a designated listed link active with probability at least $`1/(4g)`$, since the pair is present with probability $`1/4`$. **At most** $`B=\binom{\lfloor\log_2(4g)\rfloor}{2}`$ **pairs can designate any one link**. When it is active all their old endpoints belong to $S$, an event of probability $`2^{-j}`$ for $j$ distinct endpoints. In particular $`B=3`$ for doubled weight.

For any physical vertex set $Z$, let $`H(Z)`$ collect the old endpoints of all pairs whose designated links are contained in $Z$. Each pattern $`P=W_S\cap Z`$ forces $`H(P)\subseteq S`$, so its probability is at most $`2^{-|H(P)|}`$. By summing over patterns and using convexity,

```math
\frac{|H(Z)|}{4g}\le\mathbb E|H(P)|
\le \log_2\mathbb E\,2^{|H(P)|}\le |Z|.
```

The first inequality uses the activation probability for any one designated link per endpoint in $`H(Z)`$.

For an old test vertex $i$, let $`G_i`$ be the simple graph of the designated links of its incident pairs. Put $`r=\lceil64gV/m\rceil`$. Take $Z$ to be the union of two independent physical vertex samples with independent inclusion probability $`1/r`$ each. The sum over $i$ of probabilities of inducing a $`G_i`$ edge is $`\mathbb E|H(Z)|\le 8gV/r\le m/8`$. Keep at least $`m/2`$ labels whose separate probabilities are at most $`1/4`$.

For each retained $i$, the set of sites of degree at least $r$ in $`G_i`$ has size below $r$. Otherwise the first sample hits such a site and the second hits a neighbor of the first such hit with probability at least $`(1-\mathrm e^{-1})^2\gt1/4`$. A matching of size $`r^2`$ is impossible since the first sample would capture an edge with probability at least $`1-\mathrm e^{-1}`$. A maximal matching outside the high-degree set therefore covers fewer than $`2r^3`$ outside edges by its endpoints, accounting for all links that miss the set.

The sets have at most $`mr\le65gV`$ memberships in total. Remove all sites of load exceeding $`L=\lceil V^{1/4}\rceil`$, leaving sets $`B_i`$. All but at most

```math
B(2mr^3+65gV^2/L)+65gVL \qquad (8)
```

pairs of retained labels have an eligible link between their sets. The first two charges count links missing a high-degree set and links incident to removed sites, each with at most $B$ designations. A remaining link meeting both sets at a common endpoint requires intersecting sets. Summing binomial coefficients of remaining loads taken two at a time gives the last bound.

### Uniformity of the support choice

If (7) fails, $`m\ge v/4`$ eventually and

```math
g\le gV/v=O(\sqrt{\ln V}),\qquad
r\le257gV/v\le \tfrac14\sqrt{\ln V/\ln(1/\rho)} .
```

Thus (8) is $`O(V^{7/4}(\ln V)^2)`$. There are $`Q=\Omega(V^2/\ln V)`$ pairs among retained labels. For a fixed list of proposed sets, each pair lacks an eligible joining link with probability at least $`\rho^{r^2}\ge V^{-1/16}`$, including the case of overlapping sets. A test uses at most $`r^2`$ physical edges and a physical edge occurs in at most $`L^2`$ tests. Greedily separate tests sharing an edge into different classes. This uses at most $`J=1+r^2L^2=O(V^{1/2}\ln V)`$ classes with independent tests within each.

At least half the tests lie in classes of size at least $`Q/(2J)`$. In such a class the count $X$ of missing adjacencies has mean $`\mu=\Omega(V^{23/16}/(\ln V)^2)`$. Markov's inequality for $`\exp(-X)`$ and independence give $`\Pr[X\le\mu/2]\le\exp(-(1/2-\mathrm e^{-1})\mu)`$. The lists now use at most $`65gV`$ memberships. Including $`v,g`$ and the retained labels there are at most $`\exp(O(V(\ln V)^{3/2}))`$ descriptions, still few enough for a union bound over lists and large classes. With probability tending to one every list misses at least $`QV^{-1/16}/4=\Omega(V^{31/16}/\ln V)`$ adjacencies, exceeding (8).

The forbidden maximum degree is at most $`\lceil4V\rho\rceil`$ except with probability bounded by $`V(\mathrm e/4)^{\lceil4V\rho\rceil}`$, by union bounding the choices of that many forbidden neighbors. This gives the required forbidden count. Fix a realization satisfying both conclusions for every large $V$. No choice of wiring, gate sharing or clique witnesses needs to be made before the support is fixed. Compare [Fountoulakis, Kühn and Osthus v1, Section 2](https://arxiv.org/pdf/0705.0325v1#page=4) ([journal](https://doi.org/10.1002/rsa.20215)) for the disjoint branch-set setting. Here we allow overlaps, many exceptions and a growing number of links per label.

### Applying the bound to doubled weight

With (1) we have $`g=2`$ and $`V\ge v`$ since there are $`2n`$ nonconstant outputs. If $`a\gt v/2048`$, this last inequality alone implies (6). Otherwise (2) holds for any block of width $`w\ge2a`$. On a narrower block either (2) holds or

```math
v^2/256\lt a(h+2a)\le 2aV.
```

In the latter case $`V=\Omega(v^2/a)`$. Whenever (2) holds, (5) gives (7), so $`V=\Omega(vT(v))`$ by eventual monotonicity of $`\ln V/\ln(1/\rho)`$. This proves (6).

## If the weight law itself is promised

A single layer of **native correctness** already suffices for (6) under global doubling. We now weaken the weight assumption as a separate test. Let $P$ count nonconstant physical links, still with a fixed increasing map on the entire cube.

**Padding simultaneous changes.** If some one-bit increase in coordinate $e$ changes $d$ specified outputs, the same happens with those outputs whenever the other essential bits of those links are held fixed. There are at most $`d(a-1)`$ such bits. In particular we can realize this at an increase from weight $u$ to $`u+1`$ if

```math
d(a-1)\le\min(u,n-1-u).
```

Fill outside the fixed coordinates and $e$ to reach $u$. Other outputs cannot decrease.

**Two adjacent weights.** If the weight identities hold only at $`b,b+1`$ for central $b$, try $`d=3`$ at $`u=b`$. For $`a\le v/2048`$ padding is available. Three changes would contradict the gain of two. Thus $`g=2`$ is valid globally and [the same forcing argument](force.md#model-and-range) applies. To see (6) in this range, if (2) fails then $`V\ge h\gt v^2/(256a)-2a\ge v^2/(512a)`$. If it holds, raw necessity gives $`V\ge v`$ and (7) applies. Neither the exact count of all nonconstant links nor a global offset is needed for this lower bound.

**One weight only.** Suppose just that $`|F(x)|`$ is constant for $`|x|=b`$. For each $`(b-1)`$-set $y$ all $`n-b+1`$ single additions gain the same number $`d_y`$ of outputs. A position can change in at most $a$ of these additions, since each such addition is an essential input. Hence

```math
(n-b+1)d_y\le aP,\qquad
g=\max\{1,\lfloor aP/(n-b+1)\rfloor\}. \qquad (9)
```

Whenever $`(g+1)(a-1)\le\min(b-1,n-b)`$, padding rules out $`g+1`$ changes anywhere. The global slope-two conclusion would be false in general. For example, $`r\ge3`$ raw copies have weight $`2b+(r-2)b`$ on that layer and have $r$ changes on every step.

Two consequences separate different offset conventions.

1. Suppose the offset on this layer is precisely the number of positions fixed high. Thus exactly $`2b`$ nonconstant links are high on each word there. For fixed $a$, a nonconstant link is high with probability at least $`4^{-a}`$ on the uniform layer at large orders. It suffices that all of its essential bits occur, with successive conditional probabilities at least $`1/4`$. Therefore $`P\le2b\,4^a`$, yielding bounded $g$ in (9). In the only range to exclude, $`V\le vT(v)`$, padding and (2) hold eventually. Consequently the sharp order $`\Theta(vT(v))`$ persists for every fixed arity.
2. With an arbitrary offset and only one weight, use $`P\le N`$. For $`1\le a\le T(v)`$ the same distributed supports still force

```math
V=\Omega\!\left(v\,(T(v)/a)^{1/3}\right). \qquad (10)
```

Indeed, assume $`V\le vT(v)`$ since larger orders already suffice for (10). Put $`u=\max(1,V/v)`$. Then $`g=O(au^2)`$ by (9), and $`ga=O(T(v)^4)`$ is only polylogarithmic. Padding and (2) both apply, so $`V\ge v`$ by raw necessity. Now (7) gives $`au^3=\Omega(T(v))`$. For fixed $a$ this excludes linear enlargement even under the weaker reading. We do not have a matching upper order for this arbitrary-offset variant.

These arguments are mathematical lower bounds on a prescribed conversion class. At a single weight a numerical offset says nothing about the **span** on any wider interval. The selector consequence requires control of the whole designated block.
