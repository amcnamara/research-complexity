# CHECK · One star forest and one circuit for a band

**Confirmed.** The [forward implication in forest.md, (16)–(21)](https://github.com/amcnamara/research-complexity/blob/e0eab7b0245dc0f7007da7379069730883efddb1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md) and the union over a band hold at `e0eab7b0245dc0f7007da7379069730883efddb1`. I matched all 19 pinned SHA-256 digests using `git show`. This verdict covers the stated list assumption only. I exclude the final NOT selector, converses, weak policies, other models and subsequent extensions.

The key point is that the proof can be selected **after** seeing the entire low graph. I counted the wirings that realize that graph and retain that particular proof. Enough wirings survive even when the selected answer has comparatively few compatible live edges. No graph-dependent choice goes into the final circuit.

**Prior exposure.** As recorded before disclosure, I had reviewed other simulations in this session, including [native padding](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit), and knew signed-rail, threshold and restriction arguments. I may have seen hints. I had not deliberately verified this precise implication. My first challenge was a spanning star or a matching at maximal allowed density with overlapping sets, a changing winning index and adversarial negative requests. The scope above is separate from these earlier reviews.

## What is assumed and what is paid

At each sufficiently large order $V$ let $`N=\binom V2`$, $`K=\lceil V/2\rceil`$, $`g=\lceil\sqrt{\log_2 N}\rceil`$. The same integer $`w\in[N/3,2N/3]`$ applies to the list. There are $`L\le N^D`$ positive binary AND/OR DAGs on the edge and complement rails, each of size at most $`s\le N^C`$. Count gates once, including unary input inversions. Wires, constants and fan-out are free. At genuine rails every answer rejects every graph of weight $`w+g`$ having no $K$-clique.

One fixed vertex-disjoint union of stars contains all $`E_j`$, where $`m_j=|E_j|\ge N^\beta`$. For every graph of weight $w$ containing a $K$-clique, **some** answer has a true proof whose distinct negative labels $T$ satisfy $`|T\cap E_j|\le\varepsilon m_j`$, with $`\varepsilon=N^{-\gamma}`$. The exponents are fixed and $`\beta,\gamma\gt0`$. This is exactly the use of (16). At an OR the proof chooses a true child, and at an AND it uses both children. No individual answer needs to cover the low layer.

At large $V$, a $K$-clique uses asymptotically a quarter of the edges. Pad it to $w$. Hence $`L\ge1`$, and $`N^\beta\le V-1`$ forces $`\beta\le1/2`$ for any feasible family. For a sufficiently large target order $v$ take

```math
r=\binom v2,\qquad b=4/\min(\beta,\gamma)\ge8,\qquad
V=\lceil r^b\rceil,\qquad d=1+\lceil\sqrt{\log_2 r}\rceil .
```

All source bounds below refer to this $V$. The target is the native labelled graph on $v$ vertices with threshold $`\lceil v/2\rceil`$.

## Simultaneous placement

For (17) put $`p=1/\lceil\log_2 V\rceil^2`$. Independently assign each forest edge to at most one of $`C_0,\ldots,C_r`$, with probability $`p/(r+1)`$ per group. Leave it unused with the remaining probability. These groups are disjoint. The expected number $B$ used is at most $`p(V-1)`$. The chance of exceeding $`2pV`$ is below one half. For any pair $`(i,j)`$ the intersection count $`k_{ij}=|C_i\cap E_j|`$ has binomial mean $`p m_j/(r+1)`$. By the multiplicative Chernoff bound the probability that any count is below half its mean is at most

```math
(r+1)L\exp\left(-\frac{pN^\beta}{8(r+1)}\right)=o(1).
```

Indeed $`N=\Theta(r^{2b})`$ and both $`N^\beta`$ and $`N^\gamma`$ are at least a fixed multiple of $`r^8`$. Thus a common choice has $`B\le 2pV`$, $`k_{\min}=\Omega(r^7/\log^2 r)`$ and $`r^2\varepsilon/p=O(r^{-6}\log^2 r)`$. Overlaps between sets need no independence.

Write $`b_i=|C_i|`$ and $`h_i=\lfloor b_i/2\rfloor`$ for $`i\ge1`$. I checked the following placement for every filling of these groups and the reserve $`C_0`$.

* Use a membership bit per old vertex. Require the sum to be $`\lceil v/2\rceil`$ and each pair selected to have at least $`h_i+1`$ high edges in its group. Binary increments and comparisons have total size $`O(B\log V+v\log v+r)=o(V)`$. Their local truth tables specify the constant graph edges. They are independent of the input filling.
* Use one part per bit and one per gate, with respectively two possible values and at most four consistent rows. Include every reserve bit and demand output one. Within parts keep no edges. Between record parts connect exactly those rows agreeing on all shared wires. Each used center has its own singleton part, adjacent across parts except that the link to each corresponding value-one input record carries its physical data bit. Use the prescribed leaf itself for that record. All other records can be assigned fresh vertices. Even a single center shared across groups imposes precisely that list of tests. A matching needs at most $B$ centers. Unselected forest edges take whatever constants this layout prescribes.
* A transversal gives a consistent accepting assignment on a subword of the physical highs. Increasingness in the data makes the actual word acceptable. Conversely the actual word and a witness supply a transversal. The reserve never affects the label. This checks the adaptation of the [record construction](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) without assuming a small ordinary HC circuit.

Let the original layout have $P$ parts and $`P+e`$ vertices, both $`o(V)`$. Add $`K-P`$ fully joined singleton parts. Each of the $`V-K-e`$ remaining vertices can link to a representative in each of $`K-2`$ parts, omitting two new singletons. These spare vertices are mutually nonadjacent. Any clique touching them has size at most $`1+(K-2)`$. Every $K$-clique therefore uses all parts. For the number $c$ of fixed high edges before choosing the spare links, [the capacity calculation](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously) gives

```math
\begin{aligned}
c+B&\le\binom{K+e}{2}=(1/4+o(1))N,\\[0pt]
c+(V-K-e)(K-2)&\ge\binom{K-P}{2}+(V-K-e)(K-2)=(3/4+o(1))N .
\end{aligned}
```

This works for either parity. For any old weight $`a\in[0,r]`$, put $`H=\sum_{i=1}^r h_i`$. Since $`0\le H+a\le\sum_{i=1}^r b_i\le B`$, one can set exactly $`w-H-a`$ highs outside the groups at either central extreme and everywhere between. All answers use this same exterior for weight $a$.

## Soundness of every copy

Sample $j$ uniformly. Put $`Q_i=C_i\cap E_j`$ and $`k_i=|Q_i|`$ for this draw. In each data group pick a uniform $`u_i\in Q_i`$, wire it to $`(x_i,0)`$, and choose $`h_i`$ of the other $`b_i-1`$ positions uniformly high. In $`Q_0`$ hide a uniform subset of size $`m=a+g`$ with rails $`(0,0)`$. The entire reserve starts low. All other fixed positions have genuine rails. The choices across groups are independent. Eventually $`m\le 2r\le k_0`$ because $`g=O(\sqrt{\log r})`$.

The physical positive rails recover exactly $x$ under the thresholds. If $x$ is false with $`t=|x|\le a+g`$, turn on exactly $`a+g-t`$ of the hidden reserve edges. This preserves falsity and gives weight $`w-a+t+(a+g-t)=w+g`$. The genuine rails there dominate all supplied rails. In particular a switched reserve edge has gained a positive rail and was already missing its negative rail. Monotonicity in both sets of labels and the rejection promise force the copy to reject. This argument works simultaneously on every such false input. No rejection at weight $w$ or at intervening weights was used.

## Counting wirings for a changing winner

Fix a true $x$ of weight $a$. In a common reference graph $Y$ choose the $`h_i+x_i`$ high positions of each data group uniformly and independently. All reserve edges are low. This is always a true graph of weight $w$. Let $`S_i`$ be the locations matching $`x_i`$ and $`p_i=|S_i|/b_i\ge1/2`$. These sets have fixed cardinalities for this word. For each candidate $j$ set $`z_i=p_i k_i`$, using that candidate's $`Q_i`$.

The number of choices in group $i$ before seeing its resulting high set is $`k_i\binom{b_i-1}{h_i}`$. For a given high set each $`u_i\in S_i\cap Q_i`$ specifies exactly one preimage, since removing the marked position leaves all the fixed bits determined. Counting marks in either order without the eligibility condition gives

```math
b_i\binom{b_i-1}{h_i}=\binom{b_i}{h_i+x_i}|S_i|.
```

Thus the ratio to reference probability is $`|S_i\cap Q_i|/z_i`$, including zero. Conditional on a reachable graph and the chosen index the marks are uniform on the matching eligible locations. The independent group counts multiply. This verifies (18).

Call $Y$ good when (19) holds for all pairs, with $`\eta=1/(2r)`$, so $`|S_i\cap Q_i|\ge(1-\eta)z_i`$. Independent Bernoulli trials of mean $`p_i`$ conditioned on their total being $`|S_i|`$ give the reference matching set. That integer mean is a mode by the ratio of adjacent binomial probabilities, so conditioning costs at most $`b_i+1`$. Failure for the pair before conditioning requires a deficit of at least $`k_i/(4r)`$. Hoeffding's inequality and a union bound therefore give

```math
\Pr(Y\text{ fails})\le Lr(V+1)\exp(-k_{\min}/(8r^2))=o(1).
```

This bound is uniform in the fixed word. There is no union over exponentially many words in this step. On good graphs the joint ratio for **every** index is at least $`(1-\eta)^r\ge1/2`$.

Now choose an index and proof satisfying (16) as a function of the full $Y$. All its positives are supplied. A negative on a live one is impossible in a true proof. For $`T_i=T\cap Q_i`$ and $`t_i'=|T_i|`$, the $`T_i`$ are disjoint, with $`\sum_{i=0}^r t_i'\le\varepsilon m_j`$. Even if every zero outside $`E_j`$ is requested, none of those negatives is hidden. Given a good $Y$ and its selected index, a union bound on losing the proof gives (20),

```math
\sum_{i:x_i=0}\frac{4t_i'}{k_i}+\frac{m t_0'}{k_0}
\le\frac{2(r+1)(4+m)\varepsilon}{p}=o(1).
```

Indeed the matching counts are at least $`k_i/4`$ and each reserve location has inclusion probability $`m/k_0`$. Repeated uses of a negative rail have one loss event. Tracing the true children up the DAG retains acceptance whenever the proof is preserved.

### Independent count with the requests already removed

At each good $Y$ count only the wirings for its chosen $j$ preserving its chosen proof. Conditional on drawing $j$, their mass divided by the reference mass of $Y$ is exactly

```math
\frac{\binom{k_0-t_0'}{m}}{\binom{k_0}{m}}
\prod_{i=1}^r
\frac{|(S_i\cap Q_i)\setminus T|}{z_i}.
```

Each factor now counts admissible preimages directly. A reserve request excludes at most $`\binom{k_0-1}{m-1}`$ subsets. The reserve ratio is at least $`1-mt_0'/k_0`$. Each data factor is at least $`1-\eta-t_i'/z_i`$. The total amount subtracted from the individual lower bounds is at most

```math
\frac{mt_0'}{k_0}+\sum_{i=1}^r\left(\eta+\frac{t_i'}{z_i}\right)
\le \frac12+\frac{2(r+1)(m+2)\varepsilon}{p}
\le\frac34
```

eventually. Here $`z_i\ge k_i/2`$. The product is at least one minus that total, hence at least $`1/4`$, including when some actual factors exceed one. [Count.lean](Count.lean) checks the binomial mark identity, the losses from removing requests and the last product estimate under its stated budget.

For this fixed $x$, distinct graphs specify disjoint wiring events. Each graph contributes from its own chosen index with the additional factor $`1/L`$. Summing over good graphs of reference mass at least $`1/2`$ gives acceptance probability at least $`1/(8L)`$. There is no need for a fixed index to be a frequent winner under its own distribution.

## Simultaneous correctness and cost

Take $`M=8L(r+1)`$ independent copies for $a$. The chance of missing any true word at that weight is at most $`2^r\exp(-M/(8L))=2^r\exp(-r-1)\lt1`$. Fix a successful list. Each copy is positive in the old inputs, since every nonconstant supplied rail is an uncomplemented old bit. Substitution eliminates the input inversions. At most $s$ gates remain per copy. The OR costs $`M-1`$, giving (21) even if there are no true words at $a$.

For a band of length $`1\le\ell\le d`$ fix one such list for each weight $a$ in it. For every weight $t$ there and **every** such $a$ we have $`t\le a+\ell-1\le a+g`$, since $`V\ge r`$ and eventually $`N\ge r`$. Thus all copies reject every false graph there, while a true one is covered by the list at its own weight. This includes singleton bands, zero and the top endpoint. An empty band can use zero.

Flattening the OR over all copies gives a single binary positive circuit with at most

```math
\ell M s+(\ell M-1) \le 8dL(r+1)(s+1)
```

gates. The graph records, thresholds, marked locations and chosen copies specify wiring only. No runtime graph, proof, weight or index computation is used. For example, the bound is $`O(r^{2+2b(\max(D,0)+\max(C,0))})`$ as $`d=O(r)`$. Hence one polynomial degree works at all starts and all sufficiently large orders. This supplies no derivation of the required list from ordinary circuit size.

## Reproduction and limits

From the repository root with the built Mathlib checkout as the argument, run

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-forest
git show e0eab7b0245dc0f7007da7379069730883efddb1:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/plant.py | python3 -B -
python3 -B "$dir/stress.py"
sh "$dir/check-lean.sh" ../math
```

The [parent enumeration](https://github.com/amcnamara/research-complexity/blob/e0eab7b0245dc0f7007da7379069730883efddb1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/plant.py) covered 94,648 single-group draws, 44,046 density cases including 2,207 unreachable outcomes, 1,225 adaptive cases, 1,536 record cases and 1,704 reserve completions.

My [independent enumeration](stress.py) uses three blocks of sizes 4, 5 and 6, three overlapping sets and unequal reserve sizes. It minimizes the contribution over indices and a single adverse request per graph, allowing all negative labels outside the chosen set. The 7,000 reference graphs gave 56,100 counts. The worst request was in the data on 6,400 graphs and in the reserve on 600. All three indices occurred among minimizers for each old word. The smallest total contribution over the eight words was $`89/1200`$, above $`1/24`$. In the control with one possible live position per answer in the first block, each of ten reference words had some index with zero likelihood. This tests the need for simultaneous control in the argument. These toy counts make no HC success assumption.

For $`v=16,\ldots,19`$ and $`\beta=\gamma=1/32`$, the same script checks integer capacity bounds for a spanning star and a matching, using overlapping supports on the first and last three quarters of each forest. It uses conservative part counts for the record layout. It checks both central extremes, 260,852 reserve completions and 5,760 weight incidences in 2,312 bands. These are arithmetic checks of the placement and cost.

[The replay script](check-lean.sh) checks [the parent's three statements](https://github.com/amcnamara/research-complexity/blob/e0eab7b0245dc0f7007da7379069730883efddb1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/Plant.lean), the six declarations in [Count.lean](Count.lean) and four in [Band.lean](Band.lean). The latter cover preservation from a sufficient set of negatives, completion to the exact higher weight given reserve invariance, the band OR from its individual guarantees, and the gate inequality. The 13 axiom reports use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The translation from DAGs and proofs, record graph, identification of the counting spaces, tail bounds, asymptotics and existence of the fixed lists remain hand arguments.

## Comparison

The [earlier TABLE filter](https://github.com/amcnamara/research-complexity/blob/ea872a3eece106505d0f180890d2d4062d4e48a0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/proofs.md) distinguishes a negative label from repeated occurrences. Here a selected proof may use arbitrary negatives outside its own set. The graph and mark counts allow that local condition while paying for all copies.

[Jukna and Lingas, STACS 2019, Lemmas 2.2–2.3 and Theorem 1.6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=6) use random monotone subcircuits and a width bound on extensions of prime implicants for a total increasing function. See also the [2022 journal version](https://doi.org/10.1016/j.jcss.2022.05.003). [Jukna, Theorem 1](https://web.vu.lt/mif/s.jukna/ftp/hazards-prepr.pdf#page=6) uses absence of zero hazards for monotone closure by setting negated literals high. Neither hypothesis is provided by the two promised weights. Here the rejection argument uses one falsity-preserving completion per copy, and the acceptance argument counts graph-specific proofs surviving erasure.

I searched the program, historical and academic indices by star forest, accepting proofs, negative labels, partial assignments, negation width and hazard-free circuits. Semantic search reported stale vectors in some local collections. I checked references and citations for the conference and journal DOIs on negation width, the earlier 2018 record and both `arXiv:2012.10976` and `10.1137/20M1355240`. S2AG CS v2 is dated 2026-11-10 with citing years from 2020, arXiv 316 has changes through 2026-12-25 and the Crossref preprint matches run through July 2026. The conference record lacked references and the journal width record lacked incoming citations in that snapshot. Priority remains open.
