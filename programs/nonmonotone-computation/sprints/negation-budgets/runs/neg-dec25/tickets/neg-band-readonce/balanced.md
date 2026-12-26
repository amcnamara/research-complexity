# One test family for unrestricted elimination

Let $`C_0`$ be one bit and let $`C_{j+1}`$ be the AND of two ORs of two copies each of $`C_j`$, on fresh bits throughout. Thus $`C_j`$ has $`N=4^j`$ essential inputs, all its leaves at depth $`2j`$. Below, polynomial bounds are nonuniform with an exponent fixed for each fixed source exponent. Use [the full-cube model](compose.md).

## Equivalence

The following assertions about **source-specific** positive DAGs are equivalent.

1. Every polynomial source with one shared NOT whose guard admits a polynomial-size positive formula has polynomial positive size.
2. The same holds for all read-once positive guards.
3. It holds for just $`C_j`$, on its $`N`$ ports, with a linear-size source and **every port essential to the output**.

A formulation with polynomial bounds in $`n+s+L`$, for a supplied positive formula with $L$ leaves, follows from the proof of the last implication. By unfolding, a polynomial-size positive formula exists for every positive guard circuit of logarithmic depth. Conversely monotone formula balancing gives logarithmic depth for polynomial formulas. There is no such premise here on the rest of the source.

Only the last implication back to the first needs proof. Ignore constant outputs and constant guards, which have immediate simulations. The ingredients are classical monotone balancing and [SIGN's projection decoder and essential square reduction](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/proof.md#it-suffices-to-handle-linear-sources-and-essential-square-guards). Here they are applied to the single fixed alternating family, including repeated and missing labels.

**Balancing and labeling.** For a simplified positive binary formula with $`L\ge2`$ leaves, descend to a child with more than $`2L/3`$ leaves as long as possible. The larger child at the stopping node has between $`L/3`$ and $`2L/3`$ leaves. Call that subformula $S$ and the surrounding context $K$. Apply the monotone identity

```math
K(S)=K(0)\lor(S\land K(1)).
```

After constant simplification each recursive formula has at most $`2L/3`$ leaves or is constant. This yields depth $`d\le2\lceil\log_{3/2} L\rceil`$ without negated leaves. For $`L=1`$ take $`d=0`$. Any such nonconstant formula of depth at most $d$ is a projection of $`C_d`$ by variable labels only. At AND repeat each child on both sides of its corresponding OR. At OR repeat the whole pair in the other OR. A leaf filling a deeper tree is copied to all its positions. Increasing $d$ further also works.

Choose the smallest integer $`j\ge d+1`$ such that $`4^{j-1}\ge s+n+3`$. Hence $`N=4^j`$ is polynomial in $`s+n+L`$. In the first OR of $`C_j`$ label both copies of $`C_{j-1}`$ for the original guard $G$. Write $W$ for that OR on fresh independent ports. In the second OR reserve one whole copy of $`C_{j-1}`$ for padding. Use the other for a raw copy of every original variable, two selectors $u,v$, and at least one extra bit. Put any spare bits there in the extra set. The original labels and raw copies define a projection $P$ into the active and raw positions, with $`W(P(x))=G(x)`$.

**Decoder.** Let $`L_i,U_i`$ be the AND and OR over all positions labeled by variable $i$, including its raw copy. On independent inputs $z$ compute

```math
D_i(z)=L_i(z)\lor(W(z)\land U_i(z)).
```

On a projected word this gives $x$. At $`W=0`$ we have $`D=L`$ and $`P(L)\le z`$ on the labeled positions, so $`G(D)=0`$. At $`W=1`$ we have $`D=U`$ and the reverse comparison, so $`G(D)=1`$. This is the [projection criterion](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/transfer.md#when-can-the-guard-itself-be-recovered) without constant labels. Its cost is linear since the label classes partition the designated positions. Here $L$ in the decoder denotes the vector of lower values.

**Full cube and essential ports.** Let $p$ be the AND of the padding copy's bits, and $r$ the OR of all nonpadding ports except the selectors. Use the source

```math
p\land\big((u\land(A(D)\lor(B(D)\land\neg C_j)))\lor(v\land r)\big). \qquad (12)
```

Whenever $`p=1`$ the second OR of the guard is one and $`C_j=W=G(D)`$. Thus the whole function equals $`p\land((u\land F(D))\lor(v\land r))`$ everywhere and is increasing. Expose every nonpadding nonselector via $`p=v=1,u=0`$, and expose $v$ with any extra bit on. Expose $u$ on a projected true input with padding on and $`v=0`$. The same input with $`u=1`$ exposes each padding bit. The guard is computed once, including its subtree $W$. Charge $`N-1`$ gates for it, one NOT, at most $`2(s-1)`$ for frozen copies, and $`O(N+n)`$ positive gates for the decoder, selectors and additional tests. The construction is acyclic and linear in $N$.

Set the padding to one, the extras to zero, $`u=1,v=0`$, and substitute $P$ in any positive circuit for (12). This gives $F$ with no added gates. The same substitution works on every draw of a pointwise randomized simulation. With fixed advantage, polynomial-size randomized and exact positive DAGs are equivalent here by taking a majority of $`O(N)`$ independent copies, fixing a list correct on all inputs by a union bound, and implementing the majority by positive counting gates.

## Sharp obstruction to a common simulation

Consider any nonconstant increasing outer bit $K$ on $m$ inputs. Let $a$ be the fewest ones in a true input and $b$ the fewest zeros in a false input. Substitute a fresh copy of $`C_1`$ at every position. Even with adaptive positive calls in the [common-query model](rows.md#the-criterion), a cap $Q$ per draw and pointwise error $`\epsilon\lt1/2`$ require

```math
Q(2^{-a}+2^{-b})\ge 1-2\epsilon . \qquad (13)
```

For the guard made by substitution use the [first-drop experiment](rows.md#the-lower-test-with-unequal-choices). Independently in every block choose $Y$ with one uniform port on in each pair, then erase a uniform pair to obtain $X$. All choices are independent. The block values are all one for $Y$ and all zero for $X$. Use the legal targets $`h_X,g_Y`$ and the same seed as in that experiment. Each target needs at most a linear number of gates beyond the guard. Thus take a polynomial-size $K$ for polynomial sources.

* Given $X$ and the seed, the lower site's query is fixed. If high it has at least $a$ full blocks. To lie in $Y$ it must guess a hidden bit correctly in each of these blocks, probability at most $`2^{-a}`$.
* Given $Y$ and the seed, the upper site's query is fixed. If low it has at least $b$ failed blocks. In each choose a pair it leaves entirely empty. To contain $X$ that pair must have been erased, probability at most $`2^{-b}`$ independently across the blocks taken together.

Summing over the first possible drops proves (13). For $`m\ge2`$ the same lower bound holds with **all output variables essential**, still with linear overhead. Let $R$ test that every block contains a one and let $S$ test that some pair contains two ones. Use the targets

```math
f_X=S\lor(R\land h_X),\qquad f_Y=S\lor(R\land g_Y).
```

At $X$ the first gives one and at $Y$ the second gives zero. Each variable is essential on both targets, as seen with just its mate on and then both on. A different block is empty, so $R$ stays zero. The branches for a target $f$ are $`G\land f,G\lor f`$, where $G$ is the substituted guard. A first drop on either branch for ordered queries $`w\subseteq w'`$ needs $`f_X(w)=1,f_Y(w')=0`$. This forces $`S(w')=S(w)=0`$ and $`R(w)=R(w')=1`$, hence $`X\subseteq w\subseteq w'\subseteq Y`$. This is exactly the constraint used above. The same guard and the same tests serve every pair of targets.

Apply (13) with $`K=C_{j-1}`$. Both $a,b$ double at each step from one, giving $`a=b=2^{j-1}=\sqrt N/2`$. The number of maximal zeros of $`C_j`$ is $`2^{2^j-1}`$, since this count starts at one and changes by $`z\mapsto 2z^2`$. The pure CNF construction thus costs $`2^{O(\sqrt N)}`$ calls. This proves a sharp $`2^{\Theta(\sqrt N)}`$ worst common-query count even with free positive processing and fixed pointwise advantage. In particular no polynomial use of (2), with any grouping, can suffice on this family.

The equivalence concerns unrestricted redesign. The targets in the lower test themselves have short positive circuits. A query bound against common wiring cannot resolve the equivalent assertions. This leaves one concrete decision for the unrestricted case, whether every linear-size compatible source on the perfect alternating family admits polynomial positive size.
