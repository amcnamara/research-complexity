# A tiny shift on the original shared pool

**Result.** For the exact [shared-pool DNF at a9d72b53e](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/proof.md#family-and-coefficient-model), both selector encodings admit a nonnegative arithmetic DAG of $`2^{O(m)}=2^{O(\sqrt K)}`$ gates and wires at $`\epsilon=2^{-2m}`$, in fact throughout $`0\lt\epsilon\le1`$. Here $m$ counts edge roles and $K$ counts bits. A signed prefix construction would give a polynomial nonnegative bound for some sufficiently small bias if the signed prefixes were small. The [permanent reduction](projection.md) obstructs precisely this implementation, even after local gating. The minimum size over positive shifts remains open.

## Model and local charge

The graph is simple and connected with $n$ vertices, $m$ edges, fixed maximum degree bound $\Delta$, fixed edge expansion at least $`h\gt0`$ up to half the vertices and one charged vertex. In the original family edge connectivity is at least three. Write $c_v$ for the charges. The $m$ raw words have $r$ bits each. Each selects a location $a_e$ of the same $`N=\Theta(m^2)`$ data bits, with $N$ a power of two at least $`2m^2`$. Take $`r=\log_2 N`$ or $`r=8\log_2 N`$ with the prescribed full-rank linear decoder. Write $`z_p=(-1)^{b_p}`$ for the sign of data bit $b_p$. Thus $`K=N+mr`$.

For a table $A$ on a bit scope $I$ the target is the formal polynomial

```math
[A]_I=\sum_{x\in\{0,1\}^I} A(x)\prod_{j\in I} X_j^{x_j},
```

where superscripts index independent variables. A free bit contributes the sum of its pair. The certificate is $`[C-\epsilon]`$ on all bits for the number $C$ of satisfied terms of the **original** DNF. Gates add tables on equal scopes or multiply tables on disjoint scopes. A product of overlapping predicates below denotes their pointwise product **before** forming this polynomial.

Extend the violation at $v$ to all addresses by

```math
B_v=\frac{1-(-1)^{c_v}\prod_{e\ni v} z_{a_e}}2.
```

Let $\ell_v$ count colliding pairs of incident roles and $`I_v=\mathbf 1[\ell_v\gt0]`$. The original vertex terms contribute $`(1-I_v)B_v`$. Each colliding pair contributes one original pair term. Two distinct edges have at most one common vertex, so

```math
C=R+\sum_v B_v,\qquad
R=\sum_{\substack{e\lt f\\ e,f\text{ disjoint}}}
\mathbf 1[a_e=a_f]+\sum_v(\ell_v-I_vB_v).
\qquad (6)
```

Every summand of $R$ is nonnegative. In particular subtracting a violation spends at most one of the local collision units. Simplicity prevents two vertices from spending the same unit. A double edge would invalidate this accounting.

A local table can be expanded by enumerating the incident raw words and the data on their **distinct** selected locations, once per assignment. Each cylinder fixes literals on these bits and leaves all others free. A pair table needs only the two raw words. Put

```math
L=n2^{(r+1)\Delta}+m^2 2^{2r}.
```

The local expansions in (6) cost $`O(KL)`$ gates and wires using binary operations. $L$ is polynomial in $K$ for both encodings. All circuit sizes count real arithmetic, with no cost assumption about writing arbitrary real numbers in binary.

## Prefix identity

In any vertex order write $`U_i=\{v_1,\ldots,v_i\}`$ and

```math
H_i=(-1)^{\sum_{v\in U_i}c_v}
\prod_{e\in\delta(U_i)}z_{a_e}.
```

Each edge sign squares to one even on collisions. Hence $`H_0=1`$, $`H_n=-1`$ and $`H_{i-1}-H_i=2B_{v_i}H_{i-1}`$. Summation gives the exact pointwise identity

```math
C-\epsilon= R+\sum_{i=1}^n B_{v_i}(1-\epsilon H_{i-1}).
\qquad (7)
```

This uses the unlifted telescope of [Part, Lemma 3.27](https://arxiv.org/pdf/2611.01055v1) as used in [Lee, Theorem 1.4](https://zenodo.org/records/24668142/files/Main.pdf#page=9). It applies to arbitrary repetitions of locations after extending the violations.

For each violating cylinder at $v_i$, **restrict** the prefix table by setting each fixed bit pair to its two indicator values. Multiply the resulting polynomial by the product of the fixed literals and sum over cylinders. This restores exactly the desired coefficients. Restriction removes just those fixed bits from each scope. All products are disjoint, and unused free bits can be inserted at the output. Thus circuits of maximum size $P$ for the prefix biases cost $`O(L(K+P))`$ gates and wires in (7), allowing a separate copy per cylinder. A shared subcircuit never has to accept two different pins at once.

## What signed gates would buy

Assume a binary signed set-multilinear DAG for a table $F$, with scope-respecting sums, disjoint products and real unary tables or constants. Absorb scalars by empty-scope multiplication. At every gate with table $f$ construct two nonnegative tables
$`1\pm f/A_f`$.
Here one is the all-ones table on the same scope. At a leaf take $`A_f=\max(1,\max |f|)`$. At an addition use $`A_{f+g}=A_f+A_g`$ and mix corresponding outputs with weights proportional to $A_f,A_g$. At a product use $`A_{fg}=A_f A_g`$ and the identity

```math
1\pm xy=\tfrac12(1+x)(1\pm y)+\tfrac12(1-x)(1\mp y)
```

for $`x=f/A_f`$, $`y=g/A_g`$. A shared gate gets just one pair of outputs. This is linear in binary gates and wires, plus linear cost to pad missing bits. For hypothetical circuits of maximum size $s$ for all full signs take $`A=\max_i A_{H_i}`$ and

```math
\epsilon=\min(2^{-2m},1/A).
```

Mix the negative output for prefix $i$ with the all-ones table using weight $`\epsilon A_{H_i}`$ on the former. This proves a conditional $`O(L(K+s))`$ bound. The shift is positive and strictly below $`2^{-hn/12}`$, since singleton expansion gives $`hn\le 2m`$. Arbitrary signed constants could make $A$ very large. The construction asserts no bit bound for that hypothetical shift. The explicit circuits below allow $`2^{-2m}`$ itself.

## Pricing the three cases

**Unlifted.** For cutwidth $w$, Lee's Theorem 1.4 gives at most $`2^{\Delta-1}n\max(1,w^2)`$ nonnegative unary products at $`0\lt\epsilon\le\min(1,2^{3-2w})`$. Our explicit shift fits since $`w\le m`$. At unrestricted depth one can also keep the two indicators of the product sign, combining two independent pairs by summing the matching and the opposite signs separately. Each prefix uses $`O(m)`$ gates and wires. Restrict at the incident literals as above. This works at every shift up to one, consistent with [Part, Theorem 3.33](https://arxiv.org/pdf/2611.01055v1).

**Private addresses.** Give each role its own $q$ signs and $`r'=O(\log q)`$ selectors, e.g. $`q=\Theta(m)`$ a power of two. The private DNF uses only the vertex terms. An indicator for either sign of a single lookup has a sum over $`2^{r'}`$ word cylinders fixing just the selected data bit as well as the word. Pad all other bits in its private block freely. Each prefix now costs $`O(m2^{r'}(q+r'))`$ by disjoint pair combination, including unused blocks. Multiply by at most $`n2^{(r'+1)\Delta}`$ local copies and add the cost of their literals. This is polynomial in $`m(q+r')`$ at every $`0\lt\epsilon\le1`$. This comparison concerns unrestricted depth. It does not preserve a specified mixed-product depth.

**Shared addresses.** Use a binary tree on the $N$ data locations. For a prefix cut with $t$ roles make, for every node with location set $E$ and every subset $A$ of those roles, two tables with scope exactly the data of $E$ and raw bits of $A$. They indicate that all roles of $A$ land in $E$ and their product sign is respectively positive or negative.

* At a singleton $`E=\{p\}`$ multiply the word indicators of decoding to $p$ for all roles in $A$. Multiply by the appropriate indicator for $`z_p^{|A|}`$. For even cardinality this is the free data bit in the positive table and zero in the negative one. This includes the empty subset.
* At an internal node with children $E_0,E_1$, sum over $`J\subseteq A`$ the products for $`(E_0,J)`$ and $`(E_1,A\setminus J)`$, combining the two child signs by their product. Scopes are disjoint and their union is the parent scope. For each tuple landing in $E$, exactly one split and sign pair contributes. For a tuple leaving $E$, none contributes.

At the root take all cut roles, account for the charge sign by swapping the outputs if necessary and pad the noncut raw bits freely. The two tables $`P^+,P^-`$ partition the cube even when addresses collide. Use
$`(1-\epsilon)P^++(1+\epsilon)P^-`$.
The leaf decoding indicators may be shared across subsets. The total per prefix in binary gates and wires is

```math
P=O\!\left(K+N\left(3^t+(t+1)2^t+t r 2^r\right)\right).
\qquad (8)
```

Indeed, the number of pairs $`J\subseteq A`$ at a node is $`3^t`$. This counts the incoming wires of all product terms as well as their sums. Putting $`t\le m`$ in (8) and using (7) proves the announced upper. It is exponential in $m$ even though each separate lookup has a polynomial table circuit. There is no claim of matching lower cost below the previous shift window.

## Could a promise suffice for a different certificate?

Suppose instead that signed tables $F_{i-1}$ agree with $H_{i-1}$ only on global injections. Put
$`E=\sum_i B_{v_i}F_{i-1}-1`$.
This table vanishes there. On the rest of the cube using these prefixes in (7) introduces an error $`-\epsilon E`$. The residual $R$ need not even be positive on every collision. For example, collide two edges incident to the charged vertex, keep every other address distinct and set all data signs positive.

One sufficient additional hypothesis would be a decomposition

```math
E=\sum_{e\lt f} \mathbf 1[a_e=a_f]\,E_{ef}
\qquad (9)
```

by polynomial-size signed set-multilinear tables, alongside polynomial-size $F_i$. In that case reserve half the original count and use

```math
C-\delta/2=
\tfrac12\left(R+\sum_i B_{v_i}(1-\delta F_{i-1})\right)
+\tfrac12(C+\delta E).
```

In the last parenthesis leave the original vertex terms unchanged. Replace each pair term family by its equality indicator times $`1+\delta E_{ef}`$. Normalize all the signed tables as above, taking $\delta$ at most $`2^{-2m}`$ and every reciprocal normalizer. Restrict at the local cylinders. This is an exact polynomial conditional construction. Vanishing on injections alone does not provide the required efficient splitting in (9). The [projection tests](projection.md) delimit the prefix hypothesis. They neither construct such an asymmetric extension and repair nor obstruct all other certificates.
