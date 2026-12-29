# Counting coupled components without preassigning their sites

**Candidate · circuit.** On the [same physical comparison](quotient.md#fixed-comparison-and-consequence) extend the [moving decision](moving.md) at `3d83b1bf44fffae6a0574ee61e6fc02b9f5e9875`. Here there is **no** tree or bound on the number of sites in one component. The cost depends on the number of distinct components meeting a set and on unresolved owners outside it. An input may use whichever of many fixed sets gives the least cost. The rank that implements this also selects the weight band. It gives a single decision on its domain and the same uniform short-score obstruction with arbitrary shared producers outside.

Keep the fixed colors, $`1\le r\le\lfloor\ell\rfloor`$, positive mobility bits, graph $`H_x`$ of nonmobile links and catalogue test 1 of [the moving construction](moving.md#a-tree-of-possible-sites). Every component must fit a catalogue set of size at most $`V=\lceil H_0\ell X^\gamma\rceil`$. Use at most $`O(P^{5/4})`$ such sets. We retain $`G=1+\log_2 X=o(\ell)`$ and $`w_0=\lfloor c\ell/G\rfloor`$ for sufficiently small fixed $`c\gt0`$. All thresholds and tables below are ordinary binary gates with constants and wiring as in the brief. The hypothesis on small components is for $`H_x`$. The graph before the new transfers can have a linear connected component, even one meeting all the trials.

## A positive count and two tests for belonging together

Write $`C_i`$ for the component of owner $i$ and $`p_{ij}=[C_i\ne C_j]`$. The latter are positive signals by dual reachability on mobility bits. An owner is ambiguous if its own permitted choices give at least two distinct syndromes, a positive test $`a_i`$ by the fixed local alphabet. For a fixed set $D$ of owners, form the following positive bits.

* On $D$ take $`m_i=\bigwedge_{j\in D,\ j\lt i}p_{ij}`$. Their sum $`\nu_D`$ counts the distinct components meeting $D$, irrespective of how many members lie together.
* For $`i\notin D`$ take $`a_i`$, and set $`u_i=a_i\land\bigwedge_{j\in D}p_{ij}`$. Such a marked $`u_i`$ lies outside every component meeting $D$.
* Put $`d=\lfloor\log_2 V\rfloor`$. For each $`i\notin D`$ and $`0\le h\le d`$ include $`u_i\land[|C_i|\lt2^{h+1}]`$. The size comparison is a lower threshold on the number of separated owners.

The count of these bits, counting the gated thresholds and excluding the intermediate wires $`u_i`$, is

```math
 R_D=\nu_D+\sum_{i\notin D}a_i+
 \sum_{\substack{i\notin D\\ u_i=1}}
 \left(1+d-\lfloor\log_2 |C_i|\rfloor\right).                  \qquad (6)
```

The formula applies when the catalogue test passes. Else use the bit count itself. Directly counting the components meeting the ambiguous owners by the same minimum rule would have required the negation of ambiguity at earlier owners. This is the first failed premise of the simpler test. Formula (6) avoids it.

Suppose for now that we have the exact bit count. Obtain both polarities of each counted bit by keeping the positive bit and testing whether the sum of all the others reaches the count. This recovers the ambiguous outsiders and $`u_i`$, the latter at $h=d$ on the branch. It gives the size grade $`h_i=\lfloor\log_2|C_i|\rfloor`$ of each such marked owner. We claim it suffices to find the exact equivalence relation induced by $`H_x`$ on

```math
 Y=D\cup\{i\notin D:a_i=1\}.
```

Every member of $Y$ other than a marked $`u_i`$ belongs to exactly one component with a known minimum in $D$. For such a member, membership at a particular minimum is certified by separation from **all other** minima. Nonmembership is the positive separation bit itself. The test uses the available complements of the minimum indicators. For the remaining members different grades imply different components. For a common grade $h$ use the positive test

```math
 |C_i\cup C_j|\lt 2^{h+1}.
```

Its left-hand set has complement counted by the bits $`p_{iv}\land p_{jv}`$ over all owners $v$. Two different components each have size at least $`2^h`$ and are disjoint. One component has size strictly below $`2^{h+1}`$. This proves the claim, giving both polarities via agreement and separation. The procedure also works with $D$ empty, no ambiguous outsiders or singletons. There is no inference of simultaneous adjustability from projections at individual sites.

## One table per actual group of sites

Canonically index each group of $Y$ in one component by its least member. The preceding tests give masks for these groups and their complements, with an inactive index contributing just the singleton zero table. For a group $T$ and target $`z\in\mathbb F_2^r`$, take the AND over catalogue sets $S$ **containing every member of** $T$ of the following test. On $S$ require local choices and all nonmobile internal equalities as in [the joint tables](moving.md#project-a-local-answer-before-combining-it), and impose just the equation

```math
 \sum_{i\in T\cap S} s_i=z .
```

For an omitted test OR in the signal that some group member lies outside $S$. Also require plain feasibility on every $S$. It would be incorrect to require the displayed sum on a proper portion of $T$.

A global choice attaining $z$ there gives every required witness by restriction. In the other direction take one containing set for the **whole** component and restrict the corresponding witness to it. Different groups are in distinct components. The selected witnesses thus coexist. For components missing $Y$ use a plain containing test. Every owner outside $Y$ has at most one possible syndrome, so its own attainable singleton table gives precisely its contribution whenever there is a witness. Sum the group tables and these singleton tables by XOR convolution, substituting the singleton zero at a skipped index. Read the zero entry. This enforces exactly [condition (4)](moving.md#release-to-a-color), including the single global cancellation of all transfer paths.

The local signed calculation uses the site mask as parameters in the rows of the binary equations. For **each fixed mask** the predicate is monotone in local permissions and internal mobile flags. This is enough for the cleared-set construction. Use the [weight-band recursion](quotient.md#decision-cost) on just these ordinary coordinates. Keep the two parameter rails unchanged in every recursive copy. Even when a cleared coordinate could have changed the mask had the circuit been rerun, correctness of the recursion refers to the very same fixed-mask predicate at that smaller vector. All its required mask polarities are available before this calculation. No parameter is used to build the selector that supplies its own rank.

## Selecting the least cost at no additional levels

Fix a nonempty list $`\mathcal D`$ of at most $`\lfloor\sqrt P\rfloor`$ sets $D$ before seeing input. Include the empty set if desired. Allow a budget $`b_*=\lfloor c_*P/w_0\rfloor`$ for any fixed $`c_*\gt0`$. Let $`R=\min_{D\in\mathcal D} R_D`$, and let $H$ count the fixed vector of $`N=\Theta(P)`$ raw ports and all mobile flags. For $`2\le w\le w_0`$ take the **one** rank

```math
 J=\lfloor H/w\rfloor+\min(R,b_*),\qquad
 k_w^*=\left\lceil\log_2(1+\lfloor N/w\rfloor+b_*)\right\rceil . \qquad (7)
```

Positive thresholds for $R$ are ANDs across the list. Use threshold convolution for the sum in (7). Put $`E\lor[R\gt b_*]`$ at the first NOT input and its complement AND $B$ AND catalogue test 1 at the second. Use the selector only on this branch, with topologically ordered bits equal to the padded binary encoding of $J$. Use the arbitrary full source with shared suffix gates on the other branch.

Decode $`f=\lfloor H/w\rfloor`$ and $R$ on the branch. For each proposed pair $(f',R')$ require both lower thresholds and the selected equality $J=f'+R'$. Only the true pair can satisfy all three conditions. Use these exact flags for the ordinary weight band and the count tests. For the answer take

```math
 \bigwedge_{D\in\mathcal D}
       \left( [R_D\ge R+1]\ \lor\ \text{decision for }D
                    \text{ using count }R \right).                \qquad (8)
```

The guard in (8) uses the flags for $R$ and the positive thresholds for $`R_D`$. A larger count may decode inconsistent parameters. That term is automatically one. Every minimizer uses the correct count, at least one exists and **every** minimizer gives the correct decision. This explains why no arbitrary tie-breaking, signed comparison of costs or extra selection level is needed. The actual branch uses $01$ then the $`k_w^*`$ rank bits then trailing zeros.

## Costs and obstruction

There are $`O(P(1+\log_2 V))`$ counted bits per set $D$. Computing all sums omitting one bit separately by triangular tables costs $`O(P^{3+o(1)})`$. All pair union sizes via triangular tables cost $`O(P^4)`$, including the use of all grades by reading the indicated cuts. Constructing the masks, skipped-set guards, selector and decoded comparisons fits $`O(P^4)`$ per set. At most $`O(P^{5/4}P2^r)=O(P^{13/4})`$ local tests per set cost $`O(P^2)`$ apiece. The signed parameter masks enter only inside the local elimination of size polynomial in $`V+\ell`$. The binomial estimate for cleared supports is unchanged. Convolution costs $`O(P4^r)`$. Thus the price per set is $`O(P^{21/4})`$ and the whole price within the full circuit is

```math
 s'=s+O(P^{23/4}+k),\qquad k'=2+\max(k,k_w^*)
```

for a full source of size $s$ and $k$ NOTs. The cap $`P^8`$ holds eventually for $`s\le P^8-P^6`$ and logarithmic $k$. With a saturated source the estimate only gives a cap $`P^8+O(P^{23/4})`$, inside every fixed power above eight eventually. No exponent depends on the saving.

Take $`w=w_0`$. On this branch $`k_w^*=\ell-L+\log_2 G+O(1)`$. All branch positive labels satisfy the same spacing as in [the score bound](quotient.md#arbitrary-source-and-scores), hence every such distinct sequence and every nonnegative prefix score of depth at most $j$ and uniform mean $`W\gt0`$ obey

```math
 \alpha(m+1)/W\le 2^j+4\cdot2^{k_w^*}=O(2^j+PG/\ell).
```

The positive sequence may even change the minimizing set at every step. Neither skipped negative labels, probe-only failures, conditioning nor shared source computations affect the bound. When $D$ is empty, arbitrary ambiguous locations number up to order $`PG/(\ell(1+L+G))`$ without any further size promise. At $`\Theta(V)`$ component size the allowed order is $`PG/\ell`$. For a fixed $D$ without ambiguous outsiders one can instead have **linearly many** ambiguous sites in $`O(PG/\ell)`$ components, with no fixed bag for them. A smaller scale for the count can be traded for a larger width only subject to the same band bound. This controls a restricted class and gives no complete separator with growing saving unless an appropriate source already exists.
