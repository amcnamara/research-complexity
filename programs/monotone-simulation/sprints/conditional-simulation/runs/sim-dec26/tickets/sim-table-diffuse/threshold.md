# The price of replacing a law by one set

**One signed circuit throughout.** At order $V$ write $`N=\binom V2`$. Native HALF-CLIQUE asks whether the labelled edge set contains a clique on $`K=\lceil V/2\rceil`$ vertices. Use the [two rails of the earlier test](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/slots.md#the-signed-promise). A positive binary AND/OR DAG $H$ sees $`(Y,\bar Y)`$ on a genuine input. Count gates, including unary input NOTs, with free constants, wires and fan-out. A paid list can be OR-ed, paying those gates too. Fix $`N/3\le w\le2N/3`$. For each true graph $Y$ of weight $w$, let $`\mathcal T_Y`$ contain the sets of **distinct** negative labels in individual accepting proofs. Equivalently for minimization, allow all $`T\subseteq\bar Y`$ with $`H(Y,T)=1`$. Tracing a true child at OR and both at AND recovers a proof using a subset. Require every such $Y$ to have a proof.

Fix also the required upper rejection test, for example every genuine false graph at weight $`w+g`$ or throughout $`[w,w+D-1]`$. Nothing in the conversion below changes that test, the circuit, or even the selected proofs. All laws are on the $N$ physical edge positions. Define

```math
R_H(\mu)=\max_Y\min_{T\in\mathcal T_Y}\mu(T),\quad
D_m(H)=\min_{\max_i\mu_i\le 1/m}R_H(\mu),\quad
U_k(H)=\min_{E:\,|E|\ge k}R_H({\rm Unif}(E)).
\qquad (1)
```

The subscript $Y$ ranges over the low true graphs. The sets and the probability vector are each chosen once, before $Y$. Compactness gives the minimum. For integers $`1\le k\le m\le N`$ we always have $`D_m\le U_m`$. A bound for the same circuit applies after an arbitrary **common** redesign by minimizing over the same admissible circuits on both sides.

## A finite tradeoff

Suppose $`D_m(H)\le\varepsilon`$. Sort a witnessing law as $`p_1\ge\cdots\ge p_N`$ with ties broken once. Write $`L_k=\sum_{i=k+1}^N 1/i`$. For $`0\lt d\le1`$,

```math
\varepsilon(d+L_k)\le d\left(1-(1-d)k/m\right)
\quad\Longrightarrow\quad U_k(H)\le d.
\qquad (2)
```

In fact one prefix $`[M]`$, $`M\ge k`$, catches at most $`dM`$ labels of **each** set of mass at most $`\varepsilon`$. Suppose no such prefix exists. At $k$ a cheap subset of the prefix has more than $`dk`$ members. Its complement there has mass strictly less than $`(1-d)k/m`$. At every $`i\gt k`$ a cheap subset of that prefix has more than $`di`$ members, each of mass at least $`p_i`$. Hence $`dp_i\le\varepsilon/i`$. Adding the head and tail gives $`1\lt\varepsilon+(1-d)k/m+\varepsilon L_k/d`$, contradicting (2). [Lean verification](Prefix.lean) uses zero-based indices, $`c=1/m`$ and $`l=N-k`$.

There is also an **exact** finite test for forcing a set by the mass condition alone, for a given law. Put $`q_i=\lfloor di\rfloor+1`$, $`0\le d\lt1`$. Such a set exists precisely when

```math
\sum_{j=i-q_i+1}^i p_j\gt\varepsilon\quad
\text{for some }i\in[k,N]. \qquad (3)
```

The sum prices the cheapest violation in the prefix. Any other set of size $i$ has a violation of no greater price by comparing the sorted ranks. If the test fails, use the abstract family with one forced request per cheap subset. A particular circuit need not realize that family. At $`\varepsilon=0`$ take the whole positive support, which has size at least $m$.

| Minimum set size | Sufficient density, truncated at one |
|---|---|
| $`k\le m/2`$ | $`2\varepsilon(1+L_k)`$ |
| $`k=m`$ | $`(\varepsilon+\sqrt{\varepsilon^2+4\varepsilon L_m})/2`$ |
| $`k=m=N`$ | $`\varepsilon`$ |

Thus one can **keep** the minimum size $m$ in the power test of [the earlier criterion](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/eligible.md#applying-the-packing). If $`m\ge N^\beta`$ and $`\varepsilon\le N^{-\gamma}`$, a common set of size $`M\ge m`$ works with density at most $`M^{-\delta}`$ for any fixed $`0\lt\delta\lt\min(1,\gamma/2)`$ eventually. Conversely the uniform law works with the original cap and mass at most $`N^{-\beta\delta}`$. This identifies the existence conditions allowing changes of positive exponents, even with a fixed price and fixed upper test. Integer rounding of a real cap can use $`m=\lfloor N^\beta\rfloor`$ and a smaller fixed exponent.

If only $`k=\lfloor m/2\rfloor\ge1`$ is required, one can often keep a sharper exponent in the size of the **chosen** set. For $`0\lt\delta\le1`$ some $`M\ge k`$ has density at most

```math
\frac{2\varepsilon N^\delta}{\delta} M^{-\delta}. \qquad (4)
```

Otherwise, writing $A$ for the coefficient, $`p_i\le\varepsilon i^{\delta-1}/A`$ at every $`i\ge k`$. This tail has mass at most $`\varepsilon N^\delta/(A\delta)=1/2`$ by integration, and the first $`k-1`$ atoms have mass strictly below half. The zero-cost case was handled above. In particular the logarithm from one fixed density need not appear in a bound scaled to $M$.
