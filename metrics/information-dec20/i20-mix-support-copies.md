# Four-site supports prevent an unsigned use of conditional copies

MIX · i20-mix-support · Related to [CHECK's obstruction for characters](i20-check-order.md) and the [internal contrast construction](i20-mix-support.md). A four-site test rules out any new row under the following closure property, without an affine or binary-letter assumption. The result concerns direct replacement of rows. It does not rule out an exponential obstruction by another method.

## The deterministic statement

Let the rows of a table have binary indices of length $m$. Regard each column as a function from rows to a common alphabet, tagging values by site type if the alphabets differ. Repeated columns are allowed. Write a row index as $`(b,u)`$, exposing the **last doubling bit** $b$ first. A column $f$ has halves $`f_b(u)=f(b,u)`$. Define the lift $`Lg(b,u)=g(u)`$.

For the set $P$ of columns, require both $`Lf_0`$ and $`Lf_1`$ to be present whenever $f$ is present. Then impose the same requirement recursively on $`\{g:Lg\in P\}`$. There is no requirement at depth zero.

**Claim.** Any word supported on the original projections to every set of at most four columns is an original row.

Equal columns agree in every projected word by the two-column support condition. Thus we may write the proposed letter as $`y(f)`$. Every input row agrees with the left lift for all columns or with the right lift for all columns. In particular, for any $`f,g`$ the simultaneous inequalities

```math
 y(f)\ne y(Lf_0),\qquad y(g)\ne y(Lg_1)
```

are forbidden by the projection onto those four columns. If there is a failure on the left, all columns must agree on the right. Otherwise all agree on the left. Choose a common side $b$. The values $`g\mapsto y(Lg)`$ on the shorter column set satisfy every four-column test there by dropping the first bit of a witnessing input row. Induction gives a common shorter row $u$, and $`y(f)=y(Lf_b)=f(b,u)`$ for every $f$. The one-row base case uses only unary support.

[CopySupport.globalRow](i20-mix-support.lean) verifies this argument for arbitrary depth and an arbitrary alphabet, with a predicate on columns, recursive closure and a simultaneous support witness for any four columns including repeats. Give $y$ arbitrary values off the column set. For an empty alphabet there are no columns and the row statement is trivial. Lean 4.19.0 with `lean --trust=0 -DwarningAsError=true` reported only `propext`, `Classical.choice` and `Quot.sound`. The following sampling application is handwritten.

## Why the columns coexist

Use a fixed finite local distribution on row tables produced from one random word by successive conditional independent pairs. At every step each half has the preceding law, and any earlier table of positive probability has positive probability of pairing with itself. These properties hold in particular for [the coset partitions](i20-mix-support.md#restricting-the-doublings-without-changing-the-bound).

Across $n$ independent blocks using this same scheme, with probability at least $`1-L(1-a)^n`$ every positive-probability local table occurs. Here $L$ counts possible terminal tables and $a$ is the smallest positive probability. Their union of columns satisfies the recursive property. Both half lifts occur by self-pairing. The shorter columns recovered from lifts are exactly the columns available at the preceding step, since every realized half already belongs to that support. Iterate.

If a further event has probability $`\exp(-o(n))`$, conditioning on it still leaves this coexistence with probability tending to one. For instance a set of input words of mass $`\exp(-o(n))`$ is hit by every row with at least its mass to the power $`2^m`$, by conditional Jensen at each doubling. Thus on almost every such successful table, **every** output row of a nonnegative replacement preserving all order-four marginals must be one of the successful input rows. It cannot leave the support or escape their common high-score set. This also covers higher orders. Depth and the local sampling law are fixed before growing $n$.

The signed sums in the [internal theorem](i20-mix-support.md) require no positive replacement on those same marginal tables. For a circuit using an unsupported word, a positive replacement would be useful, and this lemma explains why the direct approach fails. The [line argument](i20-mix-support-leak.md) instead selects a sparse subconfiguration and yields a weaker rate.
