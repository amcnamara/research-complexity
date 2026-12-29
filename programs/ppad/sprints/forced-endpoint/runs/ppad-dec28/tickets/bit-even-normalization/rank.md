# Even totals and lists of local failures

## A more general lower bound

Use the [chain and notation (1)](windows.md). Let $`K=\lceil\log_2 n\rceil`$. Work on all first-link raw bits, including the activity targets, with every independent raw bit free. Let the affine readings $L$ have joint binary rank $r$. At each reachable reading $y$ allow $K$ functions

```math
F_{y,s}(x)=\sum_j c_{y,s,j} C_{y,s,j}(x),\qquad
\sum_j |c_{y,s,j}|\le A_0,\qquad 1\le s\le K .
\qquad (5)
```

The coefficients are real. Each $C$ is a conjunction on at most $w$ ordinary bits, including a complete failure of one first-link switch or comparison. Allow either literal polarity and repeated use of the same failure. The functions can be chosen separately at each $y$. The condition is

```math
\forall x\quad \exists s\quad F_{L(x),s}(x)=1 .
\qquad (6)
```

**Theorem.** For fixed positive $w$ and polynomial $`A_0`$, (6) requires

```math
r=\Omega\!\left(\frac{S}{K\log_2 K}\right)
=\Omega\!\left(\frac{n}{\log_2\log_2 n}\right).
\qquad (7)
```

This prices **one joint range**. In an identity with one fixed register its actual output supplies the $s$ in (6). For the lower bound we can even forget how it was computed. The proof uses the earlier signed activity estimate explicitly stated below.

## Why this covers the requested choices

Fix any partition of first-link switches and comparison pairs, keeping the two comparisons of each pair together. Let $`D_i`$ be the integer sum of all input counts minus output counts in cell $i$, taking comparison targets as outputs. On each full lifted assignment require

```math
i=B(L,z),\qquad D_i\ne0,\qquad f(L,z) D_i=1 ,
\qquad (8)
```

with $z$ a single deterministic register of at most $K$ settings. There is **no oddness condition**. Restrict each first-link variable and target to its private lift $`(0,x_e)`$, and fix other original bits to zero. This preserves the free raw cube and can only decrease affine rank. For each attainable $`(y,s)`$, set $`F_{y,s}=f(y,s)D_{B(y,s)}`$. Else set it to zero. Every attainable scalar is a reciprocal of a nonzero integer, so its absolute value is at most one.

On this cube each switch change is the sum over at most 16 complete bad raw patterns of the change on the pattern times its indicator. The absolute change is at most two. Each comparison has at most four patterns of magnitude at most one. Thus $`w=4`$ and $`A_0=32S+4M`$ suffice in (5). This is a bound per frozen function, with **no mass hypothesis** on any printed representation of (8). A forced change of two with scalar $`1/2`$ is included at full strength.

More generally, any one substituted list of polynomial absolute mass with first-link failure sources and bounded ordinary width gives (5) after freezing the readings and register and making this restriction. Extra ordinary literals outside the link become constants. Affine and register literals do not count toward $w$. They have already been frozen. This implication allows unrelated source weights. We give [one printed witness with all costs](witness.md) separately.

## Keep just the readings needed to preserve a product

At $`L=y`$ form the real polynomial on the Boolean cube

```math
P_y=\prod_{s=1}^K(1-F_{y,s}),\qquad \deg P_y\le t=wK .
\qquad (9)
```

It vanishes throughout the fiber by (6). Let $U$ span the linear parts of the readings on this cube. Write

```math
V=\mathop{\mathrm{span}}\nolimits\{u\in U:|u|\le2t\},
\qquad J=\bigcup_{v\in V}\mathop{\mathrm{supp}}\nolimits(v),
\qquad |J|\le2tr .
\qquad (10)
```

Here $`|u|`$ is Hamming weight. Take a basis from the indicated generators to get the support bound. Let $R$ be the vector of parity readings for this basis.

**Every fiber of $R$ has a product (9) vanishing on the entire fiber.** Choose any original reading $y$ attained within it, and use the corresponding fixed product. The uniform averages of $`P_y^2`$ on the small fiber $`L=y`$ and on the containing fiber of $R$ coincide. Indeed $`P_y^2`$ has Walsh degree at most $`2t`$ since $`x_j=(1-(-1)^{x_j})/2`$. The sign indexed by $u$ averages to zero on a fiber unless $u$ is in its row space, by translation. On frequencies of weight at most $`2t`$, membership in $U$ and $V$ is identical and the signs in these spaces agree at the shared point. The first average is zero, so the square vanishes everywhere on the larger fiber.

We perform this step before folding or identifying any wires. The selected formula can change from one large fiber to another. It is enough to contradict one of them.

## Bound the dimension seen at one window

Use a power of two $`N\ge2^{24}`$ with $`n\ge B`$. In the notation of (1) define

```math
D=\left\lfloor\frac{N}{64\cdot4097}\right\rfloor,\qquad
q=\lfloor D/8\rfloor,\qquad \eta=2^{-90D}.
\qquad (11)
```

We show that (6) is impossible when

```math
t\le q/2,\qquad 4(1+A_0)^K 2^{q/4}\eta\lt1,\qquad
(2t+a)r\le abq/4 .
\qquad (12)
```

For each slab separately use the [exterior columns](windows.md#placement-and-property). Denote the linear maps from its $b$ words to the reading vector $R$ contributed by the exterior sites by $`M_j`$. Put $`E_j=\mathop{\mathrm{im}}\nolimits M_j`$. For window $i$ define

```math
E_{-i}=\sum_{j\ne i} E_j,\qquad
d_i=\dim E_i-\dim(E_i\cap E_{-i}),\qquad
\sum_{i=1}^{b} d_i\le r .
\qquad (13)
```

Indeed each $`d_i`$ is at most the dimension gained when adding $`E_i`$ after just the earlier spaces. These gains telescope to the dimension of their sum. The **same** maps are used for every possible active choice, which is why this bound applies.

Let $`m_i`$ count the interior sites of window $i$ in $J$. Over all $a$ slabs together, the sum of $`m_i+d_i`$ is at most $`2tr+ar`$, by disjointness and (13). Under (12) there is a slab and an active choice $i$ with

```math
m_i+d_i\le q/4 .
\qquad (14)
```

Set its word to the second logical activities $v$. Choose the inactive words as **linear functions of the same** $v$. To do so split $`E_i`$ as $`(E_i\cap E_{-i})\oplus Z`$ with $`\dim Z=d_i`$. The projection of $`M_i v`$ onto the intersection can be supplied by $`\sum_{j\ne i} M_j t_j`$. Lift the projection linearly by choosing a preimage for each basis vector. The two copies cancel in characteristic two, leaving only the $Z$ component. Inactive interior values stay constant and all inactive switches stay correct for every $v$.

Consequently, after substitution the reading vector ranges in an affine space of dimension at most $`m_i+d_i`$. The exterior variation lies in $Z$ and the interior variation uses at most $`m_i`$ sites. Each character of the reading vector pulls back to a constant sign times at most $`m_i`$ logical wire signs and an arbitrary activity parity. The latter may have large weight. Bounding dimension alone would not bound that weight.

## One signed fiber and the comparison error

Use [the signed activity lemma (7)](../bit-even-violations/activities.md) and [its moment premises (2)](../bit-even-violations/linear.md#one-law-for-linear-size-observations) at `b769f6445c7f50a804bccb5646451211723359c2`. At parameter $N$ this gives a normalized real signed law $`\lambda`$ on logical raw assignments with all switches correct on its support. A product of signs and literals observing at most $q$ sites per logical link, including target literals at their incoming link, can be multiplied by **any** activity parity. When the literals fix a comparison mismatch, the absolute expectation is at most $`4\eta`$. We use just the first two links, marginalizing the others. Both copies of logical link two in the window read the same sample.

By (14) the readings $R$ on these assignments have at most $`2^{q/4}`$ possible values. Since the signed masses of their fibers sum to one, some fiber has indicator $I$ with $`\lambda(I)\ge2^{-q/4}`$. No positivity of the law is needed. For this fiber take the fixed product (9) justified after (10). It gives $`\lambda(I P_y)=0`$ exactly.

Consider a nonempty product $C$ of at most $K$ of the ordinary conjunctions from (5). Then

```math
|\lambda(I C)|\le4\eta .
\qquad (15)
```

To prove this expand $I$ as the average of all characters of the vector $R$ multiplied by the corresponding signs at its specified value. This identity holds even for redundant bits. A physical failure on the signed support has to be a bottom turn from [equation (2)](windows.md#active-window). The two prescribed outputs give ordinary logical literals fixing a mismatched actual and intended bit, with any constant positions simplified. These literals stay in the product. The remaining physical literals are constants, logical literals, or affine tests of activities. Expand each activity test that is not needed for the mismatch as half of one plus or minus a sign. This costs at most one in total absolute coefficients per test. The product uses at most $t$ ordinary sites, and a character of $R$ costs at most $`m_i`$ more wire sites. Repeated literals collapse, conflicting ones give zero and signs on fixed bits are constants. Thus there are at most $`t+m_i\le q`$ observations even counting the two links together, plus arbitrary activity parity. The stated signed estimate proves (15).

Expand (9) now. Every nonconstant choice uses at least one ordinary failure. The sum of absolute coefficients of these choices is at most $`(1+A_0)^K-1`$, with repetitions allowed. By (15),

```math
2^{-q/4}\le \lambda(I)
=\lambda\big(I(1-P_y)\big)
\le4\eta\big((1+A_0)^K-1\big),
\qquad (16)
```

contradicting (12). All register settings have been tested on one fiber of the same assignment space. No term received an independent setting.

## Scale

Take $N$ the least power of two at least $`K^3`$. For sufficiently large $n$ this meets the size conditions. We have $`q=\Theta(N)`$, $`t=O(K)`$ and $`K\log_2(1+A_0)=O(K^2)`$, so the first two conditions in (12) hold. The last must fail. Since $`h=\Theta(\log_2 K)`$, $`a=\Theta(m/h)`$, $`b=\Theta(n/N)`$ and $`m=K+3`$, we obtain

```math
r\gt \frac{abq}{4(2t+a)}
=\Omega\!\left(\frac{nm}{K\log_2 K}\right).
```

This proves (7). The size of the coefficient budget in (5) matters here through its logarithm. The whole-change model automatically supplies the necessary budget. The signed estimate is used only to disprove an exact pointwise identity, with no relaxation of the required equality.
