# Four raw readings for simultaneous decision

**ORACLE · candidate hand proof for [locality](../../../../../../OBLIGATIONS.md).** Put $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$ and $`L=N/B`$. Logs are binary. Let $Y$ consist of the tables computable on an address by at most $s$ paid binary AND and OR, unary NOT and constant gates. Inputs, fanout and output designation are free. There are $`Q=O(L)`$ fixed arbitrary one-bit functions, each reading at most $B$ raw table positions. All readings are simultaneous. The decoder has only the answers and is free. It must decide membership in $Y$ on every table.

**Claim.** In every such family, all but $`o(N)`$ positions occur at **four or more distinct readers**. Thus raw pins $W$ with repetitions and the number of calls satisfy
```math
 W\ge (4-o(1))N,\qquad Q\ge (4-o(1))L. \qquad (1)
```
This excludes even a positive density of degree-three positions, with arbitrary overlaps and arbitrary placement of the other pins. The case of four or more readers per position remains open. The simultaneous hypothesis is essential to the proof. The [three-pin upper bound with feedback](../../reports/2026-12-27-100944-lists.md) compares blocks with a common identifier computed from earlier answers.

Collapse repeated occurrences within a reader. Suppose along a subsequence at least $`\epsilon N`$ positions have degree at most three for fixed $`\epsilon\gt0`$. Give them each three distinct readers by appending dummy constant readers for missing occurrences. In each of three rounds pack at most $B$ positions per new reader, adding at most $`3\lceil L\rceil`$ readers in all. Dummies count their listed inputs. We use $q$ for the resulting number of readers and fix $C$ with $`q\le CL`$. We can take $`q\le 2^n`$ eventually. A reader's input set is called its support even if it ignores some listed bits. Write $`\Lambda=\log |Y|=O(n^2\log n)`$ by listing gates, predecessor indices and output.

## A domain on which one small collision suffices

We first find a set $S$ of $`\Omega(N)`$ degree-three positions with the following consequence of exactness. For every fixed constant $K$ and sufficiently large $n$, write $`F(a)`$ for the answer string on the table with ones precisely at $`a\subseteq S`$. Then
```math
 |a|,|b|\le Kn,\quad F(a)=F(b)\quad\Longrightarrow\quad a=b . \qquad (2)
```
The restriction to $S$ is important. The proof will move a collision on these sparse tables to one positive and one negative table.

**Separating siblings.** Erase a uniformly random triple of distinct address coordinates $`I=\{y,u,v\}`$. Siblings are different addresses agreeing on the other coordinates $x$. For a reader with nonempty support $A$, let $X$ be uniform there, independent of $I$. For fixed $I$ the entropy $`H(X_I\mid X_{\bar I})`$ is the mean log size of the projection fibers in $A$, at least the fraction of addresses in $A$ having a sibling in $A$. Its expectation over $I$ is at most $`3\log |A|/n`$. Indeed, in the chain rule in increasing coordinate order, condition each selected coordinate on the full complement and preceding selected coordinates. Dropping future complement coordinates bounds that term by its ordinary chain rule contribution. Each index is selected with probability $`3/n`$. Summing over readers gives a choice of $I$ with at most
```math
 3qB\log B/n=o(N)
```
incidences having this defect. Discard the affected positions.

The total of all degrees is at most $`CN`$. For a sufficiently large constant $H_0$, discard every address in an eight-element fiber containing a position of degree above $H_0$. This removes at most $`8CN/H_0`$ addresses. Retain one common value of $v$ by taking the larger half. For each remaining candidate the three incident readers are disjoint from the readers of its seven siblings. Mark each reader independently with probability one half. Retain a candidate if its three readers are marked and **all** readers of its siblings are unmarked. Each has probability at least $`2^{-3-7H_0}`$. Fix a marking retaining $`|S|=\Omega(N)`$. In the union of supports of readers touching $S$, no position of $S$ has a sibling. Repeated projections among other positions are harmless for zero prescriptions.

**Moving the collision.** Suppose $`a\ne b`$ in (2). Let $U$ be the union of supports of readers incident to $`a\triangle b`$, of size at most $`6KnB`$. Prescribe the table of $a$ on $U$. The projected prescriptions are consistent and at most $`Kn`$ are ones. The indicator $`D(x)`$ of their projected ones costs $`o(s)`$. Indeed, with $`r=\lfloor\log n\rfloor`$ and $`g=\lceil n/r\rceil`$, share all chunk equality tests in at most $`4g2^r`$ gates by branching on successive literals. Combining them into point tests and a disjunction costs at most $`Kng+1`$ further gates. Pick a cylinder $`R(x)`$ by fixing $`\lceil\log(|U|+1)\rceil`$ coordinates to a pattern missed by all projections of $U$. It contains $`2^{n-O(\log n)}`$ points.

Use [MERGE's exact threshold substitution](../mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input) on this cylinder. Start with $y$ on $R$ and $D$ elsewhere, at cost $`o(s)`$, ignoring $v$. Substituting a single gate at one input of a minimum circuit raises minimum cost by at most one, sharing that gate at every use. On $R$ build $`y\lor G(x)`$ for arbitrary $G$ by adding conjunctions one at a time. Substitute $`y\gets y\lor u`$, then $`u\gets u\land x_i`$ for each positive literal. For a negative literal the successive substitutions $`u\gets\neg u`$, $`u\gets u\lor x_i`$, $`u\gets\neg u`$ give the effect of $`u\gets u\land\neg x_i`$. Finish a term by substituting the paid constant one for $u$. All intermediate functions agree with $D$ off $R$ and ignore $v$. The endpoints realize more than $`2^\Lambda`$ different tables since $`|R|\gt\Lambda`$. The predecessor of the first crossing above $s$ on one such sequence has minimum cost exactly $s$.

Call this table $f$. Toggle just $`a\triangle b`$ in $f$ to get $`f'`$. All readers touching a change see the local comparison of $a$ and $b$. Other readers see identical inputs. Yet $`f'`$ depends on $v$, and fixing $v$ to the opposite half recovers the restriction of $f$, still of minimum cost $s$ by free extension and constant propagation. At least one first reader of $v$ disappears in any circuit for $`f'`$ under this restriction. The restricted function is nonconstant, so all propagated constants may be eliminated even with paid constants. Thus $`f'\notin Y`$, proving (2).

## Frequent reader pairs

Count the positions of $S$ on each pair of distinct readers. Call a pair heavy at count at least
```math
 \lambda=n,\qquad \lambda\longrightarrow\infty,\qquad
 \frac{\lambda n^3}{B}\longrightarrow0 . \qquad (3)
```
If $`\Omega(N)`$ positions have a heavy pair, assign each to one of them. Each reader belongs to at most $`2B/\lambda`$ heavy pairs, since each position contributes to two pairs at that reader. Greedily color the graph of heavy pairs with at most $`1+\lceil4B/\lambda\rceil`$ colors so incident edges have different colors. Keep one matching with at least $`\Omega(N\lambda/B)`$ assigned positions. Independently mark readers with probability one half and retain positions whose matched pair is marked at both ends and whose third reader is unmarked. Some marking leaves at least one eighth.

Make a bipartite multigraph on the retained pairs and the unmarked readers. Each retained position joins its assigned pair to its third reader. Order each pair once. Label an edge by the three answers of its readers, in this order, on the singleton table of its position. Keep a largest label class. This leaves $`\Omega(N\lambda/B)=\omega(q)`$ edges on at most $q$ vertices. It contains a cycle of length at most $`2n+2`$. Parallel edges give length two. Otherwise peel vertices of degree at most two, leaving a nonempty graph of minimum degree at least three. In the absence of such a short cycle a breadth-first tree to depth $n$ has at least $`1+3(2^n-1)`$ vertices.

The two alternating sets on this even cycle each put a single one at each participating reader, and nowhere else. Matched pairs are disjoint, and no third reader belongs to one of them. The labels give equal answers, contradicting (2). Hence only $`o(N)`$ positions of $S$ meet heavy pairs. Let $`T\subseteq S`$ comprise the remaining $`\Omega(N)`$ positions. Each pair occurs fewer than $`\lambda`$ times on $T$.

## Sparse contexts either expose a large affine restriction or hide one occurrence

Fix $`\delta\gt0`$ with $`|T|\ge 2\delta N`$. Choose a constant $`a_0\gt 4(C+1)/\delta`$ and an integer $`k\ge 6a_0`$. For a position $`i\in T`$ and an incident reader $c$, call the occurrence erasable if there exists a set $`P_i`$ of at most $k$ **other** positions of $T$ read by $c$ such that its answer on $`P_i`$ equals its answer on $`P_i\cup\{i\}`$. The table elsewhere is zero. This tests arbitrary Boolean functions.

Suppose at least $`\delta N`$ positions have no erasable occurrence. Sample each of those independently with probability $`a_0/B`$, then drop every sampled position in any reader carrying more than $`k+1`$ sampled positions. Conditional on being sampled, each of its three readers has mean at most $`a_0`$ other samples. By Markov and a union bound it survives with probability at least one half. Some resulting set $Z$ has
```math
 |Z|\ge \delta a_0 L/2\gt q+\Lambda .
```
On the entire cube supported on $Z$, each reader is its value at zero plus the parity of its selected positions. Indeed every step of turning on a selected position flips the answer, as at most $k$ other positions in the reader are on. The resulting simultaneous affine map has at least $`2^{|Z|-q}`$ preimages of the answer string at zero. They would all belong to $Y$ since zero belongs to $Y$. This contradicts the count. This is the global part of the argument. Local injectivity by itself would allow parity readers.

Consequently at least $`\delta N`$ positions have an erasable occurrence. For each such $i$ choose one reader $`c_i`$ and one witness $`P_i`$. Independently color every reader red or blue fairly. Keep $i$ when $`c_i`$ is red and **every other** reader meeting $`\{i\}\cup P_i`$ is blue. This has probability at least $`2^{-3-2k}`$ because each of these positions already meets $`c_i`$. Fix a coloring leaving $`\Omega(N)`$ positions. Their two blue readers are endpoints of an edge of color $`c_i`$ in a loopless multigraph. At each vertex every color occurs fewer than $`\lambda`$ times by (3). The edge count divided by the vertex count is $`\Omega(B)=\omega(\lambda n^3)`$.

We use the following fact proved below. There are two cycles of lengths at most $`2n`$ through one vertex, with **all** their edge colors mutually distinct. Let $D$ be the corresponding set of at most $`4n`$ positions and $V$ the set of blue endpoints. The cycles have disjoint edges and meet at a vertex, so $`|D|\gt|V|`$. Put $`P=\bigcup_{i\in D}P_i`$. The only selected position seen by red reader $`c_i`$ is $i$, and among $P$ it sees precisely $`P_i`$. Indeed, neither another selected position nor any of its witnesses can touch that red reader. Also $`D\cap P=\varnothing`$.

On the tables $`P\cup J`$ for $`J\subseteq D`$, the red answers stay fixed by the chosen witnesses. All remaining answers that can vary are among $V$. Their functions may have arbitrary interactions with the witnesses. There are more fillings than answer strings, giving two distinct tables of weight at most $`4(k+1)n`$ with the same answers. This contradicts (2) and finishes the proof of (1) subject to the graph fact.

## Two short cycles with distinct colors

Here is a weighted closed-walk argument in the spirit of [Kim, Lee, Liu and Tran, Theorem 1.1 and Section 2](https://arxiv.org/pdf/2211.03291#page=2). A rainbow cycle has distinct edge colors. Two parallel edges of different colors count as a cycle. We need a length bound, multiplicity at each vertex and a common vertex for two cycles.

Let a loopless colored multigraph have at most $`2^n`$ vertices, at most $`\lambda`$ incident edges per vertex of each color and edge count divided by vertex count $`\omega(\lambda n^3)`$. Delete vertices of degree less than half the original edge-to-vertex ratio until none remain below the threshold. These deletions cannot remove every edge, leaving minimum degree $`d=\omega(\lambda n^3)`$.

At each vertex $i$ prescribe a list $`F_i`$ of at most $`2n`$ forbidden colors. We claim there is a rainbow cycle of length at most $`2n`$ through **some** vertex $i$ avoiding $`F_i`$ on the **whole** cycle. For each vertex admitting any such short rainbow cycle without the avoidance requirement, take its list to be the colors of one fixed cycle through it. Use an empty list at other vertices. The claim supplies a second cycle through a vertex having a first, with disjoint colors.

Use degrees $`d_i`$ in the remaining graph. Let $`M_c`$ be the symmetric matrix with entry the number of edges of color $c$ between $i$ and $j$ divided by $`\sqrt{d_i d_j}`$, and let $`M=\sum_c M_c`$. Let $`D_c`$ be the diagonal indicator of the vertices whose lists contain $c$. We have
```math
 \sum_c M_c^2\preceq (\lambda/d) I,\qquad
 \sum_c D_c^2\preceq 2n I .
```
Indeed for any real vector $z$, in the sum $`\sum_{c,i}(M_c z)_i^2`$ apply Cauchy–Schwarz over at most $`\lambda`$ edge occurrences in each coordinate. Bound $`1/d_i`$ by $`1/d`$. Each $`z_j^2/d_j`$ occurs $`d_j`$ times. The second bound follows from list sizes. Also $M$ has eigenvalue one on the vector of square roots of degrees.

Let $`\mu_i`$ be the eigenvalues of $M$, $`T_r=\sum_i|\mu_i|^r`$. For symmetric matrix families satisfying $`\sum_c X_c^2\preceq \alpha I`$ and $`\sum_c Y_c^2\preceq\beta I`$, and nonnegative integers $a,b$ with $`r=a+b\gt0`$, we have
```math
 \left|\sum_c\mathop{\mathrm{tr}}(X_c M^a Y_c M^b)\right|
 \le\sqrt{\alpha\beta}\,T_r . \qquad (4)
```
Expand in an orthonormal eigenbasis of $M$. Apply Cauchy–Schwarz to the two families of entries over $`c,i,j`$ with weights $`|\mu_i|^a|\mu_j|^b`$, using zeroth powers equal to one. The weighted sum of squares for $X$ is at most $`\alpha T_r`$. Indeed replace the weight by the upper bound $`(a|\mu_i|^r+b|\mu_j|^r)/r`$ and apply the diagonal bounds on $`\sum_c X_c^2`$ in that basis. Likewise for $Y$.

The total weight of rooted closed walks of length $`2n`$ is $`T_{2n}=\mathop{\mathrm{tr}}(M^{2n})\ge1`$, using weight $`1/\sqrt{d_i d_j}`$ per edge traversal and multiplying. For $`h=1,2`$ Hölder gives $`T_{2n-h}\le 2^{h/2}T_{2n}^{1-h/(2n)}\le 2T_{2n}`$. Apply (4) in two ways.

* For a prescribed pair of steps, the weight with equal colors is the trace sum with $`X_c=Y_c=M_c`$ and $`a+b=2n-2`$ accounting for the two intervening arcs. Its fraction is at most $`2\lambda/d`$.
* For a prescribed step, the weight with that color forbidden at the **root** is the trace sum with $`X_c=D_c`$, $`Y_c=M_c`$ and $`a+b=2n-1`$ accounting for all other steps before and after it. Its fraction is at most $`2\sqrt{2n\lambda/d}`$. This counts a forbidden color even far from the root.

The excluded fraction is at most
```math
 \binom{2n}{2}\frac{2\lambda}{d}+4n\sqrt{2n\lambda/d}=o(1). \qquad (5)
```
The surviving walk avoids the root's list and has distinct colors. Keep the segment up to its first return to the root and excise segments between repeated internal vertices. What remains is a rainbow cycle through the root, proving the claim.

## Boundary of the argument

The graph argument needs the two endpoints left after a single erasure. Degree four could leave three, where an excess on $`O(n)`$ positions need not exist. The [supervisor's limited feedback result](../../reports/2026-12-27-103944-readers.md) has wider timing scope for its three-pin conclusion. Here the same reader functions must apply at the sparse tests, at the zero fiber and after the exact threshold extension. A decoder that also reads raw bits must count them as observations for (1) to apply. An implementation by one-bit gates of fan-in at most $B$ includes the decoder's cost separately. No upper estimate for that cost follows from the free decoder, and the proof does not count binary gates inside a reader.
