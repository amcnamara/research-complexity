# How many correctly accepted images does an advantage require?

**Density · candidate hand proof.** The useful quantity is the difference of the two conditional acceptance rates. A sparse image forces these rates close, even if all the errors lie in a few fibers. The argument gives an obstruction to one form of transfer. It gives no ordinary circuit lower bound.

## One query

For an integer $`w\ge1`$ put $`m=2^w`$, $`Q=m^2`$ and $`N=2wm`$. Draw the ordered list $X$ uniformly from the $N$-bit cube, with independent words of $2w$ bits. Write $D$ for distinctness and put

```math
p_k=\prod_{i=0}^{k-1}(1-i/Q),\qquad p=\Pr[D]=p_m.
```

Fix the independent random seed $R$ first. It includes all encoder and decoder coins and may be shared for free. For each seed, let $`F_R`$ have finitely many bits, each computed by a separate affine parity decision tree of worst-case depth at most $`r\ge1`$. Queries on a path may depend on previous answers in that tree. This includes arbitrary functions of $r$ fixed affine tests per bit. The decoder sees only the output and seed. No bound is imposed on total parity count, their supports, sharing or decoder size. Write $A$ for acceptance and let

```math
\begin{aligned}
a&=\Pr[A\mid D]=1-\alpha,\qquad b=\Pr[A\mid D^c]=\beta,\\[0pt]
u&=p a+(1-p)b,\qquad K_R=\bigl|F_R(D\cap A_R)\bigr|.
\end{aligned}
```

Here $`\alpha`$ is false rejection and $`\beta`$ is false acceptance, each averaged over lists of its own class and the seed. For $`a\gt b`$, define $`z=(1-2^{-r-1})^{-1}`$. Then

```math
\boxed{\quad \mathbb E_R K_R\ \ge\ p a\, z^{\,m(1-p)(a-b)/u} .\quad} \qquad (1)
```

The seed can have any finite law. The same proof uses expectations for arbitrary mixtures of these discrete procedures. There is no requirement that one seed meets both error budgets. For deterministic procedures drop the expectations.

**Why change the exact proof?** The [opening test](../../../../../../BASELINE.md) at revision `e6cdacf44cc920e48bc3516375ea41f61ba6613d` uses translations preserving the output to certify exact invariance of $D$, then counts pairs staying inside $D$. Errors can break invariance or remove *all* the pairs needed by a chosen bit. We instead upper-bound distinctness on each affine cell and charge the codimension needed to isolate a fiber.

## A partition for one prescribed output

Fix $R$ and a target output $y$. There is a partition of its whole preimage into nonempty affine cells $C$ of codimension $`j_C`$ satisfying

```math
\sum_C 2^{-j_C} z^{j_C}\le 1 . \qquad (2)
```

Start with the full cube. Within a current cell, keep it if the output is identically $y$, discard it if $y$ never occurs, and otherwise choose a bit and a point disagreeing with $y$. The point's path in that bit's tree cuts out a subcell of relative codimension $`1\le d\le r`$ on which disagreement is certain. On the current cell use an independent basis of the path equations with the prescribed answers. Discard the subcell satisfying them all. Split the rest by the **first** equation violated. For each $`1\le i\le d`$ there is one child of relative codimension $i$ and relative mass $`2^{-i}`$. Independent equations on the current cell give these masses even when the original path was adaptive. Continue on each child. Dimension strictly decreases.

Set $`v=z/2\lt1`$. The total child weight divided by the parent weight is at most one, since

```math
\sum_{i=1}^d v^i\le1
\quad\Longleftrightarrow\quad
2v-1\le v^{d+1},
\qquad
2v-1=v\,2^{-r}\le v^{d+1}.
```

This proves (2). It implies an exponential tail in codimension for the mass of a fiber, allowing exceptional cells of arbitrarily small mass.

## Distinctness inside any cell

On a codimension $j$ affine cell, solve for $j$ pivot bits. At least $`\max(m-j,0)`$ whole words are free of pivots and mutually uniform under the conditional law. Thus

```math
\Pr[D\mid C]\le p_{\max(m-j,0)}\le p(1+j/m). \qquad (3)
```

Indeed the increase from dropping one word at count $k$ is $`p_{k-1}-p_k=p_{k-1}(k-1)/Q`$. It is largest at $`k=m`$, because the difference between successive increases at $k$ and $`k-1`$ is $`p_{k-2}(1-(k-1)(k-2)/Q)/Q\ge0`$ for $`2\le k\le m`$. The largest increase is $`p(m-1)/(Q-m+1)\le p/m`$. This is a one-sided estimate. Cells with forced collisions satisfy it too.

## Sum only the relevant fibers

For each seed take the whole fibers of the $`K_R`$ correctly accepted images. They are disjoint and all their members are accepted. Their union $S$ in the joint experiment satisfies $`D\cap S=D\cap A`$ and $`p a\le s=\Pr[S]\le u`$. On $S$, let $J$ be the cell codimension from (2). By (3),

```math
p a\le p s\bigl(1+\mathbb E[J\mid S]/m\bigr),
\qquad
\mathbb E[J\mid S]\ge m(a/s-1)\ge m(1-p)(a-b)/u.
```

Summing (2) and applying convexity gives

```math
\mathbb E_R K_R
\ge s\,\mathbb E[z^J\mid S]
\ge s\,z^{m(a/s-1)}.
```

This proves (1). No uniform error bound within a cell or within a fiber was used. In particular, for zero false acceptance (1) gives $`p a\,z^{m(1-p)/p}`$ even for very small $a$. Alternatively every surviving cell must then have at most one untouched word, giving $`p a\,z^{m-1}`$ by the first inequality of (3).

## Controls

* With independent probability $h$ always accept, otherwise always reject, and always output a constant. Then $`a=b=h`$ and $`\mathbb E K_R=h`$. Always accepting has total error $`1-p\to1-e^{-1/2}\lt1/2`$, yet no conditional advantage.
* For $`1\le t\le 2w`$, let $g$ indicate that the first two words agree in their first $t$ bits. Output $g$ and every $`g X_i`$ for input bits $`X_i`$, using at most $`r=t+1`$ affine tests per bit. Accept exactly when $`g=0`$. The entire rejected region reveals the input, so the full map has trivial translation stabilizer. When $`t\lt 2w`$ even some distinct lists are in that region. Nevertheless $`K=1`$. Uniformity of a distinct ordered pair gives $`u=1-2^{-t}`$, $`a=u/(1-1/Q)`$, $`b=(u-pa)/(1-p)`$ and $`a-b=a/(Q(1-p))`$. A strictly positive but vanishing advantage alone cannot force a growing image.
* At $`r=2w`$, one bit per pair can test exact word equality by the $2w$ bitwise differences. Accepting just the all-zero output has $`a=1`$, $`b=0`$, $`K=1`$. This control uses an arbitrary decoder.

## Exact decision destination

For $`M=2^n`$ output bits, the sparse set consists of truth tables admitting a De Morgan circuit of at most $`n^2`$ gates under the [program convention](../../../../../../STATE.md). In a topological listing, each operation uses a constant-size type and at most two references among $`O(n+n^2+1)`$ possible inputs, constants and earlier gates. Allowing an output selector, lengths and negations only enlarges this count. Thus $`\log_2 K_R\le O((n^2+1)\log(n+2))`$ whenever $`K_R\gt0`$ and acceptance requires this exact yes table. This counts the witness circuit, independently of the size of the circuit deciding membership.

If $`M\le N^{O(1)}`$, then $`n=O(w)`$. For $`1-\alpha-\beta`$ bounded below by a positive constant, (1) forces $`\log_2\mathbb E K_R=\Omega(m/2^r)`$ when $`m/2^r\to\infty`$, since $`p\to e^{-1/2}`$ and $`\ln z\ge 2^{-r-1}`$. This excludes such a transfer whenever

```math
\frac{2^{w-r}}{w^2\log(w+2)}\longrightarrow\infty,
```

including $`r\le w/2`$. Input-dependent preprocessing beyond the stated observations can evade the proof. The result concerns the image of an encoding, leaves the [ordinary size premise](../../../../../../OBLIGATIONS.md) open, and makes no priority claim.
