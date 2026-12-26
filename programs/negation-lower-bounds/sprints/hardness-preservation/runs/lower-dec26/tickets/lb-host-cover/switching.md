# Switching with biased fixed bits and few live positions per clause

**HOST · family · candidate lemma.** An exact-weight application needs a restriction leaving a structured random set $`\Lambda`$ of positions free. Its other positions have a bias $`\rho`$ that can be far from $`1/2`$. Both signs of a literal are allowed. Only a limited number $c$ of simultaneous inclusions in $`\Lambda`$ are controlled. In particular the original clauses can have width larger than $c$.

The argument is a version of the partial witness proof in [Lyu, §5, especially Lemmas 5–6](https://arxiv.org/pdf/2301.10102#page=13). In the notation of that paper Lemma 5 for width $k$ uses a $`(t+k)`$-wise bounded live set and a background fooling CNFs under the uniform law conditional on that set. Here we count biased backgrounds directly, keep the prices for the two signs separate and bound the overshoot by the number of live positions. No novelty is claimed for the switching method. The estimates below include the cost of imposing an exact weight.

## Finite estimate

Let $`\Lambda\subseteq[m]`$ have any distribution with

```math
\Pr[J\subseteq\Lambda]\le q^{|J|}\quad (|J|\le c).
\qquad (1)
```

Independently choose a full background $x$ with independent Bernoulli $`\rho`$ bits, $`0\lt\rho\lt1`$. Fix the bits outside $`\Lambda`$ from $x$. In a collection of $N$ signed CNFs with $M$ clauses in total, delete repetitions inside clauses and drop tautological clauses. Keep the remaining order fixed. Empty clauses and empty conjunctions already give constants. Take positive integers $`a,b,s,t`$ with $`s\le\min(a,b)/2`$ and $`t+s-1\le c`$. Put

```math
Q=8q\left(\frac{a}{1-\rho}+\frac{b}{\rho}\right),\qquad
E=M\left[\binom{a+b}{s}q^s+
  (1-\rho)^{a-s}+\rho^{b-s}\right]
  +N\sum_{r=t}^{t+s-1} Q^r .
\qquad (2)
```

Except with probability at most $E$, **every** restricted CNF has a decision tree of depth less than $t$. Depth counts individual bit queries on the longest path. We can even require the following specific trees to be short.

First truncate each CNF by dropping whole clauses having more than $a$ positives or more than $b$ negatives. For each dropped clause mark the first $a$ positives if there are too many, otherwise the first $b$ negatives. For each retained clause mark all positions. The chance any marked set contains at least $s$ live positions is bounded by the first term in brackets in (2) times $M$, by (1). Condition on the live set outside this failure. Each dropped clause is permanently satisfied except with probability at most $`(1-\rho)^{a-s}`$ or $`\rho^{b-s}`$ according to its chosen sign. This gives the other two terms in brackets by a union bound. The truncated formulas are fixed before sampling. We bound deep paths in them jointly with the live count condition, with **no** conditioning of (1) on successful truncation.

## Decoding without seeing the live set

In a truncated CNF take the first clause without a known true literal. If there is none, accept. If that clause is fully assigned, reject. Otherwise query **all** of its unset positions in order, even if a true answer occurs earlier in this block, and repeat. Every nonterminal step fixes at least one bit. At either kind of leaf the decision is valid for all remaining completions.

For one formula with a path reaching $t$ queries take a deterministic such path, stopping just after its first whole block reaching $t$. If each retained clause has fewer than $s$ live positions, the total $r$ lies in $`[t,t+s-1]`$. All queries are distinct and live. Make a full word $y$ from $x$ by setting each queried position to falsify its literal in the block where queried. Keep as advice, for each query,

* the sign and ordinal of that literal **among its sign** in the clause,
* a bit ending or continuing the block,
* the path answer and the old bit of $x$.

Given only $y$, the truncated formula and advice, recover all the queried positions in order. At the beginning of each block take the first **false** clause on the current full word. Every earlier clause has a true literal fixed outside $`\Lambda`$ or already restored to a previous path answer. The intended clause had all known literals false and all its then unset positions were rewritten to falsify it. No future query can affect any position in it. Thus the intended clause is the first false one. Its recorded ordinals recover the block. Restore the path answers on that block and continue. Finally the old bits give back $x$ from $y$. Invalid advice can be discarded.

For fixed advice and $y$, this recovers one $x$ and one set $J$ of $r$ required live positions, even if many different live sets give this code. The probability of **all** such pairs is bounded by

```math
\Pr[x]\,q^r
\le \Pr[y]\,q^r(1-\rho)^{-r_+}\rho^{-r_-},
\qquad (3)
```

where $`r_+,r_-`$ are the query counts of the two signs. Indeed $x$ is independent of $`\Lambda`$, (1) applies to the reconstructed set and the forced background bits in $y$ have the displayed probabilities. There is no requirement on the conditional distribution of the remaining live positions. Summing the right side over advice of length $r$ gives at most $`\Pr[y]Q^r`$. Each query has eight choices of the three bits, and the weighted sum of the ordinal counts is $`a/(1-\rho)+b/\rho`$. Sum over $y$, lengths and formulas. This proves (2).

## Exact count outside the live set

One may instead sample $`\Lambda`$ with its original law and fix a uniform $f$-set of ones on its complement. Assume $`0\lt f\lt m-d`$ for every possible $`d=|\Lambda|`$. Use the bound

```math
(m+1)^2\max_d E\left(\rho_d\right),
\qquad \rho_d=\frac{f}{m-d}.
\qquad (4)
```

For each possible $d$ separately, use a fresh **unconditional** experiment with the original live law and common bias $`\rho_d`$ independent of the live set. For each particular live set of size $d$, the binomial count $f$ is a mode and has probability at least $`1/(m+1)`$. Conditioning on this count gives the desired uniform exterior. Thus failure jointly with size $d$ costs at most $`(m+1)E(\rho_d)`$. Sum over at most $`m+1`$ sizes. The choices of $`a,b`$ can depend on $d$ in this argument. The decision tree existence conclusion is independent of that choice. Conditioning (1) itself on $`|\Lambda|=d`$ could lose the required bound.

The two observations behind (2) matter for thin layers. Large positive clauses need more literals to be satisfied by a rare one in the background, but forcing a **false** positive literal in (3) is cheap there. Large negative clauses disappear sooner. Setting $a$ proportional to $`H/\rho`$ and $b$ proportional to $`H/(1-\rho)`$ thus costs order $`qH/(\rho(1-\rho))`$ per recovered query, with $H$ the intended logarithmic budget.
