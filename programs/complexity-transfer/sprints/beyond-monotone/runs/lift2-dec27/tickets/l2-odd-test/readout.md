# A positive test at one layer and a separation by shared gates

**SUPPORT · circuit · hand results.** Use the [single-law model](exposure.md#experiment). Two kinds of exposure have different costs. A circuit can try every affine combination of the sampled expressions, testing each for containment. Or it can recombine **parts** of the expressions. On the explicit law below even the entire affine family from $`o(P)`$ chosen samples has exponentially small score. With just $`O(\log P)`$ independent samples, a circuit of $`O(P)`$ binary monotone gates can instead attain score one with high probability over the samples. This example also evades a sufficient condition that pays for a general signed computation at just one Hamming layer.

## A computable sufficient condition

Let $`p(U)=\Pr[Z_X\subseteq U]`$ as before, and write

```math
 \delta_i=1-2\Pr[i\in X],\qquad
 D(U)=\sum_{i\in U}\delta_i,\qquad
 b(U)=p(U)-D(U).
```

If $`\delta_i\lt0`$, that input wire already has advantage $`-\delta_i`$. For any chosen set $U$ define a monotone test $`T_a`$ for $`0\le a\le |U|`$. Above weight $a$ in $U$ return one, below it return zero, and on the layer test whether the enabled columns of $A$ in $U$ span $t$. There is an exact identity

```math
 \sum_{a=0}^{|U|}\Delta_\mu(T_a)=b(U). \qquad (1)
```

Indeed the sum on any word equals its weight inside $U$ plus the answer to the span test. On $X$ this answer is one exactly when $`Z_X\subseteq U`$, by independence. On $`\bar X`$ it is always zero since every expression for $t$ has odd intersection with $`Z_X`$. In fact the vectors of any two expressions, each extended by the target indicator and zeros on $F$, are orthogonal in the row space. Subtract and average.

Choose just one layer nonuniformly. For positive $`b(U)`$ its advantage can be at least $`b(U)/(|U|+1)`$. Here is an explicit cost. Put $`N=q+H+d+1`$. A signed test for target membership costs at most $`20N^3+4N^2+2N`$ binary gates with both input signs. Use the [two-sign storage update](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/local.md#pay-for-the-remaining-interval) on the gated columns, then reduce the target through the same slots and test that its residual is zero. At an empty slot during that last reduction, a nonzero pivot bit means failure, recorded by an OR of the store controls. Equivalently pass the residual unchanged at empty slots and OR the residual bits at the end. Either procedure fits the bound. At weight $a$ supply the complement of each bit by threshold $a$ on the other bits. One all-input threshold table and one per deletion use at most $`(N+1)N(N+1)`$ gates by prefix recurrences. AND the signed test with weight at least $a$ and OR with weight at least $`a+1`$. The result is a monotone circuit with two more gates. No negated input, selected layer or random choice is computed for free.

Thus $`b(U)=\Omega(P^{-\lambda})`$ yields $`\sigma=3`$, $`\eta=1+\lambda`$, sufficient for the eighth-power price for $`0\le\lambda\lt1/2`$ if available for every matrix and law. The set and layer are fixed at design time. If a sampled union is required, assume all $`\delta_i\ge0`$ and intersect a good $U$ with the union of $s$ sampled expressions. With $`p_i=\Pr[i\in Z_X]`$ the expected loss of containment probability is at most

```math
 \sum_i p_i(1-p_i)^s\le q/(s+1)
```

by a union bound and the binomial expansion of one. The sum of deficits cannot increase. With $`s\ge4q/b(U)`$ at least half the samples retain half the margin by Markov's inequality.

## What would defeat the summed criterion?

Assume nonnegative deficits. The precise condition $`b(U)\le0`$ for every $U$ is equivalent to being able to distribute the probability mass of each expression among its own coordinates with total load at $i$ at most $`\delta_i`$. Necessity of the inequalities follows by counting the mass trapped in $U$. For sufficiency use one source arc per expression of capacity its mass, arcs of capacity two to its coordinates, then arcs of capacity $`\delta_i`$ to the sink. A minimum cut has capacity at most one and crosses no middle arc. Given source-side coordinates $U$, its optimal source-side expressions are exactly the ones contained in $U$. Hence the minimum cut equals $`1-\max_U b(U)`$. Max-flow min-cut proves the equivalence for real masses. This is a characterization of the **summed guarantee**. It does not exclude an individually advantageous layer when that sum is nonpositive.

## An explicit family at the assigned dimensions

The following construction has all three properties for every sufficiently large $P$.

* A load assignment as above exists, defeating the summed criterion for every $U$.
* Each supported target expression has probability $`2^{-\Omega(P)}`$.
* Logarithmically many sampled expressions expose enough positions to compute the answer on this support and its complements by a joint linear-size monotone circuit.

### A small symmetric matrix

Use the $`16\times32`$ evaluation matrix of squarefree monomials of degrees zero through two on five binary variables. This is the standard [Reed–Muller evaluation construction](https://arxiv.org/abs/2002.03317). The rows are independent by evaluating in increasing order of subset size, and mutually orthogonal since products have degree at most four and therefore even sum. Designate the column at zero as $t$, and the other three points of the subspace of the first two coordinates as $F$. They are independent together by the four point indicators in the first two variables. The parameters are $`h_0=13,d_0=3,q_0=28`$.

Take all seven nonzero points of the last three coordinates with the first two zero. They sum to $t$ since each monomial restricts to degree at most two in three variables. These seven columns are independent. The evaluations on that three-space have rank seven by the same subset argument, with the all-ones relation on eight positions. Appending the three columns of $F$ preserves independence, using the indicators for the three nonzero first-coordinate pairs, which vanish on the three-space. Extend this independent set to a basis, automatically omitting $t$. Removing $F$ gives a positive word with precisely the seven indicated positions as expression.

Average over invertible linear transformations fixing the first two-space pointwise. They preserve the evaluation row space by substitution, and fix $F,t$. They act transitively on the remaining 28 columns by mapping nonzero last-coordinate vectors to each other and adding arbitrary linear functions of those coordinates to the first two. Thus each position has inclusion probability $`13/28`$ and expression probability $`7/28`$. The deficit at each position is $`1/14`$.

### Replacing one variable column by a block

Take an odd positive integer $l$. For each original variable vector $a$ add $l$ private directions, disjoint across blocks. To specify its labels unambiguously, take the model with independent $`u_1,\ldots,u_l,\theta`$, local target $`t_0=\sum_i u_i`$, and variable positions

```math
 u_i,\quad u_i+\theta\quad(1\le i\le l),\qquad c=t_0+\theta .
```

Identify $`t_0`$ with $a$ by using $`u_1,\ldots,u_{l-1},\theta`$ as the private directions and setting $`u_l=a+\sum_{i\lt l}u_i`$. Use these labels in place of the old variable column.

The sum of the outer products of the pairs is $`t_0\theta^{\mathsf T}+\theta t_0^{\mathsf T}+\theta\theta^{\mathsf T}`$ since $l$ is odd. Adding the outer product of $c$ leaves $`t_0t_0^{\mathsf T}`$. This identity survives substitution, giving exactly the old contribution $`aa^{\mathsf T}`$, with zero in the private rows and columns. The full list spans the old space and all private directions since differences of pairs give $`\theta`$ and the $`u_i`$ sum to $a$. Thus rank increases by $l$, the number of columns by $`2l`$, and self-duality is preserved.

For a true local word choose an independent uniform **even** string $`b\in\{0,1\}^l`$ and select $`u_i+b_i\theta`$ for all $i$. Their sum is $a$. Add one more column, choosing $c$ with probability one half and otherwise the other member of a uniformly chosen pair. Either choice gives a basis on the private directions and $a$ since it supplies $`\theta`$. Its unique expression of $a$ uses just the $l$ selected string positions. Use the complement of such an independently generated word for a false local word. It consists of $l$ independent columns spanning a complement to $a$ in the block. With no $c$ this follows from odd parity of the flipped string. When $c$ is present, one pair is missing altogether. The other $`l-1`$ columns and $c$ are independent by looking at the missing coordinate in the $u$ basis. Their span cannot contain $`\theta`$, and so cannot contain $`a=c+\theta`$.

Substitute independently according to the original word. In each true block quotienting by private directions leaves the contribution of $a$ after allowing for the $l$ private pivots. More explicitly, the possible combinations with zero private projection are just zero and $a$, uniquely represented. In a false block only zero is possible. It follows that a basis with $F$ lifts to a basis with $F$, and each old expression lifts to the union of the string positions on its seven blocks. The variable basis size is now $`13+28l`$.

Use the largest odd $`l\le(H-13)/28`$, so $`l=\Theta(P)`$. Add $`d-3`$ pairs of identical new unit vectors, one designated in $F$ and its variable copy always absent. Add $`H-13-28l`$ more such pairs with both positions variable, choosing one uniformly. All pairs use separate directions. These direct summands preserve row orthogonality, designated independence, the target expression and positive validity. The parameters are now exactly $`H,d`$ of the experiment, with $`d\ge3`$ eventually.

### The two failures

In a true block, each string position has marginal $`1/2+1/(4l)`$, since an even string has fair marginals for $`l\ge3`$, and the extra column selects that position with probability $`1/(4l)`$. In a false block the marginal is $`1/2-1/(4l)`$. The special column has marginal one half in both cases. After averaging the seed law, each string position therefore has deficit $`1/(28l)`$. The new unit pairs have nonnegative deficits. Choosing uniformly one of the $`7l`$ expression positions gives marginal load $`1/(56l)`$ at each string position and zero elsewhere, since expression inclusion there has probability $`(7/28)/2=1/8`$. This proves the capacity assertion.

Each fixed expression has probability at most $`2^{-7(l-1)}`$ by the seven independent strings. Let a readout receive every containment bit for expressions in the binary affine span of $s$ supported expressions, selected in any way before the fresh input. Such combinations are themselves expressions for $t$ and there are at most $`2^{s-1}`$ of them for $`s\ge1`$. An input positive contains just its own expression and each negative contains none. Thus even an arbitrary readout of these bits alone, regardless of gate count, has advantage at most

```math
 2^{s-1-7(l-1)}. \qquad (2)
```

For a union of several such banks the bounds add, including when the readouts share gates or the banks overlap. More generally a family of $D$ fixed complete expressions gives at most $`D2^{-7(l-1)}`$. An affine dimension bound suffices as well, since a real affine space of dimension $j$ contains at most $`2^j`$ binary points by projection to $j$ independent coordinates. In this last formulation one must still test actual expressions for $t$. The bound concerns access to these **full containment bits**, and need not survive access to their intermediate conjunctions.

### A joint circuit using just pieces

With $`s=\lceil 8\ln(112l) \rceil`$ independent witnesses the chance of missing any string position is at most $`56l(7/8)^s\le1/2`$. The failure bound decreases further by taking more samples. Fix a successful sample. For each block compute the existence of a choice of one present position in each pair with even parity. Start with the first pair as the two possible parity flags. At each next pair the new even flag is the OR of old-even AND first with old-odd AND second. Interchange even and odd to get the new odd flag. Both flags together cost six binary gates per additional pair. No special column is read. On a true block this accepts. On a false block either a pair is missing or the only available string has odd parity. The complement of the entire input reverses these answers.

On the 28 resulting bits use the OR over the seed expressions of their seven-input conjunctions. There are at most 64 such expressions, since the complementary three-space is the graph of a linear map from three bits to two. The old positive contains its expression and its complement contains none. The total binary price is at most

```math
 28\cdot6(l-1)+64\cdot7-1
```

with free wiring of the sampled positions and no other computations. This gives **advantage one** on the law, even though the $s$-sample bound (2) is exponentially small. The gates reuse the two prefix flags to combine many possible partial strings. A list of separately completed expression tests would miss this saving.
