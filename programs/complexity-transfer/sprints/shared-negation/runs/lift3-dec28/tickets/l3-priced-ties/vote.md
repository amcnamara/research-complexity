# One positive vote when price and advantage are chosen together

**GUARD · reuse · candidate.** A ratio premise need not give the same size or even the same advantage for different pairs of laws. Here is a receiver without a logarithmic loss in the leading price. It also handles the zero physical price of a raw input. The receiver is independent of the source of the tests.

Let $X,Y$ be the two required finite sets of words on $N$ bits, and let $`1\le R\le N^{O(1)}`$. Suppose that for **every** pair of laws on $X,Y$ some positive binary test of size $s$ has advantage $`\delta\gt0`$ with $`s/\delta^2\le R`$. Size counts all its actual gates including input processing and any selection. There is then an exact positive circuit of size

```math
                     O(NR+N^2\log^3(2N)).                       \qquad (19)
```

If the hypothesis charges at least one for every useful test, including use of a single raw signal, the second term can be dropped. Either empty required set gives a constant answer. The size term in (19) permits $R$ arbitrarily close to the proposed asymptotic boundary. All random choices below will be fixed simultaneously for all input words.

## Normalizing a variable price

For each test of positive cost at most $R$ put $`t=2^j`$, the smallest power of two at least $`\sqrt s`$. It is enough to consider a finite collection, deleting duplicate implementations or taking the cheapest for each truth table. Include the zero test at nominal price one. A nonconstant test of cost zero is just an input. For laws on which all raw advantages are nonpositive there must be a paid test with normalized advantage $`\delta/t\ge1/(2\sqrt R)`$.

There are probabilities $\lambda_i$ over paid tests $`f_i`$, and nonnegative real coefficients $`v_a`$ on raw positions, such that the score

```math
             \sum_i\lambda_i f_i(x)/t_i+\sum_a v_a x_a             \qquad (20)
```

has minimum on $X$ exceeding its maximum on $Y$ by at least $`1/(2\sqrt R)`$. To see this, at a pair of laws maximize the normalized paid advantage and add $K$ times the sum of positive raw advantages. For a sufficiently large finite $K$ the minimum of this expression is at least $`1/(2\sqrt R)`$. Here is the detail for equality at the boundary. Use all actual price classes in the finite collection above. On the closed set with no positive raw advantage the maximum of normalized advantages is **strictly** above $`1/(2\sqrt R)`$ since $`t_i\lt2\sqrt{s_i}`$. If no finite $K$ worked, take a convergent subsequence of violating pairs as $`K\to\infty`$. Its limit has no positive raw advantage and maximum normalized advantage at most $`1/(2\sqrt R)`$, a contradiction. Now apply finite minimax, optimizing the distribution on tests and each $`v_a\in[0,K]`$ independently. A distribution on pairs of words yields exactly the payoff of its two marginals. This proves (20). If every useful test had cost at least one, omit the raw term and use the same minimax directly.

## Sampling and positive compression

Set $`A=\lceil 2^{16} N R\rceil`$, $`J=\lceil\log_2\sqrt A\rceil`$. Let $`p_j=\sum_{i:t_i=2^j}\lambda_i`$ and take

```math
                   n_j=\lceil A p_j/4^j\rceil
```

independent samples from the conditional distribution at this price class, skipping empty classes. Retain each sample independently with probability $`A p_j/(4^j n_j)`$, using a constant zero when discarded. Give these binary outputs weight $`2^j`$. Their expected total on a fixed word is exactly $A$ times the paid part of (20). The actual gate cost is bounded by

```math
          \sum_j 4^j n_j\le A+\sum_{2^j\le 2\sqrt R}4^j\le 2A .
```

All price classes have $`j\lt J`$. The same sum bounds the sum of squared ranges of the independent weighted contributions.

The problem is to vote without sorting $`\Theta(A)`$ signals together at logarithmic overhead. With all weights positive, compress as follows. At level $`0\le j\lt J`$ combine the samples at that weight and carries from the previous level, for $`m_j`$ signals total. Use groups of length $`2\cdot4^j`$ with a possible shorter last group. Pad the latter by one zero if odd. Sort each group with binary comparators, implemented by OR and AND, in nonincreasing order. Choose independently and fairly between all odd and all even positions of each sorted group. Forward just those outputs with **double** the weight. This is the rank rounding operation of [Agarwal et al. as described by Karnin, Lang and Liberty, section 2](https://arxiv.org/pdf/1603.05346#page=3). We choose lengths and stopping level for total monotone gate cost.

For a fixed input, conditional on every preceding draw, a group with an even sum has exact carried weight. With odd sum it has error $`\pm 2^j`$ with equal probabilities. This does not require evaluating the parity with gates. All coin choices are made at construction time. The number of output signals is always half the padded length, irrespective of the coin. Consequently

```math
      m_{j+1}=n_{j+1}+\lceil m_j/2\rceil,\qquad
      m_j\le 2A/2^j+2,\qquad
      \sum_{j\lt J}m_j\le 4A+2J .
```

For the middle inequality sum the contributions of earlier classes using $`\sum_i 2^i n_i\le 2A`$ and the geometric rounding errors. Here $`n_J=0`$. Sorting a group of length $l$ costs $`O(l\log^2(2l))`$ by recursive bitonic sorting, padding to a power of two. For binary signals the merge compares opposite halves of a list whose ones form a cyclic interval, placing all ones in the high half if there are at most half as many as positions, otherwise filling that half. The two halves again have cyclic intervals of ones. Recursing after reversing the second sorted input list proves the size estimate. Thus the total comparison cost is

```math
           O\left(\sum_{j\lt J} m_j (j+1)^2\right)=O(A).
```

The squared step bounds for the compression errors sum to at most

```math
      \sum_{j\lt J}4^j\left(\frac{m_j}{2\cdot4^j}+1\right)
                     \le 2A+J+4A/3 .
```

Expose the samples and then successive groups. Each centered increment with absolute bound $w$ has conditional exponential moment at $t$ at most $`\exp(t^2 w^2/2)`$ by convexity on $`[-w,w]`$ and the bound on the hyperbolic cosine. Apply conditional expectation successively. Including the sampling errors gives total squared bounds at most $`10A`$. For the final weight $`2^J z`$, where $z$ is the count on the remaining $`m_J=O(\sqrt A)`$ outputs, the probability of a deviation at least $`A/(8\sqrt R)`$ from the initial expected paid weight is at most

```math
                  2\exp(-A/(1280R)).
```

This follows by exponential Markov with $`t=1/(80\sqrt R)`$ in both directions. Union over at most $`2^N`$ inputs fixes all choices. Adding $`A\sum_a v_a x_a`$ to the final weight, the gap from (20) is still at least $`A/(4\sqrt R)`$. Without raw terms the last threshold costs $`O(m_J^2)=O(A)`$ by the ordinary positive counting recurrence.

## Raw inputs really are free

Divide the remaining comparison by $`2^J`$. Its gap is at least $`\sqrt{A/R}/8`$, hence greater than four. Keep coefficient one on $z$ for now. Use variables $`w_a\ge0`$ and threshold $`r\ge0`$ for a system

```math
   z+\sum_a w_a x_a\ge r+1\quad(x\in X),\qquad
   z+\sum_a w_a x_a\le r-1\quad(x\in Y).
```

The preceding gap gives feasibility. Minimize the sum of variables and take a vertex. Tight rows have coefficients of absolute value at most one, and right sides of magnitude at most $`m_J+1`$. By Cramer's rule, a solution exists with each coefficient and threshold of magnitude at most $`(N+1)!(m_J+1)`$. Multiply by the least power of two $D$ above $`4(N+1)`$ and round to nearest integers, keeping the coefficient $D$ on $z$ exact. Each side of the comparison moves by at most $`(N+1)/2`$ against slack $D$. The threshold bit is unchanged. The resulting maximum bit length including a possible sum is $`O(N\log(2N))`$ because $R$ is polynomial.

Use the positive weighted-threshold carry method, compare [Beimel and Weinreb, section 2](https://www.cs.bgu.ac.il/~beimel/Papers/monoCCC.pdf#page=5). To test an integer sum at least $r'$ add the constant $`2^l-r'`$ for a power of two larger than the maximum possible sum and threshold, then test for carry through position $l$. At each bit sort a list consisting of the raw bits with that coefficient bit present, the constant bit, and the previous unary carry signals. At the unique bit for $D$ add all $`m_J`$ remaining output signals. Pass every second position of the sorted list, computing exactly the floor of its count divided by two. The full list length summed over all positions is $`O(N^2\log(2N)+m_J)`$ since carries shrink by a factor at least two at each step before new injections. Bitonic comparison cost is $`O((N^2\log(2N)+\sqrt A)\log^2(2N))`$. Together with the earlier gates this yields (19). In particular a raw signal of arbitrarily small positive advantage was never assigned an artificial unit price.

One could build separate votes for several cost guesses only with an additional argument combining their margins. Here the choices of the mixture, scaled sampling and all random roundings are shared by one threshold. This construction does not assume that formulas of different prices have comparable advantages or that the worst pair of laws is known to the circuit at evaluation.

## Controls

[Vote.lean](Vote.lean) checks the thinned mean, the two rounding choices, a level length bound by induction, the per-level sum of squared bounds, gap preservation and one exact carry identity. [vote.py](vote.py) checks 9,660 thinning cases. In 5,694 cases keeping all the rounded samples at their original weights would change the mean. It also checks 930 two-level compactions including partial groups, with bias in 832 if always keeping odd outputs. There are 31,365 checks of the gate and squared error budgets at schedules through $`2^{49}+1`$ and 64,560 exact positive carries. None of these finite tests proves the minimax, concentration or asymptotic estimates.
