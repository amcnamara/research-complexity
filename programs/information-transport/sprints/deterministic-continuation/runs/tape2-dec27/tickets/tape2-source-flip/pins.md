# A literal flip with a sparse certificate of rejection

**SOURCE · [source obligation](../../../../../../OBLIGATIONS.md) · candidate obstruction.** A single fixed set of $`O(S\log S)`$ input positions suffices to certify **every** wrong last bit of a balanced family. The entire cylinder through each such word that fixes those positions is NO. On the very same prefixes, a linear bound on earlier moves forces $`\Omega(NS\log S)`$ further moves on the correct bit except on exponentially small seed mass. Hence the number of distinct mixtures allowed by exactness can differ exponentially between the two continuations. I give a bound on the cost of preserving the certificates in an exchange argument. The actual time to reject on an exact machine remains open.

## Statement and model

Use increasing binary address order, $`N=2^n`$, fixed rational $`0\lt\mu\lt1/8`$, $`S=\lfloor N^\mu\rfloor`$, $`L=\lfloor\log_2 S\rfloor`$ and $Z=SL$. All claims are for sufficiently large $n$. MCSP asks for at most $S$ gates, binary AND and OR, unary NOT, free inputs, unrestricted fan-out and free output selection. Use free constants. Charging one per constant gives the same yes set here by propagating constants on nonconstant outputs and using a single constant otherwise.

Use the [sprint machine](../../../../SPRINT.md) with fixed finite control and alphabet, a single local head on a blank two-way tape, and a separate pausable forward input with permanent endmarker. Only the scanned work cell can change and each head moves at most one position per step. No advice, length input, support signal, clock or reset. Require a single correct deterministic verdict on every word. Include pauses and all work through halt. Drain early verdicts with stationary work head in remembered states. The lower bound even permits a common free initial configuration depending on length and threshold.

The distribution below is a **replacement** for [the earlier last-bit law](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md). All choices including the sample, walks and completions are fixed before the machine. A uniform seed $U$ of $`B=\Theta(Z)`$ bits selects one of $`2^B`$ distinct prefixes $`p_U`$. For the same two columns 0 and 1 the truth table satisfies

```math
p_U b\in Y \quad\Longleftrightarrow\quad b=\beta_U ,
\qquad \Pr[\beta_U=0]=\Pr[\beta_U=1]=1/2 ,
```

where $Y$ is the full YES catalogue. The cut follows the advance off the penultimate letter and precedes inspection of $b$. Until then the histories, including the entire configuration at the cut, agree. Write $P$ for work moves through the cut, $I$ for the edges between the extreme work positions reached through it, and $`H_e^+`$ for subsequent crossings of $e$ through halt on the correct bit. For each fixed exact machine there are positive constants $c,\delta$ depending only on the machine and exponent such that, outside mass $`2^{-\delta Z}`$,

```math
\frac{P}{\sqrt Z}+\frac1Z\sum_{e\in I}\min\{Z,H_e^+\}\ \ge\ cN . \qquad (1)
```

For any fixed $`A\gt0`$ the event $`P\le AN`$ and fewer than $`cNZ/2`$ subsequent moves on this YES has at most that mass. With this cap, $`\Omega(N)`$ edges each require $`\Omega(Z)`$ later crossings. This is a joint exception bound, with no division by the probability of a cheap prefix. It remains exponential within either final-bit class. The bound charges moves and therefore time. It gives no corresponding edit count. The two continuations are never added.

In contrast, there is a common set $C$ of $`O(Z)`$ positions including the last, such that for **every** seed

```math
x^-_U=p_U(1-\beta_U),\qquad
v|_C=x^-_U|_C\quad\Longrightarrow\quad v\notin Y . \qquad (2)
```

Juxtaposition denotes concatenation. Here the alternative $v$ ranges over **all** binary words of length $N$. Thus at any partition into pieces, recording just the bits of $C$ local to each piece suffices for unrestricted independent replacements with matching records. These labels cost at most $`|C|`$ data bits **in total** for fixed pieces. The certificate is in the sense of decision trees. The complexity of determining whether given answers to those probes imply NO is a separate issue.

## The protected data

Use address fields $`e,r_1,r_2,D,w,x`$ with four individual bits, the low $`\log_2 q`$ bits $x$, and all other bits in $w$. Put

```math
q=2^{\lfloor(\log_2(Z/16))/2\rfloor},\qquad B=q^2,
\qquad d=\lceil4/\mu\rceil,\qquad K=\lfloor q/(4d)\rfloor.
```

Thus $`Z/64\lt B\le Z/16`$. First omit $D$ entirely. Identify $x$ with a field element in a fixed polynomial basis over the binary field of order $q$. Read $w$ in groups of $`\log_2 q`$ bits as coefficients of a polynomial $`P_w`$, with the first full group giving its constant coefficient and the last padded by zeros. Degrees are at most $d$ eventually. On $e=1$ the **target** is

```math
T_U(w,x)=U_{x,P_w(x)} ,
```

using $B$ independent fair bits. On $e=0$ start with $`r_1`$. This entire starting table costs less than $S$. Horner evaluation costs $`O_\mu(n^2)`$ gates by binary polynomial products and fixed linear reduction with four-gate XORs. Use the [packed lookup calculation](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation) with $`a=2^{\lceil\log_2(L^2)\rceil}`$ columns and groups of at most $`p=L-4\lceil\log_2 L\rceil`$. Decode rows and columns by shared trees. Precompute subset ORs within each group. Combine one per group per row, mask by the row and OR across rows. Including decoding and branch selection the additional cost is at most

```math
\lceil B/a\rceil(\lceil a/p\rceil+1)+\lceil a/p\rceil 2^p+O(B/a+a+n)
=B/L+o(S).
```

Designate the $`M=N/16`$ positions with $`(e,r_1,r_2,D)=(1,0,0,0)`$. Each $w$ gives one contiguous chunk of $q$ target bits. Two distinct chunks reuse at most $d$ coordinates by the polynomial root bound. For $K$ different chunks, setting $m=Kq$, the number of distinct fair coordinates is at least $`m-d\binom K2\ge m/2`$. Here $`m=\Theta_\mu(Z)`$. This property is for the target. The actual circuit will be allowed errors.

## Saturate a partial specification

For both arities $n$ and $n-1$ the number of tables of cost at most $S$ is bounded by $`2^{8Z}`$ eventually. Pad to $S$ gates, choose an output wire and allow three operations and two arbitrary earlier references per gate. This gives at most $`(n+S+2)(3(n+S+2)^2)^S`$ descriptions.

Choose a common sample $F$ of at most $`16384 Z`$ pairs $`(w,x)`$ so that for **every** $U$ and every table of cost at most $S$ on the reduced arity, agreement with the target on this sample at $`(e,r_1,r_2)=(1,0,0)`$ implies fewer than $`M/512`$ errors on that whole region. Indeed independent uniform draws with replacement miss an error set of this size or larger with probability at most $`\exp(-32 Z)`$. Union over at most $`2^{B+8Z}`$ pairs, then remove repeated draws. Fix the lexicographically first successful set in a fixed enumeration. Enlarge it by one representative for each field-table coordinate, possible by varying the constant coefficient, and by the final pair $`(w,x)`$ of all ones.

Specify $`T_U`$ at $e=1$ on this enlarged set for **all four** settings of $`r_1,r_2`$. At $e=0$ choose $`8Z+1`$ fixed distinct pairs $`(w,x)`$ and likewise specify all four settings, initially by $`r_1`$. Let $J$ denote this fixed domain of $`O(Z)`$ positions on the reduced arity. Define cost on $J$ as the minimum cost among **all** total extensions.

Use the [one-gate input substitutions](https://github.com/amcnamara/research-complexity/blob/11fba9bad1800d4c3825651c90aeaca160e35d01/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input). At $e=0$ maintain $`r_1\lor f(w,x)`$, initially with empty support for $f$. Substitute $`r_1\gets r_1\lor r_2`$. To add a chosen point, replace $`r_2`$ successively by its conjunction with each required literal. For a negative literal on $z$ use the three successive substitutions negation, OR with $z$, negation. Finish by substituting one for $`r_2`$. The protected values at $e=1$ never change.

The essential extra check is that **every individual substitution maps the domain into itself**. Only $`r_1,r_2`$ change. Feeding the substituted wire at every use in an optimum extension of the current partial table therefore produces an extension of the next one for at most one more gate. No property of the unspecified values is needed. There are $`2^{8Z+1}`$ different reachable endpoints by reading $`r_1=0`$ on the second set. Some endpoint has cost greater than $S$. Starting below $S$, the predecessor of the first excess along that walk has partial cost exactly $S$.

For each seed fix a walk to such an endpoint, using the first successful subset and increasing point order, and take the first minimum extension $`G_U`$ of that predecessor in a fixed enumeration. No efficient generation is presumed. Write $`a_U=G_U|_J`$. **Every** table agreeing with $`a_U`$ needs at least $S$ gates, even if it disagrees with $`G_U`$ everywhere else.

Restore $D$ and use $`G_U`$ ignoring $D$ as the YES. The designated positions with both auxiliary bits zero include a representative for each seed coordinate. The last bit $`\beta_U`$ is one fixed seed coordinate because the final pair was included. This proves injectivity of the prefixes and exact balance. Let $C$ be the copy of $J$ at $D=0$ together with the very last position. Any word in (2) has its $D=0$ restriction extending $`a_U`$, hence nonconstant of cost at least $S$. The two values on the final pair of addresses differing only in $D$ disagree. Restriction to $D=0$ saves at least one gate at the first reader of $D$ by constant propagation. An output consisting of an input alone is excluded by the nonconstant costly restriction. The unrestricted word therefore costs at least $S+1$. This proves (2), including the opposite label for the literal last bit.

## Acceptance with imperfect chunks

Here are the changes to the [clipped crossing proof](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#transfer-of-the-crossing-count). They matter because the machine can choose where to place every error.

Fix a machine $`\mathcal A`$, write $g$ for the fixed bit cost of one tape symbol and put $`h=\lfloor m/4\rfloor`$, $`W=\lfloor h/(128g)\rfloor`$. We may assume $`P\le Nq`$ since larger $P$ satisfies (1) for small $c$. Tile the work line at spacing $W$. For some offset the pre-cut boundary traversals $T$ and the sum $E$ of post-cut traversals capped at $W$ on boundaries in $I$ satisfy

```math
qT+E\ \le\ \frac{qP+\sum_{e\in I}\min\{W,H_e^+\}}{W}. \qquad (3)
```

This averages both charges over the same shift. Assign each input advance to its departure tile. Discard at most $T$ chunks split across tiles. Sort the intact ones by tile then input order. Form $j$ full groups of $K$ and at most one remainder. Thus $`M\le qT+(j+1)m`$.

For precision, these are the local records used from that proof.

* A group receives whole portions of pre-cut tile histories, including intervening unrelated inputs. On a shared tile split at the last advance of the earlier group's last chunk there. Store the tile at both marked ends of each owned portion when present. Use unassigned visits from the reference.
* Give the shift, tile identities relative to the start, ordered visits per portion and ports with state, held letter, cursor, work offset, crossing side and cut, halt and mark flags. Include which designated chunks are counted, by the first and last counted chunk in each portion and the visit ranges. Complete designated chunks wholly covered in between are determined by these ranges. There are $`O(T+j+1)`$ portions and pre-cut visits. Under the cap on $P$ each ordinary field needs $`O_{\mathcal A}(n)`$ bits.
* At the cut use snapshots on extreme tiles and tiles with a bounding edge traversed at least $W$ more times. For other tiles replace the later visits along with the last owned portion, recording sides, states, held letters, flags and any interior cut offset. There is at most one later advance, located with its count. Each interior edge serves at most two tiles. List counts can precede the lists in fixed widths, since on tiles without snapshots later visits number at most $`2W+1`$. No length of a pause needs to be recorded.

The prefix-free record lengths $`\ell_i`$ have sum at most

```math
2gWj+O_{\mathcal A}\big(n(T+j+1)+E+W\big).
```

Matching records permit independent substitution for each group. Ordered visits on each tile preserve all writes, with snapshots at every internal join. Matching cursor advances and held symbols on both sides of each crossing preserve the input even across pauses. The later visit lists preserve the remaining advance and the marker. This gives a legal path to the same verdict on the mixed word. Only equality of the records is used, with no requirement that a mixed word lie in the family.

Call a full group good if its actual $m$ designated bits differ from their targets in at most $`m/64`$ places. The sample guarantee bounds the number of bad groups by $`M/(8m)`$ on **every** path since the groups are disjoint. For fixed record $u$ let $`D_u`$ be the set of actual patterns from good occurrences on the YES inputs. Its designated positions are fixed. The chance of any one pattern there with so few errors is at most

```math
2^{-m/2}\sum_{a\le m/64}\binom ma
\le 2^{-m/2+m H_2(1/64)} \le 2^{-h}
```

by the target coordinate count and binary entropy $`H_2(1/64)\lt1/8`$. This is an unconditional seed estimate. In particular a record of length $`\ell`$ with $`|D_u|\lt 2^{h-\ell-\lfloor h/8\rfloor}`$ has good occurrence probability at most $`2^{-\ell-\lfloor h/8\rfloor}`$. Sum the prefix weights, allowing all offsets and all group choices. Outside mass $`2^{-\lfloor h/8\rfloor}`$ every good occurrence satisfies the reverse size inequality.

On a remaining YES the product of the pattern counts over good groups is at most $`|Y|`$ by independent substitution on disjoint positions and full-domain soundness. Taking logs gives

```math
\frac78 h\left(j-\frac{M}{8m}\right)
\le 8Z+2gWj+O_{\mathcal A}\big(n(T+j+1)+E+W\big).
```

For large $n$, $`2gW\le h/64`$ and the $`O_{\mathcal A}(nj)`$ term is at most $`hj/64`$. Thus $`jm\le M/4+O_{\mathcal A,\mu}(Z+nT+E)`$. Substitute into the bound for $M$, use $`n=o(q)`$, $`Z=o(N)`$, and apply (3) with $`W=\Theta_{\mathcal A,\mu}(Z)`$. This proves (1). The proof would also apply to a selected accepting path of a sound guesser. It gives no corresponding branch requirement for nondeterministic rejection.

## What fails on rejection

There are $`2^{N-|C|}`$ words in **each** cylinder (2). The cylinder has a product description at every partition, including partitions selected after seeing the word. Record the restrictions to $C$ within each piece in position order. Piece identities already determine these positions. Even listing all pin addresses explicitly would cost only $`O(nZ)`$ bits once. These same labels restrict consistently to subpieces. Replacements can be iterated, with different partitions, as long as the pin values agree. This proves a bound on the price of making the entire rejection product sound without relying on its donors staying on promise.

Even restricting to actual wrong-bit donors leaves exponentially many distinct mixed words. Partition the designated interval into consecutive groups of $K$ chunks and a remainder. Forget the $`O(Z)`$ groups meeting $C$, costing $`O(Z^2)=o(N)`$ positions. Over seeds, the sum of probabilities of having more than $`m/64`$ errors in a group is at most $`M/(8m)`$. Hence $`\Omega(N/m)`$ remaining groups each have good seed probability at least one half. The same calculation works conditioned on either value of $`\beta_U`$ since the error budget is pointwise. Each pattern has good conditional mass at most $`2^{1-h}`$. Thus each such group can supply at least $`2^{h-2}`$ different actual patterns from wrong-bit donors with that same last bit. Keep everything else fixed. Independent choices produce $`2^{\Omega(N)}`$ true NO words for **each** center. The accepting argument's $`O(Z)`$ bound on the sum of log pattern counts has become a linear lower bound. This product calculation refers to local pin records, before imposing a machine's additional port equalities.

### A paid prefix exposing the pins

The obstruction can also be tested directly against the recorded ports. In this comparison alone allow a length-dependent initial marker track. Set $`R=Z^2`$, and mark the work position of each pre-final pin in a sequential copy. Cluster consecutive marks whose gap is at most $R$. Mark an additional stop $R$ cells to the right of the last mark of each cluster. This uses $`O(Z)`$ marked sites in span $`N+R`$ or a sparse description of $`O(nZ)`$ bits. The following calculation grants their placement, as allowed in the stronger lower-bound model. Their generation is unpriced.

Use a fixed deterministic local copier. At a marked site put a temporary flag there and, **before advancing the input**, go to the next stop and back to the flag. Erase it, copy the bit and advance both heads one square. Use separate tracks for flags, marks and data. The held input and its cursor are available at every port of the excursion. Each outward trip spans at least $R$ edges and at most $`|C|R`$. The prefix uses $`N-1+O(|C|^2R)=N+o(N)`$ moves and steps, since $`Z^4=o(N)`$. It retains the full prefix and uses $`N-1+O(|C|)`$ symbol changes with a fresh data symbol for either bit. A linear cap with any fixed $`A\gt1`$ suffices here.

At **every** spacing at most $R$, every shift, each excursion crosses a boundary with the cursor still at that pin. In a full replay matching the pre-cut ports above, this port is either unchanged or replaced with the same cursor and held bit. The final bit can be fixed in the continuation. Thus the actual pre-cut port equalities already imply (2) on a negative reference. No later crossing is needed **for this implication**. In particular the geometrical counts at $`W=\Theta(Z)`$ allow $`T=O(N/W+|C|^2(1+R/W))`$ uniformly in shift. This follows by counting straight segments of each excursion and the ordinary copy. So $`qT+nT=o(N)`$ and $`E=0`$ is compatible with the rejection product test. The same observation holds with a stationary read and halt on the last bit, paying constant additional time and no further moves, **as a trace test only**.

A fixed local rule that always rejects after the copy would fail on YES. The cylinder argument supplies full-domain validity of **all the mixed rejections** but gives no efficient dispatch into those cylinders. On a blank tape the abstract product bound (2) still holds. The marked scan is only a comparison with proofs that also grant common initialization. Even with a supplied schedule we have no fast test for the partial lower bound and charge no machine with having computed it for free.

## Decision

The obstruction applies to inferring a numerical penalty from independent mixture soundness and the number of compatible patterns, including the clipped replay above. Its payload cost is $`O(Z)=o(N)`$ in aggregate for arbitrary pieces. With common preparation the negative replay can preserve this certificate inside a linear prefix even if its later crossing budget is zero. A superlinear rejection bound would need another property, for example a cost of deciding **which** partial assignments certify rejection, or a restriction on constructing the schedule from blank tape.

The [earlier stopped-path proof](https://github.com/amcnamara/research-complexity/blob/5ca7ff84271b80e1587f4ffd45a74407260a0b46/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-151842-rejection.md) changes data before the final letter to obtain slow rejections. The [earlier string test](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#deterministic-work-on-a-real-rejection) selects wrong strings using a machine-dependent collision. Here each prefix has a unique wrong last bit. We have not established (2) for that earlier source. The replacement keeps the acceptance scale but deliberately saturates a partial specification. It changes neither the simulation comparison nor the class question. Hand proof, pending independent review and priority checks.
