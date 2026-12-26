# Deleting one point in an induced edge test

Use the [experiment and constants (1)](density.md). We compare the sparse witness $`E=W'`$ with any $H$ containing the background $`R'`$ and every point of $E$ except possibly $x$. For any graph separately, an earlier maximum-degree vertex can compensate for the entire remaining witness. If it is absent on both sides, delete its incident edges and continue.

## The list of vertices

Given a graph $G$ and integer $`1\le b\le M`$, start with $`G_1=G`$. At step $r$ write $`M_r`$ for the current number of edges and $`d_r`$ for the maximum degree. While

```math
M_r\gt L_0,\qquad d_r\gt M_r/D, \qquad (10)
```

choose a vertex $`p_r`$ of that degree and let $`G_{r+1}=G_r-p_r`$ remove just the incident edges. Use fixed ties including the same first choice as in (5). The list $`p_1,\ldots,p_a`$ is repetition-free, possibly empty, with $`a=O(D\ln m)=O(D^2)`$. Indeed each step leaves fewer than $`(1-1/D)M_r`$ edges and we start with fewer than $`m^2`$. Write $`G_*=G_{a+1}`$.

Apply [(2) and (4)](density.md) to all these graphs over $`O(m)`$ slots. Except with probability $`o(1)`$, at each listed vertex

```math
e_{G_r}(E)\lt \frac{uM_r}{8D}
\lt \frac{u d_r}{2}
\le |R'\cap N_{G_r}(p_r)| . \qquad (11)
```

Indeed $`d_r\gt L_0/D\ge D`$. If the terminal graph has $`M_*\gt L_0`$ edges, its maximum degree is at most $`M_*/D`$, so likewise

```math
e_{G_*}(E)\lt \theta_0 M_*\le u^2M_*/2\le e_{G_*}(R'). \qquad (12)
```

These are events in the original joint experiment. The inequalities require no conditioning on the presence of the vertices in either word.

## The first position

Take a fixed cutoff $T$ in (5). Assume $`a\gt0`$, $`x=p_1`$ and the first vertex **unprotected** at $T$. We can require an increasing test reading only $`O_{T,u}(L_0)`$ background bits other than $x$, with success probability at least a fixed positive constant. Together with (4) for fixed auxiliary graphs, this test ensures

```math
e_{G-p_1}(R')\ge b . \qquad (13)
```

To see this, put $`F=G-p_1`$ and let $`q=|E(F)|`$ count its edges. Eventually $`M\gt L_0\gt T`$. Hence (5) fails only if $`q\ge b`$ and either $`b\le T`$ or $`q\gt Cb`$.

* If $`b\le T`$, require all endpoints of any fixed $b$ edges of $F$. The probability is at least $`u^{2T}`$.
* For $`b\gt T`$ and $`q\le L_0`$, just test (13) directly. The count has mean $`u^2 q`$ and lies between zero and $q$. The chance of reaching at least $`u^2 q/2`$ is at least $`u^2/2`$. This suffices by (1).

For the remaining case $`q\gt L_0`$ and $`q\gt Cb`$, set

```math
A=\{v:\deg_F(v)\gt q/D\},\qquad |A|\le 2D .
```

If the graph $`F-A`$ has at least $`q/2`$ edges, its maximum degree is at most $`q/D`$, so (4) gives at least $`u^2 q/4`$ background edges there. Take the test constantly true.

Otherwise the sum of degrees of $A$ is at least $`q/2`$. Require the test

```math
\sum_{v\in A\cap R'} \deg_F(v)
\ge \frac u2 \sum_{v\in A}\deg_F(v). \qquad (14)
```

Its probability is at least $`u/2`$ by the mean and maximum. For every such present vertex at least a fraction $`u/2`$ of its neighbors in $F$ are present by (4). Summing these lower bounds counts each edge at most twice. Thus on (14)

```math
e_F(R')\ge \frac u4\sum_{v\in A\cap R'}\deg_F(v)
\ge u^2 q/16\gt b . \qquad (15)
```

The test reads only the bits of $A$. The neighborhood guarantee in (4) is imposed globally, separately from the local tests. All the auxiliary graphs used here are deterministic, at most two additional graphs per slot. In particular the tests need no favorable conditioning of the neighbor counts on (14).

## Later positions and the terminal graph

If $`x=p_r`$ for $`r\ge2`$, require that $`R'`$ meets $`\{p_1,\ldots,p_{r-1}\}`$. This increasing test excludes $x$, has probability $`1-(1-u)^{r-1}`$, and reads at most $`O(D^2)`$ bits. If $x$ is outside the list impose no local test.

In addition suppose that for a terminal graph with $`M_*\le L_0`$ we have

```math
x\in V(G_*)\ \Longrightarrow\ e_{G_*}(E)=0 . \qquad (16)
```

The [independent sampling of short lists](comparison.md#small-terminal-graphs) will supply this condition. There is no assumption on the number of occurrences of one raw position.

**Deterministic implication.** Exclude deletion of a protected first vertex. Under (11)–(16) and the indicated tests,

```math
e_G(E)\ge b\quad\Longrightarrow\quad e_G(H)\ge b . \qquad (17)
```

If $`x=p_1`$ use (13). Otherwise take the first listed $`p_r`$ lying in $`E\cup R'`$, if there is one. It cannot equal $x$, since if $x$ is a later listed vertex its test supplies a still earlier hit. Thus $`p_r\in H`$. Every earlier deleted edge has an endpoint outside $E$. It follows that $`e_G(E)=e_{G_r}(E)`$, whereas $H$ contains all the edges from $`p_r`$ to its background neighbors in $`G_r`$. Now (11) suffices.

If no listed vertex occurs in $`E\cup R'`$, then $`e_G(E)=e_{G_*}(E)`$. For the large terminal graph use (12). For the small one, either (16) makes this count zero, or $x$ is isolated there and every induced edge survives. This proves (17) including the empty list.

The use of (11) is where simplicity matters. An incident edge of a present vertex needs one further point, with different neighbors giving different background trials. A large number of triples at a vertex need not have this property.
