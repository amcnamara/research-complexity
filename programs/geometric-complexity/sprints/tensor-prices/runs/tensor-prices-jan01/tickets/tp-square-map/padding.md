# A restriction preserving the cost of the starting source

SQUARE · [Boolean transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

The direct examples in [kernels](kernels.md) and [slots](slots.md) are explicitly easy. The following transfer shows why even a source whose minimum cost is unknown can be placed in the same situation. The quantifier is important. We change the source, keep the original as a restriction, and transform **any given first compatible solution** to one defeating all common output maps for the stated test. This is no construction of that first solution.

## Exact recovery and one protected block

Let $f(x)$ be any nonnegative smooth structured-decomposable Boolean source on $n$ bits. Zeros are allowed. Introduce gate bits $u,a$ and a nonempty list of fresh bits $c$. Write $w=(x,u,a,c)$ and

```math
 G=2^{|x|+a+|c|},\qquad
 H(w)=(1-u)((1-a)f(x)+a)+u(1+G^2).
 \qquad (1)
```

All masks are nonnegative unary tables. Padding the displayed products with ones yields a monotone source with $`O(S+n+|c|+1)`$ edges for source cost $S$. Extend the source tree by adjoining the new bits. Positivity of $f$ implies positivity of $H$.

Every product partition of a table $`H(w)P(y)`$ with nonzero nonnegative $P$ keeps $w$ together. To see this, fix a positive word of $P$. At $`u=1`$, any two of the remaining bits of $w$ have a nonzero two-by-two minor by the determinant for $`1+G^2`$. At $`a=1`$, changing one bit in $c$ changes the value on the $`u=1`$ row and leaves the $`u=0`$ row constant one. Hence $u$ must join them. This also works for identically zero $f$.

Given compatible real amplitudes $z$ of $f$, define

```math
 Z(w)=\big((1-u)(1-a)z(x),\ (1-u)a,\ u,\ uG\big).
 \qquad (2)
```

The squared norm is $H$. For any fixed payload vector $W$ below of squared norm $P$, use the **single vector** $`V(w,y)=Z(w)\otimes W(y)`$, up to the explicit modification in the address example. Adjoin the extra bits to the given target tree and join to the payload tree. Input and output trees need not agree.

Conversely set $`u=a=0`$, fix $c$ and choose a positive word of $P$. Divide the resulting outputs by the fixed $`\sqrt{P(y)}`$. This works on **every** solution of the enlarged source, even on a tree interleaving old and new bits. Specialize fixed leaves, evaluate constant scopes, absorb constant factors in same-scope linear gates and suppress unary tree nodes. Equivalently, keep a constant for each pinned-only scope until its parent is formed. This gives the common induced tree on the old bits. No enumeration of the possible words is needed.

For a loose edge bound, let $T$ denote the given compiled cost and $N$ the enlarged number of bits. By [the square conventions](kernels.md#order-of-operations), the original vector has at most $`T+1`$ channels, each recoverable in at most $`O(T+1)`$ edges. With a payload of $b$ coordinates of amplitude cost at most $C$ each, a separated product costs $`O(T+N+C+1)`$ per coordinate even with copying. Thus the compiled forward bound is $`O((T+4)b(T+N+C+1)^2)`$ including links. The inverse from cost $L$ takes at most $`O((L+N+1)^3)`$ by the same separate-copy convention. These bounds allow sharing. In particular for polynomially many appended bits and the polynomial-cost payloads below, polynomial compatible simulation of the enlarged family is **equivalent** to polynomial compatible simulation of the original family. The conclusion is about representation size, with arbitrary real coefficients.

## Three applications

Fix a partition on which the enlarged table factors. Call the one block containing $w$ the core block. It may also contain any subset of complete payload factors. All other blocks are called outside blocks. Substitutions into the core block may be synthetic too. They cannot depend on individual outside input values. For the [independent mixed test](kernels.md#a-vanishing-criterion-for-simultaneous-substitutions), if we do not count the core, take a nontrivially paired input there and absorb the two possible orientations into the output pairing.

### 1. Sharp linear bound with positive factors

Use the payload (4)–(5) of [the two-coordinate construction](kernels.md#two-directions-attainable-three-impossible), consisting of $t$ tilted groups of $k$ bits. Every outside block is a union of groups by that same minor argument. Each summand uses the two real baseline coordinates on all outside blocks except possibly the one containing the sign. A common linear output map on the **full tensor**, even one mixing every core and payload coordinate, preserves the resulting product of kernels. Thus at most one outside block can have real synthetic dimension above two. At most two can have mixed rank above two. In particular three blocks of real dimension three, or four of mixed rank three, are impossible even counting the core.

The unmapped vector passes the full single-block exterior test on **every** product cut. For a side containing only payload bits the earlier norm calculation just gains the squared core norm in the exterior. For a side containing $w$, take row combinations separately in each coordinate of $Z$. Complex multiplication by the exterior phase scales each resulting pair by the same exterior modulus. Exterior signs square to one. The sum therefore has the prescribed ratio. Each outside block has joint rank at least $`2(k+1)`$. These conclusions do not require a prescribed amplitude basis in the core.

The same argument works whenever the added factors have supplied compatible pairs of real amplitudes. Use their complex product in place of (4), and apply signs by modifying unary tables. The split condition is still needed, for example choose factors having no proper multiplicative split. No full-rank conclusion about arbitrary supplied pairs is assumed.

### 2. Arbitrary functions of the output with high individual ranks

Use (2) of [the group construction](slots.md#one-short-list-of-products-for-every-cut) on $`b_0=2^k-1`$ outside bits. The payload law is the positive product $`4^{|y|}`$. For every fixed core word the entire original observation depends only on the integer weight and group sum of the outside word. Those equivalences persist under any output-only function. The $`R=(b_0+1)^2`$ product factors in [the interpolation](slots.md#one-short-list-of-products-for-every-cut) can be taken **identical** for all core words, with just their vector coefficients depending on the core. Bits of the payload grouped with the core can be absorbed in the coefficients too.

By [the slot bound](slots.md#fixed-cut-count-after-polarization), on any $s$ outside blocks the product of the simultaneous dimensions is at most $`2^s(b_0+1)^4`$ even with independent left and right restrictions. A product partition of $`s+1`$ blocks can therefore use a common dimension at most $`2(b_0+1)^{4/s}`$. Yet all outside blocks admit at least their bit count plus one individually on the actual vector. The whole row space at the core cut passes too, since exterior action consists of a common scalar and a permutation on the payload label for every core coordinate.

### 3. A constant bound for arbitrary functions, with support constraints

Here is a different tradeoff. Use $c$ to address **one** of the outside bits, with a fixed surjection $`j(c)`$ onto their positions. Use $`|c|=\max(1,\lceil\log_2 b_0\rceil)`$. Group outside bits into factors of at least two bits, with $`B_i`$ the indicator that group $i$ is nonzero. Set

```math
 P=\prod_i B_i,\qquad
 V(w,y)=P(y)\, Z(w)\otimes e_{j(c),\,y_{j(c)}} .
 \qquad (3)
```

Realize $`B_i`$ monotonically as a sum over the position of the first one. The terms are disjoint products. Every bit matters to the law and the support forbids splitting a group, as the OR of two remaining bits has nonzero determinant. The squared norm is $HP$. Compute the address masks by summing indicators of the at most $`2b_0`$ selector words. Per coordinate, multiply the appropriate address mask into (2) and the chosen unary indicator into $P$ by compatible gate pairing on the respective subtrees. There are at most $`2b_0(T+4)`$ outputs and the two mask multiplications cost at most a polynomial in $`N+T`$ per output, for instance $`O((N+T+1)^4)`$ before explicit squaring. The inverse is the same pinning argument using any all-valid payload.

Let $D$ be **any** function of the entire output alone preserving observed squared lengths. On invalid payloads $`D(V)=0`$ because a zero observed length forces the real vector to vanish. On valid payloads its value for fixed $w$ depends only on the selected bit. Hence on all words it can be written

```math
 D(V(w,y))=\sum_j \mathbf 1_{j(c)=j}\,F_j(w,y_j)\prod_i B_i(y_i).
 \qquad (4)
```

For each outside block use the scalar baseline equal to the product of its support indicators extended linearly from words. Each summand in (4) uses this baseline outside at most one block. The [vanishing criterion](kernels.md#a-vanishing-criterion-for-simultaneous-substitutions) gives **at most one outside block of real dimension above one** and at most two of mixed rank above one. This remains true with unrestricted computation of $D$. The input representation is charged in full. The conclusion covers all less expensive readouts in particular.

These low interactions are compatible with high joint ranks. For a union of groups of total size $m$ the outside row span has dimension at least $`m+1`$. Restrict to valid words. Evaluating at each possible address reads both values of the selected bit, up to a nonzero coordinate of $Z$ at some $`u=1`$ word. The constant and the individual bits are independent on the all-ones word and the words with one zero. This construction makes **no** full one-cut extension claim. An observed address looking outside the row block can discard the distinction between its words.

For a positive alternative take the same selector with payload $`P=1`$ and no support masks. The one-dimensional bound is unchanged, but the added bits are then irrelevant to the source law. Another alternative making every outside bit relevant uses $`P=4^{|y|}`$ and replaces the multiplier in (3) by $`2^{|y|}`$. Then the remapping can also see the total weight. At any block of $m$ outside bits use the $`m+1`$ weight indicators as a baseline. All terms except the one touching that address block use this baseline there. Thus at most one outside block can exceed its baseline dimension in a real composition. Interpolating the total weight as in [the group example](slots.md) and using the two indicators per selected bit gives the additional bound $`2^s(2b_0(b_0+1))^2`$ on the product of the dimensions on $s$ outside blocks.

## Boundary and checks

These are **different redesigns**. Each one separately confronts all maps and product partitions in its claim. The cheap representation exists conditional on an input solution, with no assumed construction of the latter. For example the constructions become unconditional on substituting a product source with its scalar root. The converse direction permits pins precisely to recover the original source. A proof allowed first to pin the gates and repartition inside the core may be as hard as before. Nor do the claims rule out changing the amplitudes by returning to original word bits invisible at the output.

[Lean](Padding.lean) checks the gated squared length, the two minors, tensor-product norm identity and the vanishing of a two-block contraction through the two scalar kernels. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](padding.py) uses three starting amplitudes on a bit, including a zero table, with a five-bit core and two two-bit OR groups. It verifies all product cuts by a positive pivot, 1,536 entries and 1,728 zero coefficients on the two kernels for the addressed table. The proofs of the universal statements and the size implications are by hand. Independent review and priority are open.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map
python3 -B "$ticket/padding.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Padding.lean")
node graph/github_math.cjs "$ticket/padding.md"
```
