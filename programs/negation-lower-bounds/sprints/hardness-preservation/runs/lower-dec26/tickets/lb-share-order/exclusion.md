# No nested cutoff assignment has the K3 pins

**Candidate theorem.** Use the [program's fixed K3 convention](https://github.com/amcnamara/research-complexity/blob/42c23ef09e55d30f115151fb014e1d084c22e6c4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). There is **no** increasing function symmetric in all graph positions that matches the two single-position pins of K3 at every remaining weight, for any sufficiently large length. This includes all proposed nested cutoffs, even with arbitrary assignments on the tree and no price constraints.

More generally, let $d$ be the minimum number of zeros that kills a seed and let $`t=jd`$. If a matching increasing function is invariant under all permutations of the graph positions outside some fixed set of $b$ exceptions, then
```math
b=\Omega(wt). \qquad (18)
```
The function may use the exceptions, the count on the other graph positions and the full tree word together in any increasing way. In particular $`d=\Omega(\sqrt m)`$ by disjoint translates of the identity witness.

The proof uses a bias just below the transition in the **missing** graph. The tree pins bound the entropy cost of restricting the tree at each individual graph, averaged over the graphs. But at the pinned conditional mean number of missing edges, suppressing rejection using only the count would require a strictly larger cost. The discrepancy also gives (18).

## 1. What the pins fix

Use zeros and rejections, taking the dual of the whole function. There are $`Q=\binom w2`$ graph positions and $`r=2m(2^j-1)`$ tree positions. A zero set $Y$ on the tree selects a graph rule. A fully symmetric increasing rule has the form $`[S\ge b_Y]`$ for the number $S$ of missing edges, with $`b_Y\in\{0,\ldots,Q+1\}`$ nonincreasing under inclusion of $Y$. This is exactly the question under $`b_Y=Q+1-\tau([r]\setminus Y)`$.

Let the zero indicators be independent with common probability $q$. Denote the event of rejection by the control by $F$ and its probability by $R$. In K3 let $a$ be a branch rejection probability, $`D=2a(1-a)`$ the probability of disagreement and $C$ the rejection probability of the graph ballot alone. Primes mean derivatives in the indicated block bias. Exact pins give
```math
R=a^2+DC,\qquad
G_T=2a'\big(a(1-C)+(1-a)C\big), \qquad (19)
```
where $`G_T`$ is the sum of the pivotal probabilities of the tree positions of the control. Also every graph position has the same probability of being missing given $F$, and
```math
\mathbb E[S\mid F]=\frac{a^2\mu+DC\,\mathbb E[S\mid E]}{R},
\qquad \mu=Qq, \qquad (20)
```
where $E$ is the event that the graph ballot rejects.

Indeed reflected weight counts and subtraction from all words give the pins in the new orientation. Mixing a pin with bias $q$ gives the appropriate conditional probability. Subtract its two values for a pivotal probability by monotonicity, or multiply the one-pin probability by $q$ for a joint incidence. Differentiate the multilinear product expectation on the tree diagonal to sum the pivotal probabilities. Branch independence gives (19) and (20), and transitivity of the target on graph edges gives equality of their incidences. The agreed suffix is ignored. Even if allowed to use it, an increasing match has zero pivotal probability on each such position at interior bias, hence ignores it. The same identities therefore hold on the full and active cubes.

## 2. A near-minimum tree cost

Put $`L=t\ln w`$. It is polylogarithmic in $w$ and $`L/\ln w\to\infty`$. At any $`q=\Theta(1/w)`$ we have
```math
a=\exp(-L+o(L)),\qquad q a'\le (1+o(1))t\,a. \qquad (21)
```
To see this, expand a branch rejection into witnesses. At each internal majority choose two rejecting inputs and continue recursively. At each chosen seed take a minimal set of zeros forcing rejection. Such sets have at least $d$ zeros. The minimum number of required seed occurrences is $j$. At a node of height $i$ above the leaves, one may take a fresh seed and a child costing $`1+i`$ occurrences, or both children costing $`2i`$. This proves the minimum recursively from one at height zero. All chosen seed blocks are disjoint. Thus some witness has $t$ zeros and none has fewer.

The number of witnesses of size $h$ is at most $`(Km)^h`$ for an absolute constant $K$. Indeed the pruned ordered tree with $v$ seed occurrences has $`v-1`$ binary nodes. Its shape and the choices of two inputs per node can be encoded with $`O(v)`$ bits by recording leaves and choices in traversal order. Starting at the fixed root these choices identify the blocks. A composition of $h$ into $v$ positive sizes and a list of $h$ local indices among $m$ specify the zero sets. Here $`v\le h`$. In particular there is no factor of $r$ per occurrence.

Consequently $`q^t\le a\le\sum_{h\ge t}(Kmq)^h`$, which proves the first estimate. For the second, $`qa'`$ is the expected number of present zero indicators whose removal changes rejection to acceptance. At a rejection this is at most the size of **any** witnessing subset. Set $`\rho=\sqrt{\ln m/\ln w}=o(1)`$. The probability that a rejection has no witness of size at most $`(1+\rho)t`$ is at most $`\sum_{h\gt(1+\rho)t}(Kmq)^h`$. Dividing by $`q^t`$ gives at most $`\exp(-\rho L+O(t\ln m))=o(1/r)`$ since $`j=\Theta(\ln w)`$. Even charging $r$ on this exceptional event proves (21).

Use now the specific $`q,\mu,\sigma,x,C,g,c,\eta`$ from [the graph estimate (14)](deviations.md) with this $L$. In particular $`g=\ln(1/C)\le(1/2-c)L`$ and $`a/C=o(1)`$. By (19) and (21),
```math
\ln(1/R)=L+g+o(L),\qquad
\frac{q\ln(1/q)G_T}{R}\le L+o(L). \qquad (22)
```
Indeed $`G_T\le 2a'(a+C)`$ and $`R\ge 2a(1-a)C`$.

## 3. Fixing a labeled graph

Write $Z$ for the set of missing edges. For a particular labeled graph $z$ and a count $s$ let
```math
A(z)=\Pr(F\mid Z=z),\qquad A_s=\Pr(F\mid S=s).
```
The latter is the uniform average of the former at weight $s$. Write $`\mathbb E_F`$ and $`\Pr_F`$ for conditioning on rejection by the control. All logarithms of reciprocals under this conditioning are evaluated only on positive entries.

For an increasing event of probability $u$ under independent bias $q$ and total pivotal probability $I$,
```math
u\ln(1/u)\le q\ln(1/q) I . \qquad (23)
```
This is the weak biased edge-isoperimetric inequality, see [Ellis, Keller and Lifshitz, Theorem 1.6](https://arxiv.org/pdf/1702.01675#page=4). Here is a direct proof. Write $`H(u)=-u\ln u`$, with $`H(0)=0`$. At a split with section means $`a_0\le a_1`$ and mean $`v=(1-q)a_0+qa_1\gt0`$, put $`p=a_0/v`$. Then
```math
a_0=pv+(1-p)0,\qquad a_1=pv+(1-p)v/q .
```
Concavity of $H$ on nonnegative reals and $`H(v)=qH(v/q)+(v/q)H(q)`$ give
```math
H(v)\le(1-q)H(a_0)+qH(a_1)+(a_1-a_0)H(q).
```
For zero mean this is immediate. The last difference is the pivotal probability at the split. Induction proves (23), as formalized for the split recursion in [Entropy.lean](Entropy.lean).

Apply (23) to the tree at each **labeled** graph. Average under the original graph law and divide by $R$. By (22),
```math
\mathbb E_F\ln(1/A(Z))\le L+o(L). \qquad (24)
```

## 4. Fixing only the graph count

The sequence $`A_s`$ is nondecreasing by coupling through a random ordering of the edges. Two bounds will be used. First,
```math
A_s\le R/\Pr(S\ge s). \qquad (25)
```
Second, uniformly for $`s\le10w`$,
```math
A_s\le\exp(-L+o(L)).\qquad (26)
```
For (26), raise all biases to $`q'=32/w`$. The new mean graph count is asymptotic to $`16w`$, so the new probability of at least $s$ missing edges is at least one half. The tree bias increase cannot reduce the rejection probability for any fixed graph. Thus the new total probability is at least $`A_s/2`$. By (19) at the new bias it is at most twice the new branch probability, and (21) applies there too. Under the original bias $`\Pr_F(S\gt10w)=\exp(-\Omega(w))`$ by the binomial upper tail with mean at most $`8w`$ and (22). For instance apply Markov's inequality to $`(5/4)^S`$.

We show that with probability bounded below under $F$, (25) improves (26) by an exponential factor. By (14) and (20),
```math
\mathbb E_F(S-\mu)\le U+o(x),\quad
U=\sigma\sqrt{2(g-2\eta L)},\quad V=\sigma\sqrt{2(g-\eta L)}.
```
We have $`V\le x`$ and $`V-U=2\eta x^2/(V+U)\ge\eta x`$. Since $`A_s`$ is nondecreasing, the conditional count stochastically dominates the original binomial. Indeed the covariance of $`A_S`$ with a decreasing function is nonpositive by using two independent copies and multiplying the opposite-signed differences. Thus
```math
\mathbb E_F(\mu-S)_+\le\mathbb E(\mu-S)_+\le\sqrt{\mu}\le\sigma=o(x).
```
It follows that $`V\Pr_F(S\gt\mu+V)\le U+o(x)`$ and hence $`\Pr_F(S\le\mu+V)\ge\eta/2`$ eventually. On this latter event $`\Pr(S\ge s)\ge\exp(-g+\eta L-o(L))`$ by the point estimate (17) at $`\lceil\mu+V\rceil`$. Thus (22) and (25) give $`\ln(1/A_s)\ge L+\eta L-o(L)`$ there. Use (26) on the rest up to $`10w`$ and nonnegativity beyond. We conclude
```math
\mathbb E_F\ln(1/A_S)\ge L+(\eta^2/2)L-o(L). \qquad (27)
```

In a nested cutoff table $`A(z)=A_{|z|}`$ exactly. Equations (24) and (27) contradict each other. This excludes **every** such assignment. It only used the common-bias probability curve, the tree pivotal sum and the summed graph incidence. The identity of particular coordinates is needed below to price exceptions.

## 5. How many graph positions must be distinguished?

Even without any symmetry, subtraction gives
```math
\mathbb E_F\ln\frac{A(Z)}{A_S}\ge (\eta^2/2)L-o(L). \qquad (28)
```
This is the average relative entropy of the conditional law of the missing graph given rejection and its size, relative to the uniform distribution at that size. The likelihood ratio at a graph of weight $s$ is precisely $`A(z)/A_s`$.

Suppose there is a fixed exception set $B$ of size $b$ as in (18). It suffices to consider $`b\le wt=o(Q)`$. Write $`J=|Z\cap B|`$. For $`s\le10w`$, the uniform probability at weight $s$ of the exact observed pattern on $B$ is at least
```math
Q^{-J}(1-O(1/w))^b.
```
Expose the $J$ missing edges of the pattern first. Each has conditional probability at least $`1/Q`$ as long as the pattern is possible. Then each prescribed present edge has conditional probability at least $`1-s/(Q-b)`$. The rule, and hence $`A(z)`$, is constant on this whole class at fixed count. Therefore
```math
\ln(A(Z)/A_S)\le J\ln Q+O(b/w).
```
At larger counts use the bound $`Q\ln 2`$ from the probability of a single graph. By the individual graph pins and (20), $`\mathbb E_F J=(b/Q)\mathbb E_F S=O(b/w)`$. The exceptional tail above $`10w`$ is exponentially small. The left side of (28) is consequently at most $`O((b/w)\ln w)+o(1)`$. Since $`L=jd\ln w`$, this proves (18).

There is no assumption about depth, size, sharing, seed calculations inside the proposed control, or how the increasing function is computed. The obstruction concerns the output function itself and does not imply a positive circuit lower bound for arbitrary asymmetric outputs.
