# A lower bound against every producer when high proofs are forbidden

This is a **separate control** on the direction of the inequality. The optimized low price can exceed every polynomial in the ordinary price and positive decision size. In particular, the earlier refutation cannot simply substitute the low price for the ordinary price. This direction is compatible with the requested decision upper bound.

Use [the physical conventions](separation.md) and all $n=qM$ labels at $M$ positions over an alphabet of size $q$. Let $Y_z$ be the graph of a word $z$ of length $M$, one label per position. Choose a collection of distinct words with pairwise agreement less than $`M/8`$. Write $`h=n-M`$, $`p=h+1`$. Set

```math
 H=[|x|\ge p],\quad
 L=H\lor[|x|=h\text{ and the absent labels are some }Y_z].
```

These are increasing. This $L$ is precisely the order dual of the single-weight clear clip at the full endpoint $M$, since the dual answers one when the original rejects the complementary input.

We can take $f=L$, or make both constant pins fail by taking $`f=L\land E`$, where $E$ is the OR of two fixed distinct labels at one position. Each word complement contains at least one of these labels. Thus $`f\lor H=L`$ and $`U=f\land H=H\land E`$. A complement witnesses a miss of $U$ and the input with only those two labels absent witnesses $`L\ne f`$ for $`M\ge3`$. Every raw input matters when each label belongs to some word complement. Indeed deleting it from this complement loses the minimum weight.

If word membership has polynomial ordinary circuit size, a polynomial positive circuit for $L$ follows by using both rails on weight $h$, gating by the threshold at $h$, then ORing $H$. Use [the same weight construction](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md#a-concrete-unconditional-family). Hence $`s,S_0(f)`$ are polynomial. For $C$ take this very producer of $L$ and accept when the support meets the two labels of $E$. Each matrix needs at most two rectangles according as the row or the column meets them. Every miss is covered and every accepted support is true. In the variant $f=L$ simply accept everything.

## A balanced row limits the entire rectangle

Take **any** exact producer and **any** admissible rule rejecting high supports. Every accepted proof has exactly $h$ distinct labels and its missing set is a word. Every word complement is a missed minimum, so select one enabled proof per word. In that proof descend from the root while the support exceeds $`h/2`$, always following a child of largest support. An OR preserves the support and a product loses at most half. For large $h$ we reach a physical node with row support $S$ satisfying

```math
 h/4\lt |S|\le h/2 .
```

Assign the word to one accepting rectangle covering this cell. Consider one such rectangle, fixing any assigned row $S$. For every word $z$ assigned to it, the associated exterior $T_z$ has no label of $Y_z$. The cross $`S\cup T_z`$ is accepted, so its missing set is a word $Y_w$. It contains $`Y_z\setminus S`$. By agreement, either $w=z$, forcing $`S\cap Y_z=\varnothing`$, or $`|Y_z\setminus S|\lt M/8`$. Consequently every assigned word satisfies

```math
 |S\cap Y_z|=0\quad\text{or}\quad |S\cap Y_z|\gt 7M/8. \qquad (4)
```

Suppose a uniform word has uniform $t$-wise independent symbols for an even $`2\le t\le M`$ and $`q\ge 4`$. The count $X$ in (4) has mean $`|S|/q`$ between $`3M/16`$ and $`M/2`$. The displayed alternatives require a deviation of at least $`M/8`$. Its centered moment of order $t$ is the same as for independent indicators by expansion. For completeness the independent sum $Z$ with this mean has

```math
 \mathbb E e^{u(Z-\mathbb E Z)}\le e^{Mu^2/2}.
```

For each summand, subtract an independent copy instead of its expectation by convexity. The difference is symmetric in $`[-1,1]`$, so the factor is bounded by $`\cosh u\le e^{u^2/2}`$ by the power series. Average the two signs and keep the degree $t$ term in the series for the hyperbolic cosine. At $`u=\sqrt{t/M}`$, the moment is at most $`t!\,(M/t)^{t/2}e^{t/2}\le (eMt)^{t/2}`$. Markov's inequality bounds the fraction assigned to each rectangle, whence

```math
 C_{\mathrm{low}}\ge R\ge (M/(64e t))^{t/2}. \qquad (5)
```

Here $R$ in (5) is for a minimizing producer and rule. The bound on $R$ applies separately to any admissible pair. We sum over physical nodes and their rectangles, with no restriction on the number of uses or the gate count. This contrasts with [the duplication test](separation.md#a-lower-bound-uniform-over-two-complete-invocations).

## Two instantiations

* On exactly the polynomial labels of [the price example](separation.md#selecting-hard-parents-with-controlled-slack), take $`M=M_0`$ and $`t=2\lfloor d/2\rfloor`$. Interpolation gives the stated independence and a polynomial membership test. Agreement is below $`d=o(M)`$. The lower bound is $`q^{\Omega(d)}`$. The total number of words is $`q^d`$. The OR of their complement terms together with a separate $H$ producer, using the default rule, gives a corresponding $`q^{O(d)}`$ upper bound.
* To obtain $`2^{\Omega(n)}`$ use a sufficiently large **constant** prime $q$, say any prime above $`2^{32}`$. Take $`m=\lfloor M/32\rfloor`$, $`t=2\lfloor M/8192\rfloor`$. Choose $M$ independent uniform vectors in $`\mathbb F_q^m`$ and use their dot products with a word index in $`\mathbb F_q^m`$. The probability of a dependence among some $t$ columns is at most $`\binom Mt q^{t-m}`$ by summing over coefficient vectors. The probability of at least $`M/8`$ zero positions for some nonzero index is at most $`q^m 2^M q^{-M/8}`$. Both vanish, using $`\binom Mt\le(eM/t)^t`$ in the first estimate. Fix a good choice. The map is injective, its words have the agreement bound and any $t$ positions are uniform independent by surjectivity. Membership is a fixed linear subspace test with polynomial ordinary circuits. Now the base in (5) is bounded away from one on the high side and $`t=\Theta(n)`$. The upper bound by enumerating all words is $`2^{O(n)}`$.

## Where transfer to a shorter interval stops

For an order dual at a shorter endpoint $`b'\lt M`$ the missing set of a minimum may be only a $`b'`$-subset of a word. If these omissions are all at a fixed set of positions, all other positions are present on diagonal proofs. A cross can nevertheless **lose** some labels outside those positions. Even after it is forced to fit the original word, it can replace lost omissions by new omissions elsewhere.

For example, use three positions and one word with labels $`e_1,e_2,e_3`$. If the diagonal misses $`e_1,e_2`$, its column may also omit $`e_3`$ supplied by its row. A replacement row omitting $`e_3`$ but supplying $`e_2`$ can make the cross miss $`e_1,e_3`$, still two labels of the same word. The column and replacement row can both omit $`e_1`$ and both include all nonword labels. Thus containment in the same word no longer forces the first alternative of (4). There is also slack when the split permits fewer omissions. No conclusion about the optimum on the hard **primal** splits is drawn from the endpoint bound.
