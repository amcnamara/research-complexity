# An optional test for a prescribed finite distribution

The [nine equal choices](support.md#nine-equal-draws) address the original question, which allows redesigning the entire law. Here fix instead positive masses $`w_1,\ldots,w_t`$ summing to one, with one positive vector per atom. The vectors may be designed freely and may repeat. A finite test separates the construction case from a reduction for **these exact weights**. This comparison also describes a limit of trying to prove a lower bound from the choice of a particular mixture.

Use the 36 [signed requests and conflict condition](construction.md#when-does-a-pair-need-protection) on four vertices. Ask for $t$ partial assignments avoiding conflicts within each assignment, one per atom, so that each request is retained on atoms of total mass at least $p$. The answer depends on the weights and the desired success only.

* If yes, [formula (2)](construction.md#implementing-the-table-with-ordinary-positive-gates) gives joint maximum at most $`20h+88`$ on **every** supplied source. At a fixed pivot and pair the empty labels need no assignment, and at most one nonempty request needs coverage.
* If no, the following lifted source on $`n+16`$ bits with at most $`2B+41`$ binary gates and one NOT converts **any** successful $t$-entry law with those weights into an exact positive separator for the original data pivots. Let $P$ be the minimum size of such a separator. If the entries cost $`u_a`$ each, then

```math
P\le 18\sum_{a=1}^t u_a+O\big(t^2\log^3(2t)\big).
\qquad (16)
```

This is a maximum-cost comparison at polynomial $t$. The sum of sizes is bounded by $`tV`$ for maximum $V$, or $`U/\min_a w_a`$ for mean $U$. Tiny masses matter for the latter. In the other direction, broadcast any exact data separator on all outputs for every atom of the lift.

## Optimal retention within this test

No distribution of these assignments, even with freely chosen masses, retains every request more often than $`8/9`$. To see this, keep the twelve positive singleton and six negative double requests. In a fixed assignment set $`b_{ki}=0`$ when the negative double on $`\{i,k\}`$ was assigned to $i$, and set it to one otherwise. Then $r$ in [the score (8)](converse.md#a-score-with-a-sharp-error-budget) counts omitted negative doubles exactly. Any retained positive singleton with edge $`\{i,j\}`$ and label $`\{k\}`$ requires $`b_{ki}\lor b_{kj}`$, since the corresponding negative doubles would otherwise forbid both endpoints. Thus by (9) the total retained among the eighteen is at most

```math
s+6-r\le16 .
```

Averaging proves the retention bound. At equality every one of these requests must have omission mass exactly $`1/9`$, and each positive-mass assignment must omit exactly two of them. Exchanging signs gives the same conclusion on the other eighteen. The nine equal choices attain both counts.

This limits a sufficient criterion only. An omitted request need not cause an error for a particular guard. The unrestricted implication above $`8/9`$ requires the separate test on actual signals in [the converse](converse.md).

## Proof of the second implication

Use [the marker construction, (8)–(10)](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/criterion.md#if-the-graph-fails) on the complete four-vertex graph. Write $v$ for the four fresh vertex bits. For each of the six pairs $e$ take two more marker bits $`a_e,b_e`$ and form

```math
K=\bigvee_{e=\{i,j\}}(a_e\land v_i\land v_j),\qquad
L=K\lor\bigwedge_{e=\{i,j\}}(b_e\lor v_i\lor v_j).
```

Use these signals in place of the tag thresholds in [formula (6)](converse.md#same-success-parameter-in-both-directions). They take 35 gates with shared $K$, and all 16 fresh inputs are ordinary coordinates. Only the six pairs among the vertex bits are tested. The total identity and count follow as there. An original data pivot and $`K=0,L=1`$ give a new pivot with the original guard value.

For a positive request $`(e,X)`$, use site $`\lambda`$ with vertex set $X$, just $`a_e`$ and all $`b_s`$ with $`s\cap X=\varnothing`$. For a negative request $`(d,C)`$, use site $`\mu`$ with vertex set $`R\setminus C`$, all $`a_s`$ with $`s\cap C\ne\varnothing`$ and every second marker except $`b_d`$. At either site $`K=0,L=1`$. Inserting both endpoints of $e$ at the first site activates $K$. Deleting both endpoints of $d$ at the second site kills $L$. For two requests that could conflict we have $`\lambda\subseteq\mu`$. The labels are disjoint, $e$ meets $C$ and $d$ meets $X$.

For each of the eighteen positive requests, test whether the endpoint OR at its site is one on mass at least $p$. Conjoin those eighteen tests. This is a positive circuit on the original data. Four facts verify it.

1. On a low data pivot each mass is at least $p$, since otherwise the two endpoints would both be inserted too often.
2. At a high data pivot each negative request has some zero endpoint at its site on mass at least $p$ by the deletion test.
3. If the conjunction accepted a high data pivot, retain on each atom the positive requests with a one endpoint and the negative requests with a zero endpoint. Assign to such endpoints, breaking ties arbitrarily. Within each atom a conflict is impossible, since the same positive signal cannot be one at $`\lambda`$ and zero at $`\mu`$.
4. The resulting assignments achieve the required masses, contradicting the assumed failure of the finite test.

Charge eighteen copies of each joint vector with pinned tags, one OR per copy, eighteen [positive weighted cuts](support.md#arbitrarily-small-excess-on-few-atoms) and seventeen ANDs. This proves (16). The choices of vectors, the correlations of their errors and the exact real masses may all be arbitrary subject to the displayed hypotheses.

For any common law whose atoms have exactly these weights the test has the same answer, regardless of the wiring. When the weights themselves can vary, the universal bound of the main construction applies at $`8/9`$. For larger success, [the four-tag reduction](converse.md) already works without fixing any weights or support.
