# Both orders occur on native low graphs in a fixed circuit

Use [the model and notation of (1)–(3)](threshold.md). The following upper and lower estimates concern the **cost of keeping the particular signed DAG**. Every low graph may still optimize over all its proofs after the set is known. A lower estimate survives that freedom.

## A capped head and a harmonic tail

Take integers $`m/2\le k\le m`$, $`k\ge1`$, $`N\ge4m`$. Fix $`0\le d\le1/2`$ and define

```math
q_i=\lfloor di\rfloor+1,\quad b=k-q_k,\quad
a=1-b/m,\qquad B=q_k/k+L_k,\qquad
p_i=\begin{cases}
  1/m&i\le b,\\[0pt]
  a/(B\max(k,i))& i\gt b.
\end{cases}
\qquad (5)
```

This is a probability vector. It is decreasing in the weak sense with cap $`1/m`$ since $`L_k\ge1`$ by the two doublings starting at $m$, and $`am/k=m/k-1+q_k/k\le B`$. Use any fixed ordering of the edges.

For **every** edge set $E$ of size $`i\ge k`$, take its last $`q_i`$ positions in this ordering. Their ranks are at least $`i-q_i+1\ge b+1`$ since $`i-q_i`$ is nondecreasing. Their ranks are also at least $`(1-d)i`$. Together they cost at most

```math
P=\frac{a(d+1/k)}{(1-d)B}. \qquad (6)
```

Indeed each costs at most $`a/(B(1-d)i)`$ and $`q_i\le di+1`$. An abstract family forcing each possible cheap request would have $`D_m\le P`$ and $`U_k\gt d`$. To enforce requests on actual HC inputs, it suffices to select a constant fraction of the indicated positions.

## A polynomial circuit can enforce them

Assume ordinary native HC size at most $`N^A`$ eventually. Let $F$ be a positive answer correct on the two layers $`w,w+1`$ at the given central start. Such an $F$ of size $`N^{2+O(1)}(N^A+1)`$ is supplied by [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). More generally, the construction works with **any** positive answer enjoying the specified acceptance and rejection, retaining its promises. It costs $`|F|+\mathrm{poly}(N)`$. We claim a signed circuit $H$ with

```math
D_m(H)\le P,\qquad U_k(H)\gt d/36. \qquad (7)
```

Split the vertices into eight nearly equal classes. The unordered class pairs, including equal pairs, give 36 blocks of edges. Each has at most $`N/24`$ edges eventually. For each block $C$ fix a clique of order $K$ outside both classes, and designate one edge high in every other block. Choose $`|C|`$ distinct marker edges outside the clique edges, designated edges and $C$, one per member of $C$. These choices are private to this block's encoding and can be reused for another block.

On any graph at $w$ decode the first empty block, if there is one, and the subset of that block indicated by its high markers. Return the empty request if there is no empty block or the decoded mass exceeds $P$. Otherwise return the decoded set. Denote the result by $`S(Y)`$. It is disjoint from $Y$. Conversely **every** subset of a single block costing at most $P$ is decoded on some low yes. Keep the block empty, force the clique and the designated edges high, set its markers as specified and fill arbitrarily to $w$. The forced ones number at most $`\binom K2+35+N/24\lt N/3`$ eventually. At most $`2N/24`$ positions are forced zero. All other blocks are nonempty.

The decoder costs polynomial size. For instance take $d$ rational with $`O(\log N)`$ bits as below. Multiplying by a common denominator for (5) and (6) needs only $`O(N\log N)`$ bits by using a factorial and clearing the few remaining factors. Ordinary binary addition and comparison suffice. For unrestricted real $d$ only the integer $`q_k`$ enters the vector and one can store the largest attainable subset mass below or equal to $P$. Compute the indicators $`Q_e=[e\notin S(Y)]`$ **positively on the low layer**. There a negated input is exactly $`[|Y\setminus\{e\}|\ge w]`$. Tabulate the thresholds by binary recurrences for $`O(N^3)`$ gates in total and compute both rails of the decoder by De Morgan duality. All read positions are common.

With positive inputs $x$ and negative rails $z$, use

```math
H=F(x)\land\left(
 \bigwedge_e (Q_e(x)\lor z_e)
 \ \lor\ \bigwedge_e(x_e\lor z_e)\right).
```

The last branch is true on every genuine graph. It preserves all the required answers of $F$. At a low yes the first branch permits a proof using exactly $`S(Y)`$. Both branches force every member of $`S(Y)`$ since those edges are absent. This gives the first inequality of (7). For an arbitrary $E$ take the most represented block among the $`q_i`$ positions from (6), and encode just those members. Every proof at this low yes uses at least $`q_i/36\gt di/36`$ negatives in $E$. This proves (7) for all sufficiently large orders, simultaneously for every choice of $E$.

## Sharp dependence on the required size

Let $`s=1-k/m`$, $`z=\varepsilon L_k`$ and $`x=\min(\sqrt z,z/s)`$, interpreting $`z/s`$ as infinite at $`s=0`$ for positive $z$. Suppose $`z\to0`$ and $`kx\to\infty`$. Then (2) at $`d=4x`$ gives $`U_k\le4x`$ whenever $`D_m\le\varepsilon`$. Indeed $`d(s+dk/m)\ge4z`$ and $`\varepsilon(d+L_k)\le2z`$ eventually. Conversely choose dyadic $`x/64\le d\le x/32`$. Since $`1/k\le d`$ eventually, $`a\le s+2d`$ and $`P\le4d(s+2d)/L_k\le\varepsilon`$. Thus (7) forces $`U_k\ge x/2304`$.

For example take $`m=\lfloor N^\beta\rfloor`$ and $`\varepsilon=N^{-\gamma}`$ with $`0\lt\gamma\lt\beta\lt1`$. At half the minimum support the worst density has order $`\varepsilon\log N`$. At the full minimum it has order $`\sqrt{\varepsilon\log N}`$. These examples respect the upper false test even on the second layer. They do **not** separate the two optimized HC hypotheses. Removing the extra conjunction is itself a permitted common redesign with zero requests. No growing band under ordinary size alone was used in the example.
