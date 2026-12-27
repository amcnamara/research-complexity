# Removing shared nonlinear advice for the degree-four count

**Candidate theorem.** Suppose a connected simple cubic source with $n$ edges has edge expansion at least $`\rho\gt0`$, and a connected simple host has $N$ vertices, maximum degree four and girth at least $`g\ge3`$. A forest can use any finite girth lower bound. Give each graph arbitrary public vertex bits of odd total. A defect means wrong incident edge parity. All bit arithmetic is over $`\mathbb F_2`$.

On the full product Alice has a legal address on each source edge in $[M]$, $`M\ge3`$, and Bob has independent unrestricted tables of $M$ bits. The source word consists of the addressed entries. On each host edge $h$ Alice chooses a bit $`s_h(x)`$ depending on her entire row. Bob supplies

```math
B_h(Y),\qquad B_h(Y)+L_h\big(A(Y),Y|_{S_h}\big).
```

The common entries are arbitrary. The function $A$ is the same for all edges, with at most $`2^r`$ values. The differences are arbitrary on that advice and at most $k$ source tables each, for fixed $k$. A fixed vertex map $`\pi`$ must send **every** host defect to a source defect on every input pair. Maps are separate, deterministic and exact with zero communication.

Put $d=4k+3$, taking $`k\ge1`$ without loss. Use $`\xi,\epsilon`$ from [the extraction lemma](fiber.md). For some $`\delta=\delta(\rho,k)\gt0`$,

```math
r\le\epsilon n \quad\Longrightarrow\quad N=\Omega_{\rho,k}\big(n\min(g,n^\delta)\big). \qquad (3)
```

In particular the requested logarithmic cutoff holds. The constants can be uniform over $M$. The support $`S_h`$ may even be specified separately for each advice value as long as it has size at most $k$ for that value.

## Choosing the fiber and the light supports

Restrict to the first three addresses and extend any three-cell table by duplicates of its first entry. All functions can be composed with this extension, preserving the number of possible advice values, support budgets and correctness. This reduction works also for $M=3$ itself.

Let $`m=\min(\lfloor g\rfloor,\lfloor n^\delta\rfloor)`$ with $`\delta`$ chosen as in the count below. Work at large $m$ and $`N\lt nm`$. Indeed for bounded $m$ we have $`N\ge t=2n/3`$ by moving a sole defect, since the host always has a defect. The case $`N\ge nm`$ already suffices.

First choose $a$ by the empty-state law of [the lemma](fiber.md). Use the supports for this value only. Let $`P_e=\{h:e\in S_h\}`$ and

```math
K=\sum_e |P_e|=\sum_h |S_h|\le2kN .
```

If more than $b/(8L)$ source edges have $`|P_e|\ge m`$, then $`K\ge mb/(8L)=\Omega_\rho(nm)`$, as needed. Otherwise use exactly these edges as $`H_0`$ in the lemma. Obtain the pinned tables, their addresses, the residual graph $U$ of order $`u\gt n/3`$ and a nonempty family $`\mathcal Y`$ of inputs with advice $a$. Use the adjusted source charge. Intersect $`S_h`$ with $E(U)$, hardwiring the pinned entries. Every remaining $`P_e`$ is a forest since it has fewer than $m$ edges. Write $`D_w=\{\pi(w)\}\cap V(U)`$, possibly empty.

On the residual inputs write $`s_h`$ for the selector with pinned addresses supplied, $`B_h`$ for the original common term with pinned tables supplied and $`L_h`$ for the difference evaluated with **fixed** advice $a$. We evaluate this last function on arbitrary hypothetical local tuples. Off $`\mathcal Y`$, a hypothetical input need not have the given advice and the original correctness guarantee is not used there.

For $`T\subseteq E(U)`$ of size at most $d$ put $W(T)$ equal to the union of the small components of $U-T$, and write $Q(T)$ for the patterns extendible to sole defects at any prescribed vertex of the large component. By expansion $`|W(T)|\le8|T|/\rho`$. A pattern is in $Q(T)$ exactly when it satisfies the summed parity equation of each small component. This follows by solving the remaining equations on a spanning tree per component, using odd total for the final equation. Thus any word with no defect in $W(T)$ restricts to $Q(T)$. For $`S\subseteq T`$, we have $`W(S)\subseteq W(T)`$ and $Q(T)$ projects onto $Q(S)$ by choosing the sole defect in the large component for $T$.

## What a projection really gives

At each host vertex $w$ put

```math
T_w=\bigcup_{h\ni w}S_h,\qquad I_w=T_w\cup\bigcup_{v\in D_w}\delta_U(v),\qquad D^*_w=D_w\cup W(I_w).
```

Here $`\delta_U(v)`$ is the set of incident residual source edges. Then $`|I_w|\le d`$ and $`|D^*_w|\le\lambda=1+8d/\rho`$. Call a row good at $w$ for a hypothetical tuple when its word has no defect in $`D^*_w`$.

**Local cancellation.** For two rows $x,x'$ good at $w$ on the same hypothetical input $Y$,

```math
\sum_{h\ni w}(s_h(x)+s_h(x'))L_h(Y|_{S_h})=0 . \qquad (4)
```

The tuple on $`I_w`$ reads a pattern in $`Q(I_w)`$ via the first row. Use the projection property to find one actual member of $`\mathcal Y`$ agreeing on $`I_w`$. Both rows on that member are correct at the original decoded name, since all its unfrozen incident tables were included, or the decoded name was discarded and is always correct. The original host parities at $w$ therefore both equal its charge. Their sum cancels the arbitrary common entries at this one completion. The remaining terms use only $a$ and the matched tables. This proves (4). Neither row has to remain good on the enlarged list after the completion.

Different stars and different hypothetical inputs can use different completions. In particular no claim about a one-cell edit **inside** an advice fiber is needed.

## Recovering the forest identity and local entries

Fix $h$. Write $`Q_h=Q(S_h)`$ and let $`l_h(q)`$ be $`L_h`$ on the flat tuple with entries given by $q$. Choose a remote vertex $`r_h`$ outside $`W(S_h)`$ and all $`D^*_w`$ at ends of edges in $`\bigcup_{e\in S_h}P_e`$. This excludes at most $`8k/\rho+2km\lambda=o(u)`$ vertices.

Let two rows read words, each with sole defect at $`r_h`$, on one hypothetical table input $Y$. Change a single cell of table $`e\in S_h`$ to get $`\widetilde Y`$ without changing either word. At every endpoint of $`P_e`$ apply (4) at both inputs. Elsewhere the difference of the incident expressions vanishes term by term. Thus the edge vector

```math
\big((s_f(x)+s_f(x'))(L_f(Y|_{S_f})+L_f(\widetilde Y|_{S_f}))\big)_f
```

is supported on $`P_e`$ and has zero boundary. A nonempty subforest would have a leaf. The vector is zero, in particular at $h$. This argument also works for replacing a whole table when both read bits stay fixed. The forest is the support of changes in **fixed-advice functions** on the two hypothetical inputs. The two actual completions could differ everywhere outside their tested stars.

This is the edit law in [the earlier normalization](https://github.com/amcnamara/research-complexity/blob/a1f8ffffb39c219217461393fa358a6fa8e3879a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-difference/normalization.md#locally-admissible-patterns). For completeness here is the interpolation it gives. Let $`c_h`$ be the majority selector of the three constant rows on the residual addresses. For a local tuple $J$ reading $`q\in Q_h`$ put

```math
R_q(J)=s_h(x)(L_h(J)+l_h(q))
```

using any row $x$ reading $q$ there. Any two such witnesses agree on this expression. Start at a flat full extension with sole defect $`r_h`$, then edit the local cells to $J$ while retaining the two readings. Sum the edit law along the changes.

For $`q,q'\in Q_h`$ the tuples reading both form a connected graph under single-cell edits. In a table requiring one bit, move toward that constant. In a table requiring both bits, identify the table with its set of ones. Nonempty proper subsets connect by shrinking to singletons and joining singletons via their union, still proper with **three** cells. At adjacent tuples the unchanged cells allow witnesses for both patterns. Choose their exterior addresses distinct on every other residual edge. This is permitted by witness independence. Fill the exterior so the two rows read separate sole-defect extensions at $`r_h`$. The edit law gives constancy of $`R_q+R_{q'}`$ on the joint domain. Evaluate it on a tuple read in the two agreeing majority rows. The result is $`c_h(l_h(q)+l_h(q'))`$.

Consequently one local Bob function $`b_h(J)=R_q(J)+c_h l_h(q)`$ works for every readable admissible pattern, and may be zero if there is none. With $`\alpha_h=s_h+c_h`$ the identity is

```math
b_h(J)+s_h(x)L_h(J)=\alpha_h(x)l_h(q) \qquad (5)
```

for all rows reading such $q$ on $J$. These functions exist on the entire residual product.

## One global correction

Let $`G_h(x,Y)=b_h(Y|_{S_h})+s_h(x)L_h(Y|_{S_h})`$. At each $w$, its incident sum is constant over **all** pairs good at $w$.

* For a good word, all incident restrictions lie in $`Q_h`$. By (5), flattening the word preserves the incident $G$ values at the same row. On the flat word every row is good there. Equation (4) makes the incident sum independent of the row.
* For two good words, realize both on a single hypothetical full input in two distinct constant rows. Equation (4) compares these rows, and the preceding step identifies their sums with those for any pair reading the respective words.

This proves constancy. It leaves open whether the constants fit the host charge globally. Choose **one actual** $`Y^*\in\mathcal Y`$. By construction it permits a sole defect at any vertex of a set of size at least $15t/16$. For each $w$, choose such a vertex outside $`D^*_w`$ and a row reading that word on $`Y^*`$. The row may vary with $w$. All pinned addresses stay fixed. Define once for every edge

```math
m_h=B_h(Y^*)+b_h(Y^*|_{S_h}) .
```

At that same table input $`m_h+G_h`$ reproduces the original host bit on **every** row, since $`A(Y^*)=a`$. Thus the good row at each $w$ has the original correct charge. By constancy the masked parity is correct on every good pair at $w$. The argument does not attempt to sum masks computed at unrelated star completions.

We now have an exact separate-input map on the full residual product with the unchanged host, charges and selectors, and local entries $`m_h+b_h,m_h+b_h+L_h`$ using only $`S_h`$. Any defective host vertex lists a true defect among $`D^*_w`$. The lists belong only to this auxiliary proof. They have bounded size even as $r$ grows.

## Applying the degree-four argument

I use the hand lemmas starting at [Static labels and the star vectors](https://github.com/amcnamara/research-complexity/blob/63d72835f4414a1528bf90b77f67fbfd2f99a049/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-four-way/bound.md#static-labels-and-the-star-vectors) at revision `63d72835f4414a1528bf90b77f67fbfd2f99a049`. Here is the implication with the changed lists made explicit.

Group the edges of $`S_h`$ by the equivalence generated by occurring in a common small-component equation defining $`Q_h`$. The allowed patterns factor over these groups. Groups have bounded diameter in $U$ because each link uses a connected component of size at most $`8k/\rho`$ and there are at most $k$ edges per support. Retract arbitrary inputs to the allowed patterns one factor at a time, fixing good patterns. Write $`f_h`$ for $`l_h`$ after this retraction and $`R_h`$ for the union of groups essential to $`l_h`$. Then $`f_h`$ depends only on $`R_h`$. With a row $x$ fixed, count switches between words using

```math
F_h(x,z)=m_h+\alpha_h(x)f_h(z).
```

By (5) and the correction this word has the right host charge wherever $z$ has no defect in $`D^*_w`$. For each essential group choose two allowed patterns differing only there with distinct $`l_h`$. Any two enabling rows with $`\alpha_h=1`$ must agree on a changed edge. Otherwise one table tuple would realize both patterns in those rows, contradicting (5). Their projections onto this group have uniform measure at most $1/3$ by partitioning into orbits of simultaneous cyclic shift of all addresses.

The incident vectors at $w$ are the pullbacks of $`l_h`$ to $`Q(T_w)`$ modulo constants. Surjectivity ensures that a nonconstant response stays nonconstant. Every pattern in $`Q(T_w)`$ extends to a sole defect outside $`D^*_w`$, by choosing its location in the large component outside this bounded list. Hence at every row the enabled vectors sum to zero. At nonterminal stars, where both words have no defect on $`D^*_w`$, both patterns are in $`Q(T_w)`$ since $`W(T_w)\subseteq W(I_w)`$. Equal classes therefore switch together and total retained degree is even. This verifies the hypotheses of the [pairing lemma](https://github.com/amcnamara/research-complexity/blob/63d72835f4414a1528bf90b77f67fbfd2f99a049/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-four-way/stars.md), including the condition at terminals.

Thus each physical edge contributes to at most seven augmented label sets. A path with $a'$ distinct augmented labels can switch throughout with probability at most $`3^{-a'/C_0}`$ over a uniform row, for a constant $`C_0=C_0(\rho,k)`$. Indeed every contributing edge must be enabled and a maximal disjoint packing of essential groups covers the labels within bounded distance. In the other direction, fixing the row and a starting vertex, the union of augmented labels reachable on paired segments with at most $j$ labels has size at most $`4j\,8^j`$ over all word pairs.

To track the remaining costs, use [the lazy walk, anchor and interval estimates](https://github.com/amcnamara/research-complexity/blob/63d72835f4414a1528bf90b77f67fbfd2f99a049/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-four-way/bound.md#a-walk-yields-a-terminal-trail) on $U$. The walk has $m$ steps, uniform start and probability $1/6$ per neighbor. Write $`\theta=1-\rho^2/576`$. For each endpoint $v$ the expected number of stars with $`v\in D^*_w`$ is at most $`\lambda N/u`$. The probability the two endpoint classes meet is at most $`\lambda^2(N/u)(1/u+\theta^m)`$. These are the only list-size estimates needed there. They give disjoint classes of size at most $`(m+1)^2`$ each with probability tending to one. Toggle the traversal parities in a word with sole defect at the start. The resulting sole defect is at the end. The two host defect sets have odd cardinality in their own classes, giving a crossing trail under the pairing rule.

At most $21m$ augmented edge occurrences are incident as labels to a given source vertex. Thus the anchor bound remains $`C_1\ell^2`$ per vertex for time intervals of length $`\ell`$. With $`j_\ell=\lceil a_0\log_2(2\ell)\rceil`$ and $`b_\ell=\lceil b_0\log_2(2\ell)\rceil`$, the two error bounds in the pinned count are

```math
C_1^2\ell^6 3^{-j_\ell/C_0},\qquad 8C_1\ell^4j_\ell 8^{j_\ell}(1/u+\theta^{b_\ell}).
```

Choose $`a_0`$ sufficiently large, set $`\delta=1/(20+3a_0)`$, then choose $`b_0`$ sufficiently large. Both terms are at most $`2^{-20}\ell^{-10}`$ uniformly for $`1\le\ell\le m+1`$ and large $n$. In particular $`\ell^{15+3a_0}/u=o(1)`$ since $`u\gt n/3`$. The [cover by overlapping time spans](https://github.com/amcnamara/research-complexity/blob/63d72835f4414a1528bf90b77f67fbfd2f99a049/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-four-way/bound.md#paying-for-the-full-walk) gives a trail of length $`\Omega(m^2)`$ with probability at least $1/2$. Each physical edge is used at most once, even when the trail visits a vertex twice.

Every switched edge still has an actual traversed label in $`R_h\subseteq S_h`$, independent of the added labels. The expected size of the union of the $`P_e`$ for all traversed edges is at most $mK/(3u)$ by stationarity. Therefore $`K=\Omega(um)`$ and (3) follows from $`K\le2kN`$. Neither the conditioned Bob distribution nor its density occurs in the walk count. The rows there are the unrestricted residual rows, with the pinned addresses fixed once and for all.
