# A quadratic regime beyond the supplier header bound

Let $N$ be the number of distinct **nonempty** supports $`\{x:P(x,z)\}`$ in the [assigned model](patterns.md), and put $`u=\lceil\log_2(N+1)\rceil`$. Repeated copies of a support may carry unrelated predicates and observer promises. For any fixed $`0\lt\delta\lt1`$, at $`p=\lfloor\delta R\rfloor`$ there is a private report of length

```math
q=O_\delta\big(bu\log_2(2u)\big). \qquad (1)
```

Consequently $`u\log_2(2u)\le b`$ suffices for the requested quadratic bound, even for arbitrary observer promises and $`p\gt b\sqrt R`$. For example it covers polynomially many different supports in $b$ with $R$ of order $`b^3`$. More generally (1) gives the same conclusion with the corresponding constant if $`u\log_2(2u)=O(b)`$. The bound depends on a property of the task, so this does not bound the supremum at unrestricted $N$ by a quadratic.

The key point is to construct a distribution over **entire supplier classes** and round it just once. The number of first messages is bounded using the number of possible incidence patterns. No leaf index is repeated by the observer.

## Publicly remove sets of questions

Work with one column per distinct support, retaining the original questions for the decoder. Put $`r(F,C)`$ equal to triangular length on suppliers $F$ and the current set $C$ of columns, as in [the length argument](upper.md#1-length-and-cost-of-supplier-sets). Empty original supports can be ignored. For $`\delta R\lt16u`$, using the at most $R$ public hitting representatives for all columns costs less than $`16bu/\delta`$ bits with no supplier message. Otherwise $`p\ge8u`$. Put

```math
T=p/(4u),\qquad H=\lceil\log_2(R/T)\rceil,\qquad
L_j=R/2^j,\qquad \eta_j=p/(4HL_j).
```

For $`T\lt m\le R`$ use the unique band $`0\le j\lt H`$ with $`L_j/2\lt m\le L_j`$. At a nonempty supplier set $F$ of length $`m=r(F,C)\gt T`$, let $`C_F`$ be the columns in $C$ incident to at least one of these suppliers.

Start at all columns. Whenever some such $F$ admits a probability distribution on its suppliers under which **each** column of $`C_F`$ is missed with probability at most $`2^{-\eta_j}`$, record and delete $`C_F`$. Fix $`\lceil u/\eta_j\rceil`$ public representatives from $F$ hitting them all. They exist since the probability any column is missed by that many independent draws is at most $`N2^{-u}\lt1`$. Each question in the record is assigned to its first hit. On each representative $w$, the observer can send $`\beta(w,y)`$. For any legal triple whose question was assigned to $w$, the triple with supplier replaced by $w$ is legal too and the answer is the same.

The successive removal lengths $`m_i`$ sum to at most $R$ by concatenation. All later columns miss all suppliers of each earlier selected set. Thus there are at most $`R/T`$ records. Since $`L_{j(i)}\lt 2m_i`$ the total number of representatives is at most

```math
\sum_i(1+4HuL_{j(i)}/p)\le (4+8H)uR/p. \qquad (2)
```

Publicly fix the record choices before any inputs. The construction so far uses no supplier bits.

## One random class on the residue

Freeze the remaining columns $C$. For every nonempty $`F\subseteq X`$ with $`m=r(F,C)\gt T`$ there is now a probability distribution on $`C_F`$ such that **every** supplier in $F$ misses the drawn column with probability greater than $`2^{-\eta_j}`$. This is finite minimax for the zero-one matrix of misses. The minimum over supplier distributions of the largest column miss rate is attained and strictly exceeds the threshold by the stopping rule. Equivalently the maximum over column distributions of the smallest row miss rate does too.

Start with $F=X$. While the length exceeds $T$, draw one column by the corresponding distribution and replace $F$ by the suppliers in it missing that column. An empty outcome may be kept as an empty leaf. Each step drops the length by at least one since the chosen column was incident, so at most $`L_j`$ steps occur within band $j$. Every path has total charge

```math
\sum_{\text{steps}}\eta_j\le\sum_{j=0}^{H-1}L_j\eta_j=p/4.
```

Fix a supplier $x$. Conditional on its continued presence, its next-step survival probability at the current node is at least $`2^{-\eta_j}`$. To see why the path bound suffices even for varying charges, multiply the indicator of survival by two to the power of the accumulated charge. Its conditional expectation cannot decrease. Pad after stopping with zero charges up to $R$ steps. The starting value is one and the final value is bounded above by $`2^{p/4}`$ times the survival indicator. Thus any fixed supplier survives with probability at least $`2^{-p/4}`$.

## Rounding, refinement and actual messages

Suppliers with the same incidence pattern survive together. Take $`2^{\lceil p/4\rceil+u}`$ independent final classes. The probability that any supplier is uncovered is at most

```math
2^N\exp(-2^u)\lt1
```

by the at most $`2^N`$ patterns on the remaining columns. Fix a covering list of these classes. The supplier names its first containing class. Empty classes cause no problem.

Within that class the length is at most $T$. There are at most $`(N+1)^{\lfloor T\rfloor}`$ incidence patterns on the remaining columns. Indeed, the union of supports missed by a supplier is a union of at most $`\lfloor T\rfloor`$ of them by choosing fresh points and reversing the list. The missed supports are exactly those contained in this union. All supports in this argument are restricted to the named class. Padded indices from zero through $N$ describe its pattern in at most $`u\lfloor T\rfloor`$ bits. The complete first message fits since

```math
\lceil p/4\rceil+u+u\lfloor T\rfloor
\le p/2+1+u\le p.
```

The observer chooses a canonical supplier with that pattern in the class, hence admitting every remaining question the actual supplier admits. Send its one label along with the labels for (2). Which field to use depends only on the question, via the public recording order. Every field has $b$ bits. All randomness has been eliminated, and $`R/p\le2/\delta`$ gives (1).

This uses the [earlier band and removal technique](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/peeling.md) with a different test and a different terminal message. Here the supplier can name a residual incidence pattern. The logarithm in (1) comes from summing charges over bands. A bound uniform in all $N$ would also require replacing the public hitting lists or a different decoder.
