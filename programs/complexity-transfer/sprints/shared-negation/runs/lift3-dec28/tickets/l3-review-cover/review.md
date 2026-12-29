# Independent check of the alternating cover

**Confirmed for the two prescribed outputs.** At every sufficiently large order, under the $`P^8`$ gate cap, the minimum is $k$ NOTs for either bit alone and $k+1$ for both bits with their AND. The lower bounds use only the requested values on live negatives. The direct joint circuit has $`O(P^6)`$ gates and beats the two specified separate layouts with their AND. The general replay also fits the cap. The lower bound depends on emitting both bits. Their AND is identically zero on the chain used for the lower bound.

I checked [the application](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/cover.md), [its ledger](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/gates.md) and [the replay used in that ledger](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/merge.md) at `95e67e5ee017522b5050f4a5e3c2be0f5a16888e`. All seven evidence files and the parent result matched the recorded hashes. The verdict excludes the relaxed rejection budgets, the refined partition and later work. It gives no comparison to the least possible binary size of two independent realizations.

Before the freeze I had reviewed the generic bound, short scores and wider windows. I knew the grouping, rank method, Markov formula, the MERGE question and the startup description of negative ranks. I had not deliberately read the cover proof or tests. I froze a search for a failure to lift the whole chain to one column, parity and rounding failures, and unpaid selector or copy gates. The [earlier ordered-sign calculation](https://github.com/amcnamara/research-complexity/blob/d040a7b5cfc0b7d33665d81a8adef5eccad821ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-ordered-signs.md#a-limit-on-the-reviewed-construction) already gives the path idea. I tested all free sets on a graph with a remote charge. For independent checks I split the chain at the first NOT and tallied the recursion by depth.

## Inputs, closures and one column

Use the [fixed brief](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison). Fix all labels, trees, requests, matching, constants and the singleton charge before choosing the circuit. Use the [32-cycle groups with their owners and fillers](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#count-whole-runs-of-core-cycles) as supplied. They have bounded order, $P=16v$ and $`D\le 9v/10000`$. The connected quotient has a growing number of groups, so $D$ grows and counts two incidences per crossing edge. Only the tuple ports are visible. The circuit is deterministic, nonuniform and exact. Inputs, constants, wires, depth and fan-out are free. Each physical binary AND, binary OR and unary NOT costs one, including input complements.

Let $`Z_i`$ be the extendible boundary list, $N$ the bit for all lists being nonempty, $r$ the sum of affine dimensions over nonempty lists and $F$ the live common assignment test on the affine hulls. Adding ports preserves a coherent assignment. Under deletion from one table column, every surviving list point satisfies the sum of its group's charge equations. Internal table values cancel in pairs. Every two-entry table is affine over the binary field, so each hull obeys the same equation. A common solution cancels every crossing term too, contradicting the singleton charge. Thus $F$ separates both closures. It is monotone under list inclusion. When live and $`r\ge D-1`$, at most one hull is proper. Its coordinates are distinct crossing edges even with repeated neighbors. Any of its points extends freely, so $F=1$.

From the charged vertex walk along a simple path to the first crossing $e=uy$, oriented out of its group. Put constant one on the earlier path edges, the identity table on $e$, and constant zero elsewhere. The earlier path has odd incidence exactly at the charge and $u$ if they differ. If they coincide the earlier path is empty. Either way the column requires address one at $u$ on $e$ and zero at $y$ on $e$. All other equations hold identically.

For any subset $S$ of the other $D-2$ crossing incidences free precisely those incidences and fix the rest to zero. Leave internal addresses unrestricted. Enable the full local product of legal choices at each vertex. This gives a live word in that one column. Each boundary list is the predicted subcube since internal addresses can all be zero. Its dimension counts the local members of $S$. Adding any incidence to $S$ strictly enlarges the port word and raises $r$ by one. A maximal chain reaches the entire column.

## Drops and rounding

Use $`m=\lfloor(D+2)/8\rfloor`$, $B=2m+1$, $`a_j=\lfloor j(D-1)/B\rfloor`$ and the last eligible start $`J=\max\{j\lt B:a_j\le r\}`$. For $`8m-2\le D\le8m+5`$ one has $`B\le D-1\le4B`$ for $`m\ge1`$. Thus every width is between one and four and each actual start occurs on the chain. On the full cube the outputs

```math
 f_i=N\land(F\lor[J\bmod 2\ne i]),\qquad i=0,1
```

have AND equal to $F$. At the starts on the chain, the pair goes from $(0,1)$ to $(1,0)$ and back $m$ times. Each coordinate falls $m$ times and exactly one falls on each of the $2m$ steps.

A chain with a circuit using $t$ NOTs splits into at most $`2^t`$ contiguous parts with all outputs nondecreasing inside each part. At zero NOTs this follows gate by gate. The first NOT has monotone input, so cut at its only possible change. On each resulting part substitute its constant value throughout and apply induction. Thus $d$ falling steps require $`d+1\le2^t`$ even with unrestricted size and arbitrary answers off the chain. For $`k=\lceil\log_2(m+1)\rceil`$ put $`n=2^k`$. Then $`n/2\le m\lt n`$ and $`n\lt B\lt2n`$. This proves both lower bounds, including when $m$ or $m+1$ is a power of two.

## Price of one rank computation

For a group with $s$ vertices, $t$ internal edges and $d$ boundary positions, enumerate internal assignments for each boundary string. The cost per string is $`(s-1)2^t+2^t-1`$. Sum over all strings and groups to get $X$. In each recursive call charge $Z$ for the following work, writing $`d_i`$ for the boundary size of group $i$.

* Test liveness with $`\sum_i 2^{d_i}-1`$ gates across the groups.
* For dimension at least $j$ use all $`A_{ij}`$ affinely independent subsets of size $j+1$ in group $i$. Testing each witness by $j$ ANDs and then combining costs $`(j+1)A_{ij}-1`$ for $`1\le j\le d_i`$. An empty list passes none.
* Sum these $D$ indicators with $D$ rounds of $D$ thresholds each. Each new threshold ORs its old value with the AND of the current bit and the previous lower threshold. This adds $`2D^2`$ gates including the constant cases.

Use one outside-point test per affine hyperplane in each group. A group with $`d\ge1`$ contributes $`2(2^d-1)`$ tests at $`2^{d-1}-1`$ ORs apiece. Denote the totals by $h$ tests and $Q$ gates. The hyperplanes containing a live list cut out its hull, since a point outside can be separated by a linear functional after translation.

There are $e=D/2$ variables. With both polarities of each test, each containing hyperplane contributes its equation and each other test a zero row. The coefficients and right side are constants or supplied literals. In a pivot step the current and stored pivot bits determine two flags, install or eliminate. Their two polarities cost four gates. Select the stored row by a two-way multiplexer for six gates per coordinate. For the residual, mask the old stored bit by elimination, XOR with the current bit and mask off installation. Both polarities cost $2+6+2=10$ per coordinate. Thus installation deposits the row and clears the residual, elimination adds the old pivot row, and otherwise nothing changes. This preserves the processed span and clears each pivot. A residual constant one is the only obstruction since the remaining triangular system can be satisfied in reverse order. AND the complemented residual bits. The exact charge is

```math
 C=he(4+16(e+1))+h-1.
```

For fixed positive slots this computation is monotone in the negative slots. A wire swap works only on a pair already supplied.

## One selection, two prices

Keep the start $a$ selected on the original input throughout the [rank recursion](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem). At width $w$ require

```math
 G_w=N\land[r\ge a]\land([r\ge a+w]\lor F).
```

At zero use just the live and lower guards. Otherwise feed each negative slot a single width $w-1$ result on the lists restricted at its own hyperplane, using zero wires for removed entries. Each child recomputes its guards. In the active window with $F=1$, each true negative slot leaves the lists unchanged and hence returns one. With $F=0$, each false negative slot empties a list or strictly reduces dimension by a proper affine cut. Falsity persists and the reduced score cannot reach the shorter upper endpoint. Thus each such slot returns zero. The two comparisons with exact slots follow by monotonicity, even if the actual pairs of wires are inconsistent.

For a power of two $p$ pad the starts on the right by $D+1$ to reach $p$ leaves. At a level of $b$ nodes, AND the flags with the right-child threshold tests, OR the terms, invert the result once and make two child flags per node. Exactly one flag survives because the active node supplies the decision. This gives $`b+(b-1)+1+2b=4b`$ gates. In total pay $`4(p-1)`$ including $`\log_2 p`$ NOTs. Reuse the root threshold table to drive the selector before using the flags. Picking a threshold on any current table costs $`T(p)=2p-1`$ binary gates, including padding.

At width four there are $`I=1+h+h^2+h^3`$ internal nodes and $`h^4`$ leaves. Each internal node pays $`Z+Q+C+2T(p)+3`$ and each leaf pays $`Z+T(p)+1`$. Hence the tree, excluding $X$ and the selector, costs

```math
 R(p)=L+(4I+2h^4)p,\qquad L=I(Z+Q+C+1)+h^4Z .
```

* **Separately** use $n$ leaves per bit. Take the starts of its parity and prepend a dummy zero to the odd list. Store the next global start $c$ at each selected block, with $D-1$ for the last block and zero for the dummy. Return $`N\land(G_4\lor[r\ge c])`$. On the requested parity it gives $F$ in the block. The other parity passes whenever live because its preceding block has ended, including the dummy case. The last two ranks pass whenever live by the codimension argument. The binary count per bit is $`U=X+4(n-1)-k+R(n)+T(n)+2`$.
* **Together** use $2n$ leaves on all starts. Here $`G_4=F`$ everywhere by the width bound and the top two ranks. The last split already supplies both polarities of the selected index's parity. Each output needs one OR and one AND, then pay one more AND.

Including all unary gates and the final AND, the two prices and their difference are

```math
\begin{aligned}
 S_{\mathrm{sep}}&=2(U+k)+1,\\[0pt]
 S_{\mathrm{joint}}&=X+4(2n-1)+R(2n)+5,\\[0pt]
 S_{\mathrm{sep}}-S_{\mathrm{joint}}&=X+L+4n-6\gt0 .
\end{aligned}
```

Indeed $`n\ge2`$. The part of $R$ linear in the leaf count cancels exactly. With bounded groups $`X,h,Q,n=O(P)`$, $`Z=O(P^2)`$ and $`C=O(P^3)`$, so both prices are $`O(P^6)`$. No constant in this estimate has to be small.

## Generic replay on these two layouts

The [previous full-cube check](https://github.com/amcnamara/research-complexity/blob/13f391f9ca15b997c4a9d09bb5996cf018e99afb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-check/review.md) already suffices. Substitute $u=v=U$ in its binary budgets and add one AND. The resulting bound $`((k+2)^2+1)U+100(k+2)^3+1`$ is $`O(P^6\log^2 P)`$, eventually below $`P^8`$ with $k+1$ NOTs.

I also checked the pinned ledger's sharper price. Only binary gates on paths between NOTs require repeated computation. A binary gate feeding a NOT can be shared across all calls if it has no NOT ancestor. Gates never feeding a NOT can wait for the final recovered wires. At depths one through $k-1$ there are $n-2$ flags and as many products with comparisons. For $`k\ge2`$ only the first right flag and its corresponding product lack a NOT ancestor. At later levels even a right flag depends on the preceding aggregate, which contains a left term. Every internal OR in these levels receives a term with a NOT ancestor. This gives

```math
 A=2(n-3)+(n-2)-(k-1)=3n-k-7
```

repeated binary gates per circuit, and $A=0$ at $k=1$. This count includes constant comparisons on padded paths.

In the [exact-total variant](https://github.com/amcnamara/research-complexity/blob/b3e594d4b29af8a2a47a259eec48e72aee1f860a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-pair-credit/compose.md#outer-query), let $p,q$ now denote the high-bit-first NOT input words as integers. For target $T$ and first prefix still exact, let $z$ end the half with next bit zero. The producer is $`[p\gt z]`$ and the supply is $`[q+z\ge T]`$. Equal bits force a strict decision on $p+q$ versus $T$ and the four-gate majority fold ignores the tail. Otherwise the prefix stays exact. The terminal supply tests the complete first word. At equality the first pass and the terminal second pass both give exact wires. The inner comparison subtracts $z$ from $T$ using $k+1$ paired columns. Borrow accepts, an unborrowed high bit rejects, and otherwise complementary difference bits drive the second fold ending in one. Before the first disagreement every input to a cut is correct. This also explains why bad later rails cannot invalidate the replay.

Two paired XORs and a paired majority cost $12+8$ per column. Adding the inner fold and range tests gives $`20(k+1)+4k+2=24k+22`$. Read the sum by successive threshold queries on its prefix, paying one NOT per digit, then query at equality. The $k+2$ first passes have $k+1$ second passes apiece. Deducting the two original occurrences of $A$ from the copy charge gives the following total with the final AND.

```math
 2U+\big((k+2)^2-2\big)A
 +(k+2)\big(4k+(k+1)(24k+22)\big)+(k+1)+1 .
```

It agrees with the ledger. This is one replay construction with two accounts. The direct selector has the strict savings proved above. The replay itself increases the two-copy count.

## Reproduction and limits

Run from the checkout root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-cover
python3 -B "$d/audit.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shared.lean")
```

[Independent tests](audit.py) swap one edge between two complete graphs of order five. The charge has no crossing neighbor, one group is disconnected and several edges join the same groups. On all 16,384 free sets, every list bit from the actual 11,964-gate port construction agreed with the prescribed subcube. Every one of 114,688 single releases strictly increases the word. The interval and gate graph checks covered 640 totals and 2,700,928 rank cases, including power boundaries, empty lists and both high ranks. Odd totals only test arithmetic. The small graph tests the mechanism. The proof for the fixed family uses the supplied groups.

[Independent Lean file](Shared.lean) passed on Lean 4.19.0 with `propext`, `Classical.choice` and `Quot.sound` for both printed results. `window` proves the recursion for arbitrary width assuming exact signed evaluation, monotonicity in the slot vector, unchanged true restrictions, live rank loss for false ones and downward persistence of failure. `savings` proves the exact difference and strict inequality from the gate formulas for any width and $`n\ge2`$. The geometry, correspondence with physical gates, fall count and asymptotics above are hand proofs.

I also replayed [the pinned checks](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/checks.md) from Git objects. The cube test passed 365 pairs on 12,884 inputs with multiplicity. The triangle passed all 4,096 words, the small chain had length 15, and the rank run covered 16,767 blocks. `Alternation.lean` passed with its reported axioms. Its lower bound takes the producer and drop properties as premises. Running ancillary overlap tests conveys no verdict on that extension.

[Markov's system formula in Fischer, revised lectures, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) already counts falling steps. [Theorem 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=20) prices a full input inversion allowance. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) treat weight windows and fixed savings for monotone families. Here the restriction is by local affine dimension and the price must hold for the prescribed nonmonotone outputs at one fixed degree. The previous grouped bound and negative ranks are prior inputs. Priority remains open.

I searched the program and historical indexes lexically and semantically and checked academic titles and both citation directions for Markov `10.1145/320941.320945`, Fischer `10.1007/3-540-07407-4_9` and both arXiv and DOI forms of `2612.00464`. S2AG CS v2 of 10 November 2026 covers citing years from 2020, with 11 and four citations for the first two and no outgoing records there. Crossref to arXiv dates to July 2026, arXiv metadata to 25 December. Both preprint identifiers gave the same five selected OpenAlex citations on 26 December and no S2AG match. The historical index warned of staleness. The original and translated Markov editions and the relation between Fischer's proceedings survey and lectures remain unresolved.

**Next decision.** Require a reason why every cheap separator must preserve some distinction among these live negatives before transferring the extra NOT. A separator can return $F$ and discard all parity labels. The cover gives no growing saving or stronger lower bound for that task.
