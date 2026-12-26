# A low graph law for one forest at the exact gap

Use native HALF-CLIQUE on $V$ labelled vertices, with $`K=\lceil V/2\rceil`$ and $`N=\binom V2`$. Fix a central weight $`N/3\le w\le2N/3`$, put $`g=\lceil\sqrt{\log_2 N}\rceil`$ and $`q=w+g`$. A signed answer $H$ is a positive circuit on input and complement rails. At a graph $Y$ these are $`(Y,\bar Y)`$. Require rejection of **all** false graphs at weight $q$ on genuine rails. No other rejection is assumed. A genuine proof at $Y$ has sets $`P\subseteq Y`$ and $`T\subseteq\bar Y`$ of distinct positive and negative leaves. Every word containing $P$ and disjoint from $T$ is accepted by that same proof.

Fix **one** star forest $F$ with $`M=|F|`$. A paid list as in [TABLE (16)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#the-condition) has a polynomial number of such answers and fixed sets $`E_j\subseteq F`$ with $`m_j=|E_j|\ge N^\beta`$. For each true graph of weight $w$ some entry and proof must satisfy $`|T\cap E_j|\le m_j N^{-\gamma}`$ for fixed $`\beta,\gamma\gt0`$. Each answer has a common polynomial bound. Use binary AND and OR, charge every unary NOT including input negations, and allow free wires, constants and fan-out. Ordinary native polynomial size is the standing hypothesis of the proposed construction. The following adverse law needs no ordinary upper bound or external circuit hardness hypothesis.

## One distribution before all answers and price sets

For a sufficiently small absolute constant $`0\lt\alpha\lt1/16`$, let

```math
B=\lfloor4\alpha M\rfloor,\qquad a=\lfloor B/2\rfloor .
\qquad (1)
```

Take $V$ and $M$ sufficiently large. Choose disjoint sets $`A,R\subseteq F`$ of size $B$ each uniformly among ordered pairs. Use $A$ as data and $R$ as spare positions. All other positions are fixed as a function of $`A,R,V,w`$, giving a graph $`Y(X,S)`$ with ones $`X\subseteq A`$ and $`S\subseteq R`$ there. Arrange for **all** $`X,S`$ that

```math
|Y(X,S)|=w-a+|X|+|S|,\qquad
\mathrm{HC}(Y(X,S))=[|X|\ge a].
\qquad (2)
```

For the low law take $X$ uniformly among the $a$-subsets of $A$ and $`S=\varnothing`$. This law is fixed before $H$, before any adaptive read rule and before the subset $E$ of the forest to be priced. Every draw is true of weight $w$.

### Why the physical layout fits

Use the [forest placement](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#lay-out-the-data-and-reserve) with one threshold on the data. A fixed Boolean verifier counts the high data bits by summing pairs of binary counts in a balanced tree, then compares to $a$. At height $i$ it adds at most $`2B/2^i`$ pairs of $i$-bit words using $`O(i)`$ binary gates each. The sum is linear in $B$, as in [the larger-gap comparison](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/larger.md#the-common-reference). There is no use here of that comparison's matching premise.

Make each used star center a singleton part. Put each actual leaf in the value-one record of its own bit part, with a fresh vertex for zero. For isolated edges fix either orientation. Only the link from the center to that leaf depends on the bit. Include the spares in these parts even though the verifier ignores them. All other center links to other parts are high. Use gate parts with the at most four consistent records per gate and require output one. Between different parts impose agreement on every shared wire. A transversal exists exactly when some subword of the supplied high bits passes the verifier, equivalent to (2) by increasingness.

The number of these vertices, including centers, is at most $`C B`$ for a fixed $C$. Choose $`4C\alpha\le 1/64`$, using $`M\le V-1`$. Complete to $K$ parts by joined singletons. The unused vertices are independent and may each meet a fixed representative in each of $`K-2`$ parts, missing two new singleton parts. They can never be in a $K$-clique. The [shift bounds at 74f22e67f, (4)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously) bound the initial ones even with all $`2B`$ inputs high by $`N/3`$ and the available total even with all inputs low from below by $`2N/3`$. Fix enough optional links to give $`w-a`$ ones outside $`A\cup R`$. These links are distinct from the spare **positions** in $R$. The same graph layout works for every member of the list.

## Deleting one required positive

Fix any $`E\subseteq F`$ of size $m$. Call the partition good for this $E$ when

```math
k=|A\cap E|\ge\alpha m,\qquad r=|R\cap E|\ge\alpha m.
\qquad (3)
```

For each fixed $E$ the probability of failure is at most $`2\exp(-2\alpha^2 m)`$. For each intersection its size has the law of the sum of $m$ indicators drawn without replacement from $M$ positions, with mean per draw $`B/M\ge 2\alpha`$. Apply the [sampling bound of Hoeffding, Theorems 1 and 4](https://doi.org/10.1080/01621459.1963.10500830) separately. The two counts need not be independent.

Assume (3) and $`g+1\le\alpha m/4`$, which holds eventually for every polynomially large $m$. For any proof at the drawn low graph $Y$, write $`b=|T\cap E|`$. Then

```math
 b\le\alpha m/16\quad\Longrightarrow\quad X\cap E\subseteq P .
\qquad (4)
```

In fact this forces all of $X$. Take any $`D\subseteq(R\cap E)\setminus T`$ of size $`g+1`$, which exists by (3). The proof survives at $`Y(X,D)`$ by agreement on its leaves. For each $`e\in X`$,

```math
 H(Y(X,D),\overline{Y(X,D)})=1,\qquad
 H(Y(X\setminus\{e\},D),\overline{Y(X\setminus\{e\},D)})=0 .
\qquad (5)
```

The second word is false and has weight **exactly** $`w-1+(g+1)=q`$. If $e$ were missing from $P$ that same proof would survive the deletion as well. The first word has weight $`q+1`$ and its acceptance is deduced, never promised. All $`g+1`$ added edges are needed for this comparison.

This gives [a test of read histories](history.md) using (4) and a separate test using (5) when the actual proof can omit read answers.
