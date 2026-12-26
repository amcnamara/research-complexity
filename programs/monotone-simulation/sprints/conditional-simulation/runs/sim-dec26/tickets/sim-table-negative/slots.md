# One short negative proof at the lower weight

**TABLE · sufficient condition.** The cost can depend on the actual distinct negative leaves of just **one** accepting proof per low yes graph. The key is to hide where an absent input could have appeared. Its location is chosen in the wiring, but is invisible in the graph presented to the signed source. A proof chosen from that graph can target any known data region, even one identified from the positive bits.

## The signed promise

For every sufficiently large order $V$ write $`N=\binom V2`$, $`K=\lceil V/2\rceil`$. Native HALF-CLIQUE (HC) asks for a $K$-clique on labelled vertices. Fix a central weight $`N/3\le w\le 2N/3`$ and an integer gap $`g\ge0`$ with $`w+g\le N`$. A signed circuit is a positive binary AND/OR DAG $`H(Y,T)`$ on the two input rails. The genuine rails of graph $Y$ are $Y$ and its edge complement $`\bar Y`$. Charge the DAG and any input negations once, with free constants, wires and fan-out. A paid list may be combined by OR, including its gate cost in $s$.

* **Lower yes.** Each true graph $Y$ of weight $w$ has some $`T(Y)\subseteq\bar Y`$ of size at most $t$ with $`H(Y,T(Y))=1`$.
* **Upper no.** For every false graph $Z$ of weight $`w+g`$, $`H(Z,\bar Z)=0`$.

Pick one source and one proof for each low yes graph before considering its different presentations. At OR follow one true child, at AND both. A repeated negative label counts once. Taking the negative leaves for $T$ proves the first condition from a proof bound. Conversely, a proof with only those leaves exists by tracing the gates on $`(Y,T)`$. The positive leaves may include **every** edge in $Y$, with arbitrary multiplicity or shared subgraphs. The two bullet points make no demand on any other proof. In particular, inconsistent proofs need no filtering.

A frozen answer at a weight jump as in [TABLE](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/implicit.md) qualifies for every $`0\le g\lt D`$ on its $D$-weight interval if it meets the lower proof condition. Count the proof in the **answer after freezing**. This is an extra hypothesis about that answer. Under eventual ordinary size $`N^A`$, one can also [attach a supplied interval answer to a weight-only prefix](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/controls.md) with a polynomial increase. A mere pair of promises need not give a valid signed interval answer by this attachment.

## A finite transfer bound

Let $f$ be an increasing bit on $r$ old inputs. Fix $`0\le a\le a+g\le r`$. Given a graph template of the kind below, a positive circuit accepts every true input at weight $a$ and rejects **every** false input of weight at most $`a+g`$. Thus it is correct on the whole interval if every true input there contains a true input of weight $a$.

The template has $r$ disjoint sets $`U_i`$ of $B$ possible data edges each, a disjoint pool $P$ of $F$ spare edges and fixed values elsewhere. The fixed ones number $`w-a`$. For every placement $`u_i\in U_i`$ and old word $x$, set just the edges $`u_i`$ for $`i\in x`$ high in the data sets. HC on the resulting graph must equal $`f(x)`$, independently of the spare values. We will construct such templates at polynomially related lengths.

Suppose $`F\ge r`$ and $`4rt\le F`$. Then a bound for the positive size is

```math
4(r+1)(s+1)\sum_{j=0}^{h}\binom rj,\qquad
h=\min\{r,\lfloor 2t/B\rfloor\}. \qquad (1)
```

### One wired copy

Choose a placement $u$, a reserve $`R\subseteq P`$ of $r$ spare edges and a set $`J\subseteq[r]`$ of at most $h$ indices. For this copy of $H$ use these **pairs of rails at every occurrence**, including reads in arbitrary positive components.

| Physical edge | Positive | Negative |
|---|---|---|
| $`u_i`$ with $`i\notin J`$ | $`x_i`$ | zero |
| Any other data edge, including $`u_i`$ for $`i\in J`$ | zero | one |
| Reserve $R$ | zero | zero |
| All other edges | fixed value, zero on remaining spares | its complement |

For a false $x$ with $`|x|\le a+g`$, the positive graph has weight $`w-a+|x\setminus J|`$ and is false by monotonicity of $f$. Raise exactly $`a+g-|x\setminus J|`$ reserve edges. This is possible even if the mask deleted present bits. The resulting graph $Z$ is still false and has weight $`w+g`$. Both lists of rails in the table are bounded coordinatewise by $`(Z,\bar Z)`$. Thus **each copy** rejects by upper soundness. This argument is simultaneous over all choices and all no inputs, regardless of which copies will supply completeness. The reserve completion serves only as a proof of rejection.

### Find one common list of copies

Draw all $`u_i`$ independently uniformly in their own sets. Draw $R$ independently uniformly without replacement. Pay every mask $J$ in (1) for this draw.

Fix a true $x$ of weight $a$. Reveal just $`(u_i:i\in x)`$. This determines the whole low graph $Y$ with all spares off and no mask. In particular it determines the chosen $`T=T(Y)`$. For $`i\notin x`$, the position $`u_i`$ is still uniform because the **entire** set $`U_i`$ is zero in $Y$. For $`i\in x`$, $`u_i\notin T`$. Write $`C=\{i:u_i\in T\}`$. Conditional on this revelation,

```math
\mathbb E|C|=\sum_{i\notin x}\frac{|T\cap U_i|}{B}\le t/B,\qquad
\Pr[R\cap T\ne\varnothing]\le r|P\cap T|/F\le 1/4. \qquad (2)
```

The probability of $`|C|\gt h`$ is at most $`1/2`$ by Markov, including the case $`t=0`$ directly. With probability at least $`1/4`$ the paid copy $`J=C`$ works. Indeed $`J\cap x=\varnothing`$, so the positive graph is exactly $Y$. Every requested negative is supplied. A requested data edge is either off the chosen positions or has its index in $J$, and no request is in the reserve. This copy accepts.

With $`4(r+1)`$ independent draws the probability of missing any low yes is at most $`2^r(3/4)^{4(r+1)}\lt1`$. Fix a successful list before evaluation. Wire every copy and one binary OR tree. This proves (1). No sampler, proof chooser, variable address, rejection test or oracle is used at evaluation time. There is no charge per proof and no assumption about how many proofs exist.

### What can be weakened

The circuit proof only needs the lower promise on the template images with spares low. In (2) one may replace $t$ separately by bounds on **requests inside absent data sets** and **inside the spare pool**. For example all other negatives on a proof may be unrestricted. An average bound over the revealed placements for **each** low yes also works by total expectation. More generally, if the joint event that some low proof meets the two bounds has probability at least $`\rho`$ over the revealed positions, take $`\lceil4(r+1)/\rho\rceil`$ draws. Fix such a proof as a function of the revealed word whenever possible. Neither a high average over low yes words nor the selection of a different circuit on a no input gives this guarantee.

When $`h=0`$ and rejection is available at **all** weights $`w,\ldots,w+g`$, omit the reserve altogether for correctness on the interval. The unmasked positive graph already has a promised weight. Then the spare-request bound disappears. With just the upper promise one cannot in general set every spare negative high and silently fill some spares for the soundness argument.
