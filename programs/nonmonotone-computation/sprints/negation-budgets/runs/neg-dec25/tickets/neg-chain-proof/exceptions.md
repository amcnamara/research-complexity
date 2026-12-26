# A small description must admit many exceptional supports in a single context

This test allows arbitrary producer DAGs, arbitrary repetitions and any sound proof language covering the positive pivots. Keep the [same source, notation and incidence matrices](cut.md). Take a graph on $n$ vertices of maximum degree four without isolates and $`\sigma=\sigma_V\ge n/80`$, as provided by the two paths. Write $`\beta=17/16`$. On a port support $s$ count

* $`b(s)`$ vertices having both ports,
* $`g(s)`$ edges having both one-ports.

These count distinct vertices and edges, regardless of the number of proof occurrences. The default language requires $`g(s)=0`$. Soundness alone allows a single collision to excuse any number of edge violations at an occupied word.

**Theorem.** There are absolute positive constants $`c,d,\xi`$ with the following alternative for all large $n$.

* The sum $R$ of the minimum all-one rectangle cover sizes of the proof tables at the binary gates is at least $`2^{\xi n}`$.
* At **one physical gate** and **one fixed context** $a$ there are at least $`2^{\xi n}`$ distinct supports $s$ of accepted proofs $`a[p]`$ with **both** $`b(s)\ge cn`$ and $`g(s)\ge dn`$.

In the second outcome both the partial proof and the filled part of the context can individually be taken collision-free. Each comes from an accepting proof on a maximal independent orientation. Only the splice needs to have collisions. In particular the obstruction survives any subexponential allowance of exceptional supports per context, as well as arbitrary exceptions with few collisions or few edge violations. The [width-one control](escape.md) necessarily uses the second outcome.

## Set-up and constants

Use the [maximal independent set law](cut.md#one-rectangle-can-omit-many-vertices) $`\mu`$ obtained by extending a uniform independent set. For each such orientation $x$, select an enabled accepting proof and any occurrence balanced by the dominated vertices. Write $`(p_x,a_x)`$ for the partial proof and context. Assign the incidence to one rectangle of a minimum cover at the gate. The gate together with this rectangle is its class, with at most $R$ classes. These selections are fixed before sampling.

In any class, for each vertex at least one of the two sides always supplies a port. Otherwise a splice misses that vertex, contrary to soundness. Designate such a side the owner, breaking ties in favor of the partial proof. The owner is fixed per vertex and class. For ordered samples $`x,y`$ in one class write $`s_{xy}`$ for the support of $`a_y[p_x]`$. All such splices are accepted.

The following choices suffice. Use binary entropy $`H_2`$ and set

```math
l=8192,\qquad
\epsilon=2^{-16},\qquad \zeta=2^{-12},\qquad
c=\epsilon\zeta/2,\qquad d=1/(320l^2).
```

We use three exponentially small quantities,

```math
\begin{aligned}
\alpha&=2^{n(H_2(\epsilon)+\epsilon)}\beta^{-\sigma},\\[0pt]
\gamma&=(2^{n+1}\beta^{-l\sigma/4})^{1/l^2},\\[0pt]
\eta&=(2^{H_2(\zeta)}\beta^{-1/8})^{\epsilon n/2}.
\end{aligned}
```

For example $`\log_2\beta\gt 0.08`$ and $`H_2(u)\le u\log_2(\mathrm e/u)`$ give the claimed signs. The small exponents are for existence only.

## Few edge violations are unlikely in a directed splice

For two independent draws $`x,y`$ from $`\mu`$ let $`E(x,y)`$ mean that they have the same class and $`g(s_{xy})\lt dn`$. We show

```math
\Pr[E(x,y)]\le\gamma. \qquad (3)
```

Use $l$ independent left draws $`x_i`$ and $l$ independent right draws $`y_j`$. The probability that $`E(x_i,y_j)`$ holds on all $`l^2`$ pairs is at least $`\Pr[E]^{l^2}`$. Indeed, conditioning on the left draws gives the $l$-th power of the probability against a single right draw. Apply convexity. The mean inside that power is the average over $y$ of $`\Pr_x[E(x,y)]^l`$, to which convexity applies again.

On this event all draws are in one class. Let $U$ be the union of the one-ports in the left partial proofs and $W$ the union of the one-ports in the right contexts. Every vertex selected in some left orientation and some right orientation belongs to $`U\cup W`$ by its owner. Any edge from $U$ to $W$ occurs as a violated edge in some splice. Delete both endpoints of all such edges from both sets, leaving $`U',W'`$. This deletes fewer than $`2l^2dn\le\sigma/2`$ vertices.

There are no edges from $`U'`$ to $`W'`$. Moreover $`U'\setminus W'`$ misses the **original** $`N[W]`$, since each of its vertices survived and therefore had no neighbor in $W$ and was outside $W$. The symmetric assertion holds for $`W'\setminus U'`$. Each original closed neighborhood has size at least $`n/3`$ by balance and domination on each individual draw. Thus both differences have size at most $`2n/3`$. Place them on opposite sides of a balanced cut, filling the unassigned positions arbitrarily up to balance. This is possible since each side has capacity $`\lfloor 2n/3\rfloor`$ and the two capacities sum to at least $n$. The shared vertices are isolated inside the remaining union. Consequently every crossing edge meets the complement of $`U'\cup W'`$, which must have size at least $`\sigma`$.

Before deleting endpoints at least $`\sigma/2`$ vertices were already absent from $`U\cup W`$. Hence at least one of the two samples of size $l$ missed at least $`\sigma/4`$ vertices in its union of orientations. Each fixed set of that size is missed with probability at most $`\beta^{-l\sigma/4}`$ by independence and the avoidance estimate. Round the size up and union bound over at most $`2^n`$ sets and the two samples. Comparing with the lower bound on the grid probability proves (3).

## Few collisions on heavily repeated inputs

First, any prescribed zero-one pattern on $r$ vertices has probability at most $`\beta^{-r/8}`$ under $`\mu`$. If half the bits or more are zero this follows by avoidance. Otherwise there are at least $`r/2`$ prescribed ones. Their open neighborhood has size at least $`r/8`$, by no isolates and degree at most four. All those neighbors must be absent. An inconsistent prescription simply has probability zero.

Call an incidence light if the selected occurrence repeats at most $`\epsilon n`$ vertices between its two sides. By [the grouping argument for (2)](cut.md#any-sound-language-with-a-limited-number-of-repeated-labels) the total probability of light incidences is at most $`R\alpha`$. Indeed one class and one repetition pattern have probability at most $`\beta^{-\sigma}`$.

For each remaining incidence choose one of the two owners responsible for at least half its repeated vertices, with fixed tie breaking. This partitions the heavy incidences into at most $2R$ parts by class and chosen owner. Then for independent $`x,y`$,

```math
\Pr[x,y\text{ in the same heavy part},\ b(s_{xy})\lt cn]\le 2\eta. \qquad (4)
```

If the chosen owner is the partial proof, fix $y$. On $`r\ge\epsilon n/2`$ repeated positions in $y$ with this owner, $`a_y`$ supplies its port and $`p_x`$ must supply the port of $x$. Every difference yields a collision. So $x$ must match the fixed pattern on these positions up to at most $`\zeta r`$ changes. The probability is at most $`2^{rH_2(\zeta)}\beta^{-r/8}\le\eta`$. This estimate uses the unconditioned draw of $x$, counting only those outcomes where it belongs to the required part. When the owner is the context, fix $x$ instead and use the same reasoning for $y$. Adding proves (4).

## Counting supports in one column

Let $T$ be the maximum number of distinct supports as in the second outcome, over a fixed gate and context with the stated individual restrictions. For each fixed $y$ and any such support $s$ of $`a_y[p_x]`$, every one of its at least $cn$ double positions forces a bit of $x$. In fact $`a_y`$ supplies a single port there, and $`p_x`$ has to supply its opposite. The pattern estimate bounds the probability for each support by $`\beta^{-cn/8}`$. The union over possible supports and averaging over $y$ costs at most $`T\beta^{-cn/8}`$.

By Cauchy–Schwarz the probability two independent draws are in the same heavy part is at least the square of the heavy mass divided by $2R$. On these pairs either (3) or (4) applies, or both thresholds hold. Thus

```math
\frac{\max(0,1-R\alpha)^2}{2R}
\le \gamma+2\eta+T\beta^{-cn/8}. \qquad (5)
```

Choose $`\xi`$ positive and less than one third of each exponential decay rate on the right, including that of $`\beta^{-cn/8}`$, and of $`\alpha`$. If both $R$ and $T$ were below $`2^{\xi n}`$, the left side would eventually exceed the right side. This proves the theorem.

The draws here are a counting device for exact, deterministic descriptions. The conclusion neither charges one gate per support nor restricts general circuits computing the answer. In particular, the one-column exceptions can all be covered by one prime in the [linear control](escape.md).
