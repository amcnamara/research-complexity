# A constant menu of orders versus every common cut

**COINS · j20-coins-asymmetric · 20 December 2026.** The [ordered matrix test](j20-coins-asymmetric-matrix.md) leaves the possibility of optimizing the order once for the whole table. Here is a single sequence of targets which defeats **every** common order. A second specialization gives a finite-state comparison on the same paired alphabets at a fixed positive channel.

* For $`p=1/2+\delta\to1/2`$ from above with $`n\delta\to\infty`$, the targets are admissible bounded proper perturbations. A constant menu of orders with terms of dimension two describes them. For any common balanced cut, small fixed joint TV requires nonnegative width $`\exp(\Omega(n\delta))`$. In one prescribed order, even an order chosen to fit the target, unitary products need this much weight at arbitrary dimension. These are still hard simulation examples by the ordered test.
* For $`p=1/\sqrt2`$ and $`q=\sqrt2-1`$ there are full-support laws on $n$ six-valued letters with density in $`[1/2,3/2]`$ relative to a fixed iid law and **all proper projections exactly iid**. Choosing one of a constant number of orders from the first few symbols permits exact sampling with a constant number of states. Every common order requires $`\exp(\Omega(n))`$ states for sufficiently small **fixed whole-word TV error**. Even a common binary tree of nonnegative factors requires an edge this large. The marginal across each proper smaller word is particularly easy to sample.

This is a separation in states. Storing a state index in the common order costs order $n$ bits, with the matching upper bound from storing the word. We allow length-dependent order lists and transition tables in both models. The order list is fixed before sampling, and the short choice is retained as part of the state. Only the second specialization concerns exact stochastic sampling in constant state. The first concerns representing perturbations and how they test interactive simulation.

## Setup and group moments

Use independent fair signs $X$, and conditional independent ternary letters with probabilities $`P_x(0)=1-p`$, $`P_x(x)=p(1-q)`$, $`P_x(-x)=pq`$. Write $P$ for the reference pair law, $`P_x^{(n)}`$ for the row on a whole word and $`\pi`$ for the sign-word prior. A single visible site in the sampling result is **the pair** $`(X_i,Z_i)`$. The target is

```math
Q(x,z)=\pi(x)P_x^{(n)}(z)(1+h_x(z)/2) .\qquad (1)
```

Use the two involutions

```math
A=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
```

and matrices $`U_H(t)=\cos t\,I+\mathrm i\sin t\,H`$ with $`H=A`$ or $B$. At a blank take $`t=\pi_{\rm circ}`$, where $`\pi_{\rm circ}`$ denotes the circular constant. For the drifting case take the display angles in [the ordered test (3)](j20-coins-asymmetric-matrix.md#the-local-matrices). At the fixed channel take

```math
t_{x,x}=x\pi_{\rm circ}/4,\qquad t_{x,-x}=-x\pi_{\rm circ}/2 .
```

Indeed $`p(1-q)/\sqrt2=pq=1-p`$ in the fixed case. Thus in both cases the expected matrix given $x$ is zero. Each product below uses one matrix per site. We take $`h_x`$ to be the real part of the top left entry of the product, with the first site processed on the right. For any fixed input the choice of order and axes depends only on that input, so $`|h_x|\le1`$ and the conditional perturbation vanishes on averaging any one report coordinate. This proves the claimed projection and density properties.

Let the first $d$ sites, for a fixed $d$ chosen below, be selectors. Always process them first on axis $A$. Partition the remaining sites into $`2g`$ groups of sizes $l$ or nearly $l$, where $`g=\lfloor (n-d)/(2l)\rfloor`$ and the sizes differ by at most one. In the drifting case take $`l=\lceil K/\delta\rceil`$ with $K$ large and fixed. In the fixed case take $`l=1`$ (one group can have size two). Given the selector signs use one of $`2^d`$ permutations of the groups. Alternate axes $A,B$ in that order, using the same axis within each group. The choice uses all $d$ bits, so the index is uniform under the input prior.

For any fixed input, the sum $u$ of the angles on any subset containing at least an eighth of a group satisfies

```math
|\mathbb E e^{2\mathrm i u}|\le \zeta=1/2 .\qquad (2)
```

For the drifting case this follows by the single-letter second moment estimate in [the fixed-cut example](j20-coins-asymmetric-matrix.md#why-a-single-prescribed-order-cannot-cover-all-proper-arrays) and the choice of $K$. For the fixed case each letter has moment of modulus $`p(1-q)=\sqrt2-1`$. All expectations here are under the original row, even when some input letters select the permutation.

The covariance calculation needs a fixed component to avoid any lookahead in the sampler. For a full group the second-moment matrix of $`(\cos u,\sin u)`$ has least eigenvalue at least $`(1-\zeta)/2`$. Condition on all but the last pair of groups. The entering first column is a unit vector $`(a,b)`$ in $`\mathbb C^2`$. For independent last angles $u,v$ on axes $A,B$, the real part after both is

```math
\mathrm{Re}\left(e^{\mathrm i v}(a\cos u+\mathrm i b\sin u)\right).
```

Its four real coefficients on the two pairs of features have squared sum $`|a|^2+|b|^2=1`$. Thus uniformly at every input

```math
\mathbb E_{P_x^{(n)}} h_x^2\ge(1-\zeta)^2/4=1/16,\qquad \mathbb E_{Q(\cdot\mid x)} h_x\ge1/32 .\qquad (3)
```

In particular TV from the reference is at least $`1/64`$.

## One finite list works against all balanced cuts

A cut separates a set of sites $L$ from the remaining sites $R$, both of sizes at least $`n/3`$. Call a group left-heavy if at least one eighth of its sites belong to $L$, and define right-heavy similarly. For all sufficiently large lengths at least a fixed fraction of the groups are left-heavy and a fixed fraction right-heavy. For example both fractions are at least $`1/16`$, since groups have size at most twice their average and the fixed selector segment accounts for only $`o(n)`$ sites. The classes may overlap.

A uniform permutation of the groups has in expectation at least $`c g`$ adjacent ordered pairs (positions one and two, three and four, and so on) of a left-heavy then a right-heavy group, for an absolute $`c\gt0`$. Each pair draws two distinct groups. The probability of fewer than $`cg/2`$ such pairs is at most $`e^{-c' g}`$ for another absolute constant. Expose the permutation successively. Completions at two possible next choices couple by one transposition, changing the count by at most two, so the bounded differences inequality for the exposure martingale applies. Call a permutation good for a cut when it attains this lower count.

For $`M=2^d`$ independent permutations, the chance that at least half fail for a specified classification is at most $`2^M e^{-c'g M/2}`$. There are at most $`3^{2g}`$ classifications, independent of group size, since every group has at least one of the two marks. Fix $d$ sufficiently large once. A union bound gives a deterministic list for each sufficiently large length such that for **every** balanced cut at least half the indices are good. No efficient list construction is claimed. Under the input prior this is a lower bound on the probability of a good input for that cut.

## Four replicas on a split group

For fixed input let $D_x$ denote the matrix with entries

```math
D_x(a,b)=\sqrt{P_{x,L}(a)P_{x,R}(b)}\,h_x(a,b) ,
```

where the side probabilities are the two marginals of $`P_x^{(n)}`$. For every input selecting a good permutation,

```math
\|D_x\|_{\mathrm{op}}\le e^{-c''g} .\qquad (4)
```

Indeed the fourth power is at most $`\mathrm{tr}((D_xD_x^*)^2)`$, the mean of the product of $h_x$ on the four words

```math
(a,b),\quad (a',b),\quad(a',b'),\quad(a,b')
```

for independent draws of each side and its copy. Expand each real part by choosing the entry or its conjugate with weight half. For each of the sixteen patterns write $`\epsilon_j=\pm1`$ for the four signs, since the axes are real and conjugation negates the angle. The expectation of the product of entries is an entry of the product of expected four-fold matrices over groups, by independence under this row.

Write $`H_j`$ for an axis acting in factor $j$. For a left-heavy group on axis $A$, angles from $L$ shared by copies one and four give the factor

```math
\mathbb E\exp\left(\mathrm i u(\epsilon_1 A_1+\epsilon_4 A_4)\right).
```

Here $u$ is the angle sum on just its left sites. This operator is identity on the kernel of the sum and has norm at most $`\zeta`$ on the orthogonal complement by (2), since the other eigenvalues of the sum are $`\pm2`$. The other three factors for the remaining independent parts of that group commute with this sum and are contractions. If $T$ is the whole expected four-fold operator of that group and $`E=(\epsilon_1 A_1+\epsilon_4 A_4)/2`$, then

```math
\|Tv\|^2\le\|v\|^2-(1-\zeta^2)\|Ev\|^2,\qquad \|ETv\|\le\|Ev\| .
```

For a following right-heavy group on axis $B$ use $`F=(\epsilon_1 B_1+\epsilon_2 B_2)/2`$ and call its corresponding operator $S$. The commutator of $E$ and $F$ is $`\epsilon_1\epsilon_2 A_1B_1/2`$, half a unitary up to sign. In particular $`\|w\|/2\le\|Ew\|+\|Fw\|`$ for every $w$. Apply this to $`w=Tv`$. For unit $v$ the two norm losses together imply

```math
1-\|STv\|^2\ge (1-\zeta^2)(\|Ew\|^2+\|Fw\|^2) \ge (1-\zeta^2)\|STv\|^2/8 .
```

Each counted pair therefore has operator norm uniformly below one. All other groups and selector sites are contractions. Multiplying and then averaging the sixteen terms gives (4). Crucially no site on the smaller side of a split group was discarded from the product.

## Two lower bounds at fixed error

First consider representing $`h_x/2`$ by tests in the [ordered form (1)](j20-coins-asymmetric-matrix.md#what-is-being-represented) with a **single** common order. Its middle cut is balanced. Each term has weighted nuclear norm at most one, including arbitrary internal dimension. Test the approximation against $h_x$ only on good inputs. By (3) the resulting reference inner product before approximation is at least $`1/64`$. By (4) the absolute inner product after approximation is at most $`e^{-c''g}`$ times the maximum row weight. Mean absolute error at most $`1/128`$ therefore forces weight at least $`e^{c''g}/128`$. In comparison the fixed list gives total weight at most $M$ over orders by using the selector as an input multiplier. This proves the obstruction to optimizing a single order and explains the role of the sum-over-orders convention in that test.

Next let any nonnegative law $W$ approximate the joint target in TV. Suppose its matrix at a balanced cut of the paired sites has nonnegative rank at most $r$. For each $x$ set $`W_x(z)=W(x,z)/\pi(x)`$, a nonnegative array that need not have total one. It has nonnegative rank at most $r$ on the report cut by restriction. Set $`\Delta_x=\sum_z |W_x(z)-Q(z\mid x)|`$, with mean twice the joint TV.

Trim rows of the report matrix whose $`W_x`$ marginal exceeds twice the reference left marginal, and columns analogously, both tests made before deletion. The exact target has both reference marginals by properness. Thus the total removed mass is at most $`4\Delta_x`$, because each deleted side mass is at most twice its excess. In the restriction of the nonnegative decomposition to the retained rectangle, each remaining product $`a b^\top`$ has both marginals bounded by twice their respective reference probabilities. For a nonzero term this gives

```math
\left(\sum_i a_i^2/P_{x,L}(i)\right)\left(\sum_j b_j^2/P_{x,R}(j)\right) \le\frac{2\sum_i a_i}{\sum_j b_j}\frac{2\sum_j b_j}{\sum_i a_i}=4 .
```

Therefore the absolute sum of that product against $h_x$ is at most $`2 e^{-c''g}`$ for good inputs. By (3) and the trimming losses,

```math
1/32\le 5\Delta_x+2r e^{-c''g}
```

on good inputs. Averaging with their indicator yields $`1/64\le10\,\mathrm{TV}(W,Q)+2r e^{-c''g}`$. In particular at TV at most $`1/1280`$ we have $`r\ge e^{c''g}/256`$. The proof also applies when only the conditional arrays are supplied as nonnegative trains for each input, provided the cut is common and the errors are averaged under $`\pi`$. It uses no upper bound on the approximating density.

An order with $r$ stochastic states gives at most $r$ nonnegative products at its middle cut by summing over the boundary state. Here fresh private randomness is free and all persistent randomness is included in the state. The same factorization holds across an edge of a nonnegative tree tensor network, with the edge dimension in place of the number of states. A binary tree with single-site leaves has an edge with both sides of size at least $`n/3`$, for example by descending into a child with more than $`2n/3`$ leaves while possible and then taking the largest child. Hence these models obey the same lower bound for every chosen common structure.

## Exact sampler at the fixed channel

Store the $d$ selector signs and the current product of matrices, starting with the identity. The selector locations are read first. Up to the last site draw independent reference pairs. The selected schedule thereafter depends only on the selector signs, already known. At the last site draw its sign uniformly, then draw its conditional report letter by multiplying each of the three reference probabilities by the density in (1) evaluated at that completion. The probabilities sum to one by the zero matrix mean. The site choice is determined before this draw. Given the whole input, every preceding observation has its reference joint law and the final update supplies the exact density.

The register is finite independently of length. Up to scalar signs the generators are rotations by multiples of $`\pi_{\rm circ}/4`$ on $A$ and $B$. Conjugation permutes the six signed matrices $`\pm A,\pm B,\pm\mathrm i AB`$ by direct multiplication. A determinant-one unitary commuting with $A$ and $B$ is $`\pm I`$. Hence the generated group has at most $`2\cdot6!`$ elements. Transition probabilities, including the fixed algebraic constants in the last draw, are free as in the nonnegative stochastic comparison. Time is the prescribed step number. With a charged clock there is an extra factor of at most $n$ in the state count. No uncharged persistent coin or source of choices between orders is used.

The operational distinction is the ability to use an early finite observation to decide the order in which the remaining labelled sites are generated. This is unconditional sampling of the joint law. It does not give Bob the input or implement the earlier one-way simulation without paying for communication.

## Simpler control and external scope

The separation between a constant order menu and a common tree has an easier proof **without** the fixed conditional ternary restriction. This limits the external claim one should make for the construction. For four equiprobable letters viewed as two independent bits, pair two sites $`(a,b),(c,d')`$ with the sign

```math
(-1)^{b+d'+ac}.
```

It is proper on both sites and has weighted operator norm $`1/\sqrt2`$ across the two sites by the two-by-two sign matrix on $a,c$. Use an even number of nonselector sites, groups of size one and the same constant list argument to get many split pairs on most indices for any balanced cut. Choose the ordering by the first bits of the selector sites. Multiply the pair signs and the signs of the **second** selector bits. Adding half this product to one preserves every proper projection, including at the selectors. Sampling in the chosen order requires only the finite selector, a running sign and one unfinished pair. Conditioning on the selector letters, the weighted cut norm of the sign is at most $`2^{-s/2}`$ for $s$ split pairs by tensoring, with selectors contributing only a sign. The same trimming proof gives the fixed-TV lower bound. By contrast in the actual ternary rows for sufficiently small positive drift every unit-modulus proper array is a scalar product across sites by [the square test](j20-coins-asymmetric.md#unit-modulus-control). The ordered rotations realize a non-scalar test while keeping the projection constraints as the drift tends to zero.

[Zhang, Wang, Arenas and Van den Broeck, Restructuring Tractable Probabilistic Circuits, Theorem 3.8 and Definition 3.7](https://starai.cs.ucla.edu/papers/ZhangAISTATS25.pdf#page=4) give an exact construction for a **specified** target variable tree from a structured source and valid covers. Its state bound depends on the sizes of unions of cover labels. Our source uses a menu of orders and the proof gives a necessary bound for **every** single tree under approximation. We only compare nonnegative edge factorizations, with one paired symbol per leaf, and do not need a converse to their general restructuring method. [Oseledets, Theorem 2.1](https://doi.org/10.1137/090752286) concerns exact unrestricted cut ranks for a fixed order. Neither the state index nor the length-dependent schedule description has exponential bit length here. The evidence concerns the cost of committing to one order under specified constraints. It does not by itself settle an externally posed open problem.

Exposure before this test included the fixed-order example and the [scalar phase and spectral results](j20-coins-asymmetric.md) at `629da056f`. The fourth-trace prediction was recorded before the split-group test. The fixed-channel sampling consequence is a deduction from the same construction. Independent review, closest antecedents and priority are open. For the main ticket, the missing unrestricted rare-event bound is unchanged.

## Checks

[Python](j20-coins-asymmetric-orders.py) enumerates exactly 48 reachable matrix values and checks the fixed-channel mean identities in the quadratic number field, using quaternion coordinates. The selector state costs at most $`2^{d+1}`$ choices including prefixes in addition to that matrix register, so $`48\cdot2^{d+1}`$ states suffice with the known step. The program checks 256 commutator columns and 729 group classifications with all orders on six groups. [Lean](j20-coins-asymmetric-orders.lean) verifies the adjacent loss arithmetic, trimming and product inequalities and TV constants with `propext`, `Classical.choice` and `Quot.sound`. The permutation concentration argument, matrix identities in general lengths and sampling comparison remain handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-asymmetric-orders.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-asymmetric-orders.lean)
```
