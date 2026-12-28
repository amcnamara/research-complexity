# A shallow prefix costs additional negations

**GLOBAL · candidate for the circuit obligation.** Use the [common-cut conventions](../l2-common-cut/evidence.md#fixed-decision-and-scope) at `9a8c4ba9d6068d3a6d93e9da072637ac276f52c0`. At every sufficiently large order $v$ take the first valid labelled choice of the [uniform graph](../l2-uniform-host/proof.md) at `3b08d31999346ead42f6f26b64432e6cfdf6d510`, with charge one only at the first core vertex. The proof works for every compliant choice at the fixed constants. The graph and charge are selected before the budget, circuit, depth or prefix. Put $`P=16v`$, with sixteen ports per vertex and $`2v`$ edges. A coherent row chooses a binary address on each edge and enables the corresponding tuple at each vertex. A Bob column uses any two data bits per edge, enabling a tuple when the sum of the selected bits is the public charge at its vertex, modulo two. Require exact acceptance above every row and rejection below every column. Other answers are free.

Let $s$ count each physical binary AND, binary OR and unary NOT once, including all producers and input complements, with free inputs, constants, wires, depth and fan-out. Let $k$ count actual NOTs. In some topological order suppose the inputs to the first $j$ NOTs, after fixing earlier NOT outputs at every prefix, have positive unbounded fan-in descriptions of depth at most a fixed $`h\ge1`$. Assume polynomial total description size including the prefixes. There is no assumption on the depth of any actual gates or the remaining $`k-j`$ producers. All logs are binary.

## Finding

Use the three premises of [the uniform review](../l2-check-uniform/review.md#inputs-to-the-implication) at `a5152c21b5bcc4cd3d59f9aecc257d41ff818359`, specified below. For $`s\le P^8`$ and $`0\le j=O_h(\log\log P)`$,

```math
\begin{aligned}
k&\ge j+\log P-\log\log P-O(1) &&(h\le2),\\[0pt]
k&\ge j+\log P-(h-1)\log\log P-6\log\log\log P-O(1) &&(h\ge3).
\end{aligned}
\qquad (2)
```

Constants can depend on the fixed description bound, depth and family. Any other fixed polynomial physical cap works with a change of constants. In particular $`j=\lceil h\log\log P\rceil`$ suffices for $`k\ge\log P-O(1)`$. At larger depths any coefficient strictly above $`h-1`$ suffices. Take the larger of (2) and the [unrestricted bound](../l2-check-uniform/review.md). The only draws in the proof select one wire substitution for the entire circuit. They incur no error.

The [counter test](count.md) shows why the proposed sparse clamp alone cannot prove this even at depth four. Our substitution fixes many more ports, repeats variables and uses the geometry of the two promises. We need one common prefix only on a family of positive witnesses. Negative witnesses are checked even if they leave that prefix early.

## A hard block of logarithmic order

The graph premise at `9534a85d2038bda605f03e82ecfe7a342c7d805b` supplies a simple skeleton $`F_n`$ of maximum degree $`\Delta`$ for each sufficiently large $n$. For every integer $`\lceil\log n\rceil\le T\le n`$, disjoint sets of size $T$ cover at least $`\rho n`$ vertices and induce expansion at least $`\epsilon`$. Here $`\rho,\epsilon\gt0`$ are constants. Use this twice, on different orders, without any need to nest packings in the same skeleton.

Take $`t=\lceil C\log P\rceil`$ and the entire $`F_t`$ with any singleton charge $c$. This auxiliary source is connected and its middle-third boundary is at least $`\epsilon t/3`$. Use the fixed alphabet $`q=2^{32784}`$. Give each tuple $z$ at each vertex $u$ an independent permission to use the binary column

```math
c_u e_*+\sum_{e\ni u} e_{e,z_e}.
```

Write $f$ for membership of $`e_*`$ in the span of the permitted columns. There are $`O(t)`$ columns, coordinates and nonzeros, since $q$ and $`\Delta`$ are fixed. The following two sets will suffice.

* Let $R$ consist of coherent $q$-address rows, one tuple per vertex, **and the all-ones word**. All are accepted by $f$, since summing a row cancels every edge twice.
* Let $D$ consist of the enabled words from all Bob tables on the $q$ cells per edge, using charge $c$. The functional with value one on the target and the table entries on the cells kills every enabled column. Thus $f$ rejects all these words.

No monotone binary circuit of size at most $`P^8`$ separates $R$ and $D$. In fact pair coherent rows with the tables independently. At each gate use the rectangle of rows giving one times tables giving zero. An AND splits on the latter coordinate, an OR on the former, with covering children. An input reached this way gives the vertex where the addressed tuple is forbidden. Propagate constants and prune unused nodes. At most $`2P^8+1`$ DAG nodes including inputs suffice since each binary gate adds at most two outgoing edges in the search. The other two premises, [McGuire's fixed-alphabet lifting and connected degree theorem](../l2-uniform-host/proof.md#graph-and-lifting-premises) at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`, imply $`\log S\gt\epsilon t/2304-2`$ for a rectangle DAG of size $S$. These are the rational derivation of degree $`256\lceil\log(2S)\rceil`$ and its exclusion when three times that degree is below the inclusive middle boundary. The order is at least four. Choosing $C$ large enough gives the contradiction. The physical charge can be outside every block.

## What a common positive prefix buys

Suppose a substitution of wires and constants into the physical ports realizes $`\bigwedge_{i=1}^m f(X_i)`$ on disjoint variables, sending each yes above Alice and each no below Bob. Suppose the first $j$ actual NOT inputs have the same word on $`R^m`$. Then

```math
2^{k-j}\ge m+1. \qquad (3)
```

Write $p$ for the full word of NOT inputs with earlier positions more significant. This word is lexicographically nondecreasing in the ports. Before its first difference the earlier complements agree and the next producer is monotone after their substitution. Start at all ones. In turn vary one fresh block, keeping earlier choices in $R$ and later blocks at ones. There must be a choice in $R$ strictly lowering $p$ from its current word $a$.

Otherwise every such positive has $`p=a`$ and every word in $D$ has $`p\le a`$, since the current block is maximal. Cut every NOT, feeding $`1-a_i`$ at all its uses, and keep its cut input $`g_i`$ and the cut final output. Starting with this output, combine backwards with $`g_i`$ by AND for $`a_i=1`$ and OR for $`a_i=0`$. The first mismatch decides the comparison, and on ties the circuit still gives the actual answer. This monotone separator costs at most $`(s-k)+k=s`$ with shared gates counted once. That contradicts the block bound. Save a strictly smaller choice and continue. All $`m+1`$ visited positive words have the same first $j$ bits, proving (3). This is the [first-difference argument](../l2-common-cut/scores.md) applied only after the substitution. No assertion of prefix agreement on the entire negative cube occurs here.

## A sparse affine realization of a flexible permission

For odd $`B=2d+1`$ use $B$ free Boolean parameters. We need an affine system with a binary flag $z$ which can always be zero, and can be one precisely if at least $`d+1`$ parameters are one. Its only parameter uses must be permissions at unary leaves. Its total binary equation occurrences, including all copying, can be

```math
O(B\log^3(2B)). \qquad (4)
```

Use the field with $`2^r`$ elements, $`r=\lceil\log(2B)\rceil`$, and $B$ distinct points. Take an unknown polynomial of degree at most $d$ with degree-$d$ coefficient $z$ in the prime subfield. Each coordinate bit of the evaluation at point $i$ is required to be zero unless parameter $i$ is one. Zero polynomial always works for $z=0$. A monic polynomial of degree $d$ can vanish at all disabled points exactly when there are at most $d$ such points, by the root bound and the product of the required linear factors times a power of the indeterminate. Thus a majority is expressed by **existential affine feasibility**.

Here is a direct evaluation count, in the spirit of the [additive transform basis of Lin, Chung and Han](https://arxiv.org/abs/1404.3458). On a binary subspace $V$ of the field of size $N$, recursively choose one monic polynomial of each degree from zero to $`N-1`$. At size one use the constant one. Otherwise take nonzero $`a\in V`$. The map $`g(X)=X^2+aX`$ is binary linear with kernel $`\{0,a\}`$. Given the basis $`b_i`$ for $`g(V)`$, choose

```math
b_i(g(X)),\quad X b_i(g(X))
```

for degrees $`2i,2i+1`$. Monicity and distinct degrees give a basis also at every initial segment. Use unknown coefficients directly in this basis, pinning all above $d$ to zero and the one at $d$ to $z$. Evaluate even and odd parts recursively on $`g(V)`$, then combine at each $x$ with multiplication by the constant $x$ and addition. Starting at the full field this costs $`O(B\log(2B))`$ binary-linear field operations. A constant multiplication uses $`O(r^2)`$ binary XOR occurrences including uses of inputs and outputs. Equations enforcing these gates and the $r$ permission leaves per point give (4). There is no basis-conversion cost. This calculation is for graph space. No evaluation or majority gates are supplied to the separator.

## Packing and both signs of the projection

For each block use one separate group of $B$ parameters per ordinary column. Take its flag as the coefficient of the column, with the column sum required to be $`z_f e_*`$. Allow a separate bypass flag $`z_b`$ by a group of odd size $`B_0`$, requiring $`z_f+z_b=1`$ over the binary field. Thus the block evaluates to

```math
f(\text{ordinary majorities})\ \lor\ \text{bypass majority}.
\qquad (5)
```

Indeed the inactive ordinary part can use all zeros and a bypass can always be disabled as a witness. Use disjoint systems for different blocks. The parameters are independent before any restriction. For unprotected direct blocks one can instead use raw permissions and require $`z_f=1`$.

As in [the affine projection](../l2-escape/projection.md) at `79d997fc471f24135a695d148b0d44f9291dbf96`, split a variable into its occurrences by an equality tree, with a free end if needed. Split each equation by a tree of trivalent binary sums with its right side at one node. Internal sums can be filled from the leaves, and summing the equations recovers the original relation. Subdivide once per connection to ensure simplicity. This makes a subcubic graph with vertices plus edges

```math
O\big(t B\log^3(2B)+B_0\log^3(2B_0)\big).
\qquad (6)
```

Fix $`L=\max(4,\Delta+1)`$, $`A=(4L+2)q^3`$. The given host contains the tuple and tree graph on $`F_n`$ for $`n=\lfloor v/(10A)\rfloor`$. For each induced piece $S$ of size $T$ in its packing, use [the retained vertices](../l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) $`U_S`$. These regions are disjoint with order $`\Theta(T)`$ and **uniformly positive expansion**. To see this, group the tuples, anchor, unit tree and cycle cell trees of each original vertex. These groups are connected. Tuples differing at one coordinate share a retained cycle coordinate, and the trees link consecutive sockets. Assign link-tree interiors to adjacent groups by expanding from both sets of leaves, retaining connectivity and at least one distinct crossing per skeleton link. Group sizes are bounded by a constant $J$ since degrees, labels and cycle lengths are fixed. On a cut of smaller side $w$ and boundary $d'$ at most $d'$ groups split. Rounding by representatives gives a smaller count $a'$ with $`w\le J(a'+d')`$ and $`\epsilon a'\le(1+\Delta)d'`$. This proves the claim.

Apply [the elementary routing proof](../l2-direct/routing.md#elementary-routing-bound-used-in-1) at `af686a76aa49bc666b7b97768c3ff778afc47d3c` inside **each** such region. It gives a subdivision of any simple subcubic graph of vertices plus edges at most $`cT/\log^2 T`$ for a fixed small $c$. Its hypotheses are bounded degree at most four and fixed positive edge expansion. The proof samples walk bridges with independent terminals, uses the local lemma for intersections of halves with different owners except the two halves of one edge, and takes tree medians for at most three attachments. No stronger minor theorem is used. Hence when (6) fits this bound and $`\lceil\log n\rceil\le T\le n`$, the host accommodates $`\Omega(P/T)`$ independent copies.

Set subdivision interiors to equality and unused incidences to zero. Each vertex enables exactly the tuples satisfying its assigned relations. At a permission endpoint the zero tuple is always present, and the other allowed tuple has port equal to its parameter. All other ports are constants. This is a single positive wire map. Feasibility gives a coherent binary row. For infeasibility, include the disabled unary equations and select equations summing to $0=1$ by binary linear algebra. Add the selected equations locally. Every edge has equal coefficients at its two ends. Use those coefficients as slopes of two-entry tables and write $b$ for the vector of local right sides. Its sum is odd. The physical charge plus $b$ has even sum, so there are edge offsets with precisely those incidence sums, obtained by leaf elimination on a spanning tree of the connected host. The tables offset plus slope times address then cover every enabled tuple. These arguments apply to **every** assignment of parameters before any sorting, freezing or identification. In particular an inconsistent discarded copy could spoil the entire construction. The bypass below prevents this.

## Reducing the first tests while preserving flexible groups

Take $`h\ge3`$. Put $`H=h-1`$ and $`w=\lceil(D_0+10)\log P\rceil`$ for a fixed $`D_0\ge1`$ bounding the number of description gates after the wire substitution by $`P^{D_0}`$. We restrict parameters at $H$ successive stages, reducing all gates of heights one through $H$ to trees. In each stage, conditional on the past, work independently in the remaining parameters of each ordinary or bypass group. For a group with $N$ live parameters give each assignment in $`\{0,1,*\}^N`$ mass proportional to

```math
\theta^{\# *}2^{-|\#1-\#0|},\qquad
\theta=\begin{cases}
1/64 & \text{first stage},\\[0pt]
1/(64w) & \text{later stages}.
\end{cases}
\qquad (7)
```

Here the imbalance counts only newly assigned bits. Earlier answers stay fixed. Stars remain free. Fixing a star to **either** bit incurs original mass divided by new mass at most $`2\theta`$, even for changes in the same group. This local ratio is the reason to use a soft penalty for imbalance.

### Switching with the ratio in (7)

For a DNF of width at most $u$, the probability that its canonical decision tree after restriction has depth at least $w$ is at most

```math
\sum_{r=w}^{w+u-1}(8u\theta)^r. \qquad (8)
```

The same holds for CNFs by complementation. Here is the single-test encoding, adapting [the earlier switching proof](https://github.com/amcnamara/research-complexity/blob/a053f751e74898b6d0fb8e824bb3616738320878/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md#switching-along-the-path). Remove repetitions and contradictory terms. Order terms and literals. Stop if resolved. Otherwise query all free variables of the first nonfalsified term, even if an early answer would suffice. Continue in whole terms.

Pick one witnessing path by fixed tie-breaking and stop at the first whole term reaching at least $w$ queries. There are $`w\le r\lt w+u`$ distinct queried stars. Replace each by the satisfying value in the term that queried it. Record its ordered position in that term, an end-of-term bit and its path answer, at most $`(4u)^r`$ records. Find the first completely satisfied term in the image. All earlier ones were falsified by already fixed values. The indicated positions recover the first changed variables. Restore their **path answers** and repeat. Earlier falsifications now have their original fixed or restored witnesses, and the next intended term is fully satisfied. After decoding, turn the recovered variables back into stars. This gives an injection with the record. Each image has original mass at most $`(2\theta)^r`$ times image mass by (7). Summing gives (8). No independence of the individual bits is needed here.

At height one use $u=1$. At each next height represent each child tree by the DNF of its accepting paths or the CNF excluding its rejecting paths. An OR or AND of these respectively has width at most $u=w$. Shorter children remain trees after further restrictions. Thus (8) conditionally gives failure probability at most $`2\cdot8^{-w}`$ per gate at its stage. A union bound makes all reductions succeed with probability $`1-o(1)`$. The full schedule can be sampled even on failure. Each final test of height at most $h$ is now a CNF or DNF of width $w, possibly signed. This argument needs no size bound on the path expansions.

### Survival and the role of the bypass

Without the imbalance penalty, stars have independent probability $`\theta/(2+\theta)`$ and the frozen bits are fair. The mean penalty under that law is at least $`1/(2(N+1))`$. Conditional on any star set, a central binomial outcome has probability at least $`1/(N+1)`$ and imbalance at most one. Thus the probability in one stage of either fewer than $`\theta N/6`$ live positions or imbalance greater than $a$ is at most

```math
 2(N+1)\big(\exp(-\theta N/24)+2^{-a}\big).
\qquad (9)
```

This uses the binomial lower tail at half the mean. Choose $`a=C_1\log\log P`$ for an ordinary group and $`a=C_1\log P`$ for a bypass. For each choose the next odd initial size at least

```math
C_2 w^{H-1} a ,
\qquad (10)
```

denoted respectively by $B$ and $`B_0`$. The constants depend only on the fixed bounds. Conditional on the previous stage guarantees in (9), the final count is bounded below on success by $`C_2 a/384^H`$. Every intermediate requirement $`\theta N`$ is at least six times this bound. Take $`C_2`$ sufficiently large that the final count exceeds $Ha$ and each exponential in (9) is at most $`2^{-a}`$. Since $`N=O((\log P)^H)`$, taking $`C_1`$ large gives total failure probability per group at most $`(\log P)^{-5}`$ ordinary or $`P^{-4}`$ bypass. On success the remaining star count strictly exceeds the absolute imbalance over all stages. Tying those stars to one wire makes that group's majority the wire. Constants can realize either value as well.

Now (6) is $`O((\log P)^{h-1}(\log\log P)^4)`$. Take

```math
T=\left\lceil C_3(\log P)^{h-1}(\log\log P)^6\right\rceil .
```

For sufficiently large fixed $`C_3`$ the routing condition holds, since $`\log T=O_h(\log\log P)`$. The order is within the skeleton packing range. Let $M$ be the number of blocks so obtained. All $`M\le P`$ bypass groups succeed with probability $`1-o(1)`$. Each block has $`O(\log P)`$ ordinary groups so the expected number of blocks with any ordinary failure is $`o(M)`$. Markov's inequality and the switching estimate give a common restriction with at least $`M/2`$ intact blocks, all bypasses flexible, and all stated shallow representations. No conditioning on success of switching was used in (9).

Set bypasses of spoiled blocks high, completing all their other parameters arbitrarily. Set the other bypasses low and tie surviving ordinary groups to their respective independent logical variables. Formula (5) now gives a conjunction of at least $`M/2`$ hard blocks. Substitution preserves the width bound, simplifying repeated variables, constants or contradictions. The extra bypass is paid once per block because we need every discarded copy feasible, whereas ordinary group success is only required on a large fraction of copies.

### The last level on positives only

Proceed along the actual prefix, starting empty. At each step consider only the product of the remaining $R$ sets with the previously saved positive choices. If the next value is constant there, extend the prefix by that value. Otherwise use a true term at some such positive for a DNF, or a false clause at some such positive for a CNF. Fix **every touched block** to its value in this same positive. At most $w$ blocks are removed, and the certificate persists for every completion. Even a signed certificate is legitimate. Prefix agreement on remaining positives is preserved by inclusion. Effects on negatives at earlier tests do not matter by (3). At most $`jw=o(M)`$ blocks are lost. Apply (3) with $`m=\Omega(P/T)`$ to prove the second line of (2).

## Direct argument at depths one and two

Use instead the [simultaneous witnesses](../l2-check-uniform/independent.md#simultaneous-witnesses) at `a5152c21b5bcc4cd3d59f9aecc257d41ff818359`. Take $`T=\lceil C_4\log P\rceil`$ and $`M=\Omega(P/\log P)`$ retained pieces $`U_S`$. In each keep all its ports. Use as positives **all** coherent rows obtained by arbitrary internal binary addresses and zero outside, plus all ones. Take the review's columns of internal slopes with charge at the selected anchor as negatives. Concretely a port is enabled if the dot product of internal slopes and its tuple is the anchor indicator. Set all exterior ports to one. Positives combine by union of internal edge choices. For a negative block use its slopes extended by zero and offsets along a path from the physical charge to its anchor. Every other block is then unrestricted. The reviewed simulation of source rows and columns on the split skeleton gives monotone size greater than $`P^8`$ for $`C_4`$ sufficiently large. Its middle boundary bound is $`\epsilon T/[3(1+(\Delta+\epsilon)/2)]`$. Enlarging the positive set retains the lower bound. This partial product suffices verbatim for (3).

A uniform internal row makes any specified port zero with probability at least $1/2$ since the piece is connected of order greater than one. For one next frozen test on remaining blocks use its positive DNF or CNF, with at most $`P^{D_0}`$ terms or clauses. Set $`\gamma=1/(16\max(1,j))`$ and $`b_*=\lceil 4(D_0+2)\ln(P)/\gamma\rceil`$. If a DNF has a surviving term touching at most $`b_*`$ blocks, set those blocks to ones. Otherwise independently select each block with probability $`\gamma`$ and fix the selected ones to independent uniform internal rows. Any given term survives with probability at most $`(1-\gamma/2)^{b_*}`$. Thus some choice kills all terms using at most $`2\gamma M`$ blocks, by a union bound and Markov. In a CNF, if a small clause is falsifiable at a product positive, fix its touched blocks to that witness. Otherwise all small clauses hold throughout the positive domain. Selecting blocks with the same probability and fixing them to **ones** satisfies all large clauses at once with the same cost bound. Remove constants first and handle a constant test directly.

Repeat down the reached prefix. At most $`j(b_*+2\gamma M)`$ blocks are lost, leaving a constant fraction. Apply (3). This proves the first line of (2) without routing or a depth penalty.

## Limit on the inference

For the distinct [half-clique model](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/result.md) the earlier approach bounds reached changes via product sensitivity on a pool and an embedding retaining an induced set of vertices. Raw product restrictions of ports here need not admit any coherent positive. Even turning off all ports at a single vertex defeats that argument. Our use of switching is within (5) and uses (7) instead of a product influence identity. The full promises are certified before the switching step.

Arbitrary later producers need no additional premise in (2). For an unrestricted separator with a growing saving, the first missing step is to find a comparable common positive prefix at the required cost **without** the shallow description hypothesis, or an equally strong way to charge the residual comparisons. Polynomial binary size alone does not justify any bounded number of switching stages. Neither (1) nor (2) resolves the unrestricted saving question.
