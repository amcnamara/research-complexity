# Charging every bit of a parallel list

The [common restriction](restriction.md#model) yields a complementary estimate when the number $r$ of parallel comparisons grows, or when the gaps take few scales. A direct product calculation does not need the decoder to be fixed in advance. Both results apply to two questions.

## An unsigned bound for arbitrary decoding

Use $r\ge1$ separately promised boards, with normalized scores $`z_i=2d_i-1`$ of activity at most $`K_i`$ for $`1\le i\le r`$. For strict word comparisons use the doubled terms and negative constant as before. These are worst-case caps on all sparse inputs. The signs can be unrelated. The same oracle, arbitrary physical reuse and exposed setup are allowed. A deterministic decoder can read the entire visible description, the answers and the supplied faces, and make its own membership queries. Let $q$ cover setup and any one unit evaluation, and $b$ cover setup and any one decoder branch, clocking arbitrary answers. Pad shorter lists by constant scores when necessary.

For each $i$ take the set $`J_i`$ of dyadic indices $j$ occupied by $`2^j\le |z_i|\lt 2^{j+1}`$ somewhere on this domain. The analysis may know these sets nonuniformly. The full range $`0\le j\le\lfloor\log_2 K_i\rfloor`$ always suffices. Put $`l_i=|J_i|`$. Take $e$ the smallest positive even integer with $`3^e\ge 2r`$ and define

```math
 W_i^\sigma(z)=\prod_{j\in J_i}(2^j+\sigma z)^e,\qquad
 \sigma\in\{-1,1\}.
```

For the correct sign of $z$, the weight is positive. The wrong weight is nonnegative and at most $`3^{-e}`$ times the correct one. Indeed the factor at its own scale has absolute ratio at most $1/3$, and all the rest at most one. Given the vector of true signs $s$, let $`D_X(\sigma)\in\{-1,1\}`$ denote the decoder run with the proposed sign vector, using sign $1$ for even parity. Then

```math
 P(X)=\sum_{\sigma\in\{-1,1\}^r}D_X(\sigma)
                   \prod_i W_i^{\sigma_i}(z_i(X))              \qquad (1)
```

has the sign of $`D_X(s)`$. Relative to the weight of $s$, the weight of all other patterns together is at most $`(1+3^{-e})^r-1\lt1`$, by the binomial theorem and the geometric series at $1/2$. This works even if every wrong branch gives the opposite answer. All scores are integers and $`|P(X)|\ge1`$.

This uses the classical rational approximation idea for PP closure. Compare Fortnow and Reingold, [Lemma 4.1, Lemma 5.3 and Theorem 5.4](https://lance.fortnow.com/papers/files/pptt.pdf#page=5). Here the resource is **actual active units after expansion**, and each candidate unit pays only for its own guessed decoder branch. General PP closure supplies no polynomial cap on this number.

Expand (1) by indexing one proposed sign vector, and in every factor choosing one of the constant copies or one signed input unit. Repeated uses have separate choices and a product of active signs is one sign. This is an accounting argument even when many choices use the same physical gate. The query cost per expanded unit and total activity satisfy

```math
 q_*= b+qe\sum_i l_i,\qquad
 K_* \le 2^r\prod_i\prod_{j\in J_i}(K_i+2^j)^e
     \le 2^r\prod_i(2K_i)^{e l_i}.                             \qquad (2)
```

There is no factor $`2^r`$ in the query count. A single word fixes its proposed answers, so the decoder only takes that branch. The bound is valid for varying prints since unit addresses may be padded and setup recomputed. No expansion needs to be printed by the original reduction.

For $`\delta=nq_* /(M-n)\lt1`$, parity forces

```math
 \boxed{\displaystyle
 n\log_2 3+2\log_2(1-\delta)
       \le r+e\sum_i l_i\log_2(2K_i)}.                          \qquad (3)
```

Indeed, on any $n$-set $A$ use the [parent signed functional and equation (3)](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/weights.md#a-single-signed-test-on-each-restriction). Its alternating weights of total absolute value $`3^n`$ agree in sign with every value of $P$, giving at least $`3^n`$. To recall the upper bound, for positives $U$ and negatives $V$ of any leaf the absolute test is $`[U\subseteq A]2^{|V\cap A|}`$. Conditional on $`U\subseteq A`$, expand the power as a sum over subsets of $V$. Terms with subset size $j$ sum to at most $`\delta^j`$ by sampling without replacement. The conditional probability the leaf actually fires is at least $`1-\delta`$. Summing absolute contributions over the nonzero leaves therefore gives expectation at most $`(1-\delta)^{-2}K_*`$. Combine with (2). This application does not assume the polynomial caps for a single comparison survive (1).

### Consequences

* For two boards $e=2$. If $`K=\max_i K_i`$ then $`n\log_2 3+2\log_2(1-\delta)\le 2+4\log_2^2(2K)`$. Thus for subexponential query cost and $`M=4^n`$, the worst individual cap is at least $`2^{(\sqrt{\log_2 3}/2-o(1))\sqrt n}`$. This constant uses a cap at every input, whereas the common restriction gives a lower bound on **average activity at size** $n$.
* For bounded $`l_1+l_2`$, even with varying magnitudes and signs inside a scale, one cap must be $`2^{\Omega(n)}`$. More generally a possible pair with polynomial caps in $m$ and $`n=\omega(\log m)`$ needs $`l_1+l_2=\Omega(n/\log m)`$. It also needs both answer bits to depend on identities by [the layer test](layers.md). Large cancellation alone does not establish sufficiency.
* For $r$ polynomially many questions of polynomial individual cost in $m$ and $`n=\omega(\log m)`$ the necessary tradeoff is $`r\log(2r)=\Omega(n/\log^2 m)`$. In particular $`r=\Omega(n/\log^3 m)`$. Asking every cutoff uses $n$ questions. For $`n=m`$, any polynomial power saving in this list length fails in the oracle model. These assertions concern nonadaptive threshold calls. Adaptive membership probes are already charged. They do not extend to an adaptive choice of the next threshold.

## A two-board upper bound below the one-board price

For $`k=|X|`$, set $`a(k)=\Re(\mathrm i^k)+\Im(\mathrm i^k)`$, $`b(k)=\Re(\mathrm i^k)-\Im(\mathrm i^k)`$, where $`\mathrm i^2=-1`$. They are signs with period four, and $`a(k)b(k)=(-1)^k`$. To represent each sign as a sum, replace $`\mathrm i^k`$ by $`(\mathrm i-1)^j`$ in the two formulas to get integer coefficients $`u_j,v_j`$. The binomial theorem gives

```math
 a(k)=\sum_{j=0}^k\binom kj u_j,\qquad
 b(k)=\sum_{j=0}^k\binom kj v_j,\qquad
 \max(|u_j|,|v_j|)\le\sqrt2\,2^{j/2}.
```

Take one signed word for each copy of a marked subset with the indicated integer multiplicity, including the empty subset. Each word has a strict sorted list, size, unique padding and copy number. Comparisons and membership tests use polynomial print and queries, since each list has at most $n$ entries of $`2n`$ bits at $`M=4^n`$ and each coefficient has $`O(n+1)`$ bits. One may use a table generated by the integer recurrence for multiplication by $`\mathrm i-1`$. The common unsigned upper bound is $`\sqrt2(1+\sqrt2)^k`$ per comparison. The bits differ exactly on odd inputs.

By [the signed seam layout](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#to-a-board), three pairs per active word, one negative bias pair and the fixed exterior face give $`d_i=3z-1`$ for a word sum $`z=\pm1`$, and $`F_i\le6\sqrt2(1+\sqrt2)^k+3`$. There is a single occupied box in each half and both charges are nonzero. Use $`t=2,R=0`$ and supply the fixed exterior face on each board if requested. The two normalized board scores are $3,-9$ according to the word sign. This is a genuine improvement in exponential base over the $`3^{n+1}-2^{n+1}`$ one-board extremum, using ordinary symmetric subset weights and XOR. Neither upper bound is a polynomial-face reduction for superlogarithmic $n$. The XOR product lower bound $`3^{n/2}`$ on the larger top activity on good restrictions leaves a gap even for this decoder.
