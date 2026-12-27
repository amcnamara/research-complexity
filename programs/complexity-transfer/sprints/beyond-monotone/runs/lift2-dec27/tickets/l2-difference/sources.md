# Which source hypotheses suffice?

Keep the same full Index product, $`M\ge3`$, two-address host, odd charges, arbitrary selectors, arbitrary common Bob functions and fixed decoding lists of length at most $`\lambda`$. Let the connected simple source $G$ have maximum degree $d$ and $t$ vertices. Fix $`d,\lambda`$. The simple host has order $N$ and girth at least $g$. Write $`K=\sum_h |S_h|`$ for the total table incidences of the **differences alone**. The notation here is local to this file.

## A linear middle cut suffices in the assigned regime

If the host is subcubic, each $`|S_h|\le k`$ for fixed $k$, and every cut of $G$ with both shores of size at least $t/3$ has at least $`\beta t`$ crossing edges for fixed $`\beta\gt0`$, then

```math
N=\Omega(t\min(g,t^\delta))
```

for some $`\delta\gt0`$ depending only on fixed parameters. This includes a source with one extra subdivision vertex, as long as the stated middle cut estimate holds.

Indeed use $`m=\min(\lfloor g\rfloor,\lfloor t^\delta\rfloor)`$ in [the proof of (5)](bound.md). If at least $`\beta t/4`$ source edges have $`|P_e|\ge m`$ the cost follows from $K$. Otherwise delete those edges. Repeatedly remove a shore of size at most half the current order with expansion below $`\beta/4`$. At the first crossing of $t/3$ removed vertices, the removed union has size at most $2t/3$ and original boundary less than $`\beta t/4+(\beta/4)(2t/3)\lt\beta t`$. Thus the remainder has more than $2t/3$ vertices and expansion at least $`\beta/4`$.

The remaining proof uses the expansion of just this remainder, with the following substitutions for degree $d$. At most $dm$ labelled edges occur at a source vertex, so the number of anchors is still $`O_d(L^2)`$ per vertex at interval length $L$. The diameter bound on groups implies boundedly many nearby labels with the revised degree. Use probability $1/(2d)$ per neighbor in the lazy walk. The median argument uses $2d$ instead of six in Cauchy–Schwarz, giving $`\theta=1-\beta^2/(64d^2)`$ and expected union size at most $mK/(du)$ at remainder order $u$. The two forward choices in the path count use the **host** degree, which stays at most three. This proves the assertion after choosing the cutoff exponent with the revised constants.

## The cost of a source with no expansion assumption

Here allow arbitrary host degree. Define $`T_w`$ to consist of the source endpoints of all tables in the supports $`S_h`$ incident at $w$, before pruning. Put

```math
A=\left|\bigcup_w T_w\times T_w\right|,\qquad
L=\min(\lfloor g\rfloor,\lfloor\log_2(N+1)\rfloor),\qquad
R=(N+K)\frac{\log_2(2+L)}{L}.
```

Assume $`A\le C N(2+L)^p`$ for fixed $`C,p\ge0`$. Then every subgraph of $G$ has a balanced separation of order $O(R)$, where balanced means each exclusive shore has at most two thirds of the vertices. Thus $G$ has treewidth $O(R)$. For bounded host degree and bounded tables per difference, both $K,A=O(N)$, so the separation bound becomes $`O(N\log(2+L)/L)`$.

This extends [the earlier separator argument](https://github.com/amcnamara/research-complexity/blob/8e63b2660eeb54eff5b08453bc034d63d5e10fb1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss/separators.md) to unrestricted common entries. The new issue is that the small-component lists can now grow, and a remote defect must exist even at a large support. The proof below checks those costs on every subgraph.

### Controlling the enlarged lists

We have $`t\le\lambda N`$ by moving a sole defect. Bounded $L$ is immediate. Fix any subgraph with $`w_0\gt R`$ vertices and minimum middle cut $`b\gt R`$. Smaller graphs admit the separation taking every vertex. Smaller middle cuts yield a separation by adding the crossing endpoints from one shore to the other. Put $`\eta=b/w_0`$. Discard from this subgraph all source edges with $`|P_e|\ge L`$. There are at most $`K/L\lt b/4`$ for large $L$. The previous middle cut argument leaves a connected $U$ of order $`u\gt2w_0/3`$ and expansion at least $`\eta/4`$. Freeze the exterior in the original connected $G$ using one word with sole defect in $U$, even if the subgraph was disconnected.

Write $`S'_h=S_h\cap E(U)`$ and $`T'_w`$ for the endpoints of these remaining supports at $w$. Since $`|T'_w|\le\sqrt A`$ and source degree is bounded, $`|S'_h|\le d\sqrt A`$. Now $`\eta^{-1}\le\lambda N/R=O(L)`$ and $`u\gt 2R/3`$. For each $h$, all small components of $`U-S'_h`$ together have at most $`8|S'_h|/\eta`$ vertices. Excluding also the old lists at endpoints of all $`P_e`$ for $`e\in S'_h`$ costs at most $`2\lambda L|S'_h|`$. The combined exclusion is $`O(L\sqrt A)=o(u)`$ since $`N\ge2^L-1`$. In particular the large component exists and has a remote vertex.

Each remaining table appears fewer than $L$ times globally. A source vertex therefore belongs to at most $2dL$ sets $`T'_w`$. Each ordered pair in their squares is counted at most that many times. At one host vertex, at most $`d |T'_w|`$ distinct source edges occur and each can occur at most $L$ times there. Thus

```math
\sum_w |T'_w|^2\le 2dLA,\qquad
|D_w^+|\le\lambda+(8/\eta)dL|T'_w|,\qquad
\sum_w |D_w^+\cup T'_w|^2=O(N+L^5 A).
```

The final quantity is $`o(u^2)`$, so two vertices occur together on no enlarged list. [The normalization](normalization.md) now applies on $U$, giving local pairs with supports $`S'_h`$ and the enlarged lists for the same host. This argument counts repetitions of one source table across a star even if host degree is unbounded.

### Applying the prior path lemmas

For clarity, the following step uses the hand proofs of [the dispersed step lemma](https://github.com/amcnamara/research-complexity/blob/8e63b2660eeb54eff5b08453bc034d63d5e10fb1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss/separators.md#a-dispersed-step-with-controlled-congestion) and [the physical edge count](https://github.com/amcnamara/research-complexity/blob/8e63b2660eeb54eff5b08453bc034d63d5e10fb1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss/crossing.md#counting-the-physical-edges). Their independent review is open. The only relation needed on $U$ consists of equal vertices and those in a common $`D_w^+\cup T'_w`$. Its size $J$ is $`O(N(2+L)^{p+5})`$ by the preceding display.

Take a power of two $`L^{p+19}\le q\lt 2L^{p+19}`$, which is at most $u/2$ for large $L$. The dispersed step lemma supplies a random simple path out of each vertex with a doubly stochastic endpoint matrix bounded entrywise by $1/q$. Unit mass at each start loads each edge by at most $`D=O(\log(2+L)/\eta)=O(L)`$. Concatenate $2L+4$ such steps numbered zero through $2L+3$ with uniform initial point. Use fresh randomness given the start of each step.

Any two steps whose indices differ by at least two contain related vertices with probability at most $`J(1+dD)^2/(uq)`$. Under unit mass per start, at most $1+dD$ mass can visit a vertex. The first step starts uniformly and the other has start probabilities at most $1/q$ conditional on the entire earlier step because of the intervening transition. Summing over $`O(L^2)`$ pairs is $o(1)$. By the load bound and Markov we may simultaneously take $O(LD)$ total traversals and at most $m'=O(LDK/u)$ distinct host edges reading traversed source tables. Also $`m'=O(L^3)`$ since each traversal contributes fewer than $L$ host edges.

As in [the ternary tests](https://github.com/amcnamara/research-complexity/blob/8e63b2660eeb54eff5b08453bc034d63d5e10fb1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss/separators.md#applying-the-ternary-tests-without-double-counting), use two flat words differing by the traversal parities with sole defects at the initial and final vertices. Label each host edge in the union by its first contributing step clamped to $[1,2L+1]$. Incident indices differ by at most one. Edges at the two classes of decoder lists start and end at the extreme indices. Contributions at even index $2j$ lie in steps $2j,2j+1$, separated from the endpoint steps by at least two. Thus no list at any edge reading a differing coordinate there contains either defect. The forest edit and crossed-table test for the **new local pairs** applies. At each even index at most two of three letters permit switching on rows constant there on the differing coordinates. Assign letters to traversed source edges by first step, as in the cited proof. Each ternary word yields a simple switching path joining the two classes by odd parity. The physical edge lemma applies because there are at most $`2m'\le 2^{\lfloor\sqrt L\rfloor}`$ possible endpoints per side. It gives

```math
L^2\le2^{37}m'=O(LDK/u)
  =O\big(LK\log(2+L)/b\big).
```

Hence $b=O(R)$ as needed. The argument uses the enlarged lists only for relation size, separation of the endpoints and correctness at every defect. It does not require a bound on the individual costs of consulting these auxiliary lists.

By [Dvořák and Norin, Theorem 1](https://arxiv.org/pdf/1408.3869v2#page=2), the treewidth of $G$ is at most fifteen times the uniform balanced separation bound. The [shared descent](https://github.com/amcnamara/research-complexity/blob/8e63b2660eeb54eff5b08453bc034d63d5e10fb1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss/separators.md#the-source-itself-has-a-small-shared-dag) gives a binary rectangle DAG with at most $`(3t-2)M^{d(\mathrm{tw}(G)+1)}`$ physical vertices for the **original** source. At fixed alphabet its log minimum is $O(R)$. This optional consequence bounds what the ordinary pullback comparison can certify even for poorly expanding sources. It does not bound the host minimum or affect the independent proof of (5).
