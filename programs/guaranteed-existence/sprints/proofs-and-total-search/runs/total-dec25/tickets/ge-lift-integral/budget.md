# The integral budget relaxation reaches the old leading value

LIFT · candidate obstruction to transferring a lower bound · [model and notation](integral.md)

**Claim.** Keep one shared integral list, arbitrary nonnegative weights summing to one, and the original TV constraint. Relax visible quadratic representability to the cap and disagreement inequalities specified below. The optimal leading coefficient for this relaxation is exactly $`7/150`$. Even fixing both counts modulo four within each main support, and requiring its pairs to determine the two subblock parities at every disagreement, is compatible with equality.

The example uses one law per length and ordinary weighted uniform components on sets. It simultaneously passes these tests after many restrictions and every real quadratic exponential tilt of each label. Its main labels fail the [conditional rectangle test](rectangles.md), and [every genuine list near this law is exponentially large](distance.md). Consequently the example does **not** assert equality for genuine lists. It isolates what the inequalities lose even after imposing integrality and matching all the words.

## Exact tests being retained

Use $k$ independent free signs, with $`\lceil10\log_2 n\rceil\le k\le 2n`$. Substitute into the original signs by constants or signed copies of these signs, using each parameter at least once. This is injective. It allows ordinary coordinate restrictions as well as identifications. Test the two inherited products $X,Y$ when they reduce to signed products on disjoint, nonempty parameter sets. Also test each single inherited product $X,Y,XY$ when nonconstant, with no disjointness requirement on the other products in this case.

Write $`s_a`$ for the lengths of the one or two active blocks, $l$ for the number of unused parameters and $`M=2^k`$. A cell $F$ prescribes the tested signs. A mask $g$ meets each active block evenly and can act arbitrarily on unused parameters. Let $`d_a`$ be its sizes on active blocks. Write

```math
 R=2^l\prod_a B_{s_a},\qquad
 W_g=2^l\prod_a B_{d_a}B_{s_a-d_a}.
```

Use the following tests **per label**, for all such substitutions, cells and masks. Let $v$ be the restricted weighted label multiplied by any exponential of a real quadratic on the parameters. For every cap $`t\gt0`$ require

```math
 \begin{aligned}
 &\sum_{x\in F}\min(v_x,t)-\sum_{x\notin F}v_x\le tR,\\[0pt]
 &\sum_{x\in F}\min(v_x,t)\min(v_{x^g},t)
       -\sum_{x\notin F}v_x v_{x^g}\le t^2W_g .
 \end{aligned}
 \qquad (14)
```

These are necessary for genuine labels. The first is the receiving price with unused signs fixed and then summed out. For the second, bound the clipped product by the clipped paired weight. Its exponent separates across the cut. Fixing the unused signs, apply the [product step](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/induction.md#the-product-step-from-a-row-estimate) and the already proved price to the two factors, allowing empty blocks. This also works for the empty and full masks since here the price is available in all dimensions. Sum over the unused signs. Continuity covers limits. The first original-cube inequality alone gives the lower bound by (2).

The examples below even satisfy the stronger **count** tests at every strict quadratic threshold $T'$ on the parameters. For $A$ the restricted support define $`A_g=\{x:x,x^g\in A\}`$. The tests are

```math
 |T'\cap F\cap A|-|T'\cap F^c\cap A|\le R,\qquad
 |T'\cap F\cap A_g|-|T'\cap F^c\cap A_g|\le W_g .
 \qquad (15)
```

For weighted uniform components these imply (14). Clip both the positive and negative sums of the weights, using the product weight for the pair and the larger cap comparison on the positive side. Integrate their strict superlevel sets to $t$ and $`t^2`$ respectively. On the support the log weight is quadratic after a tilt, and the paired log weight is quadratic as well. This argument uses (15) only for the examples. No general two-block quadratic threshold theorem is assumed.

## The common integer list

For all sufficiently large $n$ define

```math
 \xi=n^{-1/4},\quad d=(4/225)(1-\xi),\quad p=2/9-2d,\quad
 (a_1,a_2,a_3)=(1/3+d,1/3,1/9),\quad
 J=\left\lceil\frac{p T}{4(1-\xi)}\right\rceil,\quad
 B=\lceil n^{4/5}\rceil .
 \qquad (16)
```

Here $B$ is a bucket count. All random choices are in the existence proof. They are fixed once before using the list and have no role in sampling from it.

* There are $4J$ main labels. In the heavy cell, each of the two negative counts is either zero or two modulo four. Assign $J$ labels to each of the four resulting classes.
* In addition, there are $B$ labels for each of three partner groups. Start with every component weight vector zero. Independently at every heavy word choose one of the following outcomes, of probabilities $`d,p,a_1,a_2,a_3`$, which sum to one. A hole gets zero. A main word gets mass $h$ from just one uniform main label of its class. A word assigned to partner group $i$ gets mass $`h/9`$ from each of nine **distinct** labels drawn uniformly in that group.
* At each word of $C_i$ choose only labels of group $i$, uniformly without replacement, each again giving $`h/9`$. Use three labels for $C_2$ and one for $C_3$. For $C_1$ use three plus a Bernoulli variable of mean $9d$. Make all choices independently across words.

The expected unnormalized total is one. Expected deletion from $P$ is $`Hd=\epsilon(1-\xi)`$ in the heavy cell, and expected addition is the same in the first light cell. By independence, with probability tending to one both differ from their means by at most $`n^{-2}`$ since the variances are $`O(1/m)`$. Divide every label by the same total, a factor $`1+O(n^{-2})`$. The sum-norm change is at most $`2n^{-2}`$ and TV is at most $`1/100`$ eventually. The masses of the resulting vectors are the normalized label probabilities, each component being uniform on its support. Empty labels could be omitted. Thus

```math
 K\le4J+3B,\qquad b_n^2(4J+3B)\longrightarrow7/150 .
 \qquad (17)
```

For a pair of main hits at disagreement $g$, in each original block the negative count on the changed sites equals half the number of changed sites **modulo two**. This follows by subtracting the two counts modulo four. The orientation condition holds simultaneously on every mask of each main label.

## Uniform concentration over tests

For a fixed test in (15), a single count difference is a sum of independent variables of range length at most one. For nonempty $g$ group the pairs into $M/2$ unordered pairs of words. Each term then has range length at most two, independently across pairs. For $`g=\varnothing`$ the counted event is a single support membership. The probability of a deviation from expectation larger than $`M/n^3`$ in either direction is at most $`2\exp(-M/n^6)`$. This follows from the centered log moment bound $`z^2(b-a)^2/8`$ for a variable in $`[a,b]`$, obtained by integrating its tilted variance, and exponential Markov.

There are at most $`(M+1)^{1+k+\binom k2}`$ strict quadratic threshold sets. Perturb the constant downward to break ties. The regions of the $M$ evaluation hyperplanes in coefficient space number at most the binomial sum through its dimension, by adding hyperplanes one at a time. Listing subsets with padding gives the stated bound. Across all $k$, substitutions, cells, masks, thresholds and label choices the total number is at most $`\exp(O(n^3))`$. Since $`M\ge n^{10}`$, all errors are at most $`M/n^3`$ simultaneously with probability tending to one.

## Main labels

For any given main label, at a permitted word its support probability is $`p/J\le4(1-\xi)N/m=16(1-\xi)b_n^2`$. The permitted words must be in its specified class. At two distinct words the probabilities multiply. For the single-product tests even ignoring the classes suffices. We have $`R/M\gg n^{-1/2}`$, $`W_g/M\gg n^{-1}`$ by the central binomial bound, while the support probability is $`O(n^{-1})`$ and the probability of both memberships is $`O(n^{-2})`$ for a nonempty mask. For the empty mask use $`W_\varnothing=R`$.

Now consider the two-product tests. It suffices to bound **all** hits and pairs of hits, ignoring the threshold and all negative terms. The only contributing cell is the inherited heavy cell. For the single count, if either $`s_a\lt\sqrt n`$ then $`R/M\gg n^{-3/4}`$, which suffices. Otherwise the fraction of the whole parameter cube in the prescribed modulo-four class is $`1/16+O(2^{-\sqrt n/2})`$. This estimate and its pair version are proved just below. Consequently the expected count is at most

```math
 M(1-\xi)b_n^2(1+O(2^{-\sqrt n/2}))\le(1-\xi/2)R ,
```

since each $`s_a\le n`$ and $b_s$ is nonincreasing. The empty mask again has this budget.

For a nonempty mask, if any $`d_a,s_a-d_a`$ is smaller than $`\sqrt n`$, then $`W_g/M\gg n^{-7/4}`$ and the crude pair bound suffices. Otherwise the fraction of words whose two endpoints are in the specified class is $`1/64+O(2^{-\sqrt n/2})`$. The expected number of pairs is at most

```math
 4M(1-\xi)^2 b_n^4(1+O(2^{-\sqrt n/2}))\le(1-\xi)W_g .
```

Indeed $`b_j=\sqrt{2/(\pi j)}(1+O(1/j))`$ for either parity, so $`b_{d_a}b_{s_a-d_a}\ge 2b_n^2(1-O(n^{-1/2}))`$ by $`d_a(s_a-d_a)\le n^2/4`$. All these margins absorb the uniform count error.

**The two class frequencies.** Use input bits for negative signs. After substitution the two negative counts are integer affine forms $`L_1,L_2`$ in the parameter bits, modulo four. Their coefficients are odd precisely on the corresponding active sets. On an active parameter of one, the other has even coefficient. Expand a residue indicator using the four powers of $`\mathrm i=\sqrt{-1}`$. In the single count calculation the zero frequency contributes $`1/16`$. If some frequency is odd, every bit on that active set supplies factor of magnitude $`2^{-1/2}`$. Nonzero all-even frequencies cancel by an active bit.

For the pair use four frequencies $`u_a,v_a`$ modulo four for $`L_a(x),L_a(x^g)`$. On the flipped and unflipped sides the coefficients of the original bit are multiplied by $`u_a-v_a`$ and $`u_a+v_a`$ respectively. If some multiplier is odd, the same attenuation applies. Otherwise a multiplier equal to two gives exact cancellation by a bit of the associated active set on that side. The surviving choices are $`(u_a,v_a)=(0,0),(2,2)`$ in each block. They contribute one each before division by $`4^4`$ because the mask preserves both original parities and both residues are prescribed equally at the two ends. This gives $`4/4^4=1/64`$.

## Partner labels

The inclusion probability of one group $i$ label is $`\rho=9a_i/B`$ on **both** $C$ and $C_i$, and zero elsewhere. For one product ignore restrictions on the support and use the crude upper counts $`M\rho`$ and $`M\rho^2`$ on nonempty masks. They fit with slack as above since $`\rho=O(n^{-4/5})`$.

For two products, any threshold $T'$ has counts on the inherited cells $C,C_i$ differing by at most

```math
 M D_*,\qquad D_*=\sum_{a:\text{the prescribed products differ on block }a} b_{s_a}.
 \qquad (18)
```

To see this for a single changed block, fix all other parameters, and use the parity discrepancy estimate below. If both change, pass through an intermediate cell and use the triangle inequality.

At a fixed cell $F$ the expected left side of (15) is nonpositive unless $F$ is one of $C,C_i$. For those two cells the expected excess is at most $`M\rho D_*`$ for the first test and $`M\rho^2 D_*`$ for the second with nonempty mask, by the single-block comparison and a path of one or two changes. These are $o(R)$ and $`o(W_g)`$ uniformly. Indeed

```math
 \frac{D_*}{b_{s_1}b_{s_2}}=O(\sqrt n),\qquad
 \frac{D_*}{\prod_a b_{d_a}b_{s_a-d_a}}=O(n^{3/2})
```

by $`b_v=\Theta((1+v)^{-1/2})`$. Thus all partner budgets also absorb the concentration errors. This proves simultaneous feasibility.

**Single-block discrepancy used here.** On $s$ free signs, a strict quadratic threshold has positive-set parity sum of magnitude at most $`B_s`$. For odd $`s=2j+1`$, if fewer than $`\sum_{i=0}^{j-1}\binom si`$ errors occurred when the polynomial sign predicts parity, a nonzero multilinear polynomial of degree at most $`j-1`$ could vanish on them by dimension. After tie removal, its square times the threshold polynomial would have positive parity correlation but degree at most $`2j\lt s`$. This contradicts character orthogonality. Compare both orientations and count agreements. For even $s$ fix one sign and double the odd bound. Lengths one and two are immediate. This is the parity argument of Aspnes, Beigel, Furst and Rudich, [author text, Theorem 2.2 and Lemma 2.3](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf).
