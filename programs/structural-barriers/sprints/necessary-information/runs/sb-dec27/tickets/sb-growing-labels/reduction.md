# A sparse version equivalent to the remaining question

The reduction to [repair after the vote](gates.md) can be made in **both** directions at the level of uniform bounds for all fixed fractions. This locates the remaining dependence on $R$ in a restricted incidence problem. It retains arbitrary redesign on both links.

## A graph with short lists of questions

Fix constants $`0\lt\lambda,\eta,\gamma\lt1`$. Use a finite incidence $P$ on $`X\times Z`$ of triangular length at most $R$. Require the following extra structure.

* A nonempty $`F\subseteq X`$ meets every support $`S_z=\{x\in X:P(x,z)\}`$ and $`r(F,Z)\ge\gamma R`$.
* Some distribution $`\mu`$ on $F$ satisfies $`\mu(M_F(E))\le2^{-\eta r(F,E)}`$ for all $`E\subseteq Z`$, where $`M_F(E)`$ is the set of suppliers in $F$ missing all of $E$.

Given $b$ label bits and an arbitrary first map $A$ on **all** of $X$, take vertices

```math
(a,h,E),\qquad a\in A(X),\quad h:X\to[2^b],\quad E\subseteq Z,\quad r(F,E)\le b.
```

Join two when some $`z\in E\cap E'`$ satisfies

```math
a,a'\in A(S_z),\qquad h(S_z)\cap h'(S_z)=\varnothing. \qquad (1)
```

Call the graph $`G_b(P,F,A)`$. The restriction on $E$ is a length bound. There may be arbitrarily many questions in $E$. Each $E$ touches at most $b$ of the public first-hit blocks obtained from $F$, by taking one of its questions per touched block in order.

The following two statements are equivalent.

1. For every fixed $`0\lt\delta\lt1`$, the assigned $`W(R,b,\lfloor\delta R\rfloor)`$ is $`O_\delta(b^2)`$ uniformly in positive integers $R,b$.
2. For every fixed $`\lambda,\eta,\gamma`$ as above, under the two extra conditions one has

```math
\min_{A:X\to\{0,1\}^{\lfloor\lambda R\rfloor}}
\left\lceil\log_2\chi(G_b(P,F,A))\right\rceil
=O_{\lambda,\eta,\gamma}(b^2)
```

uniformly in the incidence and in $R,b$.

In particular one can ask only about tasks with at most $b$ touched blocks for each observer input, retaining the length bound and the stated conditions. It would also suffice to prove the estimate for the larger collection having the block count bound alone. The change of fixed fraction in the reverse implication is explicit below.

## From the original problem to the restricted one

The graph is realized by the [universal construction](universal.md) with observer input $`(h,E)`$. At a copy $`(z,t)`$, with $t$ any Boolean predicate on the labels, require $`z\in E`$ and $t$ constant on $`h(S_z)`$. The answer is the constant and the separate label is $`h(x)`$. Singletons are eligible choices of $E$, and constant predicates are available. Thus the product promise is nonempty. Repetition leaves length unchanged. An edge forces distinct reports by using the predicate indicating the first of the two disjoint images. Conversely any coloring gives a common reader because equal colors cannot require opposite answers at the same copy. This holds for every fixed $A$. Apply statement 1 at fraction $`\lambda`$.

## From sparse graphs to one chain

Fix $`\delta`$ and an arbitrary task for statement 1. Use the [two-price construction](majority.md) at the smaller first budget $`p_0=\lfloor\delta R/2\rfloor`$. Assume $R$ large enough depending only on $`\delta`$ for the rounding guarantee and $`p_0\ge\delta R/4`$. Otherwise use the public $R$-representative list for $bR$ bits.

The residue already has a supplier map of length at most $`p_0`$ and a common majority report of length $`O(b^2)`$. Set

```math
L=\lceil256/\delta\rceil,\qquad
\lambda=\delta/(4L),\qquad
\eta=\delta/64,\qquad
\gamma=\delta/256.
```

There are at most $L$ large records. On the questions of each record keep the original supplier set $X$ and the whole incidence restricted only in the question coordinate. The selected $F$ meets all the recorded questions. Its length there is unchanged by omitting the questions it missed, so exceeds $`p_0/64\ge\gamma R`$. The recorded price $`p_0/(16R)`$ is at least $`\eta`$, giving the required distribution.

Put $`\rho=1-2^{-\eta}`$ and set

```math
k=\left\lceil\frac{b+\log_2(4/\rho)}{\eta}\right\rceil,\qquad
b'=\lceil 2k/\rho\rceil=O_\delta(b).
```

In each record use the [vote test](gates.md#the-readers-test) with this lower bound $`\rho`$ on hit probability. The list is chosen from $F$ and the actual labeling $`h(x)=\beta(x,y)`$. Send it in $`O_\delta(b^2)`$ bits. Whenever the vote decides, it is correct on a permitted question. For this $y$, let $E$ consist of all questions of the record with $`Q(y,z)`$ where the vote does not decide. The exceptional-list count gives $`r(F,E)\le b'`$.

Apply statement 2 with $`b'`$ bits to each record, embedding the original labels into the larger alphabet. Fix all the resulting maps and colorings in advance. The supplier sends their first messages along with the residue message. This costs at most

```math
p_0+L\lfloor\lambda R\rfloor
\le 3\delta R/4\le\delta R,
```

so integer length fits. For each record send the color of $`(A(x),h,E)`$ for that record's map, in $`O_\delta(b^2)`$ bits. To use the color when the vote does not decide, the reader asks the graph decoder for the value of the predicate $`D_2(\cdot,z)`$, extended arbitrarily on unused labels. For a legal question routed here, $`z\in E`$ and the predicate is constant on $`h(S_z)`$, by the product promise. This includes suppliers outside $F$. Keeping the entire $`S_z`$ and testing both first messages in (1) is essential to the deduction.

The record or residue is determined publicly from $z$. All fields can be padded independently. There are at most $L$ records, so the full report has $`O_\delta(b^2)`$ bits. This proves the equivalence.

## Consequence for a potential obstruction

If the uniform estimate fails at a fixed $`\delta`$, statement 2 fails already at the particular triple above. By [the bound with a hash index](majority.md), any sequence with unbounded ratio has a subsequence with $`\log_2\log_2(R+2)/b^2`$ tending to infinity. By [the length-independent bound](upper.md), $b$ must also tend to infinity along such a subsequence. The same restrictions apply directly to the universal sparse task. A bad hash family or a bad partition does not imply such a sequence of optimized graph costs.
