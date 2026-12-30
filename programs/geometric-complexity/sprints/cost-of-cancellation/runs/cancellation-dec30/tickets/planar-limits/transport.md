# Moving price tests to selected rays or sectors

Here is a second reduction on the [fractional box](payments.md) followed by a limitation of this particular approach. In the reduction the word columns remain fixed. The limitation allows the designer to choose the sectors and change the comparisons at each input.

## An absolute bound for some weight-only planes

Suppose a nonzero evaluation $\ell$ from the plane depends only on $\lambda$ and the weights. Let $S$ be a set of $s$ payload labels meeting every edge with a nonzero coefficient in $\ell$. Assume $\ell$ vanishes when all those weights are at the common upper endpoint. Then the full width is at most

```math
 2^s(2r+2)+pq+t(p+q)+2 .                                             \qquad (21)
```

In particular the weight-only plane in [the two-scale example (14)](shadow.md) admits (21) with $s\le2$. Use the difference of the two centered weight readings. One can label those two edges with a common endpoint, giving $s=1$.

Fix a bit pattern on $S$. Raise every edge occurring in $\ell$ to the upper endpoint. For each such edge designate one of its ends in $S$. If that end is absent from the pattern, pay the entire increase to it. If present, pay the increase to the opposite end. Apply the same increments at every selector. This is a linear map of the observed price, using $\lambda$ for the upper endpoint. All old allocations extend by these nonnegative increments. On every one-selector word with that pattern, an increased crossing payment always goes to the unselected end. Thus the loss stays exact for that pattern. Losses on all one-selector words weakly increase.

Every image lies on the line of planar prices from $\ell=0$. Pull back the two-ray witness by the transpose of each map, using a fixed preimage per translated point. Use the actual word column on its own pattern and the zero-loss reference column on every other pattern. Take the sum of additions with one decomposition per translation as in [the block proof](payments.md#pullback-and-one-simultaneous-column). The extra products in (21) pay ordinary losses at other selector counts. This proves (21) including ties and collisions.

## A counting fact about nonnegative bilinear polynomials

Let $F(x,y)$ be a sum of a constant, linear terms and mixed terms $`x_i y_j`$ on two independent sets of uniform bits. Suppose $F\ge0$ on the entire cube and $m$ nonzero mixed coefficients have pairwise disjoint endpoints. Then

```math
 \Pr[F=0]^3\le (3/4)^m .                                                \qquad (22)
```

**Proof.** Write $Z$ for the zero event. At a zero let $A$ count the left bits whose individual flip takes the point out of $Z$, and $B$ the analogous number on the right. Set both counts to zero off $Z$. For fixed right bits the left function is affine and nonnegative. If there are zeros, they are exactly a subcube with all nonzero-coefficient bits pinned to their minimizing values. Its codimension is $A$ throughout. Reversing the roles gives

```math
 \mathbb E[\mathbf1_Z 2^A]\le1,\qquad
 \mathbb E[\mathbf1_Z 2^B]\le1 .
```

For each matched coefficient $`c_{ij}`$ count a failure when $`c_{ij}(1-2x_i)(1-2y_j)\lt0`$. If at a zero both single flips were free, this expression would equal the value at the double flip, impossible for a failure. Thus at a zero the number $N$ of failures is at most $A+B$ by disjointness. On the whole cube $N$ is a sum of $m$ independent fair bits. Therefore $`\mathbb E[2^{-N}]=(3/4)^m`$. At a zero the product $`2^A 2^B 2^{-N}`$ is at least one. For $`p_0=\Pr[Z]`$ apply arithmetic–geometric mean on the event to the three terms below. Off the event the inequality is immediate.

```math
 3p_0^2\mathbf1_Z
 \le p_0^3\mathbf1_Z 2^A+p_0^3\mathbf1_Z 2^B+2^{-N}.
```

Taking expectations gives

```math
 3p_0^3\le 2p_0^3+(3/4)^m .
```

The exponential order is necessary for this general statement, since a sum of $m$ disjoint bit products vanishes with probability $`(3/4)^m`$. No optimal base is asserted.

**If the sign is dropped**, the corresponding general bound is $O(1/\sqrt m)$ by [Kwan and Sauermann, v1, Theorem 1.1](https://arxiv.org/pdf/2312.13826v1#page=3) ([journal](https://doi.org/10.1112/S0010437X25102789)). Change from bits to independent uniform signs. Fixing fewer than $m$ variables leaves one nonzero mixed coefficient and cannot make the polynomial constant, exactly the robust dependence required there. Exponential decay would be false, as a centered sum of disjoint products has an atom of order $1/\sqrt m$ by the binomial formula. The unsigned comparison alone uses this published input.

## The same plane can obstruct sums and transport

Take $h$ divisible by four and two matchings $`M_1,M_2`$ of size $h$ with all $2h$ edges vertex-disjoint in the complete bipartite payload graph. Use $p,q\ge 2h$ and planar evaluations

```math
 \alpha=\frac{1}{h}\sum_{e\in M_1}\xi_e,\qquad
 \beta=\frac{1}{h}\sum_{e\in M_2}\xi_e,\qquad
 \xi_e=(X_e-\lambda)/\delta .
```

Use the other $d=pq-2h$ weight readings for the bounded segments in [the shadow construction](shadow.md). The full square of planar evaluations is available independently of the other readings, including at its origin. Use the same slower shadow and replace the fast segment by $`K^2`$ times the planar polygon with evaluations at its displayed points

```math
 2j\beta-(j^2/h)\alpha,\qquad -2h\le j\le2h,\quad j\text{ integral}.     \qquad (23)
```

A simplex lift costs at most $4h+1$ inequalities. Thus the bound (12) increases by at most $4h-1$. At $\alpha\gt0$ the winner is the nearest $j$ to $h\beta/\alpha$ clipped to the endpoints. Every slower vertex still wins on some open interval of directions, where one can also avoid the finitely many fast ties. The two scales force separate choices in this order. Every open sector obtained from a bounded class has one fixed fast winner, and its closure lies in that winner's closed angular region. This holds also with label compression because strict fast regions have optimizer sets separated by order $`K^2`$ at distinct fast vertices. Thus all the lower bounds (13) persist using even payments on the slice where both matchings have centered weights zero. There are only $O(h)$ additional angular cuts.

### Which comparisons are being counted

Fix $1\le J\le h/4$ and select any $J$ of these closed sectors **before** the test price is given. Fix a selector. At any input price $w$, let $`s_w`$ be its one-selector loss as a function of the payload bits. A comparison may be **any finite nonnegative linear combination** of one-selector losses at any prices in the chosen sectors, plus any affine function of the bits. The component prices, selectors, coefficients and affine correction may all be chosen after seeing $w$. Labels are kept fixed. The number of terms inside one comparison is free. A family must have at least one exact comparison at every word of the same $w$.

For some one price the required number of comparisons is

```math
 \begin{cases}
 \exp(\Omega(h/J)) & \text{if every comparison dominates }s_w
                         \text{ everywhere},\\[0pt]
 \Omega(\sqrt{h/J}) & \text{even with no sign requirement on the differences}.
 \end{cases}                                                          \qquad (24)
```

The first rule includes the nondecreasing transports of (21). The second allows both signs outside the words on which a comparison is used. Both allow different comparisons to serve different words, with arbitrary overlap.

### A separated corner after the sectors are known

Use $J+1$ candidate prices with planar evaluations

```math
 (1/2,\,2j\lfloor h/(4J)\rfloor/h),\qquad 0\le j\le J .
```

Each is realized with every matched weight at an endpoint, by choosing the number of high signs in each matching. Other weights can be at endpoints too, with even payments throughout. The second coordinates belong to $[0,1/2]$ and have spacing at least $1/(4J)$ by $\lfloor x\rfloor\ge x/2$ for $x\ge1$.

Put $\epsilon=1/(64J)$. One sector can come within maximum distance $\epsilon$ of at most one candidate. Indeed any such nearby pair of readings has positive first coordinate and slope in $(-2,2)$. For two points in the same closed region of (23) with slopes in this range, their slopes differ by at most $1/h$, including clipped end regions. At each nearby point the second coordinate of the candidate differs from half the slope by at most $3\epsilon$. Thus two candidates reached by that sector would differ by at most $6\epsilon+1/(2h)\lt1/(4J)$. This is impossible. Choose a missed candidate $w$. The proof also works with arbitrary $J$ lines through zero in place of the selected sectors, by using slope difference zero.

### No cancellation of the changed matching entries

At the missed candidate each contributing price must differ on at least $h/(128J)$ matched edges, since each centered coordinate can change by at most two and one average changes by more than $\epsilon$. Consider a comparison. Its effective matrix of weights is a nonnegative combination of the component matrices. If its total coefficient equals one, every change at a given matched edge has the same weak sign since the input is an endpoint there. The support of the change therefore contains the changes of any positively weighted component. If the total exceeds one, every low input edge changes strictly because the lower endpoint is positive. If it is below one, every high input edge changes strictly. Already the first matching has $h/4$ low and $3h/4$ high edges.

The comparison minus $`s_w`$ therefore has at least $h/(128J)$ nonzero disjoint mixed coefficients. Affine corrections do not affect them. Apply (22) or the unsigned comparison, and cover the uniform cube by the zero sets to get (24).

**A variant allowing independent permutations.** For square parts of size $h$ take the plane reading $\lambda$ and the average of all $`h^2`$ centered weights, with the same fast polygon. Use corners with first evaluation one and second $2j\lfloor h/(4J)\rfloor/h$, realized by high counts divisible by $h$. Their spacing is at least $1/(4J)$. In one region the second readings differ by at most $1/h$ at scale one. To avoid equality at the spacing threshold one can use the sharper spacing $2/h$ when $h=4J$. More generally the spacing is at least both $2/h$ and $1/(4J)$, so subtracting $1/h$ still leaves at least $1/(8J)$. Some candidate stays farther than $1/(32J)$ from the chosen readings. Total weight is invariant under arbitrary permutations of the payload labels within each part, even a different permutation per term. At least $`h^2/(64J)`$ coefficients change for each component and the endpoint argument still applies. Both endpoint types occupy at least a quarter of the matrix. Greedily selecting disjoint edges removes at most $2h$ changed entries per choice, leaving the same order of disjoint coefficients and giving (24). This variant has no common annihilator price.

**Boundary of the conclusion.** Comparisons are counted here, not inequalities. A general numerical factorization is free to discard these sectors, to use new nonlinear column data or to share work between many comparisons. The example has the ordinary width in [the shadow control](shadow.md) after redesign. Thus (24) rules out a bounded number of the specified price substitutions as a universal repair of the sum proof. It does not impose their cost on all lifts.
