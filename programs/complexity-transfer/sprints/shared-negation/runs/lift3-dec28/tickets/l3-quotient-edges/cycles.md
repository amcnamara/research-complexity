# Choosing the signs of quotient functions can cost the whole logarithm

**WINDOW · circuit · candidate.** Use the [ordered host, singleton, closures and physical cost](directions.md). Even restricting to a single connected failed region with **one relative equation at every socket**, preparing a consistent orientation of local binary functions can cost $`\ell-O(1)`$ NOTs at any size. The result includes arbitrary input-dependent grouping with an identifiable choice. The circuit need only expose one bit per available argument of a requested function, with unrestricted behavior off that domain. No vertex charge, positive answer, or full witness encoding is required for the bound. A [decision on the very same words](contraction.md) bypasses it. The bound does not follow just from needing to select a valid witness.

## A lift with no given origin

Use the actual [all-owner zero-physical-excess installation](https://github.com/amcnamara/research-complexity/blob/642400602e5a2a795358e39a32d0083dcc0ced0f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess/installation.md#no-intermediate-site-is-needed) on the [fixed socket graph](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). Keep a mark at one public reserved socket. The logical graph is connected with $`\Theta(P)`$ sockets and minimum degree two. Fix any subset $`E_0`$ of its edges. On every other edge use the entire alphabet with any fixed surjective binary table. On edges in $`E_0`$ use the following independently chosen **oriented states**.

* On a pair of three distinguished labels give the two labels opposite bits. There are six states.
* On all three use any nonconstant binary table. There are six states.

Write $`f_e`$ for the bit function of the state. At socket $v$ allow all tuples of these domains with sum of their incident bits equal to a fixed $`c_v`$. Take odd total demand. Replacing a pair state by an extending triple state only adds permissions and hence only adds raw ports. Each pair has two extensions and each triple two restrictions of the indicated kind. The bipartite graph is a connected 12-cycle. For instance the ordered pair $(a,b)$ with bits $(0,1)$ can move in two steps by replacing either one of its entries by the third label. These moves visit all six ordered pairs.

All of these words are in $`V\cap Z`$. To check this on the logical blocks, every label is locally supported since another incident table is onto. Inside the product of the projected affine hulls there is precisely the indicated affine equation. Indeed any affine equation on the local tuples is a sum of functions of the individual labels plus a constant. Interchanging two labels in one fiber shows that its summands are constant on each fiber. Each is thus affine in the corresponding table bit. Flipping any two table bits shows that their multipliers are all equal. Every function on a subset of the one-hot labels extends affinely on its span because the reduced labels are affinely independent. This proves the equality of hulls, also at degree two. The projections match without any deletions and $`r_v=1`$. Adding the equations rules out a common assignment. The physical installation transfers this failure with every reviewed regional answer fixed. This use of the lift takes no auxiliary data from the input.

Furthermore any odd linear witness, with arbitrary choices of unary extensions, has these same nonzero functions on differences. At each site its restriction to the projected directions is zero or the given normal. Equality on a shared edge propagates this choice by nonconstancy. A witness using zero everywhere on those directions has even total, by evaluating its summands at arbitrary common edge origins. Consequently the normal is used everywhere. In the graph of directions all the effective nodes are in **one** ungrounded class. This holds even though a pair domain on an edge has dimension only one and a triple domain dimension two.

## What has to be exposed for the obstruction

For an input let the computation designate a list of subsets $B$ of $`E_0`$. A fixed list is allowed. More generally the list must be the same on comparable challenge inputs when the word of NOT inputs is the same. For example identifiers computed with both signs inside the circuit suffice, since all those outputs are increasing when the NOT gates are fixed. The designation always depends only on the raw input. A partition can change with the input. Allow any shared gates and any off-index redesign. For each designated $B$ suppose that for every tuple $a$ of **available labels** in the Cartesian product on $B$, some gate or positive readout supplies
```math
                      h_B(a)=t_B+\sum_{e\in B} f_e(a_e)\pmod 2 .
```
The choice of $`t_B`$ is unrestricted, separately for every subset and every input. The readout for a common identifier and argument must be increasing between comparable challenge inputs with the same word. It can use arbitrary gates already charged, with extra positive computations, and need not distinguish unavailable labels. A choice depending only on the NOT word can even be made for free. Single-edge sets ask only for an orientation of the nonconstant quotient function up to a flip. This includes producing the two sides of its partition, a normalized table, or any code from which this side can be read positively. It also includes a single chosen occurrence per boundary edge. Mere tests of equality or difference on **pairs** of labels do not give this readout.

Let $\mathcal C$ consist of even subgraphs of $`E_0`$, viewed as binary vectors, including zero. Require that on every challenge input the map
```math
             z\longmapsto\left(\sum_{e\in B}z_e\right)_{B}
             \quad\text{on }\mathcal C
```
have rank at least $s$. These sums are modulo two. We prove $`2^k\ge 1+\Omega(s)`$ for the number $k$ of physical NOT gates, without any size hypothesis. A list of all singleton sets has rank equal to the cycle dimension. For groups reading only the parity on their **entire** cut, the rank is zero since cycles meet cuts evenly. The distinction matters to the escape.

## Entropy in the choice of orientations

Order NOT inputs topologically with the first digit most significant. Along any increasing chain the word never decreases, by positivity before its first differing digit. For each oriented realization $x$ let $Y(x)$ be the designated list together with its vector of constants $`t_B`$ measured against the generating functions. This is a mathematical variable for the proof only. On a single pair-to-triple extension with unchanged word, the list stays the same. On each common Cartesian product for a nonempty $B$ the functions summed in the formula agree between the realizations. The sum takes both bits. A change of the constant would lower a one on some old available tuple, impossible by positivity. Omit empty subsets, which contribute no rank. Thus **every change in $Y$ forces a strict word increase** on such a step.

Independently at each edge of $`E_0`$ draw a uniform pair state with probability $`1-p`$ or a uniform triple state with probability $p$, for $`1/4\le p\le3/4`$. Use base-two entropy. Flipping both colors of the whole table at each edge of an even subgraph leaves all raw inputs unchanged, including all socket permissions. This action preserves the sampling law. Conditional on an orbit the realization is uniform, the designated list is fixed, and the vector of constants translates by exactly the map above. It is uniform on a coset of size at least $`2^s`$. Hence $`H(Y)\ge s`$.

Put $`m=|E_0|`$ and write $`X_i`$ for each independent state. We give the short product estimate explicitly. Since $Y$ is determined by the states, the [chain rule and conditioning inequality](https://arxiv.org/pdf/0901.0044#page=4) of Madiman and Tetali, Lemma IV, together with independence give
```math
 \begin{aligned}
 H(Y)&=\sum_i\big(H(X_i)-H(X_i\mid Y,X_{\lt i})\big)\\[0pt]
 &\le\sum_i\big(H(X_i)-H(X_i\mid Y,X_{-i})\big)\space
     =\sum_i H(Y\mid X_{-i}).
 \end{aligned}
```
Here $`X_{-i}`$ denotes all other states. Conditioning reduces entropy. At fixed other states each summand costs at most $`\log_2 12`$ bits and vanishes on a constant fiber. On every nonconstant fiber at least one of the twelve directed extensions changes $Y$ by connectivity of the cycle. Let $`q_i(p)`$ be the probability of a change when drawing those other states at bias $p$ and a uniform directed extension at $i$. Then
```math
                   \sum_i q_i(p)\ \ge\ \frac{s}{12\log_2 12}.
```

For each coordinate independently sample a uniform directed extension and a uniform time in $[0,1]$. Start with all pair states and perform the extensions in time order. This is an increasing chain of **actual residual negatives**. At time $p$ of coordinate $i$, all other independent states have precisely the required mixture because each end of the cycle is uniform on its side. Integrating over the middle half of the interval gives at least $`s/(24\log_2 12)`$ expected strict increases. A word of $k$ bits can increase strictly at most $`2^k-1`$ times. This proves the bound. Sampling constructs a test chain only. The receiver and the lower comparison allow no errors or random advice.

## Growing groups still expose linear rank

Take $`T=\lfloor\eta\ell\rfloor`$ owners with fixed sufficiently small $`\eta\gt0`$. Use the given induced packing to obtain $`\Omega(P/T)`$ disjoint expanding sets of that size. Include all sockets of each selected owner and every link inside its set. These connected graphs have order $`n=J T`$ for the fixed cycle length $J$, and uniform edge expansion $h$ by [cycle rounding](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). Let $`E_0`$ be the union of their internal edges. Retain **all** other edges with full tables. Logical failure still uses the whole connected graph. There are no independent failures isolated within the packing.

Consider **any** partition of the sockets into groups of size at most $`\gamma n`$ for the small fixed fraction specified below, even allowing disconnected groups and groups spanning different packed sets. Designate one singleton readout for each edge in $`E_0`$ crossing the partition. In one packed graph contract the connected components of edges lying within groups. The resulting connected multigraph has node weights at most $`n/4`$ in original sockets. Its cycle space is the image of the original cycle space on the crossing edges. Indeed the parity condition after contraction is necessary. Conversely pair the odd endpoints inside each contracted component along its connecting paths to extend any even crossing set.

Choose a spanning tree of the contraction and a weighted centroid, obtained by moving into a branch heavier than half until there is none. At least $`3n/4`$ weight is outside the centroid, in branches of weight at most $`n/2`$. To bound **the number of nontree edges**, a single balanced cut at a centroid with unbounded degree would not suffice. Instead apply expansion to every such branch in the original graph and sum. Tree edges account for one crossing per branch, and every nontree edge for at most two. The tree term can still be linear if there are many branches. The centroid has at most $`3|W|`$ incident edges for its weight $`|W|`$ at maximum degree three. Choose the group cap
```math
                       |W|\le \gamma n,\qquad
        0\lt\gamma\le\min(1/4,h/(2(h+3))).
```
Then $`h(n-|W|)\le3|W|+2d`$ where $d$ is the number of nontree edges. Thus $`d\ge hn/4`$. This is the projected rank by the fundamental cycles of the spanning tree. Summing over the packing gives $`s=\Omega(P)`$. Omitting any $`o(P)`$ requested singletons preserves this conclusion provided the retained list obeys the same identification rule.

Consequently all such preparations, including per-input identified partitions into $`o(\ell)`$ sites or a sufficiently small constant times $\ell$, require $`k\ge\ell-O(1)`$. This excludes both proposed savings and every smaller unbounded saving at every degree, including $`P^8`$, even along subsequences. More generally a projected rank $s$ gives $`\log_2 s-O(1)`$ for $`s\ge1`$. The argument extends to unbounded packed sizes $T$ in the available range with the same fraction rule. The explicit low-price escape below uses logarithmic $T$. This statement leaves open unmarked choices, reconstruction of joint relations only and decisions exposing no such parity functions.
