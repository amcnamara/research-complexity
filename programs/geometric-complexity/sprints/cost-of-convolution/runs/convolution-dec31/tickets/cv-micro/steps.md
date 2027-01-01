# A large loss at one facet transition

**Extension of [the contact charge](ranks.md) for [faces](../../../../../../OBLIGATIONS.md).** Allow a mixture of rows from the two lifts, chosen afresh at each transition of a flag. Given polynomial total cost, there are $`2^{\Omega(n/\log^2 n)}`$ distinct facets of the positive joining face where every supporting certificate needs $`\Omega(n/\log^3 n)`$ independent row directions on hidden motion **on each side**. Moreover, on every saturated positive flag to almost every selected contact there is a single step at which **both** hidden dimension losses exceed the combined visible dimension drop by a factor $`\Omega(n/\log^3 n)`$. The quantifiers are given below. These conclusions are compatible with the current unrestricted counting scale.

## Observed columns

Use the real pair, the prescribed edge $e$, joining price $`w_0`$, finite list $T$, point $`c\in e`$ and simultaneous choices of preimages in [the rank argument](ranks.md#fixed-data-and-varying-tests). All signed prices, all ties and both lift costs are retained. In particular $`T\subseteq Q^{w_0}`$. Set $`R_0=R^{w_0}`$. For a nonempty face $X$ of $`R_0`$ write $`X=C_X+Q_X`$ for its summand faces. These are well defined by taking the addition preimage in $`C_n\times Q`$ and projecting. Inclusion of faces preserves both inclusions. We use only faces above a tested terminal face $`X_*=R^w`$ in the interval $`[X_*,R_0]`$. Throughout this interval $`e\subseteq C_X`$ and

```math
     T_X=\{q\in T:c+q\in X\}=T\cap Q_X\supseteq T_{X_*}\ne\varnothing .
```

All such faces are exposed arbitrarily near $`w_0`$ on the closed edge wall. Add a small positive multiple of a price exposing the face inside $`R_0`$. The resulting target face contains $e$ by the inclusion property.

For each $`q\in T`$ pair its two chosen preimages in a single column. Over $`T_X`$ let $`L_X`$ be the span of differences of paired columns. Both visible projections on this span are the same map $P$, since the fixed translation by $c$ disappears. Put

```math
          d_X=\dim\mathrm{aff}(T_X),\qquad H_X=L_X\cap\ker P.
```

Projecting $`H_X`$ to either set of lift coordinates gives **all** the corresponding hidden differences of that chosen list. Indeed, lift the coefficients of any linear combination of single-side differences to the paired differences, whose visible projection is the same.

For $`Y\subseteq X`$ say a set of physical inequality indices **selects** $`T_Y`$ from $`T_X`$ if exactly the columns in $`T_Y`$ make all these rows tight, among those in $`T_X`$. Use indices from either lift in any combination, including an empty set. Let

```math
       s(X,Y)=\min_J\mathrm{rank}(M_J|_{H_X}),
```

where the minimum is over selecting sets and $`M_J`$ takes the indicated slack differences. Every support of positive multipliers for a certificate exposing $Y$ in the positive body selects the trace. So does any such support for $`Q_Y`$ in the negative body. The same holds for relative certificates on the parent preimages allowing their affine hull equations for free. Thus the family is nonempty. Its minimum depends only on the two lists at this step and their rows. No coefficient restrictions or preferred choices of certificates enter this definition.

### Two consequences of selection

1. There is a selecting set with at most $`d_X-d_Y+s(X,Y)`$ indices. Take a minimizing set. Its kernel on $`L_X`$ contains $`L_Y`$, whose visible image has dimension $`d_Y`$. The [two-map rank identity](ranks.md#rank-on-each-certificate) gives the claimed bound on its row rank on $`L_X`$. A common zero on a column of $`T_Y`$ allows us to retain just an independent set of rows on that span. Equivalently, apply the coordinate compression lemma below to the image of the slack differences.
2. For either lift write $`F_X,F_Y`$ for the original full preimages of the corresponding faces and $`P_0`$ for its projection's linear part. Then

```math
    s(X,Y)\le
    \dim(\mathrm{dir} F_X\cap\ker P_0)-
    \dim(\mathrm{dir} F_Y\cap\ker P_0).                            \qquad (10)
```

Indeed take a single-side certificate, which is allowed even in the mixed minimum. Its rows annihilate $`\mathrm{dir}F_Y`$ by nonnegativity and equality everywhere on that preimage. The observed hidden directions on its side are contained in $`\mathrm{dir} F_X\cap\ker P_0`$. This proves (10), including unbounded fibers and lineality. Duplicate rows cannot increase a selecting rank. Adding independent unused directions cannot lower the required charge by changing the representatives, since the argument holds for every fixed choice.

## A single paid step on every flag

Fix $`a+b\le n^p`$ for a constant $`p\gt2`$. Use $`\ell=2`$ in [the trace version of (7)](ranks.md#traces-of-large-affine-dimension), with $`g=O_p(\log n)`$ satisfying $`(3/2)^g\gt2b+1`$. Take one terminal price per distinct trace in that family, $N$ of them, with

```math
 \log_2 N=\Omega(n^2),\qquad
 K=O_p(n\log^2 n),\qquad d_{X_*}\ge D-K .
```

Use the $N$ in (7), discarding excess traces if needed. The terminal positive and negative faces also have dimension at least $`D-K`$ by inclusion of the trace up to translation. The price choices may depend on the bodies, and the retained prices may depend on $T$. The column choices must be fixed across tests.

Take **any** saturated flag $`R_0=X_0\supsetneq\cdots\supsetneq X_l=X_*`$ in the positive face lattice. Its length is at most $K$, with positive visible drop one at each step. Put $`s_i=s(X_{i-1},X_i)`$. Select the trace at each step with the reduced rows from consequence 1. The unordered union of these index sets determines $`T_{X_*}`$ on the original list $T$. Indeed a surviving column must pass every row, and any column passing the union survives successively from the root. No encoding of the flag, ordering or side choices is required beyond using the disjoint union of the two row lists. Its size is at most

```math
            d_{X_0}-d_{X_*}+\sum_i s_i\ \le\ K+\sum_i s_i .
```

Thus at most $`B(a+b,K+u)`$ terminal traces admit **any** flag with $`\sum_i s_i\le u`$, where $`B(m,r)=\sum_{j=0}^r\binom mj`$. Take $`u=\lfloor\alpha n^2/\log_2 n\rfloor`$ for sufficiently small fixed $`\alpha\gt0`$ depending on $p$. The log of the bound is at most $`(K+u)\log_2(a+b+1)`$ and is less than half of $`\log_2 N`$ for all large $n$ by choosing $`\alpha`$ small enough.

For every remaining terminal trace, on **every** such flag the following positive weights sum to at most $`3K`$ by telescoping.

```math
          b_i=1+\dim Q_{X_{i-1}}-\dim Q_{X_i}+d_{X_{i-1}}-d_{X_i}.
```

Consequently for some step of that flag

```math
             s_i\ \ge\ \frac{u}{3K}\, b_i
                  =\Omega_p(n/\log^3 n)\, b_i .                    \qquad (11)
```

This applies simultaneously to both original lifts by (10), on all but a $`2^{-\Omega(n^2)}`$ fraction of the selected terminals. For bounded lifts the drop of the negative shift in [the source test (1)](contact.md#the-source-test-before-taking-an-image) on this step, **after subtracting its visible dimension drop**, is already at least (11). The statement concerns a change in the source before pushforward. The surviving target stalk still has degree zero. With arbitrary fibers we use (10) alone.

## Many facets directly below the joining face

There is also a direct first-step consequence, without the ratio to the negative visible drop. Consider relative facets $Y$ of $`R_0`$ containing at least one of the selected terminal faces. Call a trace $`T_Y`$ expensive if $`s(R_0,Y)\gt r`$, for a threshold $r$. This depends only on the trace for the fixed paired columns. Let $F$ count the distinct expensive traces.

Every terminal face is an intersection of at most $K$ such facets. Choose independent tight facet normals inside the affine hull of $`R_0`$. Consistency at a point of the terminal face implies all tight equalities and hence recovers the face. Its trace is the intersection of the facet traces. Encode the expensive ones just by their indices among the $F$ traces.

For the remaining facets take selecting rows with rank at most $r$ on $`H_{R_0}`$ per facet. Their combined rank there is at most $`Kr`$. Their common zeros on $T$ include the whole terminal trace. So on $`L_{R_0}`$ their rank is at most $`K+Kr`$ by the two-map identity. Reducing these rows **together** accounts for visible dimension only once. Retain their original indices. Intersecting their zero set with the encoded expensive traces determines the terminal trace. Therefore

```math
                      N\le B(a+b,K+Kr)\, B(F,K).                   \qquad (12)
```

With $`r=\lfloor u/K\rfloor`$ the first factor is at most $`\sqrt N`$ as above. Since $`B(F,K)\le(F+1)^K`$,

```math
         F\ge N^{1/(2K)}-1=2^{\Omega_p(n/\log^2 n)},\qquad
         r=\Omega_p(n/\log^3 n).
```

This counts distinct traces, so it also counts distinct positive joining facets and distinct negative faces. Each such joining facet is the intersection with an actual facet of $R$. Indeed at least one facet defining the smaller face is not tight on all of $`R_0`$, and any proper face containing a relative facet is that facet. An ambient facet selected this way contains the terminal face, so its price retains $e$ and selects the same trace **on this list**. Its normal need not be near $`w_0`$. Adding a small multiple of it to $`w_0`$ recovers the joining facet nearby. The single-step certificate bound holds for both prices on these columns. Nothing here requires the negative face to be a facet.

## A tradeoff without a polynomial budget assumption

For all sufficiently large $n$, take **any** pair and lifts in the model. Fix the same open-wall list and representatives at any chosen edge. Suppose that on every relative facet $Y$ of $`R_0`$ whose target summand contains $e$ and whose trace is nonempty, $`s(R_0,Y)\le r`$. This permits different sides or mixtures of rows on different facets. For example, it suffices that on each facet at least one side loses at most $r$ hidden dimensions by (10). Put $`L=\log_2(1+a+b)`$. Then, with an absolute constant,

```math
        (1+r)L^3=\Omega(n),\qquad
        1+a+b\ge 2^{\Omega((n/(1+r))^{1/3})}.                    \qquad (13)
```

Indeed $`b\ge D`$ since $R$ is full dimensional and its lift projection kills the common kernel of the rows inside the direction space of the lift. Otherwise a feasible line would have unbounded image. Full dimension follows from the target words of weight at most two. Choose $g$ minimal with $`(3/2)^g\gt 2b+1`$, so $`k=O(L^2)`$. In [the two-position layout](shallow.md#actual-facets) the selector count and number $h$ of payload blocks are both of order $n$, independent of the lift budgets. If $`k\gt h/2`$ then already $`L=\Omega(\sqrt n)`$. Otherwise the finite trace proof gives $`\log_2 N=\Omega(n^2)`$ and $`K=O(n\log n+nk)=O(nL^2)`$. That proof needs only the displayed inequality for $g$ and $`k\le h`$. The polynomial bound there was for the final rate substitution. Now $`F=0`$ in (12), hence $`\log_2 N\le K(1+r)L`$, proving (13).

A constant bound on the mixed charge therefore forces at least $`2^{\Omega(n^{1/3})}`$ total inequalities. Even a bound $`r=o(n/\log^3 n)`$ excludes every polynomial. The charge hypothesis is additional. We have no such bound for arbitrary redesign. The counting argument requires large charges in any hypothetical polynomial pair.

## Checks, comparison and remaining question

[Steps.lean](Steps.lean) checks selection of at most the image dimension many zero coordinates, restriction to columns using a common zero, reconstruction by the union along a finite flag and the telescoping size estimate. [Micro.lean](Micro.lean) checks the rank identity and counting given injective labels. All nine declarations passed under Lean 4.19.0 with only `propext`, `Classical.choice` and `Quot.sound`. The geometric application, bounds on the traces and rate substitutions are author proofs awaiting independent review.

```sh
T=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Steps.lean")
```

The [earlier scalar rank audit](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-wall/ranks.md) considers abstract budgets across intervals of the sum face lattice. It points out the issue of using common physical rows. Here all flags use actual paired columns, and even a mixed choice of selecting rows is charged on observed hidden directions. The result is a necessary condition. The [polar example](ranks.md#a-control-with-the-same-order-of-charge) has $`m!`$ distinct terminal traces with $`K=3`$ in dimension $`d=m+2`$ and $`O(d\log d)`$ total rows. In that example the same union proof, taking $`u=\lfloor\delta d\log d\rfloor`$ and using the binomial estimate for small fixed $`\delta`$, forces a step with charge $`\Omega(d\log d)`$. Formula (12) forces $`2^{\Omega(d\log d)}`$ expensive facet traces too. Thus even these single-step necessities can occur at the counting scale. An unrestricted advance would require additional constraints on simultaneous use of these rows specific to the correlation target.
