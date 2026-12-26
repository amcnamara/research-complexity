# Interpolating independent ports on two random words

This lemma replaces an arbitrary list of monotone port functions by **short positive formulas on the outer variables** between two specially chosen inputs. The list may even arise from two different maps if their order fails sufficiently rarely. There is no size bound on those maps. Only the number of ports is charged here.

## Sampling and statement

Use $M$ cells, partitioned among $d$ outer bits. Let $`e(i)`$ be the owner of cell $i$. Each cell has $q$ positions, with $`q\gt2M`$. A vector $a$ of $M$ letters in $`[q]`$ gives a lower word $`X(a)`$ by putting just position $`a_i`$ on in each cell. A vector $b$ gives an upper word $`Y(b)`$ by putting all positions on except $`b_i`$. They are ordered exactly when $`a_i\ne b_i`$ everywhere.

Take the uniform law on such ordered pairs of letters, independently in every cell. Denote by $`L(a),U(b)`$ two vectors of $p$ bits satisfying

```math
\Pr[L(a)\not\le U(b)]\le\gamma .
\qquad (1)
```

In particular for any common increasing encoder $E$ one can take $`L(a)=E(X(a))`$, $`U(b)=E(Y(b))`$ and $`\gamma=0`$.

The sampled pair $`(a,b)`$ is the seed. On an outer input $`t\in\{0,1\}^d`$ call a cell active if $`t_{e(i)}=1`$. Independently of other cells, do the following.

* In each active cell keep $`b'_i=b_i`$ and resample $`a'_i`$ uniformly outside $`b_i`$.
* In each inactive cell keep $`a'_i=a_i`$ and resample $`b'_i`$ uniformly outside $`a_i`$.

For every fixed $t$ the new pair has the original law. The extra randomness is used only for the proof.

**Lemma.** For integer $`w\ge1`$ let $`V=\sum_{j=0}^{\min(w,M)}\binom Mj`$. For any $`\lambda\gt0`$ there are $p$ positive DNFs $`P_{a,b}`$ depending on the seed, each with at most $V$ terms of width at most $w$, such that for every fixed $t$

```math
\Pr[L(a')\le P_{a,b}(t)\le U(b')]
\ge
1-\gamma/\lambda-p(2M/q)^w-2pVq^w\lambda .
\qquad (2)
```

For $`\gamma=0`$ take $`\lambda=0`$ and omit the ratio. In this case the upper inequality is deterministic. No DNF uses the resampled letters. The same rule produces the formulas before $t$ is chosen.

## Density calculation

Write $I$ for a subset of cells. In a subset of $`[q]^I`$ of uniform density above $`(2M/q)^w`$ one can find a nonempty part with at most $w$ coordinates fixed and all other one-letter probabilities at most $`1/(2M)`$ in the uniform law on the part.

Indeed, if a marginal exceeds this bound, restrict to that coordinate and value. Density in the remaining product increases by a factor greater than $`q/(2M)`$. This cannot happen $w$ times since density never exceeds one. If all coordinates have been fixed, there is no marginal left to check. Remove the resulting part and restart on the remainder in the original product. This partitions any starting set except for a remainder of **absolute** density at most $`(2M/q)^w`$.

For a part with fixed set $S$, and any proposed omitted letter at each position of $`I\setminus S`$, at least half of the part avoids all those omissions. This follows by adding at most $M$ probabilities of size $`1/(2M)`$. No independence within the part is required.

## The formulas

For each $`S\subseteq[M]`$ of size at most $w$ define a random vector $c$ by fixing $`c_i=b_i`$ on $S$ and independently drawing $`c_i`$ outside $`a_i`$ uniformly elsewhere. For output port $j$, include the term $`\bigwedge_{i\in S}t_{e(i)}`$ precisely when

```math
\Pr_c[U_j(c)=0]\le 2q^w\lambda .
\qquad (3)
```

Allow constant terms and empty lists. Once the seed is fixed the condition is a nonuniform choice of wires. The probabilities are not gates.

**Upper inequality.** For a term true on $t$, $S$ contains only active cells. Conditional on the entire $a$ and on $`b_S`$, the vector $b'$ has exactly the law of $c$. The inclusion test for this term uses no other letters of $b$. Hence the probability of including this true term and seeing $`U_j(b')=0`$ is at most $`2q^w\lambda`$. Take the union over terms and ports. Conditioning on the entire seed here would give a wrong argument.

**Lower inequality.** Call a lower word $x$ of letters good when

```math
\Pr_{y\mid x}[L(x)\not\le U(y)]\le\lambda
```

in the original law. The probability of a bad $a'$ is at most $`\gamma/\lambda`$, or zero in the exact case. Fix the inactive letters of $a'$, equal to those of $a$. The active letters of $a'$ are still uniform in their full product **before** conditioning on $b$. For each port $j$ apply the density calculation on these active cells to all good completions $x$ with $`L_j(x)=1`$. Discard the remainders at total probability cost at most $`p(2M/q)^w`$.

If $a'$ belongs to a retained part with fixed set $S$, then every $x$ in that part agrees with $a'$ on $S$ and so avoids $`b_S`$. Now hold the seed fixed. For every possible $c$ in (3), the inactive letters of $x$ avoid the corresponding letters of $c$. At least half the part avoids all the remaining omissions by the density calculation. Thus

```math
\tfrac12\Pr_c[U_j(c)=0]
\le \Pr_{x,c}[U_j(c)=0,\ \forall i\ x_i\ne c_i],
```

where $x$ is uniform on the part independently of $c$. For each fixed $x$ the mass of any compatible $c$ under (3) is at most $`(q-1)^{|S|}`$ times its mass in the original law conditional on $x$. Indeed each compatible vector in that conditional law has probability $`(q-1)^{-M}`$, while a vector sampled for (3) has mass at most $`(q-1)^{|S|-M}`$. Since $x$ is good and $`L_j(x)=1`$, the right side is at most $`q^w\lambda`$. Therefore this part supplies a true term. This proves (2).

In particular with $`q=4M^2`$, polynomial $p$ and exponentially small $`\gamma`$ in a positive power of $M$, one can take $w$ constant and get vanishing failure. The [application](barrier.md) exploits pointwise success. It never takes a union bound over the outer cube at this step.
