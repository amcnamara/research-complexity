# A test of the intermediate budget on the full cube

All circuits are exact nonuniform DAGs. Count each physical binary AND and OR, and unary NOT including at the inputs, once. Wires, inputs, constants and fan-out are free. Write $`S_j`$ for minimum total size with at most $j$ NOTs, with all raw coordinates available. There is one output.

## Removing the controls without losing the budget

Use [the specified extension](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#including-an-arbitrary-seed-in-the-same-test). Rename the old seed $f$, its cofactors $A,B$ and its guard $G$. Thus $`f=A\lor(B\land\neg G)`$ is increasing on $l$ bits, $`A\le B`$ and the three positive bits are available in two frozen runs of a circuit with $`b_0`$ binary gates and one NOT. Assume $`G(0)=0`$, using a dummy guard if necessary. Each vertex block is $`(a,z,c,w)`$, with $s$ color bits $z$, $`g=\bigvee_i z_i`$, $`w\in\{0,1\}^l`$ and $m=l+s+2$. The extended seed and lower cofactor are

```math
F=a\lor(c\land(f(w)\lor g)),\qquad
A_*=(a\land(G(w)\lor g))\lor(c\land(A(w)\lor g)).
```

Write $b$ for the binary count in the supplied extended implementation. The displayed extension in the parent takes at most $`2b_0+s+9`$ binary gates and one NOT. In the reverse direction the old seed is obtainable by fixing $`a=g=0,c=1`$ in $F$.

Let $E$ have $t$ edges. For a vertex signal $v$ use $`v_e^\vee,v_e^\wedge`$ for the join and meet of its endpoint values. Denote by $X$ the full vertex blocks and define

```math
T(X)=\bigvee_{e\in E}\big(A_*(X_e^\vee)\lor F(X_e^\wedge)\big),\qquad
T_0(w)=\bigvee_{e\in E}\big(A(w_e^\vee)\lor f(w_e^\wedge)\big).
```

The [unextended control](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#one-deletion-and-the-full-input) has a direct positive answer of size at most $`(2s+4)t-1`$, since the single-block answer there is just $a$. For the extended control, if $f(0)=1$ then $F=a\lor c$ and $T$ is positive at cost at most $`t(m+b+5)`$. Otherwise set $`v_i=c_i\land w_i`$ bitwise. Then

```math
T(X)=T_0(v)\lor \bigvee_{e\in E} \big(A_*(X_e^\vee)\lor a_e^\wedge\big).
```

Indeed $`f(v_e^\wedge)=c_e^\wedge\land f(w_e^\wedge)`$. The color term at the meet with both switches high is already covered at the join. If either switch is high, $`A(v_e^\vee)\le A(w_e^\vee)\le A_*(X_e^\vee)`$. Otherwise $A(0)=0$. Fixing $`a=g=0,c=1`$ recovers $`T_0`$ exactly. For **every** $j$,

```math
S_j(T_0)\le S_j(T)\le S_j(T_0)+2tl+t(m+b+3).                   \qquad (1)
```

There are at most $2t$ incident vertices. Pay for the masks, $m$ joins, one lower run, one AND and two ORs per edge including accumulation. This comparison uses the designated cofactors on the two sides of the identity. It imposes no restrictions on circuits minimizing either size.

## A quantitative implication for every raw circuit

Use the [two-verifier patterns](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#from-two-verifiers-to-a-single-threshold) of the parent. The following more general hypotheses isolate exactly what is used.

* A pattern contains private edges with disjoint endpoints, some of which can be marked by a fixed projection of a word on $n$ bits. Each mark is a constant or an uncomplemented bit. Two private edges conflict if a cross is present. Among the potentially marked edges the maximum conflict degree is at most $D$, with $`D\ge1`$.
* On each yes word a packing of $L$ private edges is marked. On each no word there is a packing of $H$ edges each apart from **all** marks. A packing consists of pairwise disjoint edges with neither cross present in the whole pattern for each pair. Let $K$ be minimum positive size for separating the yes and no words.
* Write $r$ for maximum packing size, $`q=\lceil\log_2(r+1)\rceil`$, $`M=2^q-1`$. Require $`1\le L\le M`$ and $`L+H\gt M`$.

Take any law $`\mu`$ supported on rejecting inputs to the old seed $f$ with $f(0)=0$. Let $`\nu`$ be the law of the bitwise meet of $D$ independent draws from $`\mu`$. For price $P$ define

```math
\gamma=\min_{C\ge f,\ C\ \mathrm{positive},\ |C|\le P}
       \Pr_{v\sim\nu}[C(v)=1].
```

The minimum includes the constant one. A cover $C$ has to accept **all** seed positives. No correctness on other words is required. If $`S_q(T)\le P`$, then for **every** $`\mu`$,

```math
K\,\gamma^L\le (n+2)(P+1).                                      \qquad (2)
```

Only one particular cut of each frozen circuit is used for the final separator. A circuit can inspect raw bits at every gate. It need not compute any of the parent's summaries.

### Positive cuts of arbitrary redesigns

Restrict to $`T_0`$ using (1). Order the inputs to the NOT gates topologically, first digit most significant, and write $W$ for their integer word. Then $`0\le W\le M`$ even with fewer than $q$ gates. Each threshold of $W$ or of $`2W+T_0`$ is positive of cost at most $P$. Freeze every NOT output to the complement of the corresponding target digit. Starting at one for an even cut or the frozen output for an odd cut, read the frozen guards in reverse, taking OR at a zero digit and AND at a one digit. At the first disagreement the guard has the correct prefix. When all digits agree the starting bit decides. Constants handle out-of-range cuts. Each replaced NOT pays for one binary gate and all frozen binary gates are shared. This is the computation in [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), with the full numerical word as in [the parent](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#every-circuit-on-the-summaries). In particular $W$ is increasing.

Start from a rejecting raw word with $W$ at least $i$. All blocks outside endpoints of occupied edges are zero. For an edge apart from the occupied edges, set both endpoints to the same fresh input $v$. The new answer is $f(v)$. The fresh diagonal contributes exactly $f(v)$, edges meeting one fresh endpoint and one zero block contribute at most $f(v)$, and there is no edge to an occupied endpoint. Thus the odd cut $`[2W+T_0\ge2i+1]`$ on this substitution is a positive cover of $f$ at price $P$. On a rejecting draw from $`\nu`$, passing that cut forces the new word to reach $i+1$. The probability of passing is at least $`\gamma`$. The same argument works for each fixed history.

### Sharing just enough rejection information

For each conflicting pair of potentially marked private edges draw one independent label with law $`\mu`$, shared by the two edges. Give each private edge enough additional private draws to have exactly $D$ labels. Its value is their meet. For a given mark word put the value at both endpoints of each marked edge, and put zeros elsewhere.

1. Every such assignment rejects. A join across marked edges is below their common rejecting label. All remaining joins are below a single rejecting label or zero. Since $`A\le f`$, every join term vanishes and all meet terms vanish too.
2. On any fixed packing the values are **independent with law** $`\nu`$. Even two positions with a common neighbor use different random draws. No conditioning on the rest of the labels is needed.
3. After fixing the labels, every raw bit is a constant or a mark bit, hence a projection of the original $n$ bits.

Assume $`\gamma\gt0`$, the remaining case of (2) being immediate. On a no word the integer must be below $L$ for **every** drawing. Otherwise the $H$ apart edges could be filled successively with rejecting values increasing the guaranteed level by one each time, since each step has positive probability. This would exceed $M$. On a yes word consider only the marked packing, initially leaving all other blocks zero. The successive odd cuts pass together with probability at least $`\gamma^L`$ by independence on that packing and the bound for every fixed prefix. Filling the rest of the marks can only increase $W$. Thus $`[W\ge L]`$ accepts that word with at least this probability.

Take $`N=\lceil(n+1)/\gamma^L\rceil`$ independent drawings. The probability of missing some yes word is at most $`2^n\exp(-N\gamma^L)\lt1`$. Fix successful drawings as nonuniform constants. OR their positive cuts. The total price is at most $`NP+N-1`$, which proves (2). There are no random inputs to the delivered separator.

### Instantiation and comparison of adjacent budgets

In [the parent graph](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#setting-the-budget), let $a_+,a_-$ be the two group counts. Use $d=32$ copies, $p$ disjoint padding edges and slack $`0\le\sigma\le31`$. Select $`L=32a_+`$ and $`H=32a_-+p`$, giving $`L+H=M+32-\sigma`$. At most 28 other atoms conflict with an atom and each has 32 copies, so $D=896$ works uniformly. Use the [enlarged padding](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#one-deletion-and-the-full-input) to ensure $`t\lt2^{q+1}`$. Counting marks by prefix thresholds then selecting the right cut gives

```math
S_{q+1}(T)\le t(2m+2b+2)+2t(t+1)+6\cdot2^{q+1}+q+1.             \qquad (3)
```

The first term pays for the summaries, the second for two triangular counting tables, the last two for the binary selection with a shared NOT at each level. The [opposite endpoint](https://github.com/amcnamara/research-complexity/blob/954653de3735552acba24b24df26657d4e188391/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/patterns.md#restricting-an-arbitrary-redesigned-circuit) still gives $`S_{q-1}(T)\ge S_0(f)`$ by disjoint restriction, halving and tying blocks. Inequality (2) addresses the **intermediate** cost.

For the complete bipartite matching separator on side $h$, $`n=h^2`$ and $`L,t=O(h^2)`$. By [Cavalar et al., v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1), $`K\ge2^{h^{1/3-o(1)}}`$. If all covers of size at most $P$ miss at most $`1/(2L)`$ of the meets, then $`\gamma^L\ge1/2`$ and

```math
S_q(T)\gt P\quad\text{whenever}\quad 2(n+2)(P+1)\lt K.              \qquad (4)
```

Separately, the [degree-three matching theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L107) gives hosts with $`K\ge2^{ch}`$ for some $c\gt0$, and $`n,L,t\le C_0h`$ for a constant $`C_0`$. A **fixed** miss probability $`\delta=1-2^{-c/(2C_0)}`$ now suffices in place of $`1/(2L)`$. Indeed $`K(1-\delta)^L\ge2^{ch/2}`$.

Consequently a universal polynomial upper bound at $q$ would give for **every** seed and **every** rejection law a polynomial-size positive cover missing at least an inverse polynomial fraction of the meets, or a constant fraction with the sparse theorem. For example take $h$ proportional to $`l+b_0+1`$ so the matching lower bound eventually beats any given polynomial and the constructed pattern still has polynomial size. A finite number of exceptional seed sizes can use exact truth tables. The cover may depend on the law. Conversely a superpolynomial lower bound against these one-sided covers at the indicated accuracy would give an actual raw separation by (3)–(4). This seed hypothesis implies exact positive hardness. The converse is unproved. The exact positive circuit is itself a cover missing every meet.
