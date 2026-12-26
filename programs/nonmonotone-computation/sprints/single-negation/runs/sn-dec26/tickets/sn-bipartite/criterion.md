# A graph test for arbitrary pins

The [bipartite construction](colors.md) has a generalization. A finite endpoint choice on the tested graph gives either a polynomial joint construction or a reduction from unrestricted deletion of the last NOT. Both alternatives concern **one actual guard**, fixed throughout all tests.

Let the graph be simple, with $m$ active vertices $R$ and $b$ edges. We ignore isolated vertices when testing the graph, while all raw bits remain available to the circuit. Use [the same model](colors.md) of positive signals, a single guard $G$, an increasing total source $`f=H(x,\neg G(x))`$, and pivotal set $`W=\{A=0,D=1\}`$. Write $`A=H(x,0),D=H(x,1)`$. The joint binary source size is $B$, the positive continuation size $h$.

## Endpoint choices

For every edge $e$ take every label $`X\subseteq R\setminus e`$ of size **one or two**. Make two requests, called positive and negative, for each labeled edge. Assign each request to one of its two endpoints. The only prohibition is the following conflict.

> At edges $`e=\{i,j\},d=\{i,k\}`$ with $`j\ne k`$, the positive request $`(e,X)`$ and the negative request $`(d,C)`$ cannot both be assigned to $i$ when $`k\in X,\ j\in C,\ X\cap C=\varnothing`$.

A graph passes if there is a conflict-free assignment. All choices concern the graph alone. There are only $`2b\binom{m-1}{2}`$ requests for $`m\ge 2`$. The conflict conditions are binary clauses on the choices. Their existence suffices for nonuniform circuit design. For a bipartition assign positive requests to the first part and negative requests to the second. A system of distinct endpoint representatives can instead assign both signs of a given edge to its representative.

**Why labels of size two suffice.** Fix a sign, an edge $e$ and an arbitrary $`S\subseteq R\setminus e`$. One endpoint $i$ has the following property. For each $`k\in S`$ there is a label $`X\subseteq S`$ containing $k$ assigned to $i$ at this sign and edge. Indeed, if both endpoints fail, take a failing element for each of them. The set consisting of those elements, possibly just one, must be assigned to one endpoint, contradicting failure there. For the empty set either endpoint works.

## If the graph passes

For a positive assignment at $`e=\{i,j\}`$, put

```math
\begin{aligned}
M_{e,i,k}(x)&=\bigvee_{\ell\in R\setminus e:\ (+,e,\{k,\ell\})\ \text{assigned to }i}x_\ell,\qquad k\in R\setminus e,\\[0pt]
U_i(x)&=\bigvee_{e\ni i}\left(A(x\cup e)\land
       \bigwedge_{k\in R\setminus e}\big(D(x\setminus\{i,k\})\lor M_{e,i,k}(x)\big)\right),\\[0pt]
T_i(x)&=A(x\cup\{i\})\lor\left(D(x\setminus\{i\})\land U_i(x)\right).
\end{aligned}
\qquad (5)
```

The value $`\ell=k`$ corresponds to a singleton label. Use zero for empty disjunctions, one for empty conjunctions, and arbitrary constants for inactive outputs. The negative assignments justify the design.

At a pivot, the outer line of (5) prevents individually illegal insertions and deletions as in the [earlier insertion and deletion test](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/pivots.md#one-output-and-one-wire). It remains to prevent two particular failures of (3).

**Both absent, joint insertion illegal.** Suppose $`e\cap x=\varnothing`$ and $`A(x\cup e)=1`$. Apply the label observation with positive sign and $`S=x\cap R`$, calling the resulting endpoint $i$. For $`k\in S`$ the witnessing sublabel makes $`M_{e,i,k}=1`$. For $`k\notin S`$ in the conjunction, neither deleted bit is present so $D$ remains one. This gives $`U_i=T_i=1`$, preventing the double insertion.

**Both present, joint deletion illegal.** Suppose $`d\subseteq x`$ and $`D(x\setminus d)=0`$. Use negative sign and $`S=R\setminus x`$ to find endpoint $i$ of $`d=\{i,k\}`$. We show $`U_i=0`$. Consider any incident $`e=\{i,j\}`$ for which $`A(x\cup e)=1`$. Then $j$ is absent, hence distinct from $k$. Take the negative sublabel $`C\subseteq S`$ containing $j$ assigned to $i$. In the conjunction for $e$ the term indexed by $k$ has its $D$ input zero. If $`M_{e,i,k}=1`$ some positive label $`X=\{k,\ell\}\subseteq x`$ was assigned to $i$. This is exactly the forbidden conflict with $C$. Thus the term vanishes. This proves $`T_i=0`$, preventing the double deletion.

These are all possibilities. Each pair image and the original word lie between the legal intersection and union in (3). Thus the actual guard agrees. The joint price is at most

```math
\left(2m+\binom m2+b\right)h+
2b\big((m-1)(m-2)+1\big)+2m .
\qquad (6)
```

Charge the two frozen single-position replies per active vertex, one double deletion per unordered pair and one double insertion per edge. Per incidence the $`m-2`$ terms use at most $`m-1`$ gates each including conjunction with the accumulated answer. The disjunctions over edges cost at most $`2b`$ in all, and the last line of (5) costs $`2m`$. No history of tested edges is supplied. In particular the exponent stays bounded as the graph grows.

## If the graph fails

Here we allow new isolated coordinates for data and markers. For **any** original one-NOT source on data $x$, let $P$ be the minimum positive cost agreeing with its increasing answer on its original pivotal set $W$. We build a new increasing one-NOT source whose tested graph consists of the given graph on fresh tag bits and isolated vertices. Let $Q$ be the least joint vector cost for this new source and its actual guard. Put $`N=b\binom{m-1}{2}`$. We obtain

```math
Q\le P\le N(Q+2),\qquad
\text{added inputs}=m+2b,\qquad
\text{binary source size}\le 2B+6b+5 .
\qquad (7)
```

The graph must have at least one request to fail. All size bounds are polynomial in the original parameters and the graph size.

**A fixed positive guard construction.** A tag word $t$ consists of vertex bits $`v_i`$ for $`i\in R`$ and two marker bits $`p_e,q_e`$ for each edge. Define

```math
\begin{aligned}
K(t)&=\bigvee_{ij\in E}(p_{ij}\land v_i\land v_j),\\[0pt]
L(t)&=K(t)\lor\bigwedge_{ij\in E}(q_{ij}\lor v_i\lor v_j).
\end{aligned}
\qquad (8)
```

Here $E$ is the tested edge set. As in the [earlier one-guard reduction, (12)](https://github.com/amcnamara/research-complexity/blob/82b470f13ff888e15c822ac121649225d9c97688/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-directions/guard.md#the-total-source), use

```math
\begin{aligned}
G'(x,t)&=K(t)\lor(G(x)\land L(t)),\\[0pt]
H'(x,t,z)&=A(x)\lor K(t)\lor(D(x)\land L(t)\land z),\\[0pt]
H'(x,t,\neg G'(x,t))&=A(x)\lor K(t)\lor(f(x)\land L(t)).
\end{aligned}
\qquad (9)
```

The last identity holds by absorption on the full cube and proves the output increasing. A pivot has exactly $`x\in W`$, $`K=0,L=1`$. There the guard is $G(x)$. Gates upstream of the original NOT can be retained and the others copied at most twice for the frozen branches. Charge $`6b-1`$ for (8) with shared $K$ and six gates for the two new positive circuits in (9). There is one additional unary gate, the only NOT of this new circuit. Using the old separator on every vector output proves $`Q\le P`$. On low pivots every tested image only removes bits, and on high pivots it only adds them.

**Two sorts of pinned inputs to this one circuit.** For a positive request $`(e,X)`$ define $`\lambda(e,X)`$ by taking vertex set $X$, just the marker $`p_e`$ among the first markers, and $`q_s=1`$ exactly when $`s\cap X=\varnothing`$. For a negative request $`(d,C)`$ define $`\mu(d,C)`$ by taking vertex set $`R\setminus C`$, setting $`p_s=1`$ exactly when $`s\cap C\ne\varnothing`$, and every second marker except $`q_d`$. Both settings have $`K=0,L=1`$.

At the positive setting, adding both endpoints of $e$ activates $K$. At the negative setting, deleting both endpoints of $d$ kills $L$. Moreover, whenever two requests can conflict at $i$, the corresponding words obey

```math
\lambda(e,X)\subseteq\mu(d,C).
\qquad (10)
```

Indeed the vertex sets are ordered by disjointness of the labels. The first marker $`p_e`$ is present on the right because $`j\in C`$. The second marker $`q_d`$ is absent on the left because $`k\in X`$.

**Extraction.** Take any passing vector. For each positive request evaluate the OR of its endpoint signals at $`(x,\lambda(e,X))`$. Let $J(x)$ be the AND of those $N$ answers.

At an original low pivot, every such OR must be one. Otherwise the image adds both endpoints and the actual guard in (9) becomes one. At an original high pivot, every negative request has a zero endpoint signal at $`(x,\mu(d,C))`$. Otherwise the image deletes both endpoints and that guard becomes zero. If $`J(x)=1`$ there, choose one one-endpoint per positive request and one zero-endpoint per negative request. Positivity of the common vector and (10) forbid any conflict. This contradicts failure of the graph test. Hence $J$ is an original separator.

Use at most $N$ copies of the entire vector with tag constants, $N$ ORs and $`N-1`$ ANDs. This proves (7). Only the positive requests enter the extracted circuit. The negative requests constrain the same physical signals of the supplied solution. All other pins remain among the required tests. The proof uses a subset of the necessary agreements and no second guard.

**Interpretation.** For any fixed failing graph, allowing isolated data positions, a polynomial joint bound is equivalent to polynomial deletion of the last NOT for a total increasing bit, since $`P\le S_0(f)\le P+h`$. The same transfer applies to a larger tested graph containing that graph if the additional positions are available for the data and markers. Its extra tests cannot invalidate the extraction, and the upper construction passes all tests. This classification does not assert a superpolynomial lower bound for that side. Passing graphs already have the unconditional bound (6).
