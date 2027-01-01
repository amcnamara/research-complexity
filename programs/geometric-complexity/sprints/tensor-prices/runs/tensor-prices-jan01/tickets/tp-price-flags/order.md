# One supplied order gives fourth-root cost

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author conditional upper bound.** For every genuine price there exists **one ordering of the labels** for which the following holds. Use the mode $01$ loss as a function of the word indicators. On each slice specifying that the first $i$ labels have exactly $h$ selected positions, that function is a sum of squares of degree $`O(k^{1/4})`$ in the word indicators. The same holds on each slice of total weight below $h$. Here $`k=3r`$ and $`h=O(\sqrt k)`$. These $`O(k)`$ slices cover the whole cube.

The order may vary with the law, and a law decomposition is unavailable to the two lists. If a Boolean circuit of size $b$ supplies **any** successful order at each required packed reading, the fixed support cone and the entire physical payment cost at most

```math
           \mathrm{poly}(n)b+\exp(O(n^{1/4}\log n)).                  \qquad (1)
```

Alternatively a fixed menu of $M$ orders covering all readings gives $`M\exp(O(n^{1/4}\log n))`$. The new exponent here is conditional. Neither a small supplier nor a short covering menu is established.

The proof uses [the capped hit lemma](../tp-escape-plane/hit.md) at `1bc52e44d` and [charging hits](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/charges.md). The change is a common ordering **before** the word is known. The remaining splittings are certified on entire Hamming slices by short word polynomials. This escapes the premise that each paid certificate covers a full [interval](intervals.md). It does not match the unconditional reach of [the cube-root construction](../tp-escape-plane/plane.md).

## A single ordering with bounded charges

Take a probability distribution $`w_A`$ on the $r$-subsets $A$ of $`[k]`$. Write $`s=\lceil\sqrt k\rceil`$ and $`h=\lceil6k/s\rceil`$. Assume $`3\le s\le h\le r`$ and $`s\lt r`$, as holds eventually. Use positive-weight masks only. Choose $`0\lt \epsilon\lt \min_A w_A`$. For a vector of scores $`\ell\in[\epsilon,1]^k`$ let $`p_A`$ be the $s$-th smallest score on $A$. There exist scores in that box with

```math
 \alpha_{Ai}=\frac{w_A}{\max(\ell_i,p_A)}\quad(i\in A),
 \qquad
       \sum_{A\ni i}\alpha_{Ai}\le1,\qquad
       \sum_{A\ni i}\alpha_{Ai}=1\quad(\ell_i\gt\epsilon).             \qquad (2)
```

Take a fixed point of the continuous box map $`\ell_i\mapsto\max(\epsilon,\sum_{A\ni i}\ell_i\alpha_{Ai})`$ by Brouwer's theorem, with the right side computed simultaneously. Each term in the sum is at most $`w_A`$. This proves (2) and uses no continuity in the input law. Write $`c_A=w_A/p_A`$. Since at least $s$ labels attain the maximum charge $`c_A`$,

```math
                          c_A\le1,\qquad \sum_A c_A\le k/s .         \qquad (3)
```

Order labels by nonincreasing score with any tie order. Take **any** prefix $P$ of this order with $`|P|\ge h`$ and write $`D=[k]\setminus P`$. Put $`m_A=|A\cap D|`$. Suppose some $`m_A\gt s`$ and put $`\tau=\max_{i\in D}\ell_i`$. Then

```math
 \tau\gt\epsilon,\qquad
        \sum_{A:m_A\gt s} w_A m_A\le k\tau .                         \qquad (4)
```

Indeed for every such mask $`p_A\le\tau`$ and $`p_A\ge w_A\gt\epsilon`$ by (3). At each of its remaining positions $`\alpha_{Ai}\ge w_A/\tau`$. Sum (2) on $D$. In particular every prefix position is saturated in (2).

## A polynomial for missing every selected label

Use $`g(x)=1-x+\binom x2`$. On the slice $`|V\cap P|=h`$ let $`J=|A\cap P\cap V|`$. A square proof below means equality on that slice to a sum of squares of real polynomials in the word indicators, with the stated bound on degree of the bases. We need one polynomial $`\phi`$ with $`\phi(0)=1`$ for which all of

```math
       \phi(J),\quad 1-\phi(J),\quad \phi(J)-1+J,\quad
       g(J)-\phi(J),\quad g(J)-\phi(J)-(J-3)/2                       \qquad (5)
```

have square proofs of degree $`O(\sqrt h)`$.

Use the [polynomial identity there](../tp-escape-plane/hit.md#a-polynomial-for-the-gap) with cap $h$ and $`m=\max(8,\lceil4\sqrt h\rceil)`$. It gives

```math
      p(x)=g(x)(1-xQ(x)^2)\ge0\quad(0\le x\le h),\qquad
      g(x)-p(x)=3\binom{x}{3}Q(x)^2 .
```

Here $`\deg Q\le m-1`$, $`Q=P_0/P_0(1)`$ with $`P_0(1)^2\gt1/3`$ and $`0\le P_0(x)\le1/x`$ for positive $x$ on this interval. Thus $`0\le p\le1`$ on $`[0,1]`$, $`0\le p\le1/4`$ on $`[1,2]`$ by $`xQ^2\le3/x`$ and $`|g|\le1/8`$ there, and $`p\le x^2/2`$ on $`[2,h]`$.

With $`T_m`$ the Chebyshev polynomial of the first kind put

```math
        R(x)=\left(\frac{1-T_m(1-2x/h)}{2m^2 x/h}\right)^2,
              \qquad \phi(x)=p(x)R(x).
```

The removable value is $`R(0)=1`$. Setting $`x/h=\sin^2 u`$ makes the expression inside the square equal to $`\sin^2(mu)/(m^2\sin^2 u)`$. Hence $`0\le R(x)\le\min(1,1/(256x^2))`$ at positive $x$. In particular $`0\le\phi\le1`$, with $`\phi\le1/2`$ on $`[1,h]`$. The last expression in (5) is nonnegative on the continuous interval since it equals $`(1+(x-2)^2)/2-\phi(x)`$.

For clarity, every polynomial of degree at most $`4m+1`$ nonnegative on $`[0,h]`$ has the form $`x\sum_i f_i^2+(h-x)\sum_i g_i^2`$ with bases of degree at most $2m$ by [the interval calculation](../tp-escape-plane/hit.md#interval-and-boolean-squares). Both $J$ and $`h-J`$ count selected labels on this slice, hence are sums of squares of bits. This handles the first, second and last expressions. For the fourth use $`p(1-R)`$ and the displayed triple term, a sum of squares by expanding the triple indicator. For the third, $`(\phi(x)-1+x)/x`$ is a polynomial nonnegative on $`[1,h]`$. Multiply it by each counted bit in $J$ separately. When that bit is one, $`J-1`$ and $`h-J`$ are sums of the other appropriate bits. Use the interval proof on $`[1,h]`$ and include the bit in each square base, so the identity holds also when it vanishes. This proves (5) with base degrees at most $`2m+3`$.

## Paying the tail on an entire slice

On the same slice put $`K=|A\cap D\cap V|`$. The exact identity is

```math
 g(J+K)=(g(J)-\phi(J))+\phi(J)g(K)
          +(\phi(J)-1+J)K+(1-\phi(J))\binom K2 .                    \qquad (6)
```

The last two products have square proofs by (5). Partition $`A\cap D`$ into $`b_A=\max(1,\lceil m_A/s\rceil)`$ blocks of size at most $s$, allowing one empty block. Write $`K_i`$ for the selected count per block. Then

```math
      g(K)+(b_A-1)=\sum_i g(K_i)+\sum_{i\lt j}K_iK_j .
```

Each $`g(K_i)`$ has base degree $`O(\sqrt s)`$ by the cap lemma since $`s-K_i`$ is a sum of nonselected bits and a nonnegative constant. Thus $`\phi(J)g(K)+(b_A-1)`$ has a square proof by multiplying the block identity by $`\phi`$ and adding $`(b_A-1)(1-\phi)`$. It remains to pay the common deficit $`\sum_A w_A(b_A-1)`$ from the first terms of (6).

If every $`m_A\le s`$ the deficit is zero. Otherwise use (4), giving a deficit at most $`k\tau/s`$. Write $`J_A`$ for the prefix count at each mask. For every $A$ we have a square proof of

```math
 w_A(g(J_A)-\phi(J_A))-\frac{\tau}{2}
           \left(\sum_{i\in A\cap P}\alpha_{Ai}1_{i\in V}-3c_A\right)
                         \ge0.                                        \qquad (7)
```

Indeed set $`b=\min(w_A,\tau c_A)`$. Use $`w_A-b`$ times the fourth expression in (5), plus $b$ times the last one. The difference to (7) consists of the nonnegative constant $`3(\tau c_A-b)/2`$ and the singletons with coefficients $`(b-\tau\alpha_{Ai})/2\ge0`$ because $`\ell_i\ge\tau`$ on $P$. Summing (7), the paid quantity is

```math
        \frac{\tau}{2}(h-3\sum_A c_A)
                 \ge \frac{\tau}{2}(h-3k/s)\ge k\tau/s .
```

Thus the combined polynomial $`F_V=\sum_A w_A g(|A\cap V|)`$ on the slice has a square proof of base degree at most $`4m+6`$. Products of sums of squares simply multiply their bases. No bound on the number of masks or the number of squares in this proof is needed. They all lie in the same bounded-degree space.

For each word of size at least $h$ take the prefix ending at its $h$-th selected label. Smaller words lie in slices $`|V|=j`$ for $`j\lt h`$, on which each mask uses just the first cap lemma since $`h-|A\cap V|`$ is a sum of selected bits outside $A$ and a nonnegative constant. This proves the covering statement.

## From a supplied order to one physical change

Here are details of the finite test in (1). Use the integer grid of [the fixed flags construction](wires.md#actual-coordinates), checking nonnegative pair entries directly. For any given permutation use its slices above. Only their lengths, the specified counts and the relabeling of variables matter. Set $`a=4m+6`$ and $`B=\sum_{i=0}^{2a}\binom ki`$.

On each slice use the space of restrictions of ordinary multilinear monomials of degree at most $a$. Select a basis from them, including the constant. All statements about linear relations, also among products, can use the uniform Gram matrix of the list through degree $2a$. Its entries are rational probabilities of including prescribed sets. On a prefix of size $i$ with required weight $j$, a set meeting it in $v$ positions and the rest in $u$ has probability

```math
                  2^{-u}\binom{i-v}{j-v}/\binom ij
```

with zero for $`j\lt v`$. Hence all needed relations are rational with polynomial bit size in $`k,B`$ by minors. There is no need to enumerate the slice. These relations can be fixed once per length and count.

Consider matrices on the selected basis that are positive semidefinite, have constant entry one and obey all linear identities among the basis products on this slice. Thus their entries are values on the products of one linear functional $L$ with $`L(1)=1`$. This includes every point evaluation. Conversely, any square certificate through degree $a$ forces $`L(F)\ge0`$ on every such matrix. All entries have absolute value at most one. Indeed a basis monomial $f$ has $`L(f^2)=L(f)`$ and the principal minor with one gives $`0\le L(f)\le1`$. Use the other two-by-two minors for the off-diagonal bounds.

The uniform Gram matrix on the selected basis is positive definite. Its denominator divides the number of slice points, at most $`2^k`$. Its determinant is at least $`2^{-kB}`$ and its largest eigenvalue is at most $B$, so $`2^{-kB}B^{-B}/2`$ is an inner Frobenius radius about this rational matrix relative to the equations. Radius $2B$ suffices outside. Use just the **size** consequence of [Grötschel, Lovász and Schrijver as stated by de Klerk and Vallentin, Theorem 1.1](https://arxiv.org/pdf/1507.03549#page=2), as in [the existing grid readout](../tp-escape-plane/plane.md#bit-cost-at-the-vertices). At the signed integer array the values $`r(r-1)F_V`$ are integers and the objective coefficients have polynomial bit length. A fixed Boolean test distinguishing nonnegative minimum of $`r(r-1)L(F)`$ from minimum at most $`-1`$ has size polynomial in $B$ and the grid length by that theorem, for example with additive accuracy $`1/4`$. No behavior between the cases is prescribed. This is only the sign test for the fixed known-winner losses.

For a genuine grid reading scale its law to probability one when nonzero. The proof on each slice rescales by the positive mass. Zero works directly. Conversely, for **any** supplied permutation an unsafe word lies on a tested slice and its point evaluation rejects. The easy modes are covered by pair nonnegativity. Thus a supplied order with the asserted property on each genuine input suffices. If supplied by a circuit, check that it really outputs a permutation. If using a fixed menu, accept when one member passes all tests. The resulting circuit is used at each initial packed block via [the branch tests and equality (2)](wires.md#accounting-for-the-whole-circuit). This gives a single payment of all marked rows, all winners, and after the physical conversion all mixtures including ties and strict losers. With $`B=k^{O(k^{1/4})}`$ it costs (1) or the stated menu price. No upper bound on $`V(C_n)`$ follows.

The fixed point in (2) was taken on a **particular** law giving the pair readings. Nothing in this proof lets a circuit see the law or an uncharged order chosen after the input. In particular, membership in the convex hull of the projections using all orders would not force a successful order at the decoded pair array. The first missing implication for (1) is selection or a comparably cheap substitute.
