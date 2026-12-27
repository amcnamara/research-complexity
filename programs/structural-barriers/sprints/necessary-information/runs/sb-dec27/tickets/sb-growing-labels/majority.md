# A common majority decoder removes the length bands

In the [exact model](patterns.md), uniformly in positive integers $R,b$ at every fixed $`0\lt\delta\lt1`$,

```math
W(R,b,\lfloor\delta R\rfloor)
=O_\delta\big(b^2+\log_2\log_2(R+2)\big). \qquad (1)
```

In particular the requested quadratic upper bound holds up through $`R=2^{2^{b^2}}`$. The proof spends the first message on reaching one of many supplier classes. At the class the observer can select a list of labels depending on the class and the actual observer input. All the lists use exactly the same majority decoder, so there is no need to give the reader a class index or to pay for the lists of other classes.

## Two prices

Use the [sampling proof](sampling.md) with the following changes. Write $`p=\lfloor\delta R\rfloor`$ and take $R$ sufficiently large depending only on $`\delta`$ that $`p\ge\delta R/2`$ and its leaf rounding bound holds. As there, for all smaller $R$ the direct public hitting list costs $`bR=O_\delta(b)`$.

For a nonempty supplier set $F$ and the current question set $C$ use triangular length $`m=r(F,C)`$ and the suppliers $`M_F(E)`$ missing every question in $`E\subseteq C`$. Call a distribution on $F$ admissible at price $`\eta`$ if

```math
\mu(M_F(E))\le 2^{-\eta r(F,E)}\qquad(E\subseteq C).
```

Start with all questions. As long as some $F$ with $`m\gt p/64`$ has an admissible distribution at price $`p/(16R)`$, record it and delete all its incident questions from $C$. This is the only global removal. In particular the test here uses $`m\gt p/64`$ even when $`p/(8b)`$ would be larger. Lists concatenate as before, so there are at most $`64R/p=O_\delta(1)`$ records. Each has price at least $`\delta/32`$. Use [the vote and repair rule](gates.md) for each record at cost $`O_\delta(b^2+\log_2\log_2(R+2))`$ bits each. Its proof uses only admissibility and the price lower bound.

Freeze the remaining questions $C$. Starting with $F=X$, generate **one** random leaf as follows.

* At $`m\gt p/64`$ use price $`p/(16R)`$. Admissibility fails by the global stopping rule.
* At $`m\le p/64`$ use price two. Stop if $F$ is empty or has an admissible distribution at this price. In particular every nonempty set of length zero can stop.
* Whenever admissibility fails, use the [finite minimax step](sampling.md#the-residue-fits-on-the-first-link) at the current price. Draw a set $E$ of positive rank, keep $`M_F(E)`$, and charge $`\eta r(F,E)`$. For each present supplier the expectation of its survival indicator times $`2^{\eta r(F,E)}`$ exceeds one.

Each step loses at least the charged rank by concatenation. The total charge is at most

```math
\frac{p}{16R}R+2\frac p{64}=\frac{3p}{32}\le p/4.
```

Consequently each supplier has probability at least $`2^{-p/4}`$ of reaching the leaf, by the same conditional expectation argument. The final leaves are still intersections of complements of supports. The ranges consisting of all leaves containing a given supplier still have VC dimension at most $R$. In a shattered collection each leaf excludes one supplier present in all the others, and a question used to exclude it isolates that supplier among the witnesses. Thus the leaf rounding proof applies unchanged. Fix a public covering list, whose index length is at most $`p/2+O(\log(R+1))\le p`$. Send the first index containing the supplier. No further subdivision is needed.

## One list, whichever leaf was named

Every named leaf $F$ has a public admissible distribution at price two on the residue. Apply the [small-record argument](sampling.md#small-records-need-only-labels) within that leaf. For clarity, retain the labels of $`x\mapsto\beta(x,y)`$ of mass at least $`1/(4K)`$, $`K=2^b`$. Normalize on them. For every incident question the labels witnessed there have normalized mass at least $`2/3`$, since at most $`1/4`$ of the original mass misses the question and at least $`3/4`$ was retained.

The sets of witnessed retained labels have VC dimension at most $`1+(b+2)/2`$. In a triangular list the fiber of the first label misses all later questions, so their length on $F$ is at most $`(b+2)/2`$ by admissibility. The list after the first position lifts to suppliers, and shattering would give such a list. A fixed number $`t=O(b)`$ of labels, the same length bound for every leaf, therefore suffices to give a strict majority of witnesses on every incident question by [sampling to error one twelfth](sampling.md#a-sampling-fact).

The observer sends just this one list for the residue, selected deterministically from the named leaf and $y$. If the actual question is in the residue and legal, it is incident to that leaf. Every witness gives the true answer under $`D_2`$. The reader uses majority on the transmitted labels, with any fixed tie rule. On a removed question it uses the corresponding global field instead. The question alone determines this choice. The label list costs $`bt=O(b^2)`$ bits and all fields have fixed maximum lengths. This proves (1).

## Exact scope of the remaining loss

The only length-dependent term in (1) comes from specifying a member of the family of hash functions for the large records. If a public family must separate **every** pair of $M$ blocks into $a\ge2$ outputs, the column of values of a block across the family must be distinct from every other block's column. With $n$ functions this requires $`a^n\ge M`$. At fixed $a$ the index for an arbitrary member then costs at least $`\log_2\log_a M`$ bits. This is a limitation of requiring the family to handle arbitrary pairs. It is no lower bound on reports for a fixed task, even for its actual exceptional sets. The [single exponential protocol](upper.md) avoids such indices entirely with a larger dependence on $b$.
