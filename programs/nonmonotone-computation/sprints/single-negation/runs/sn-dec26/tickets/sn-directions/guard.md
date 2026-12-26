# Ten two-coordinate tests for one actual guard

**Equivalence with the last NOT question.** Use [test (8)](pairs.md) with just the given guard of a total increasing bit. The following reduction has constant overhead in the number of extra inputs. The same positive signals must serve all tested faces. Each individual evaluation of the dual guard is just one way to use these signals. The model does not require outputs for all faces simultaneously.

Let $`f(x)=H(x,\neg G(x))`$ have original raw length $n$, joint binary count $B$ and one NOT. Write $`A=H(x,0),D=H(x,1)`$ and $`W=\{A=0,D=1\}`$. Write $P$ for the minimum positive cost agreeing with $f$ on $W$ only. As in the [sprint brief](../../../../SPRINT.md),

```math
P\le S_0(f)\le P+h
```

where $h$ is the binary size of $H$. We construct another total increasing bit with $`n+14`$ inputs, at most $`2B+36`$ binary gates and one shared NOT. Let $`Q_{10}`$ be the least joint positive size of a vector passing its **single actual guard** on the ten specified free pairs below. Let $`Q_{\rm all}`$ require all free subsets as tests. Then

```math
Q_{10}\le Q_{\rm all}\le P\le 9Q_{10}+9 .
\qquad (9)
```

Consequently a fixed polynomial upper bound for the ten-pair price on arbitrary polynomial-size one-NOT sources, even just the constructed layouts with these pairs, implies polynomial deletion. Conversely, polynomial deletion supplies cheap common vectors for every face of every such source. The exponents may depend on the source degree. The sizes and lengths change by at most constant factors plus constants in the reduction. Nothing here establishes either polynomial simulation or a superpolynomial one-NOT separation.

## A fixed pattern of tags

Use nine vertex bits numbered from zero to eight and five marker bits numbered from nine to thirteen. The ten pairs of free positions are exactly the following edges, with every other position pinned arbitrarily. A two-digit string denotes a pair of vertices.

```math
E_+=\{01,23,40,56,78\},\qquad E_-=\{12,34,05,67,80\}.
```

No assignment to nine Boolean variables can have at least one one on every positive edge and at least one zero on every negative edge. If vertex zero is zero, the first five-cycle forces values $`1,0,1,0`$ at vertices one through four, failing edge $40$. If vertex zero is one, the other cycle forces $`0,1,0,1`$ at vertices five through eight, failing edge $80$.

Give the positive edges distinct markers in displayed order. Let $`L_e`$ be the set containing the marker of $e$ and the neighbors of both its endpoints along negative edges. Define a fixed query word $`q_i`$ for each vertex, and a word $`U_d`$ for each negative edge, by

```math
q_i=\bigcup_{e\in E_+:\ i\in e} L_e,\qquad
U_d=d\cup\bigcup_{i\in d}q_i .
\qquad (10)
```

Let $L(t)$ test whether some $`L_e`$ lies in the tag word $t$. Let $K(t)$ test whether some $`L_e\cup e`$ lies there. For positive $e$ and negative $d$,

```math
\begin{aligned}
&L_e\cap e=\varnothing,\quad L(L_e)=1,\quad K(L_e)=0,\quad K(L_e\cup e)=1,\\[0pt]
&d\subseteq U_d,\quad L(U_d)=1,\quad K(U_d)=0,\quad L(U_d\setminus d)=0.
\end{aligned}
\qquad (11)
```

Indeed the two cycles have no triangle or four-cycle. Only a positive edge meeting $d$ has its marker present at $`U_d`$. Such an edge shares a vertex with $d$, so $`L_e`$ contains the other endpoint of $d$ and cannot survive deleting $d$. The other endpoint of $e$ cannot be in $`U_d`$. It would have to be a negative neighbor of an endpoint of some positive edge meeting $d$. A negative neighbor along $d$ is excluded since this vertex lies outside $d$. A direct connection to the common vertex along a negative edge would duplicate $e$. The remaining possibilities close a triangle or four-cycle. Thus no $`L_e\cup e`$ is present. Every vertex belongs to a positive edge. The left identities follow from the unique markers and the different edge signs. [guard.py](guard.py) also checks all incidences directly.

## The total source

Build

```math
\begin{aligned}
G'(x,t)&=K(t)\lor(G(x)\land L(t)),\\[0pt]
H'(x,t,z)&=A(x)\lor K(t)\lor(D(x)\land L(t)\land z),\\[0pt]
f'(x,t)&=H'(x,t,\neg G'(x,t))
       = A(x)\lor K(t)\lor(f(x)\land L(t)).
\end{aligned}
\qquad (12)
```

The last identity holds on **all** raw inputs by absorbing the $K$ term and splitting on $L$. It proves monotonicity. At any fixed $`L_e`$ the output is the original $f$. Keep both frozen continuations and the original guard. Gates upstream of the NOT can be used unchanged, and all other positive gates need at most two copies, so the original part costs at most $`2B`$ binary gates. The five sets $`L_e`$ have sizes $`4,3,4,3,3`$. Their terms and the OR for $L$ cost 16 gates. Reuse the terms, add two ANDs per edge and four ORs for $K$, then two gates for the new guard and four for its continuation. This is 36 new binary gates. The only NOT is on $G'$.

A pivot of (12) has $`x\in W`$, $`L=1`$ and $`K=0`$, exactly. Therefore $`G'=G`$ there. For the upper bound in (9), feed one original separator of cost $P$ to every vector output. On a low pivot each face image only removes bits. On a high pivot it only adds bits. Positivity of $G'$ proves agreement for every free subset, including those involving data positions.

## Reading a separator from any ten-pair vector

Let $T$ be any vector passing (8) for $G'$ on the ten pairs. No condition is imposed on its other outputs. Define

```math
b_i(x)=T_i(x,q_i),\qquad
J(x)=\bigwedge_{ij\in E_+}(b_i(x)\lor b_j(x)).
\qquad (13)
```

Take $`x\in W`$. If $`G(x)=0`$, the word $`(x,L_e)`$ is a low pivot for every positive edge $e$. Test the face freeing exactly that edge. If both signal values are zero, both endpoint bits turn on in the image, and $K$ makes the new guard one. Thus some endpoint signal is one. By positivity it stays one at that endpoint's query word, since $`L_e\subseteq q_i`$ for $`i\in e`$. Hence $`J(x)=1`$.

If $`G(x)=1`$, the word $`(x,U_d)`$ is a high pivot for every negative edge $d$. Test the face freeing that edge. If both signal values are one then both bits are deleted and $L$ vanishes by (11). Since $`K\le L`$, the new guard becomes zero. Thus some endpoint signal is zero. It stays zero at the query word because $`q_i\subseteq U_d`$ for $`i\in d`$. Every negative edge now has a zero endpoint among the $`b_i(x)`$. The two-cycle argument forces $`J(x)=0`$.

This proves (13) agrees with $f$ on $W$. Charge nine copies of the vector with tags hardwired, one per query, then five ORs and four ANDs. This gives the last inequality of (9), even if the original vector shared every gate. A replacement for $f$ costs at most another $h$. The reverse direction and all pivot assertions are independent of witness selection.

## Fewer tested words and a sharp omission control

In fact the extraction uses only the corner $`L_e`$ per positive pair and $`U_d`$ per negative pair for each original word. In (9) one can insert the least price of passing only those corners and the least price of passing their entire specified squares, in that order, between $`(P-9)/9`$ and $`Q_{10}`$. Every data assignment still counts.

On the designated positive square, $L$ is always one, and $K$ holds only with both endpoints present, by the unique marker. On the designated negative square $K$ is always zero. There $L$ holds exactly when at least one endpoint is present. To see sufficiency with just one endpoint present, take any positive edge through the **absent** endpoint of $d$. Its marker is present and its term contains the other endpoint of $d$ but omits its own two vertices. Thus the pivotal tags on those squares omit $11$ and $00$ respectively whenever the original word is pivotal.

Omitting any one of these ten **specified squares** permits one constant vector on all nine others for arbitrary original data and guard. A Boolean assignment meeting the nine surviving signed edge conditions gives such a vector. On the broken cycle alternate around its remaining path, starting with zero at an endpoint of a dropped positive edge, or one for a dropped negative edge. Both ends then have the same bit. Vertex zero gets the favored value for the intact cycle (zero if its two incident edges are negative, one otherwise), so extend by alternating along the other four vertices. The image always lands on an allowed corner, where the actual guard is unchanged. [guard.py](guard.py) verifies all 512 assignments, with five choices per omission. This control leaves out all other tag settings. It makes no minimality claim for the number of pairs when arbitrary further tag settings are tested.

[Guard.lean](Guard.lean) checks (12), the pivotal set, the two site tables, the inconsistent demands and the projection from the specified corners. Its site and query masks are recomputed from (10) by [guard.py](guard.py). Test (8) on the other words, the upper bound in (9), deletion of a square and the size arithmetic are handled by the hand arguments.

**Scope boundary.** The [two-guard obstruction](pairs.md) uses different guards with identical tested signals. Under one fixed guard, (9) explains why transferring that lower bound would be decisive. Conversely the one-coordinate test in [pairs.md](pairs.md#convention) always has a polynomial bound. If one could choose separate signals for each individual face, a two-bit face could simply tabulate its increasing answer by a constant-size positive circuit and feed it to both signals. Requiring a single physical vector is essential.
