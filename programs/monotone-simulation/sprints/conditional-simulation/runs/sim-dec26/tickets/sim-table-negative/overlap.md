# Positive reads, actual proofs and enabled proofs

In [the earlier guard test](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/proofs.md) a proof was *enabled* by a graph $Y$ if its positive labels $S$ were present, even if some negative labels $T$ were also present as edges. A consistent proof requires $`S\cap T=\varnothing`$. An actual proof on genuine signs has the additional property $`Y\cap T=\varnothing`$. The difference matters here because a placement can hide the address of an absent input even from the positive reads of the source. A present position is exposed.

## A bounded number of overlaps is enough

[The growing saving in (5)](placement.md#one-degree-for-a-growing-band) remains valid if, on every low true $Y$, the proof only has to be enabled and consistent, with $`|T|\le t\le N^{1-\delta}`$ and

```math
|T\cap Y|\le l \qquad (13)
```

for a fixed $l$. Keep the full upper rejection requirement there. In fact only rejection at the high endpoint for the block is needed for each application. Take the full template of (3). For each placement pay the copies for **every** subset $W$ of at most $l$ edges among the fixed ones and the $r$ chosen live edges. Override both rails of $W$ to the genuine zero setting, including every positive port reading them. Leave the unmodified live rails equal to $`(x_i,0)`$. Use a random reserve of $`r+l`$ optional zero edges as in (1). No other data mask is needed for this power range.

For a false old input of weight at most $`a+g`$, the positive word before the reserve is a subgraph of the unmodified no graph. Its weight lies between $`w-a-l`$ and $`w+g`$. Raise reserve bits to weight $`w+g`$. This graph is still a subgraph of a template no instance with those reserve bits high. Negatives are again bounded by the genuine complement. This proves rejection of every copy. In particular no distinction between the occurrences of a positive label inside different components is allowed.

Condition on the revealed positions of a low yes and select the promised proof there. Its requests hit any hidden absent live position with probability at most $`t/B`$ by (2), and hit the reserve with probability at most $`(r+l)t/F`$. The sum tends to zero at the enlargement used for (5). In a draw missing both, use $`W=Y\cap T`$. Consistency keeps every positive leaf and all requested negatives are supplied. Use the same $`4(r+1)`$ draws and union bound as in (1) for large lengths. The extra size factor of at most $`\sum_{j=0}^l\binom Nj`$ in the answer term of (5) has fixed degree. This proof charges real changes in fixed ones as well as deleted inputs. The [local count on an arbitrary eligible set](eligible.md) alone does not bound losses in fixed ones.

A negative marker on a positive port left high is unsafe even at one bit. Add the identically false branch $`x_e\land\neg x_e`$ by OR to any correct signed answer. Granting its negative while retaining the original positive at the other occurrence accepts any no input containing $e$. Such graphs occur throughout the central third for large orders, for example by thinning a complete tripartite graph around $e$ (and using four parts if rounding requires). At a placement with both signs zero, or with the actual zero pair, this branch always fails.

## Two controls on the stronger assumption

**One overlap can be necessary for the short proof.** Under the ordinary size premise let $A$ be a positive answer correct on two consecutive central weights, available by [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). Fix a clique and OR its conjunction into $A$. Take a low yes $Y_0$ containing the clique and some further edge. Write $`L(x)=\bigwedge_i(x_i\lor\neg x_i)`$. Multiply the answer by

```math
\left(\bigvee_{i\in Y_0}\neg x_i\right)
\lor\left(\bigvee_{i\notin Y_0} x_i\right)\lor L(x).
```

At $`Y_0`$ every actual proof needs all $`N-w`$ absent negatives through $L$. An enabled consistent proof can use the clique and the negative of one extra present edge. Every other low yes has a genuine short proof, using a disagreement with $`Y_0`$ and a positive proof of $A$. Thus (13) covers a supplied circuit missed by the actual-proof bound.

**Short enabled proofs can require many different overrides.** Take $`j=\lfloor(\log_2 N)^2\rfloor`$ and $4j$ distinct positions outside the fixed clique, grouped as $`(p_i,q_i,c_i,d_i)`$. Choose a base $U$ of $`w-j`$ edges including the fixed clique and all $`p_i,q_i`$, but no markers $`c_i,d_i`$. Both $`w-\binom K2`$ and $`N-w`$ have linear slack. Write $M$ for the set of all markers. Use the positive escape

```math
B_0(x)=\bigvee_{e\notin U\cup M}x_e\ \lor\ \bigvee_{i=1}^j(x_{c_i}\land x_{d_i}).
```

Consider this actual signed answer, unchanged on genuine signs because of $L$.

```math
A(x)\land\left(L(x)\lor B_0(x)\lor
\bigwedge_{i=1}^j
  \big((x_{c_i}\land x_{p_i}\land\neg x_{q_i})\lor
       (x_{d_i}\land x_{q_i}\land\neg x_{p_i})\big)
\right). \qquad (14)
```

Every low yes has a consistent enabled proof of cost at most $j$. If $`B_0`$ holds, take positive proofs there and in $A$. Otherwise the weight forces **all** of $U$ and exactly one of $`c_i,d_i`$ in each pair. Take the clique conjunction and follow these markers. This proof uses $j$ negatives, all on present edges, disjoint from its own positive leaves.

On the $`2^j`$ latter inputs every enabled proof with at most $j$ negatives must take the indicated marker branch. The positive escape is false and $L$ requires at least $`N-w`$ distinct negative labels to be enabled. Any override mask supplying such a short proof while keeping its positive leaves must zero exactly one of $`p_i,q_i`$ in each pair, the opposite one to the chosen positive. Different marker strings therefore need different masks. This costs at least $`2^j`$ preassigned masks under this rule.

Equation (14) meets the short enabled coverage requirement on **every** low yes. The obstruction concerns overriding present positions to realize such proofs in the given coordinates. The whole signed circuit is equivalent to $A$ on genuine signs, so redesign can eliminate the entire cost. Neither example is a lower bound on positive functions.
