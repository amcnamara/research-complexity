# The exact lower witness can cost exponentially more than the final answer

The existence test in [the interval theorem](interval.md#polynomial-cost-for-a-tree-of-threshold-gates) has a natural interpretation. Look for a low positive word inside the current input. Its exact value on **all** legal replies can be expensive even when every crossing has a successful single insertion. Here is a separation between computing this intermediate bit and computing the final bit. It also limits a direct generalization of the [weighted algorithm](weighted.md).

## Claim and cost model

Take even $n$, $`a=n/2`$, $`b=a+d`$, $`1\le d\le n/4`$. Let $d$ diverge, however slowly. At each such length there is a fixed positive guard of polynomial size and a family of legal positive branch pairs with the following properties.

* For **every** compatible increasing output with this guard there is a universal positive circuit on the band of polynomial size in $n$ and the supplied size. One level of insertions suffices.
* For the indicated family, computing the following bit throughout the band has a sharp cost.

```math
W(x)=[\exists X\subseteq x:\ |X|\ge a,\ G(X)=0,\ B(X)=1] \qquad (19)
```

Under the external sparse matching premise the minimum number of binary gates for a common positive construction across these branch pairs is

```math
2^{\Theta(d\log(n/d))}
```

The same holds for the exact existence bit in the singleton test of (6), including on **actual** replies of the branches. The two bits coincide in this family.

The lower bound counts gates of a common positive circuit with inputs $x$ and the actual singleton replies. Even giving it the monotone parameters defining the branches does not help. Alternatively allow any number of adaptive positive sites, charging each site at least one and counting intervening gates. The same asymptotic lower bound applies. For the first growing width it is $`n^{\Omega(d)}`$. This is a **gate** obstruction to implementing a specified intermediate result, even though the information in the singleton replies suffices.

There are two essential qualifications. The branches may be chosen separately for each parameter, but the way to compute the intermediate bit cannot be redesigned per parameter. The graph parameter below indexes descriptions and is outside the $n$ bits whose weights are tested. Also, a circuit asked only to compute $F$ may bypass (19) wherever the high branch already suffices. That escape occurs in the proof.

## External input

Use the public Lean statement [Cslib Frontier, `degreeThree_lower_bound`, lines 94–107](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107), December 25 revision. For every sufficiently large $r$ there is a bipartite host with $r$ vertices per side and maximum degree three such that every monotone gate graph deciding perfect matching on its subgraphs has size at least $`2^{c r}`$ for a common $`c\gt0`$. Inputs may name all pairs. This is an external public result used conditionally here. I checked the pinned theorem statement and [HOST's audit](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [build receipt](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). No host uniformity, randomized lower bound or new external build is assumed.

## Encoding one choice by each omission

Set $`l=\lfloor\log_3(b/d)\rfloor`$ and $`r=dl`$. Then $`b/d\ge3`$, so $`r=\Theta(d\log(n/d))`$. Fix the host for $r$. At each left vertex number the incident edges by distinct slots in $`\{1,2,3\}`$ and mark unused slots invalid. Partition the rows into $d$ blocks of $l$ rows. Each block has $`3^l`$ symbols, one per vector of slot choices. A symbol is valid if all its edges exist in the host and have distinct right endpoints. Two valid symbols in different blocks are compatible if their right endpoints are disjoint.

Fix a set $Q$ of $b$ coordinates, with one position per block and symbol, using $`d3^l\le b`$ positions. Its other positions are fillers. On sets $R$ of omitted positions inside $Q$ make a positive test $C$ requiring both of the following.

* Each block has some valid symbol in $R$.
* For every pair of blocks, some compatible pair of their symbols lies in $R$.

This costs $`O(n^2)`$ by direct ORs of singleton or pair tests and a final AND. The test may use different symbols in different comparisons. With at most $d$ omissions, passing forces exactly one symbol per block, no fillers, and all selected choices pairwise compatible. This gives a perfect matching of the host by injectivity between equal finite shores. Every perfect matching supplies such omissions.

Define the positive guard

```math
G(U)=[U\not\subseteq Q]\ \lor\ \neg C(Q\setminus U).
```

The second term is the positive dual of $C$ on the raw coordinates in $Q$. Every low word of weight at least $a$ is exactly $Q$ minus $d$ symbols encoding a perfect matching. In particular there are no low words above $a$. The [insertion construction (10)](height.md#two-directed-approximations) with depth one therefore makes the true low inputs pass and keeps all false high inputs rejected. Equivalently use $`A\lor (B\land G^*((A(x\cup\{i\}))_i))`$ on the band. This is polynomial for arbitrary compatible branches.

## Legal replies carrying the parameter

Let $z$ describe any subgraph of the fixed host. Give each symbol position $i$ an availability bit $`p_i(z)`$, zero for an invalid symbol and otherwise the conjunction of the corresponding edge bits of $z$. Put $`p_i=0`$ at fillers in $Q$. Use the positive branches

```math
B_z(U)=\bigwedge_{i\in Q}(U_i\lor p_i(z)),\qquad A_z(U)=G(U)\land B_z(U).
```

For each fixed $z$ the availability bits are constants, and the one-NOT source computes the increasing function $`B_z`$ everywhere. When $z$ varies these branches are still positive in all their arguments.

At the single legal band input $`x=Q`$, both identity answers and all $`A_z(x\cup\{i\})`$ equal one. The singleton deletion replies inside $Q$ are precisely $`p_i(z)`$. A witness in (19) is exactly a compatible list of available symbols, equivalently a perfect matching in $z$. More generally throughout the band the singleton existence test agrees with (19). A witness passes all required replies by monotonicity. Conversely a candidate must contain each mandatory position, since omission requires a positive answer to deleting it from $x$ and every mandatory position is required by $`B_z`$. Thus $`B_z(X)=1`$.

Suppose a common circuit of cost $K$ computes this test. Fix $`x=Q`$ and wire its replies and any direct parameters from $z$. This is a positive substitution of size polynomial in $n$. For extra adaptive sites, substitute the two displayed positive branch formulas on each ordered list of earlier wires, charging at most $`(K+1)n^{O(1)}`$ in total. The resulting positive circuit decides perfect matching on every subgraph of the selected host. Adding $`O(n^2)`$ for inputs and constants covers the external gate convention. Its lower bound forces $`K\ge 2^{\Omega(r)}`$, since $`r/\log n`$ diverges for growing $d$. Indeed for $`d\le\sqrt n`$ the logarithm in the row count is at least half the logarithm of $n$. For larger $d$ the row count is at least $`\sqrt n`$. The argument with site overhead makes no claim at bounded width.

For the upper bound enumerate the possible omitted symbol lists of length $d$. For each valid compatible list require all raw bits in the remaining word and all deletion permissions in the list. These conditions suffice because the only potentially mandatory positions omitted are selected symbols. The total charge is $`O(n3^{ld})`$, also allowing a direct evaluation of the permissions. This is $`2^{O(r)}`$.
