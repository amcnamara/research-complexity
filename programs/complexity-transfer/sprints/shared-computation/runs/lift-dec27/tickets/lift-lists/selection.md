# From a list to one actual answer

**Two different costs.** A feasible fixed-list encoding on full Index always admits a binary rectangle DAG with linearly many nodes for the **list task**. For arbitrary relations a list of two can still leave exponentially many nodes to select a correct answer, even after observing both encoded words. For bounded-degree Tseitin, the lists themselves must be long. On the robust cubic family every sign of every port of the explicit three-port construction retains a constant fraction of the original vertex-search cost.

## Port descriptions and gate accounting

Write $d$ for the number of physical ports and $t$ for the list budget. A signed output index uses $`\lceil\log_2(2d)\rceil`$ bits. For $q$ public labels a table of lists needs at most

```math
2d\left\lceil\log_2\left(\sum_{j=0}^{\min(t,q)}\binom qj\right)\right\rceil
```

bits under public enumeration. This charges description separately from communication. Reading out one list as a sequence of labels can cost $`t\lceil\log_2 q\rceil`$ bits plus its length. A short index into a fixed dictionary does not identify which listed label works.

The [construction](lists.md#a-construction-for-every-column) at two addresses has $`d=k+f`$, $`f=\lceil k/2\rceil`$. Its image test accepts exactly strings whose $k$ primary bits have even parity and whose duplicates agree. Every row satisfies these conditions and every column fails at least one. Local maps for an edge read just two address bits or four table bits and use bounded-size Boolean logic. Public choices of lists and equations are fixed advice. The separator is exact on the two images. No values outside them are required.

To get a **monotone** promise separator append each bit's complement as another input on **both** sides. A directed difference now identifies one original sign and its list. On the $2d$ inputs compute both parity values of a growing prefix using two ANDs and one OR per value at each step. Test each duplicate equality by two ANDs and one OR. Conjoin the parity and equality tests. On consistent pairs of complementary inputs this implements the image test with at most

```math
g=6(k-1)+4f
```

binary AND/OR gates with unbounded fan-out. This also defines a total monotone extension on the doubled length. On the original length, an ordinary circuit may supply the complements with $d$ NOTs. For $k=2$ all three bits on a row agree, whereas the column is nonconstant. On doubled inputs OR the all-one and all-zero tests, using five gates. On raw inputs use two binary ANDs for all-one and negate the OR of all three for all-zero, then OR the answers, six gates in all.

For a binary monotone separator put the accepting rows and rejecting columns at each gate in a rectangle, pulling back both sides through the local maps. OR gates split the row side, AND gates the column side. The two child rectangles cover the parent, and input nodes carry lists. Use a physical gate once even when shared. There are at most $`g+\min(2d,g+1)`$ total nodes, since a connected binary computation with $g$ internal gates has at most $g+1$ used inputs. For a global list use a single terminal. Consequently **if any** encoding of the stipulated kind exists for $`m\ge2`$, we can redesign it to return lists in at most $`\max\{1,11n\}`$ nodes, where $n$ is the number of word bits. This is an existence bound even when the original maps were arbitrary. In particular a larger one-answer DAG lower bound precludes *every* such single-label encoding.

## What a selection argument must pay

Count all nodes including sinks in a binary rectangle cover DAG. Let $D$ be the minimum for the original search relation. For each used signed input $j$ let $H_j$ be the minimum size on its entire difference rectangle to return any one legal label, even one outside the proposed list. Allow the original private inputs. We may also require selection from the list, at possibly greater cost. Substitution once per physical input gives

```math
D\le g+\sum_j H_j.
```

An empty rectangle may be pruned. This construction is valid with arbitrary overlap and sharing. In an ordinary separator with $g$ binary gates and free negations, compute each gate and its negation in the doubled representation, using at most $2g$ binary gates by De Morgan's laws. Then the same bound uses $2g$ in place of $g$. For larger fan-in charge the binary expansion, $r-1$ for fan-in $`r\ge2`$. The fixed-label [monotone tuple comparison](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/separator.md#what-size-means) has $H_j=1$ outright.

For a list whose validity predicates together depend on only $b$ word positions, Alice can send their addresses and Bob can name a working label. This costs at most $`b\lceil\log_2 m\rceil+\lceil\log_2 t\rceil`$ bits. Splitting on the $`m^b`$ address tuples and then on at most $t$ answers gives at most $`2tm^b-1`$ nodes. In particular at arity at most $w$ per candidate, $`b\le wt`$. The bound need not be small when $t$ or $w$ grows.

## A gap for every encoding with lists below the global price

Let the word be $`(x,y)\in\{0,1\}^2\times\{0,1\}^r`$ for $`r\ge2`$. There are eight labels. The legal ones are

```math
R(x,y)=\{(u,p):u\in\{0,1\}^2,\ u\ne x,\ p=\bigoplus_{i=1}^r y_i\}.
```

For each parity a global cover needs two different prefixes, so $\tau=4$. At $m=2$ the two labels $`(u,0),(u,1)`$ miss just the prefix $u$. The four choices of $u$ therefore give conflicting parallel edges. A singleton misses all prefixes at the opposite parity and fixes no position. Thus $t_2=2$, realized with exactly three ports.

Take **any** separating encoding with $`t\le3`$, with no size bound. Each nonempty miss set is a union of classes specified by a prefix and a parity. No single tail bit is fixed, because each parity class allows either value there. By [binary factorization](lists.md#exact-restrictions-on-a-port), every nonconstant row bit must therefore be XOR of the two prefix addresses, possibly negated. Both signed miss sets then fix the prefix to complementary pairs.

Fix mixed prefix tables and fix both prefix addresses. Allow any tail tables with at least one mixed table. At that column the available rows realize all four prefixes and both parities independently.

* Every constant row port must agree since a word missed by its active list is attainable.
* At a nonconstant port the two missed prefixes have equal parity. Inverting the two mixed prefix tables gives address pairs with the same XOR. Thus both missed prefixes give one common row bit. The miss set of that sign can be reached with its required tail parity, forcing Bob's bit to equal that common bit.

The **entire pair of encoded words** is fixed under these variations. In particular no deterministic observation of these two words, or transcript based only on them, recovers the answer. There is at least one nonconstant row port. For any such port and either specified sign we can choose the prefix addresses to give that sign and the prefix table orientations to give the opposite column bit.

Allow the private inputs again. Restrict the tail to Alice's arbitrary binary row $a$ and Bob's tables $`b_i(0)=0,\ b_i(1)=w_i`$ with $`w\ne0`$. The answer must specify $`a\cdot w\bmod 2`$. Every sink rectangle of any correct recovery DAG is monochromatic in this inner product, even if the label need not come from the list. For a nonempty rectangle $A\times B$ choose $`a_0\in A`$. If the span of $`a+a_0`$ for $`a\in A`$ has dimension $s$, then every $`w\in B`$ is orthogonal to the span. Thus $`|A|\le2^s`$ and $`|B|\le2^{r-s}-1`$ since the zero column is absent. Each rectangle covers at most $`2^r-1`$ pairs. This adapts the standard [inner product exercise, §1, Exercise 1.1](https://yehudayoff.net.technion.ac.il/files/2016/03/book.pdf#page=29) to both colors and this restriction.

The root contains $`2^r(2^r-1)`$ pairs. Even with arbitrary merging at least $`2^r`$ different sinks and $`2^{r+1}-1`$ total nodes are necessary. This order is attainable by revealing the addresses and returning one of the eight labels. Thus even **optimal lists of two** can leave $`\Theta(2^r)`$ nodes of selection cost, for every representation, on a single pair of encoded words. This example uses a global parity predicate. It makes no bounded-arity claim.

## One signed coordinate versus the whole message

In the [robust cubic family](examples.md#a-regular-family-and-a-test-that-changes-the-answer) take **any** encoding at the minimum list length $`M-1`$. A nonconstant row bit must be an XOR of two adjacent edge addresses up to negation. Indeed it needs at least two oppositely fixed positions. The omitted critical labels must have stars containing both, hence be at the common vertex. Fixing the two edge bits specifies the entire wrong cubic pattern there. Thus each list omits just its corresponding pattern. The two patterns have the same third bit because both are wrong and the first two bits are opposed. Factorization and complement invariance now give the asserted XOR.

Let $H_0,H_1$ be the costs of returning a legal clause after a difference of each sign at **one such port**. Bob's bit may be arbitrarily nonlocal. Then

```math
D_C(G)\le 2(H_0+H_1)+3.
```

First Alice sends one of the two addresses. Bob freezes that table to its selected bit and sends his new port bit. Alice flips the disclosed address if needed to create a difference. Every selected bit is unchanged. For each address and each resulting sign use separate preimages of the corresponding recovery graph, restricting rows to the group of the disclosed address. This uses two copies per sign and three new internal nodes. Thus at least one sign costs $`(D_C(G)-3)/4`$ or more. The construction works whenever flipping one fixed address always toggles the row bit. [Recovery.lean](Recovery.lean) proves word preservation and builds the combined ranked cover on `Copies U V` for arbitrary vertex types $U,V$ and arbitrary Bob bit. Counting that type is by hand.

**Revealing the entire pair can be much stronger.** With $d$ ports, if every fixed pair of encoded words allows one-answer recovery at cost at most $H$, then $`D_C(G)+1\le 4^d(H+1)`$. Reveal both words and attach a recovery graph on each resulting nonempty rectangle, pruning empty branches. With constant $d$ this forces a hard pair whenever the original DAG is large.

In contrast, start with the explicit three-port encoding. In the line graph, whose vertices are the $n$ original edges and whose adjacency means sharing an endpoint, take a spanning tree containing the comparison already used. For each of the other $n-2$ tree edges add the corresponding XOR port with any one of its witnessed parities, using the [column rule](lists.md#a-construction-for-every-column). This preserves soundness, separation and the optimal list budget. Now $n+1$ ports suffice to disclose every adjacent tree XOR of Alice's addresses. Given both encoded words, all Alice addresses follow from **one** disclosed address. Bob can then give one valid label in any chosen differing port's list. Every fixed pair has a recovery tree of at most $`4t-1`$ nodes. The hard single-coordinate result and this linear bound refer to different information. In particular a conclusion for every encoding and unlimited full disclosure, as in the eight-label example, would fail on these cubic graphs.

## Each of the six signs on the cubic construction

Let $D_V(G)$ and $D_C(G)$ be the full two-address costs for a defective vertex and its exact clause respectively. Take the three-port construction on adjacent edges $e,f$ of a [robust cubic graph](examples.md#a-regular-family-and-a-test-that-changes-the-answer). Deleting both keeps the graph connected. Every port depends only on these two positions. Every sign at every port occurs by choosing the address XOR and a constant first table. For the cost $H$ after **any one** such signed output, even allowing a clause outside its list,

```math
D_V(G)\le 4H+3,\qquad D_C(G)\le16H+15. \qquad (1)
```

In fact the same inequalities hold after any nonempty deterministic transcript inspecting only these encoded words. Fix prefix addresses and tables at $e,f$ witnessing the transcript. Use them as replacements. At the root of the unrestricted problem first split Alice into the four original address pairs. In a group Bob knows the original two selected bits. For each bit changed by replacement, complement every cell of the tables on a fixed path joining that edge's endpoints in the remaining graph. Repeated changes cancel. The changed edge plus its path has even incidence everywhere, so **the entire defect set is unchanged**. These are separate row and column maps within each group, giving a valid pullback of the promised graph. Dropping the pattern is sufficient for vertex search. For clause search split further on the two original bits on Bob's side. Now the edge changes are public, so each returned pattern can be corrected at its vertex with no new terminal. A tree with four or sixteen leaves accounts for the additive terms. This argument does not impose any regularity on the recovery DAG.

For the [diamond replacement](examples.md#a-regular-family-and-a-test-that-changes-the-answer), let $G$ denote the enlarged graph. Each signed output of the explicit connector construction satisfies $`D_V(G)\le4H+1027`$. To see this, choose the constant first connector table to force the sign's opposite column bit. Choose the second constant so the diamond has even adjusted charge and set all five internal tables to constants satisfying the diamond. Choose the replacement address XOR for the desired sign. Now split the original rows on both connector addresses. Within each group Bob knows both original connector bits and announces which component has odd adjusted charge. Exactly one does. If it is the old side, the old adjusted charges before and after replacement differ on an even set. Toggle old tables on paths pairing this set in the connected old side. The resulting defects are precisely the original old-side defects. If the diamond is odd, Alice can name its five internal addresses and Bob can name a defective diamond vertex in two bits. This latter tree costs at most 255 nodes. The total is at most $`3+4(1+H+255)`$. This argument concerns signed ports, without a claim about every finer transcript across this cut.

The comparisons are unconditional. Applying the [reviewed two-address host estimate](https://github.com/amcnamara/research-complexity/blob/aae35afa28b41d85a1b1a5bfc94f0d519e9c0819/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md) gives $`2^{\Omega(h/\log h)}`$ further nodes on expanding families with $h$ vertices, under McGuire's external lifting and rational degree results and the Chuzhoy–Nimavat minor theorem. The review concerns the host estimate. These applications to lists are additional deductions. There was no local rebuild of the external release. The list examples do not give an unrestricted circuit lower bound.

[selection.py](selection.py) inspects all 93 lists of size at most three for each tail length two through four, all four prefix orientations and all nonzero inner-product columns. It checks the attainable prefix sets and maximum monochromatic areas (3, 7, 15). On $K_4$ it checks 1,048,576 choices of an original input and two replacement bits, retaining the defect set by fixed path flips.
