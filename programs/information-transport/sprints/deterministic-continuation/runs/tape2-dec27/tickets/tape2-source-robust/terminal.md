# Concentrating the errors at the marker

Use the same [costed observations](rows.md#scales-and-errors) and the [lower bound (2)](distance.md). Two controls quantify what the result says about the **actual** schedule.

## The same exceptional probability in the exponent

Let $`E_*`$ be the event over the original seed that some nearby genuine NO and permitted partitions give **strictly fewer** than $`Q/(5280sP)`$ errors on every one of the $132$ readers. The lower bound gives an upper bound on its probability. Conversely the [exceptional pattern of the horizon readers](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/exceptions.md) gives zero errors even for comparison at every individual work edge and with exact departure cells. In particular

```math
\Pr(E_*)=2^{-\Theta_\mu(q^2/\log q)} . \qquad (5)
```

For clarity, set $r=512p$ and use the $`r^2`$ block and traversal pairs $`0\le u,t\lt r`$ at left digit string zero. Require the shifts to vanish along these paths and all $32$ maps to vanish on the specified edges. Each list is within the independence bound. With $`O(q)`$ total shift bits per path, plus $32q$ map bits, the cost in the exponent is $`\Theta(qr^2)`$. All assignments then agree on the copy index of each of those rows. The same left and right checks on differences in these rows impose at most $6rpH$ binary conditions per group and copy. The pinned argument varies between $32Z$ and $33Z$ positions across disjoint such blocks outside group zero, with dimension at least $30Z$. The entire YES count is smaller. This is the lower estimate in (5), using the unchanged checks and the original marginal.

## A nearby NO with no departure disagreement

For **every** planted reference there is a nearby NO giving no mismatched suffix advance on any reader, and with

```math
\max_i m_i=O_\mu(gQ/s) \qquad (6)
```

for a permissible choice of partitions. Thus the two bounds agree in the exponential rate. Their ratio is at most order $gP$. The lower estimate in (2) is uniform over partitions. This upper example uses particular partitions.

Take the last group and allow arbitrary bits in any $`u=\lceil16Z/H\rceil`$ of its entire rows. The group has room since its length $T=MQU$ with $U=D/A$ and $A$ fixed grows faster than $Z$. The allowed distance is at most $`uH\le16Z+H\lt33Z`$. Even after removing the entire YES catalogue at least $`2^{16Z}-2^{8Z}`$ genuine NOs remain. The description is unchanged since there are earlier groups.

The last group is odd. Readers checking it use raw row advances and the fixed padded traversals. They report **both** kinds of moments from this group at the marker. Its data never choose offsets in a later group. Readers checking even groups can consume the modified letters in windows belonging to the penultimate group's reports, or as copies, but every offset there is fixed by the unchanged previous data. Hence all advance cells coincide. The initial report, all checks of earlier groups and all checks at untouched terminal sites remain equal. This uses [the prescribed transfer of each piece](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/schedule.md#traversing-and-reporting) and the absence of later signal states in the exact continuation.

On any one reader at most $u$ terminal sites are affected since each row is assigned to just one site on that reader. Use intervals of $D$ work cells for every partition, allowed for all $`w_i\ge1`$. Each affected zone and its reporting trips are contained in $`O((g+1)D)`$ cells, so intersect only $`O(g+1)`$ tile boundaries. Entry, exit and other repositioning outside the reporting trips use neutral states. Count each affected boundary once even if many bits differ there. This proves (6), since $`Z=\Theta(Q^2)`$ and $`u=O(Q/s)`$.

Consequently no positive universal departure-only distance follows, even on the good seeds. Also a metric allowing the deletion of a whole terminal group at unit cost would lose this guarantee. Under the stated metric the group has many separate sites with separate gaps. A lower bound from repeated trips through a single gap would miscount the errors.

## Resource and quantifier check

Everything above uses [the full schedule from blank](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/schedule.md). In particular earlier predictions and holds are charged. At the target length preparation costs $`O_\mu((Q^{16}+BQ^{9/16})\mathrm{poly}(n))`$. Traversals and nonterminal windows cost respectively $`O_\mu(BQ(g+1)/s)`$ and $`O_\mu(BQ(g+1)ps/q)`$. The one terminal row report costs $`O_\mu(Q^{16.72}\mathrm{poly}(n))`$. With $`a=\lfloor Q/q^{12}\rfloor`$ the all-site bit reports cost $`O_\mu(B((a+1)n^6+(g+1)qa+g+1))`$. The initial gap and the walk back take $`O_\mu((1+\lambda)(g+1)D+B(g+1))`$. This report is still executed even though the lower proof does not count its boundaries. Earlier guesses fit by geometric summation.

As $`Q^{16}\mathrm{poly}(n)=o(B)`$ and $`q=\Theta_\mu(n)`$, the per-reader cost through all reports is still $`O_\mu(BQ/(n^{1/4}(\log n)^{1/8}))`$ steps on every target word. Each of the displacement and work-symbol change counts is at most that cost, and the span through reporting remains $`O_\mu((g+1)B)`$. The retained words are used for one exact full-domain decision, with time through halt bounded separately by $`2^{O_\mu(Z)}\mathrm{poly}_\mu(N)`$ on target lengths. No reader computes the discrepancy, the changed support or the circuit used in the gate bound.

For any law on genuine pairs preserving the original planted marginal, even allowing partitions to depend on the pair, the probability that **all** readers have fewer than the threshold in (2) is at most the upper bound of (5). Thus at least one reader exceeds or meets the threshold with probability at least $`(1-\Pr(E_*))/132`$. This last reader may depend on the law and length. No conclusion about the time required for a correct verdict on either word follows.
