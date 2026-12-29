# Price of the joint and blocked construction

Use [the circuit and notation in (17)–(20)](blocks.md). This is an explicit upper bound even if one pays again for common subcomputations across outer trials. Let $`L_0=2\Lambda+s+d+N/s=O(s+n/s)`$ be the largest number of data bits of one row, before taking both signs. In the following counts factors polynomial in $u$ absorb the $t$ list and map choices, the count and rank slots, linear label lengths, and all votes of size polynomial in $u$. Factors exponential in $g$, $d$ or $b$ will be displayed.

## Slots

Use the [shared scan's index convention](../l3-shared-amplification/scan.md#physical-slots-and-order-of-the-tests) at `b2eabb6e61424f6eee2ce8777f3eda50d526f4cb`. Each active state has positive one-hot flags of its count $w$ and rank $r$, grouped by residues modulo $`g+1`$ and $`g+d+2`$. At the old prefix counts lie between $`x_i-g+1`$ and $`x_i`$ and ranks between $`\rho_i-g+1`$ and $`\rho_i+d`$ by (18). Require matches of both indices across versions at renewal by OR of pairwise products of corresponding flags. At any one old slot, including different good versions, each residue has only one possible interpretation.

Even before any new guard the candidate indices coming from active states lie in $`[x_{i+1}-g,x_{i+1}]`$ and $`[\rho_{i+1}-g,\rho_{i+1}+d+1]`$. The diameters are strictly less than the moduli. Thus each shift of the old one-hot flags followed by the OR of contributions has one meaning at a new slot of a good version. The activation test can use the combined tables. Failing slots have every flag suppressed. Renewal uses the old index only. The length of the extra interval in (19) is determined by the physical time alone and needs no new slots.

All ranks at most $n$ are considered, with out-of-range contributions discarded. No true path is discarded. The number of slots per prefix is polynomial in $u$. Counts and suffixes can be obtained once for $`O(n^2)`$ positive gates. Thresholds on lists and maps use the ordinary positive recurrence for at least a given number of input ones.

## One physical step without renewal

The within-version cost is bounded by
```math
                u^{O(1)}\, n L_0\,2^{d+2q}                           \qquad (21)
```
per version. Here are the charges.

* With both signs available, a bit sum uses the two ORs of the corresponding ANDs. A table addition pairs $`2^{2q}`$ labels and processes $`O(L_0)`$ presence and data flags per pair. This includes testing full rows and collecting equal labels by binary ORs. A dense correction at fixed list indices, map, $`\lambda,c`$ needs at most $`N+1`$ such additions once. There is one further addition for each of the $`N+1`$ stored names. The number of $`\lambda,c`$ is $`2^{d+1}`$. The incoming-column and final-mark membership tests cost no more than a constant number of dense addition chains.
* For each resulting row, forming the shifted data, checking the old auxiliary zero and the new row, and computing each destination label take $`O((q+1)L_0)`$ gates per map. Test each destination label and gate and OR contributions to all output flags. This costs at most $`u^{O(1)} L_0 2^{2q}`$ per name and enumerated alternative. Both the renewal vote described below and all ordinary votes and activation tests use positive gates. No oracle choice of a good list is wired.
* The one-hot indices provide both signs of each required fixed constant at the current rank. A dense vector of fixed coefficients shifted to the interval (19), or the relevant band of a row of $`P_j`$, costs $`O(ns)`$ gates for all offsets, since each sign is an OR over ranks with the specified value. Encoded bits of a fixed vector are constants. For a unit name $`e_m`$ at an offset $z$, the one flag is the one-hot test for $`r=m-z`$. The zero flag is the union of the two strict ranges around that value, with out-of-range cases fixed on active indices. Use shared prefix and suffix ORs of the one-hot tests. Thus **all** unit-name boundaries cost $`O(ns+n)`$, including either sign. Dot products with the selected band are charged at the actual rows. This prevents a dense lookup of size $n$ per name per offset.

These operations include skippable copies, selection of every current row equation, and routing even at a false count. Only constant truth tables of the small operations are used. The positive signs of a derived bit are not literal complements on arbitrary invalid flags.

## One renewal

The following is a bound **over all versions** at a block start,
```math
 u^{O(1)}2^{O(b)}
     \left(p\,n L_0\,2^{2q}+p^2 n s\,2^{2q}\right).                    \qquad (22)
```
This cost is incurred at most $`\lceil n/s\rceil`$ times in a trial.

1. Use rank flags to select the group containing $`r+\Lambda+1`$, its successor, and their offsets. There are only $`O(n)`$ rank flags, each contributing to a constant number of ORs for these indices. Include an all-zero group when necessary. Extract each of the two encoded sender bits by masking and OR over $`N/s`$ group slots at each stored row, with both value flags. Gate by complete presence of the old row. The price over all names and labels is at most $`u^{O(1)} p n L_0 2^q`$. Matching count and rank costs $`u^{O(1)}p^2 n`$.
2. For each selected group, sending map, list, unit name or zero, form the [scalar flags in (14)](reply.md#conditional-scalar-sum) for every form on the label by enumerating all label and form pairs. This costs $`u^{O(1)}p n 2^{2q}`$, shared by all receivers. Select each needed shifted boundary unit table by OR over ranks of masked flags for the appropriate unit, using the zero name when padded. The price over all $`O(s)`$ offsets is $`u^{O(1)}p n s 2^q`$. For each ordered sender and receiver pair also synthesize all receiver auxiliary column tables from at most $N$ unit terms per column and form, costing $`u^{O(1)}p^2 n 2^q`$. **None** of these dense additions is repeated per receiving row.
3. Each receiver version has $`u^{O(1)} n2^q`$ possible receiving rows. Compute $`Z_{J_r}+B_{J_r}`$ from (16) in two signs at cost $`u^{O(1)}s`$ per row using the shifted constants. Even allowing separate work per sender, conditional label selection, scalar additions and signed replies cost $`u^{O(1)}s2^q`$ per receiving row and sender for both groups. This gives $`u^{O(1)}p^2 n s 2^{2q}`$ over all versions. The calculation pays for **every** receiving label, including colliding ones.
4. Each receiving row decodes the two whole groups at cost $`O(hp\,2^{O(b)})`$. Use even a direct $`O(s^2)`$ selector of the desired $s$ positions from them, by OR over the possible offsets, with zero padding and gating. This fits (22) since $`p\ge s`$. The extended data for complete rows are redistributed within their receiver by testing all pairs of old and new labels in each list and voting over source maps. This costs $`u^{O(1)}p n L_0 2^{2q}`$, including all the old and new bits.

At a matching pair of active indices the selected groups coincide. Suppression at an inactive sender and the two required equalities are enforced at its replies. Arbitrary faulty senders control no receiver indices. These counts include the choice between the two adjacent decoded groups even if the new interval is not aligned.

## One fixed bank

For one fixed mask the common failure probability is at most $`5(n+1)2^{-s}`$ and, conditional on a good common sequence, the chance of at least $s$ faulty versions is at most $`p^s n^{-10s}\le n^{-9s}`$ eventually. Thus one outer trial fails with probability at most $`2^{-s/2}`$, including its majority over versions. For the least odd $`F\ge16n/s`$ independent outer trials a strict majority fails with probability at most
```math
                2^{F-sF/4}\le 2^{-sF/8}\le 2^{-2n}.
```
Union over all $`2^n`$ possible masks fixes every gate. Nothing must detect the good events at evaluation. The $`Fp`$ versions are still $`n^{1+o(1)}`$ in number. The [earlier whole-trial count](../l3-covered-bases/trials.md) is consistent with this quantity. The saving is in the **size of the computation per version**.

Multiply (21) by $`Fnp`$ and (22) by $`F\lceil n/s\rceil`$. Initialization, last tests and both majority layers fit, allowing a further $`O(Fp^2+F^2+n^2)`$. Since $`L_0=O(s+n/s)`$, $`p/s=2^{O(u/\log_2 u)}`$, $`d,b=O(\sqrt u)`$ and $`q=g+O(\sqrt u)`$, the total is at most
```math
 \begin{aligned}
  2^{2g+O(u/\log_2 u)}
  \left(\frac{n^2}{s}\left(s n (s+n/s)+s^2 n\right)\right)
   &=2^{2g+O(u/\log_2 u)}\,O(n^3s+n^4/s)\\[0pt]
   &\le n^{7/2}2^{2g+O(u/\log_2 u)} .                               \qquad (23)
 \end{aligned}
```
In the first line the renewal term $`p^2 n s`$ becomes $`p^2 n`$ per step after division by $s$. The $`p n L_0`$ term of (22) is absorbed by the ordinary steps. The last inequality uses $`\sqrt n/b\lt s\le\sqrt n`$. This proves (17).

Both changes matter. Keeping a literal length-$s$ boundary through the joint additions instead of the scalar test restores a factor $s$ in the cross-version work. Asking again after every physical permission also restores that factor. The price here includes both the scalar tests and the extra literal interval.
