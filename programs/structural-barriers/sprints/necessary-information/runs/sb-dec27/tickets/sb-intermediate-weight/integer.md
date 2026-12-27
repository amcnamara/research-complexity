# A common sample library for an integer rectangle cover

Let the nonempty legal domain on finite alphabets be exactly $`P(x,z)\land Q(y,z)`$. Assume the Boolean answer satisfies $`D_1(y,z)=D_2(\beta(x,y),z)`$ with one bit $`\beta`$ on legal inputs. Take any cover of $P$ by $m$ nonempty complete rectangles $`U_i\times V_i`$. For integer $`16\log_2(m+1)\le p\le m`$ there is a deterministic exact chain $`D(B(A(x),y),z)`$ with fixed lengths

```math
|A|\le p,\qquad |B|=O(m/p+\log(m+1)).
```

The reader gets no other information. Descriptions and local work are free. This removes the logarithmic factor at $`p=\lfloor m^{3/4}\rfloor`$. We give the argument for ordinary rectangles first because it isolates two issues with tiny weights.

A permitted question for $y$ at which $`D_2(0,z)\ne D_2(1,z)`$ forces a unique label, known to the observer from $`D_1(y,z)`$. Every supplier admitting that question must have this label at $y$. The reader can use either bit on questions where its two outputs agree.

## Assign costs and cover the suppliers

Write $`I(x)=\{i:x\in U_i\}`$. Choose a probability $`\mu`$ on the suppliers maximizing $`\sum_i\ln\mu(U_i)`$. A positive product is feasible and a maximum exists by compactness for the product. Differentiating toward a point mass at any $x$ gives

```math
\sum_{i\in I(x)}\frac{1}{\mu(U_i)}\le m.
```

Put $`k=32m/p`$ and $`a_i=1/(k\mu(U_i))`$. Thus every supplier sees cost at most $`p/32`$. The total over all indices could be far larger than $m$.

Keep each index independently with probability $`e^{-a_i}`$ in a set $J$. For a fixed supplier the probability that $`I(x)\subseteq J`$ is at least $`e^{-p/32}`$. Conditioned on this, the expected cost of $J$ is at most $`p/32+m\lt2m`$, since every other index contributes $`a_i e^{-a_i}\le1`$. Thus with probability at least $`e^{-p/32}/2`$ it covers this supplier and costs at most $`4m`$.

With $`2^{\lfloor p/2\rfloor}`$ independent trials every pattern $`I(x)`$ is covered by a low cost set simultaneously with positive probability. In fact there are at most $`2^m`$ patterns and $`2^{\lfloor p/2\rfloor}e^{-p/32}/2\gt m`$ in the stated range. Fix such a list publicly. The first part of the supplier message is the index of the first suitable set.

## Refine one set

For the suppliers $F$ assigned to the same $J$, let the live indices be $`I(F)=\bigcup_{x\in F} I(x)`$, of cost at most $`4m`$. For a test input $y$ let $`T_j(F,y)`$ contain the live indices whose right sides contain some permitted question forcing bit $j$ for $y$. If both sets cost more than $k$, split the class by $`\beta(x,y)`$ and recompute. In child $j$, every index from $`T_{1-j}(F,y)`$ disappears by completeness and the two identities. Hence every path makes at most $`4m/k=p/8`$ binary choices. Test inputs are fixed at nodes before the real inputs arrive. The supplier sends its path with padding, within budget.

For the actual $y$ at the terminal class choose a bit $j$ with $`T_j(F,y)`$ of cost at most $k$. It suffices to exhibit a short public list of suppliers hitting every $`U_i`$ for those indices. These suppliers can come from anywhere in $X$.

## One library across all first messages

Sample a subset of $X$ by including each $x$ independently with probability $`1-e^{-k\mu(x)}`$. For each $i$ the chance to hit $`U_i`$ is

```math
1-e^{-k\mu(U_i)}\ge\frac{1}{1+a_i}\ge e^{-a_i}.
```

Increasing events in independent bits are positively associated. For two increasing functions condition on the last bit, use induction on the other bits and then note that the covariance of the two conditional means is the product of their nonnegative increments times the variance of that bit. Apply this successively to the hit indicators. Hence for any index set of cost at most $k$, the probability to hit all of it is at least $`e^{-k}`$.

If $N$ is the sample size, $`\mathbb E N\le k`$ and independence gives $`\mathbb E e^N\le e^{(e-1)k}`$. So $`\Pr[N\gt4k]\le e^{-2k}`$. Each target is hit with a list of length at most $`\lceil4k\rceil`$ with probability at least $`e^{-k}/2`$. Draw $`\lceil 2e^k(m+1)\rceil`$ lists, discarding oversize draws. The probability any of at most $`2^m`$ targets is missed is below one by a union bound. Fix a successful library, padding lists by arbitrary suppliers.

The observer sends $j$, a successful list index and the actual $`\beta(x',y)`$ bits on that list. The reader uses label $j$ if any listed supplier admitting $z$ has label $j$, and $`1-j`$ otherwise. It applies $`D_2`$ to the chosen label and $z$. A legal question forcing $j$ is covered at the actual supplier by a live rectangle, hence has a listed witness. A legal question forcing the opposite has no such witness, even outside the first class. Thus the same reader is exact for all messages. Counting all fields gives the asserted bound.

## Where indivisibility entered

The derivative works with arbitrary weights by weighting each summand. Keeping an index with probability $`e^{-w_i a_i}`$ then contributes $`w_i a_i e^{-w_i a_i}`$ in expectation, which need not be bounded by a fixed multiple of $`w_i`$. Likewise the product of the hit probabilities pays $`a_i`$ for each index even when $`w_i`$ is tiny. Simply inserting weights into these two calculations would be insufficient.
