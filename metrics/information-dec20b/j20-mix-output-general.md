# A subexponential single-RBM conversion for general hidden Markov output laws

MIX · `j20-mix-output` · 20 December 2026. General argument following the [unifilar subcase](j20-mix-output.md) at `86acc4366`. Hand proof. Independent review and priority open.

## Statement

Fix a positive integer $q$. A source has initial row $`\pi`$ and nonnegative $`q\times q`$ matrices $`T_i(y)`$, $y$ in a finite alphabet at time $i$, with $`\sum_y T_i(y)`$ row stochastic. An entry is the joint probability of emitting $y$ and entering the column state given the row state. Thus

```math
 P(x)=\pi T_1(x_1)\cdots T_n(x_n)\mathbf1.
```

For binary alphabets and any fixed $`0\lt\epsilon\lt1`$, including $`1/32`$, **one binary restricted Boltzmann machine** on the same $n$ visible bits has whole-word TV error at most $`\epsilon`$ and

```math
 \log(m+1)=o(n),\qquad \max |W_{ij}|=O(n),\qquad \max |b_j|=O(n^2). \qquad (1)
```

Here $m$ is the number of binary hidden units, $W$ the interactions, $b$ the hidden biases and the visible biases can all be zero. The visible law has log score $`\sum_{j=1}^m\log(1+\exp(b_j+W_j\cdot x))`$ up to normalization. There is no external random model selection. The bound is uniform over the source including time and horizon dependence, zeros and arbitrarily small probabilities. Assume the entire law specification is known, real parameters and free design. This is an existence theorem. It supplies no rate for the little-oh, no polynomial width guarantee and no efficient learning or sampling algorithm.

We prove a stronger intermediate statement. Call a log score of arity $d$ a finite sum of arbitrary real functions, each depending on at most $d$ specified positions. Count positions even when their alphabets differ. Write $`a_q(n,\eta)`$ for the least $d$ allowing normalized exponentials of such scores to approximate **every** source above within sum of absolute differences $`\eta`$, over arbitrary finite alphabets. Full arity works by smoothing. Then for each fixed $`q,\eta\gt0`$,

```math
 a_q(n,\eta)=o(n).\qquad (2)
```

The proof of (2) does not bound scalar coefficients or numbers of terms. A final compactness argument at a fixed block count prices both resources for (1). All score arities below include any one-position base measures. We may restrict each alphabet to symbols of positive uniform-row mass. To restore deleted symbols add a finite, sufficiently large negative unary penalty there and extend all other tables arbitrarily. We keep strict error slack.

## A quantitative alternative on an interval

For each position define row emission probabilities $`p_{is}(y)=\sum_t T_i(y)_{st}`$, their arithmetic mean $`r_i(y)`$ over $s$, their geometric mean $`g_i(y)`$, and

```math
 h_i=1-\sum_y g_i(y)\in[0,1].
```

For an interval let $`M(x)`$ denote its matrix product, $`Z(x)`$ its sum of entries and $`R=\prod_i r_i`$ its product reference. We use two facts.

* For each $`\zeta\gt0`$ there is $`B(q,\zeta)`$ such that if $`\sum h_i\ge B(q,\zeta)`$ and $`q\ge2`$, one can replace $`M(x)`$ by nonnegative matrices of **nonnegative rank at most $`q-1`$**, with summed entrywise absolute error over all words less than $`\zeta`$.
* If $`\sum h_i`$ is bounded by a fixed constant, $`M/R`$ can be approximated in entrywise mean under $R$ by a bounded continuous function of a fixed number of finite-state computations and additive scores along them. These scores are tight under $R$. The approximation tolerance is arbitrary and fixed.

The first assertion is about sums over the interval's words. It does not require closeness on every individual word.

### Large loss and the endpoint matrix

Fix $x$ with $`Z\gt0`$. Start uniformly before the interval and condition on this word. The posterior path is Markov, by factoring the product with the fixed observations. Its endpoint joint matrix is $`J=M/Z`$. Suppose the entrywise $`\ell_1`$ distance of $J$ from the cone of sums of at most $`q-1`$ nonnegative rank-one matrices is at least $`\delta`$, where $`0\lt\delta\lt1`$. Denote the hidden path by $`S_0,\ldots,S_l`$. At every cut $i$ we have

```math
 J=\sum_s \Pr(S_i=s\mid x)\,u_i(s)v_i(s)^\top ,
```

where $`u_i(s)`$ and $`v_i(s)`$ are the two endpoint conditional probability columns given $`S_i=s,x`$. Deleting a term shows every state has mass at least $`\delta`$. Replacing one $`u_i`$ by another and merging the terms shows distinct $`u_i`$ at a cut have $`\ell_1`$ distance at least $`\delta`$.

Under this posterior law, $`u_i(S_i)`$ is a reverse martingale, since it equals the conditional expectation of the initial state indicator vector given the suffix of states. Thus

```math
 \sum_{i=1}^l \mathbb E\|u_{i-1}(S_{i-1})-u_i(S_i)\|_2^2\le1.
```

At step $i$ the edges across which the two $u$ vectors are at $`\ell_1`$ distance less than $`\delta/3`$ form a partial matching by separation at both ends. Write $`e_i`$ for the posterior probability of other edges. Then $`\sum e_i\le9q/\delta^2`$.

Write $`K_i`$ for the posterior row transition. Its permanent is the probability that independent draws from all rows have distinct destinations. Completing the partial matching to a permutation and using minimum state mass gives $`\mathrm{per}(K_i)\ge1-e_i/\delta`$. We also have a fixed positive bound at every step. In fact the joint matrix of the two neighboring states has nonnegative rank distance at least $`\delta`$ from the same cone, since stochastic maps from the two states to the endpoints contract entrywise $`\ell_1`$ and preserve the cone. Entries at least $`\delta/(2q^2)`$ must contain a perfect matching. Otherwise some set of rows has fewer neighboring columns than its cardinality by Hall's theorem. Those columns together with the remaining rows cover the retained entries by at most $`q-1`$ lines. Assign each retained entry to one covering line to get nonnegative rank at most $`q-1`$ after deleting less than $`\delta`$ mass. This contradicts the distance. Hence $`\mathrm{per}(K_i)\ge(\delta/(2q^2))^q`$.

Take $q$ independent posterior trajectories. Their probability of having distinct states at every cut is at least a constant $`c(q,\delta)\gt0`$. Indeed their initial distinctness probability is at least $`q!\delta^q`$, and the conditional factors are $`\mathrm{per}(K_i)`$. For $`e_i\le\delta/2`$ use $`\log(1-e_i/\delta)\ge-2e_i/\delta`$. There are at most $`18q/\delta^3`$ other factors. On the other hand, summing the original path weights over initial and successive permutations gives that same probability exactly as

```math
 \frac{q!\prod_i \mathrm{per}(T_i(x_i))}{Z(x)^q} \le\frac{q!\prod_i g_i(x_i)^q}{Z(x)^q} .
```

The common denominator is $`Z^q`$ since the uniform initial factors cancel. Consequently the sum of $Z$ over the words at distance at least $`\delta`$ is at most

```math
 (q!/c(q,\delta))^{1/q}\prod_i(1-h_i) \le (q!/c(q,\delta))^{1/q} e^{-\sum_i h_i}.
```

Use zero there and at $`Z=0`$, and a distance less than $`\delta`$ approximation to $J$ scaled by $Z$ elsewhere. Since $`\sum_x Z(x)=q`$, first make $`q\delta`$ small and then increase $B$. This proves the first assertion.

### Bounded loss and additive scores

Put $`Y_{is}=p_{is}/r_i`$. Under $`r_i`$, each ratio has mean one and lies in $`[0,q]`$. Pointwise $`\sum_sY_{is}=q`$. Applying the arithmetic-geometric mean inequality to the square roots gives

```math
 v_i=\mathbb E_{r_i}\max_s(Y_{is}-1)^2 \le 2q(1+\sqrt q)^2 h_i .
```

Indeed $`\sum_s(\sqrt{Y_{is}}-1)^2=2q(1-q^{-1}\sum_s\sqrt{Y_{is}})`$ and the average square root is at least $`g_i/r_i`$. Thus $`\sum v_i\le V`$ for a fixed $V$.

Sample a deterministic next state for every time, state and symbol independently according to the conditional transition given that symbol. Use any successor at a zero row. For a fixed starting state and a fixed tape of these choices, let $`s_i`$ be the state just before symbol $i$ and set $`L=\prod_i Y_{i,s_i}(x_i)`$. The row of $`M/R`$ is the mean over tapes of $L$ times the terminal state indicator vector. This follows by summing paths on each input separately. For **every fixed tape**, predictability of $`s_i`$ and independence under $R$ give

```math
 \mathbb E_R L=1,\qquad \mathbb E_R L^2\le\prod_i(1+v_i)\le e^V .
```

Averaging a fixed number of independent tapes thus suffices for any fixed entrywise mean tolerance, by variance and averaging over $R$. Choose and freeze the tapes.

To make the features tight and finite, first choose a fixed upper cap $A$ on $L$, at mean cost at most $`e^V/A`$. For $`0\lt u\lt1/2`$ put $`Y'=\max(Y,u)`$, applied to all ratios. For each row $`\mathbb E_{r_i}(Y'-Y)\le4uv_i`$. Therefore replacing $L$ by $`L'=\prod_i Y'_{i,s_i}`$ before taking the same cap costs at most $`\mathbb E_R(L'-L)\le e^{4uV}-1`$. Choose $u$ small after $A$. Define the real feature

```math
 z=\log L'=\sum_i \log Y'_{i,s_i}(x_i).
```

Its second moment is uniformly bounded. On $`[0,q]`$, the functions $`|\log\max(y,u)-(y-1)|`$ and $`(\log\max(y,u))^2`$ are bounded by constants times $`(y-1)^2`$, by Taylor's theorem near one and compactness elsewhere. Subtract the predictable means of the log increments. The resulting martingale sum has second moment at most a constant times $V$, and the sum of the means has absolute value at most a constant times $V$. Our approximating matrix is continuous in these features and the terminal indicators, using $`\min(e^z,A)`$ times the indicator. It is uniformly bounded on all real $z$. This proves the second assertion.


## Two tools for score arity

**Recording deterministic paths.** We use the [finite-state product expansion](j20-mix-state-tilt.md) at `f6747332d`. Here are the details needed over arbitrary alphabets. For any fixed reference law and fixed $`\gamma\gt0`$, compute the states of a fixed number of deterministic tapes at every prefix by scores of arity $`o(n)`$, together with a nonnegative integer defect score of arity $`o(n)`$. The defect is positive with reference probability at most $`\gamma`$. Whenever it is zero all the state indicators are exact.

Indeed, for each requested prefix multiply its deterministic transition matrices in a balanced tree of branching $`b=\lceil C\log(2n)\rceil`$ and height $`l=\lceil\log_b n\rceil`$, padding by identities. Let $`D=q^q`$ and $`r=\lfloor(1-1/(2D))b\rfloor`$. At each node choose independent uniform default deterministic matrices $`A_j`$ and expand the ordered product of the $b$ computed child matrices $`P_j`$ as the product of $`A_j+(P_j-A_j)`$. Retain only terms using at most $r$ differences. On each fixed input the true children match at least $`b-r`$ defaults except with probability at most $`\exp(-b/(8D))`$ by the binomial lower tail. If the children are correct and this event of enough matches holds, the truncated product is exact. There are polynomially many nodes across all requested prefixes. Increase $C$, union bound, average over the reference and fix all defaults. The sum of squares of the entry residuals at each node against the full product of its computed children gives the defect. All matrices have integral entries and zero defect forces correctness from the leaves up. Arity adds under multiplication. Thus the computed entries cost at most $`r^l`$ and the defect at most $`2b r^{l-1}`$, both $`o(n)`$ since $`b^l\le bn`$ and $l$ grows on the order of $`\log n/\log\log n`$. Each feature $z$ above uses just one further unary lookup multiplied by each predicted state indicator, then summation. No bound on score magnitudes is needed here.

**Compact score fitting on a fixed product.** Fix $t$ positions with fixed finite alphabets, constants $`0\lt c\le C`$ and a probability product measure $`\mu`$ on those positions. Suppose $`c\le F\le C`$ admits a nonnegative matrix product representation with internal dimensions at most $d$ and nonnegative boundary vectors. For $`0\lt\tau\lt1`$ there is a real score $g$ of arity at most $`\max(1,a_d(t,\tau))`$ such that

```math
 \|g\|_\infty\le L,\qquad \mathbb E_\mu|e^g-F|\le 2\tau\,\mathbb E_\mu F .\qquad (3)
```

The same finite $L$ works for all the stated $`F,\mu`$ with these dimensions and bounds.

To see this, multiply each local matrix by the corresponding mass under $`\mu`$ and normalize the resulting product to the law $`\mu F/\mathbb E_\mu F`$. This is a source with $d$ states. Indeed compute the suffix total column at each cut, starting with the right boundary. Multiply each entry of a local matrix by the next suffix mass and divide by the preceding suffix mass in its row. Give zero-denominator rows arbitrary stochastic kernels. Weight the initial row by the initial suffix column and normalize. The weights telescope on possible paths and zero-suffix states are unreachable. Pad dimensions if needed. Applying the definition of $`a_d`$, take the log of the approximating probability, subtract $`\log\mu`$ on the product support by unary terms, and add $`\log\mathbb E_\mu F`$. Extend the unary terms finitely to zero-mass symbols. This gives (3) with $`\tau`$ in place of $`2\tau`$ and a potentially nonuniform bound on $g$.

The admissible arrays form a compact set. With counting measure the same normalization identifies them with arrays in the given box that are a bounded scalar times a $d$-state law. These laws are continuous images of products of finite probability simplexes. The family of $`\mu`$ is compact too. For each pair $`(F,\mu)`$ the chosen score still works with $`2\tau`$ on a neighborhood by continuity and $`\mathbb E_\mu F\ge c`$. A finite subcover gives $L$, which we take at least one.

## Induction on states

For one state the output is a product, giving (2). Suppose (2) holds for $`q-1`$ states. Take $`0\lt\eta\lt1`$, $`\tau=\eta/100`$ and any fixed integer $`K\ge2`$. All constants below may depend on these and $q$, uniformly in $n$, the kernels and the letter alphabets. We will show

```math
 \limsup_{n\to\infty}\frac{a_q(n,\eta)}{n} \le\frac{1+2\max(1,a_{q-1}(K+1,\tau))}{K} .\qquad (4)
```

The essential point is that the accuracy on the right is independent of $K$.

### Where to reduce rank

Split into $K$ nearly equal cells. Set $`B=B(q,\zeta)`$ for a small positive tolerance $`\zeta`$ chosen below. In each cell of total loss $`\sum h_i\ge KB`$ take a separator consisting of one of its $K$ nearly equal subcells of loss at least $B$. The total number of positions in separators is at most $`n/K+2K`$. Replace each separator matrix by its nonnegative rank at most $`q-1`$ approximation above.

The gaps before, between and after separators each comprise at most two short ends from the cut cells and one core of consecutive uncut cells. Each end has length at most $`\lceil n/K\rceil`$ and each core has total loss at most $`K^2B`$. Empty pieces are allowed and have identity matrix. Without separators there is just one core.

Use a reference probability $`\mathcal R`$ independent across pieces. On each core use $R$, and on each short end and separator use $`Z/q`$ on the whole piece. These last measures need not be product internally. Restrict to their supports for now. Each original matrix divided by its reference has integrated row sums one. Each short-end density matrix has entries at most $q$. Each separator replacement divided by its reference has entry sum at most $2q$, since its approximation to $J$ has entry sum at most $`1+\delta`$ or is zero. Write the latter density matrix as $`A B'`$ with inner dimension $`q-1`$. Normalize each row of $`B'`$ to be a probability, absorbing its sum into the corresponding column of $A$ and using an arbitrary probability at unused rows. Both factors now have entries at most $2q$.

Replace each core density matrix by the bounded function of its tapes and features proved above, with total entrywise mean error less than $`\zeta`$. These choices can be made simultaneously. Indeed for a random matrix $N$ put

```math
 \|N\|_*=\max_s\mathbb E\sum_t |N_{st}|.
```

This norm is submultiplicative for independent matrices by conditioning. For each changed piece the error in this norm is at most $`\zeta`$ and its new norm at most $`1+\zeta`$. Telescoping bounds the integrated error in the scalar contraction by $`(1+\zeta)^{2K+1}-1`$. Choose $`\zeta`$ first so this is less than $`\tau/2`$. Only after this choice are the fixed core loss bound, tape counts, caps and floors needed.

Finally quantize both separator factors and the short-end densities on a sufficiently fine fixed mesh and add a tiny positive constant to every entry of those matrices and of the core approximants. This preserves the separator factorization. The additional scalar error is less than $`\tau/2`$ by uniform continuity of the finite contraction on bounded boxes, with the initial probability row and terminal ones unchanged. The resulting scalar $F$ satisfies for fixed positive $`c,C`$

```math
 c\le F\le C,\qquad \mathbb E_{\mathcal R}|F-P/\mathcal R|\le\tau,\qquad \mathbb E_{\mathcal R}F\le1+\tau .\qquad (5)
```

The pointwise box holds for all patterns of quantized types, all choices of terminal states and all real core features. Uniform positivity follows by taking one path from an initial state of mass at least $`1/q`$. The original law vanishes outside the reference support.

### Fitting one score

Fix the separator types, core terminal states and real core features $`z\in\mathbb R^p`$. Regard the pair of short-end types in each gap as one letter. Its alphabet size is bounded independently of $n$. Under $`\mathcal R`$ these letters have a product law $`\mu`$ independent of the fixed records. The matrix product for $F$ on these letters has internal dimensions at most $`q-1`$, cutting each separator between $A$ and $`B'`$. With one gap it is a one-letter array. Pad to $`K+1`$ letters by trivial positions. Apply (3) with $`d=q-1`$, including the conditional mass $`\mathbb E_\mu F`$ in its error bound. There is no division of the global budget by a small probability of seeing a record. All alphabet sizes may be padded to fixed bounds, using copies of types and zero probabilities. The bound $L$ is uniform over the records.

We explain why the selected scores can be combined at the required arity. In this step use true records first. Fix $`\gamma\gt0`$ with $`3\gamma(C+e^L+1)\le\tau`$. Add a dummy zero coordinate if needed to have $`p\ge1`$. Choose $T$ so $z$ lies in $`[-T/2,T/2]^p`$ except on reference mass at most $`\gamma`$, by the second moment bounds. For fixed separator and terminal records the arrays $F$ are uniformly continuous in $z$ with a common modulus, by the capped exponentials and bounded contraction. Use a shifted grid of fixed mesh so small that on each cell the variation of $F$ in sup norm is at most $`\tau c/10`$. For each cell meeting $`[-T,T]^p`$ use a score from (3) at one representative, for each discrete record pattern. By triangle inequality the integrated error over the short ends at any point of this cell is at most $`3\tau\mathbb E_\mu F`$ at that point.

Interpolate the scores continuously in thin strips around the grid boundaries, leaving them unchanged elsewhere. For instance use the product of one-dimensional weights that switch linearly between adjacent cells, extending the grid of representatives one cell past the box. A common shift vector keeps the reference mass of all strips at most $`\gamma`$ by averaging the shift in each coordinate over a mesh period. Indeed the probability for any fixed point is bounded by twice the strip half-width times $p$ divided by the mesh. Use a fixed sufficiently small half-width. The resulting arrays of scores are bounded by $L$, have the same arity in the short-end letters and are uniformly Lipschitz on the box by the bounds on the weights.

Apply tensor Bernstein approximation on the box, of degree $s$ in each coordinate, to these continuous scores. The error can be made at most $`\tau/2`$ with fixed $s$ by the Lipschitz bound and binomial variance. The polynomial is a sum of fixed basis polynomials times score arrays of the stated short-end arity. Outside the box its magnitude is at most $`L\max(1,\|z\|_\infty/T)^{ps}`$ by the absolute binomial sums in the rescaled variables $`(1+z_i/T)/2`$. Subtract

```math
 L\sum_{i=1}^p (z_i/T)^{2ps}
```

to keep the result at most $L$ globally and increase $s$ so that this subtraction costs at most $`\tau/2`$ on the half box.

Use the deterministic record computation with reference $`\mathcal R`$ and failure probability at most $`\gamma`$. Select the discrete terminal patterns by products of computed indicators, and the separator patterns by tables on the union of all separators. Substitute the computed features into the guarded polynomials. Subtract a sufficiently large multiple of the integer defect to keep the score at most zero wherever the defect is positive. Such a coefficient exists because the input space is finite, independently of the arity price. Denote the resulting score by $G$.

Outside the union of the three exceptional sets (large features, strips, defective records), $G$ differs from the selected cell score by at most $`\tau`$. For true records the union depends only on core positions, so integrating over short ends is legitimate. On the good set the integrated absolute error in fitting $F$ by $`e^G`$ is at most

```math
 \big(3\tau e^\tau+e^\tau-1\big)\mathbb E_{\mathcal R} F .
```

On the exceptional sets the error is at most $`\tau`$ in total by our choice of $`\gamma`$. Together with (5) the integrated error against $`P/\mathcal R`$ is below $`12\tau`$. Add $`\log\mathcal R`$ as a score, using each whole separator and each whole short end separately and each core position individually. Normalizing the exponential costs at most another $`12\tau`$ in sum of absolute differences since that bounds the mass discrepancy. Restore any excluded words of a piece by a large finite negative penalty on that piece and arbitrary finite extensions of tables. There is ample slack to stay below $`\eta`$.

In the arity count the union of all separators costs at most $`n/K+2K`$. Each term in the short-end scores uses at most $`\max(1,a_{q-1}(K+1,\tau))`$ letters of cost at most $`2\lceil n/K\rceil`$ each. The core terms and the defect have arity $`o(n)`$ because at fixed $K$ there are only boundedly many terminal indicators per pattern and the polynomial degree is bounded. Summing scores does not add their arities. The same bound covers all reference and support terms. This gives (4). Send $K$ to infinity after the limsup and apply the induction hypothesis to obtain (2).


## Paying for the binary conversion

Fix $K$ and split the binary word into $K$ consecutive blocks of length at most $`\lceil n/K\rceil`$. This is a new application of (2). Use the product reference $`\mathcal R`$ of block laws $`Z/q`$ on their respective supports. Divide each block matrix by its own reference. All entries are bounded by $q$. Quantize these matrices on a sufficiently fine fixed mesh and add a small positive constant to all entries, where the choices may depend on $`K,q,\epsilon`$. By the same finite contraction estimate as above, this gives a scalar density $F$ within $`\epsilon/10`$ integrated absolute error of $`P/\mathcal R`$. It is bounded above and bounded away from zero on all arrays of the resulting block types. It has nonnegative matrix product dimensions at most $q$.

Apply (3) on the $K$ type letters under their reference product law, with $`\tau=\epsilon/50`$. This gives a score $g$ bounded by a constant $L$ of arity $`a=\max(1,a_q(K,\tau))`$ in block types. Extend the type map to excluded block words by one of the existing types. Mix each reference block law with its uniform law with a fixed positive probability $`\lambda`$ so small that $`2K\lambda e^L\le\epsilon/10`$. Denote the resulting reference by $`\widetilde{\mathcal R}`$. Then

```math
 \sum_x |\widetilde{\mathcal R}(x)e^{g(x)}-P(x)| \le 2K\lambda e^L+2\tau(1+\epsilon/10)+\epsilon/10\lt\epsilon .
```

After normalization the TV is at most this sum. Each block log reference now has magnitude at most $`\lceil n/K\rceil\log 2+\log(1/\lambda)`$, even on previously impossible blocks.

The bounded score $g$ has a bounded local decomposition. Anchor each position at one fixed type, and expand the product over positions of the sum of the anchoring operator and identity minus that operator. Terms with differences at more than $a$ positions vanish on each original summand by its arity. Each of the at most $`2^K`$ remaining terms depends on at most $a$ blocks and has magnitude at most $`2^K L`$ by expanding the differences. Split these tables and the block log references into scaled copies of magnitude at most one, using in total at most $`C_{K,q,\epsilon}(n+1)`$ copies. Each has scope at most $`a\lceil n/K\rceil`$ visible bits.

The [finite local construction](j20-mix-rbm.md) at `cfa6f8543`, [checked at `4239468a3`](j20-check-rbm.md), realizes any such unit-bounded log table up to a constant by at most $`2^h`$ hidden units on $h$ bits, with zero visible biases, interactions $`O(h)`$ and hidden biases $`O(h^2)`$. Pad scopes to at least three with ignored existing visible coordinates for $`n\ge3`$. Constants can be discarded. Concatenate all these hidden units, since summing binary hidden bits independently adds their visible log scores. Thus

```math
 \limsup_{n\to\infty}\frac{\log(m+1)}n \le(\log2)\frac{\max(1,a_q(K,\epsilon/50))}K .
```

Here take $m$ minimal under common parameter caps of the indicated orders, available uniformly in $K$ since each copy has magnitude at most one and $`h\le n`$. Send $K$ to infinity in (2). This proves (1).

## Scope and comparisons

* The comparison fixes the law of the full visible word, the visible alphabet and the approximation metric. A sequential generator with boundedly many states can use fresh random hidden transitions at each step. Equation (1) rules out a necessary exponential number of hidden bits at fixed TV in converting these laws to a single RBM. It leaves the polynomial question open. The same order of total description length suffices in bits. Start at $`\epsilon/2`$ and round each parameter with absolute error at most $`\epsilon/(16(m+1)(n+1))`$. Each softplus is one-Lipschitz so the score changes by at most $`\epsilon/16`$ on every word, hence normalized ratios lie in $`[e^{-\epsilon/8},e^{\epsilon/8}]`$. This adds less than $`\epsilon/2`$ TV at a cost of $`O(\log((n+1)(m+1)/\epsilon))`$ bits per parameter. Construction time and the cost of obtaining samples remain separate issues.
* [The deterministic update argument](j20-mix-output.md) at `86acc4366` gives a quantitative rate for unknown start and deterministic successor given the emitted bit. Enumeration of all initial tapes would have a growing number of hypotheses for general updates. Here only bounded-loss regions need tapes. The proof uses the deterministic expansion from [`f6747332d`](j20-mix-state-tilt.md) there and a separate nonnegative rank argument on the other regions.
* [SYNTH](j20-synth-filter.md) at `2ac4a4120` uses [Golowich et al., Theorem 4.7](https://arxiv.org/pdf/2201.04735) for block observation laws separating every pair of prior beliefs by a fixed fraction of their distance. At fixed block length, number of states and observability constant, it gives at most $n$ log tables each on $`O(\log n)`$ consecutive bits of magnitude $`O(\log n)`$. This yields polynomial width by the same local conversion. Our scopes need not be consecutive and we impose no such separation. Low-loss tapes can carry state through long uninformative stretches.
* [Chen et al., Section III](https://arxiv.org/pdf/1701.04831#page=7) compare exact tensor network and RBM descriptions with specified architecture. [Martens et al., Theorems 9–10](https://proceedings.neurips.cc/paper/2013/file/7bb060764a818184ebb1cc0d43d382aa-Paper.pdf#page=8) use pointwise control of scores. Neither comparison supplies a fixed whole-law TV barrier for the unrestricted RBM here. [Alman and Williams, Lemma 3.2](https://arxiv.org/pdf/1611.05558v2#page=7) interpolate prescribed consecutive Hamming levels. The [IP tilt](j20-mix-ip-tv.md) checked at [`2be0debe5`](j20-check-ip-tv.md) treats a scalar sum. The path computations in (2) can depend on the order even at identical counts. The local archive and primary literature searches recorded for the first note yielded no direct resolution. Historical priority and independent review of this general argument remain open.


## Reproduction and limits

* [Python](j20-mix-output-general.py) enumerates hidden paths and tests posterior reverse martingale identities and the distinct-path probability by rational arithmetic on 1,022 possible words, with 419 impossible words handled separately. A determinant witness on 580 nonsingular cases checks 2,724 matching steps. The last four-state cyclic matrix has a row dependence but its four diagonal entries need four nonnegative rectangles, so ordinary rank alone cannot certify the required reduction. Another 600 deterministic tape rows test mean, second moment and flooring bounds.
* [Lean](j20-mix-output-general.lean) verifies a direct alternative to the split into small and large $`e_i`$. In `matchBound` put $`p_i=\mathrm{per}(K_i)`$, $`b=(\delta/(2q^2))^q`$, $`d_i=e_i/\delta`$ and $`D=9q/\delta^3`$. The conditional factors have product at least $`\exp(-D/b)`$. Both lemmas pass the pinned compiler at `--trust=0` with only `propext`, `Classical.choice` and `Quot.sound`. Their premises, posterior path arguments, compactness, score construction, induction and conversion are hand proofs. Neither the finite tests nor the Lean fragment constitute independent verification.
* The first falsification targets are the word-summed nonnegative rank drop and the arity bound (4) at a tolerance independent of $K$. Removing either uniformity would leave the claimed state induction unsupported. A stronger efficient or polynomial-width claim would require additional estimates.
