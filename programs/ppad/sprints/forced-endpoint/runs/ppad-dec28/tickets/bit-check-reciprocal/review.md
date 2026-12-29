# Reciprocal matching and one joint endpoint

**Confirmed for sharing.** I checked the [fixed enlargement](https://github.com/amcnamara/research-complexity/blob/ec4bed5d04b931fa4f0b88ee57220096652af982/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-agreement/bank.md), [direct splice](https://github.com/amcnamara/research-complexity/blob/ec4bed5d04b931fa4f0b88ee57220096652af982/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-agreement/wires.md#explicit-partners) and [size argument](https://github.com/amcnamara/research-complexity/blob/ec4bed5d04b931fa4f0b88ee57220096652af982/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-agreement/transfer.md) in `bit-paired-agreement` at `ec4bed5d04b931fa4f0b88ee57220096652af982`. The conclusions concern unrestricted **nonuniform Boolean circuit size**. The circuits for the different minima may have unrelated implementations.

| Claim | Verdict | Scope |
|---|---|---|
| Polynomial $`W_K`$ implies polynomial $`F_2(m,r(m))`$ and $`C_r`$ | **Confirmed** | The selector must work on every source-valid print, including mixed colours. |
| Polynomial $`F_2(m,r(m))`$ and $`C_r`$ imply polynomial $`W_K`$ | **Confirmed** | Both partner directions come from one charged DAG. The residual bound counts physical endpoints. |
| $`C_r(m)\le C_1(m)\le W_K(m)+O_K(m^2+N_K(m))`$ | **Confirmed** | The coefficient on joint choice is one, including when the chosen answer is a source. |
| Reverse cost and common width below | **Confirmed** | For $R=1$ the multiplier can be $m$. |

For fixed $`K\ge2`$, $`m\ge2`$, let $`R=r(m)`$ for a positive nondecreasing integer schedule $`r(m)=O(\log(m+1))`$. There is a single width $`m\le M=O_{K,r}(m+C_r(m))`$ for which

```math
\begin{aligned}
 W_K(m)&\le Q F_2(M,R)
       +\big(N_K(m)+N_2(M)+C_r(m)+2^R\big)^{O_{K,r}(1)},\\[0pt]
 Q&=m \quad (R=1),\qquad Q=O(m^3R^5 16^R)\quad(R\ge2).
\end{aligned}
```

**Model and independence.** A source-valid print $X$ has $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$. Use only reciprocal arcs. Loops have two incidences and isolates have none. The set $E$ of answers consists of all nonzero degree-one names. The common bit is required only on source-valid unanimous inputs in the specified count range. Other replies are free. The output charged by $`W_K`$ must be all bits of a single member of $E$. The matching price includes all preparation on $X$, with no per-instance advice. All circuits see the full print and have zero error on their own promises. Count physical binary AND, OR and unary NOT gates once, with free constants, wires and fan-out.

The freeze records earlier exposure to labelled trace compilation, locality two, choice, matching and signed cancellation. Before the pin I tested a chosen detached source and the inconsistency of independent mixed answers. I also recorded the exchange of two auxiliary sinks before reading the parent. This is an independent check with prior exposure. The new checks below include a proof of the splice on arbitrary proposals and a separate cancellation argument by toggling two rows.

## Necessity and the cost of selecting a partner

Pad each locality-two row to locality $K$ by extending the arity field and unused slots with zeros, retaining names and used entries. This is fixed wiring. The first output wire of joint choice is correct on all the required unanimous prints, hence $`F_2(m,R)\le W_K(m)`$.

For every old name $v$ add the independent directed edge $`a_v\to b_v`$. All three names project to $v$. Pair sinks to sources other than zero. The following accounting starts with the two ends of each **old arc**, including the one from zero.

* Spend the outgoing incidence of $x$ and incoming incidence of $y$ on $`x\to y`$ by matching $`b_y`$ with $`a_x`$. No two arcs spend the same incidence.
* At an old sink $v$, the unused $`a_v`$ matches $v$. At an old nonzero source $v$, the unused $`b_v`$ matches $v$.
* For an isolate match $`b_v`$ to $`a_v`$. A loop already used both auxiliary names in the first step.

This covers every eligible source and every sink except $`b_0`$. It fails the projection requirement because zero is excluded. Both partner maps use only a constant number of evaluations of the two old maps and their mutuality tests. In particular a bank vertex needs only the old incident neighbor in one direction, or the local case when that direction is missing.

Run the joint selector once, obtaining $`w\in E`$. Transpose $`b_0,b_w`$ on the sink side of this matching. Apply the transposition before the forward lookup and after the inverse lookup. The two maps are still inverse on the covered names. The sole unmatched name is $`b_w`$. If $w$ is an old source the moved pair now joins $`b_0`$ to $w$ itself, so the orientation causes no failure. Even if one requires a proposed source at the free sink, let it propose $`a_0`$. All reverse proposals on eligible sources already avoid $`b_w`$.

With $`w_m=\lceil\log_2(m+1)\rceil`$, the full length is

```math
 N_K(m)=m+1+2m\big(\lceil\log_2(K+1)\rceil+Kw_m+2^K\big).
```

A binary multiplexer tree on $`2^{w_m}\le 2(m+1)`$ leaves reads a variable vertex bit at a printed address using $O(m)$ gates. Include a dummy slot for zero. This avoids paying a comparison of full addresses at every leaf. There are $`O_K(m)`$ reads per evaluation. The bounded arities, padded tables, two tag bits, comparisons and output switches fit the claimed overhead. Both directions share the one computed $w$. Relaxing the residual cap can only reduce the minimum, proving the first quantitative inequality.

## Sufficiency starts with the exact surviving names

Fix any eligible joint partner DAG of size $`C_r(m)`$. On the enlarged graph add an arc only for a reciprocal proposal from a true sink to a true source other than zero. Each uses precisely one vacant outgoing and one vacant incoming port. Preserve old mutual arcs, loop unused tag codes and set remaining vacant proposals to self. A one-sided self proposal cannot become a loop. An isolate becomes a loop. The old zero retains all three source equations. This also handles reciprocal arrows of wrong types, nonreciprocal arrows, pairs closing cycles and disconnected components.

Thus exactly the unmatched endpoints other than zero remain as answers. Every arc balances one incoming and one outgoing incidence. Excluding the known source leaves an excess of one sink, unchanged by adding detached edges and by removing opposite pairs from the endpoint set. Write $L$ for the physical survivor count and $U$ for their distinct projections. Then

```math
 1\le |U|\le L\le R,\qquad U\subseteq E.
```

Only $L$ must be odd. A bound on $`|U|`$ alone does not justify the capped separator. For example start with just $`0\to1`$ and other names isolated. Match $`b_v`$ to $`a_v`$ for all $`v\ne1`$. The survivors $`1,a_1,b_1`$ have a single valid projection but need a physical cap of at least three.

If $R=1$, apply the label-preserving conversion below to each of the $m$ projected coordinates. Unanimity forces every bit of the same word. For larger caps, coordinate-wise assembly can fail. For a width-three control let $S$ output $100$ if the middle input bit is set and $001$ otherwise. Let $P$ output $010$ if the first bit is set and $000$ otherwise. This uses at most one argument per output. The only old arcs are $`000\to001`$ and $`010\to100`$. Match each auxiliary sink to its own auxiliary source. All three coordinates are mixed on the three survivors and the allowed replies can spell $000$. This is the failure tested in the freeze.

## Why one complete answer survives arbitrary mixed replies

I checked the [growing-cap comparison](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#the-sign-identity) on $U$, allowing even cardinality and repeated physical representatives. For each Boolean label of the projected name, the conversion preserves the $L$ physical answers and puts that label first. A reply equals at least one label on $U$. Unanimous positions force it. At a mixed position both binary values occur. No agreement across mixed positions is assumed.

Take $`R\ge2`$. Let $B$ be the least power of two at least $`R^2`$, and fix $`H=mR+1`$ binary linear maps from $m$ bits to $`\log_2 B`$ bits. Fix the family at this length so that for every nonempty set of at most $R$ words, some map in the family is injective on that set. The successful map may depend on the set. For a random map the failure probability on a fixed set is at most $`\binom R2/B\le 1/2`$. Failure of every independent map on any of the at most $`2^{mR}`$ sets, counted via padded tuples, has probability less than one. All maps are used. Their bits are fixed for the length.

For one map place a single marker and the word in its indicated block of an otherwise zero message. Use $B$ blocks, each padded to $`\ell`$ chunks of $h$ bits. Put

```math
 \varepsilon=2^{1-R},\quad
 \ell=\left\lceil\frac{m+1}{h}\right\rceil,\quad
 k=B\ell,\quad q=2^h,\quad q\ge64k/\varepsilon^2.
```

Take the least positive $h$ meeting the inequality. Take the $k$ chunks in increasing order as coefficients over the field of order $q$ in a fixed binary basis. Use Reed–Solomon evaluation at all $q$ field points followed by the Hadamard code of all $q$ binary linear forms on each symbol. This is a binary linear code of length $`n=q^2`$. Every coordinate is one label. At any evaluation point, annihilating the differences from one reference symbol imposes at most $`|U|-1`$ binary linear conditions. Thus at least $`2^{1-|U|}\ge\varepsilon`$ of the forms are unanimous.

**Independent cancellation test.** Give row $i$ in column $j$ sign $`s_{ji}=+1`$ if its bit equals the reply, and $-1$ otherwise. For every odd mask $D$ of distinct rows, the product of their signs compares the XOR of those rows to **one** copy of the reply. On a mixed column toggle two indices of opposite signs. This pairs the odd masks with opposite products. On a unanimous column every product is positive. Hence

```math
 \sum_{D\text{ odd}}\sum_j\prod_{i\in D}s_{ji}
 =\#\{D\text{ odd}\}\,\#\{j\text{ unanimous}\}.
```

One nonempty odd mask therefore gives score at least $`\varepsilon n`$ over all columns together. The mask is used only in the proof. Linearity makes that word the encoding of the corresponding XOR of messages.

**List guarantee.** I checked [Guruswami and Sudan, conference manuscript, Theorem 8, Section 5.2](https://people.csail.mit.edu/madhu/papers/2000/concat-conf.pdf#page=5) against the [full manuscript, Theorem 7, Section 5.2](https://people.csail.mit.edu/madhu/papers/2000/concat-full.pdf#page=13). Their base alphabet here is binary, with extension size $q$ in our notation. With no erasures and $`\delta=(k-1)/q`$, the sufficient error condition is $`2e\le n(1-\sqrt\delta)-O(1)`$. The score gives $`2e\le(1-\varepsilon)n`$, and $`\sqrt\delta\le\varepsilon/8`$. The slack is at least $`7\varepsilon n/8`$ before the constant, growing without bound. The field size and inverse accuracy are polynomial in the block length. This invokes the existing polynomial-time list theorem. Polynomial-time simulation includes bit costs, list outputs, recovery of message bits and verification. If a randomized implementation is used, amplify the probability of including the required list on each received word to failure below $`2^{-n}`$ and fix one successful tape over all words by the union bound. Count every repetition and filter by re-encoding. Finitely many small exceptions can use fixed tables.

For the map injective on $U$, every such odd sum of messages has a marked block, and each marked block in that sum carries one actual member of $U$. The polynomial lists include at least one such sum. Check candidate words on the original print for nonzero name and exactly one mutual incidence. Use one first passing index for all output bits. Any other list entry that passes is also an old answer. This proves joint choice without requiring the winner to be a particular survivor.

**Separator count.** Here $`h\ge2`$. Failure at the preceding width and $`B\le 2R^2`$ give

```math
 \begin{aligned}
 2^{h-1}&\lt64 B\big(\lfloor m/(h-1)\rfloor+1\big)4^{R-1},\\[0pt]
 q&\le128m R^2 4^R,\\[0pt]
 Q=Hq^2&\le32768m^3R^5 16^R .
 \end{aligned}
```

The middle bound uses $`\lfloor m/(h-1)\rfloor+1\le2m`$. It avoids treating a rounded message size as constant across widths. This counts all label calls including all maps. No list member calls the separator again.

## Linear width and the entire generated print

**Inner graph.** Fix $X$ temporarily. Its table names become taps and its entries become constants. Each old map then costs $`O_K(m)`$ gates. Inside a copy of the partner DAG, all taps of $X$ become constants as well. The two directions, roles and reciprocity at the proposed name take constantly many copies, for total $`O_K(m+C_r(m))`$ including tag checks, comparisons, old maps and switches. Hardwiring here measures the size of the labelled graph for one row. The outside circuit must still generate the print from the variable $X$.

**One label.** The count above gives $`h=O_r(\log(m+1))`$. At a fixed evaluation point, evaluation of the single marked block before shifting to its position is affine on $m$ input bits. Its $h$ bits and the block index are given by $`O_r(\log(m+1))`$ affine rows. Group the rows into constantly many groups of at most $`\lfloor(\log_2 m)/2\rfloor`$ for $`m\ge4`$. Within each group, XOR the inputs with identical column pattern once per pattern, then combine those sums for each output row. There are at most $`\sqrt m`$ patterns, costing $`O(m+\sqrt m\log m)`$ gates per group. Each of $B$ possible block shifts is fixed linear multiplication on $h$ bits at this point, including the identity for zero shift. Selecting the shifted result and applying the requested form fits $`O(Bh^2)`$ additional gates. This is polylogarithmic for the schedule. XOR costs constant in the given basis. Thus a single label fits $`O_r(m)`$, with finite small widths absorbed. The singleton labels are projections.

**Locality two.** I rechecked the [first trace](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md#a-graph-with-local-tests-for-valid-words) and [two-input conversion](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md#characterization-of-every-mutual-pair). The necessary interface is a valid zero source and explicit binary maps and label, with input width plus gate count $`D=O_{K,r}(m+C_r(m))`$. Each mutual edge is first subdivided between trace hubs, growing one trace prefix beside a full trace and then erasing the other. Gate checks and opposite output pins determine each prefix by induction. The full side certifies the edge. Hub flags retain the old directions. Two registers and a unary clock use $O(D)$ bits. Individual failure tests and each step are constant-depth local functions. No conjunction over all tests becomes a step input.

The second conversion uses slots indexed by the **constant depth of those functions**. I checked the possible spurious incidences. A failed-test triple updated by $`(a,u,v)\mapsto(b,a\land\neg v,u)`$ in both maps forces $`u=b\land\neg u`$ across a mutual pair. Thus the failures and registers vanish at both ends. The blank word is a loop before translation. Any other incident word has a single active slot. Along a transition, copied inputs and opposite-side gate updates force the true shifted traces layer by layer. At the middle, copying on opposite sides fixes both input vectors before the two regeneration tests. A new source feeds the old zero hub, making it internal. The nonzero hubs retain exactly their old flags. Interior states have both incidences. Moving the masked label to the first pin and translating the new source preserves the required bit. The number of slots is constant, each with $O(D)$ data and guards, and each output reads at most two names. This gives one answer per surviving physical endpoint in all components.

**Outer DAG.** Take one common width $`M\ge m`$ bounding all these templates. Pad with zero outputs in both maps. Any vertex with a nonzero padding bit has no reciprocal incidence. Reorder or collapse repeated arguments as needed, adjusting the truth tables. Print the unary header, arities, one-based names, shifted tables and every unused zero, charging $`N_2(M)`$ per description. The compiler is polynomial time on explicit lists. Simulate it for each label, including all variable choices of taps, source masks and constant bits from $X$. The fixed partner DAG itself has a description of polynomial length in its gate count plus input and output lengths. Separate print generation per call, all map and field data, the lists and the old incidence tests together fit the additive polynomial since $Q$ is polynomial in $`m+2^R`$. Only the $Q$ physical copies of the first-bit circuit carry its possibly larger price. This is an upper bound allowing arbitrary sharing and redesign.

For the family conclusion $`C_r(m)`$ polynomial makes $M$ polynomial in $m$. Monotonicity yields $`R\le r(M)`$, so $`F_2(M,R)\le F_2(M,r(M))`$. Finally $`2^R`$ is polynomial in $m$. This uses no uniform computation of the schedule. It proves sufficiency for the two hypotheses together.

## Verification record

* [Splice.lean](Splice.lean) proves exact survival and source validity for arbitrary maps and role filters on the enlarged names. [Columns.lean](Columns.lean) proves mixed-column cancellation and existence of a single odd mask given signs with at least one positive per column. Its parity test is the product of one minus sign per selected row. [Copies.lean](Copies.lean) checks the arithmetic bound on $Q$ given the previous-width failure and bucket bound. The seven printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. The four printed declarations in the pinned [Bank.lean](https://github.com/amcnamara/research-complexity/blob/ec4bed5d04b931fa4f0b88ee57220096652af982/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-agreement/Bank.lean) replay with `propext`. The full graph encoding, transfer of the published list theorem, locality compiler and physical size simulation are hand arguments.
* [checks.py](checks.py) exhausts $3,072$ valid pairs on two bits and tests the exchange for $3,408$ sink choices and $336$ source choices. One representative per mutual graph gives $39$ graphs and $40,839$ partial matchings, including corrupted raw proposals around the prescribed pairs. There are $13,548$ with all projections valid, of which $11,142$ leave at most three endpoints. Among these, $3,744$ have even support and $486$ have three endpoints projecting to one word. The separate sign check tests $29,968$ admissible arrays of replies on three columns and one through four rows. These tests are finite.

Run from the checkout root in Bash with the named Git objects and built sibling Mathlib.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-reciprocal
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-agreement
pin=ec4bed5d04b931fa4f0b88ee57220096652af982
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
unset PYTHONOPTIMIZE
git show "$pin:$parent/Bank.lean" | check_lean_file --stdin
check_lean_file "$here/Splice.lean"
check_lean_file "$here/Columns.lean"
check_lean_file "$here/Copies.lean"
python3 -B -Werror "$here/checks.py"
```

## Attribution and boundary of the verdict

The [earlier port argument](https://github.com/amcnamara/research-complexity/blob/2c19cb0a6267bf9c769c5a59f37f388ea6c69a29/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/paths.md#a-general-fact-about-pairing-ports) already permits adding edges in vacant directions. The growing-cap and label conversions are inherited as linked above. [Buss and Johnson, manuscript pp. 8–9](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/NPSearch/NPSearch.pdf#page=8) use a disjunction of two composition failures in OntoPIGEON. Our unnormalized isolated vertices fail both and are excluded. [Göös et al., v3, Lemma 5, pp. 23–24](https://arxiv.org/pdf/2205.02168v3#page=23) use opposite signed copies and two matchings in a proof-to-query reduction. Their matchings do not supply the charged joint partner DAG on these full prints.

I compared program records and historical matches for reciprocal endpoint pairing, signed matching and common labels. The history index reported staleness and DOI vectors were stale. The offline graph used arXiv release 316 through 25 December 2026, S2AG CS 10 November 2026 with citing years from 2020, July 2026 Crossref links and selected updates. I checked incoming and outgoing records for the [coding paper](https://doi.org/10.1145/335305.335327), [Buss and Johnson](https://doi.org/10.1016/j.apal.2012.01.015), the proof-complexity preprint and its [conference](https://doi.org/10.1109/FOCS54457.2022.00111) and [journal](https://doi.org/10.1145/3663758) identifiers. Older reference lists were incomplete. The [Lee record cited by the compiler](https://zenodo.org/records/25293698) was inaccessible in this check and unresolved in the local citation graph. The locality argument relies on the pinned internal construction. Priority remains open.

The first missing implication for a colour hypothesis alone is production of a suitable reciprocal matching, or another way to ensure joint choice. A separately hardwired answer per print makes the transposition easy but does not yield one charged DAG over all prints. A predicate for checking a proposed pair alone does not provide the two output maps assumed in this theorem. This check gives no verdict on other matching models, on uniform running time, or on a superpolynomial lower bound.
