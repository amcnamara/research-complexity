# Which definitions change the switched count bound?

**PROOF · candidate for independent review · [mass](../../../../../../OBLIGATIONS.md).** The no-extension lower bound survives the addition of all the violation flags and their prefix disjunctions when wrong gate rows are charged. It fails with just binary XOR as the gate basis. Logarithmically many exposed nonlinear bits suffice for polynomial charged mass, whereas an equally small common family of parity readings still forces superpolynomial mass. These are statements about the reviewed CNF. They supply no complexity lower bound for the promised bit.

Use [the fixed input, rules, prediction test and lower bounds](projection.md). The original variables include all lifted switches and activities. Each original term still fixes a complete violation of **one** clause and can refine it with arbitrary literals of both signs. The charged rule additionally prices each wrong table row as a possible source, with the same refinements, and requires an identity on every augmented assignment. Only the substitution rule discards inconsistent settings. In the table $T$ is the number of first-link clauses, $`T=\Theta(n\log n)`$, and $r$ counts names or directions across **all original-source terms**, excluding the charged errors.

| Available definitions | Result on this CNF | Reason |
|---|---|---|
| Arbitrarily many unary gates | Exact old minimum under either rule | Every substituted test is a constant or an original literal. |
| Violation flags and their prefix ORs | $`\Theta(T)`$ substitution mass, $`2^{\Theta(n)}`$ charged mass | [Restrict all gates to zero](projection.md#the-same-definitions-under-both-rules). |
| Binary XOR and constants | $`\Theta(T)`$ under both rules, even with width eleven and at most one helper test on each original term | [Signed differences of shared prefixes](parity.md), including all gate errors. |
| Any definitions with affine exposed bits of common rank $r$ | $`A\ge 2^{\Omega(\sqrt n/(r+1))-O(1)}`$ even with unbounded term width | [Retune the signed functional and keep a common set of blocks](affine.md). |
| Arbitrary definitions of bounded fan-in | Polynomial mass requires and admits $`\Theta(\log n)`$ exposed names in the sense of minimum count | [Elimination (2)](projection.md#three-elimination-tests) and the construction below. |

In particular, fan-in two is the first arity at which some gate basis suffices for polynomial charged mass. For the last row the lower bound allows arbitrary definitions, while the upper bound uses tables of arity at most eight as specified. The number of physical gates is accounted for separately. A polynomial number of gates of small arity does not imply a small joint space of linear readings.

The same conclusions on mass hold if the charged atom is the signed equation $`y_j-g_j`$ times a literal cube. A wrong row is one such term up to sign. The private assignments and both elimination tests for original terms still apply by consistent evaluation. In the flag restriction each equation becomes zero or a negative original violation. The cost of writing out the whole wrong-row basis from one signed equation is bounded by $`2^8`$ under the stated arity cap. We charge literal refinements on equations as well as on original terms.

## Compress the names visible on original terms

The following general transformation supplies the last upper bound. Start with any finite charged identity $`P=1`$ of mass $L$ and width $w$ on a CNF of width at most eight. Take $T$ original violation indicators $`V_i`$ covering the original sources actually used, padding with zero leaves up to $`2^h`$ for $`h=\lceil\log_2 T\rceil`$. We will keep only the $h$ root address bits on original terms, at a cost of

```math
O(T)\ \text{new gates},\qquad O(1+h)\ \text{new circuit depth},\qquad
O(w+h+1)\ \text{width},\qquad O(T(1+h)^2+L(1+h))\ \text{mass}. \qquad (9)
```

The new gates read original bits and other new gates. All old definitions stay. All new proofs below are static equalities of bit functions with real addition. Coefficients remain signed units for signed-unit input lists.

Use a complete binary tree. Each leaf flag $`p_i`$ is defined by the table of $`V_i`$. For node $v$ with children $l,r$ define the nonempty bit $`p_v=p_l\lor p_r`$ and the high address bit $`b_v=1-p_l`$. The remaining address bits $`Z_v`$ are individual three-input multiplexers selecting the corresponding bits of the child address $`J_l`$ or $`J_r`$ according to $`b_v`$. Set $`J_v=(b_v,Z_v)`$, with empty addresses at the leaves. There are $`O(j+1)`$ gates per node of height $j$, giving (9)'s gate and depth bounds by geometric summation. All letters in the next argument denote **assigned** values. Gate definitions can fail arbitrarily.

Write $`Q_v(J)`$ for the sum over descendant leaves of $`V_i`$ times the indicator that $J$ equals the within-node index of that leaf. Put $`E_v=p_v-Q_v(J_v)`$. At a leaf this is a charged table difference. At an internal node let $c$ denote the child selected by $`b_v`$. Then

```math
E_v=(p_v-p_c)+E_c+Q_c(J_c)-Q_c(Z_v). \qquad (10)
```

Selection here means expanding into the two cases with opposite literals of $`b_v`$.

* The first difference is zero if the OR and high-bit gates are correct. Enumerate their four involved bits and charge each nonzero row to one failed gate.
* For the last difference, on each child and leaf the indicator difference between two addresses is a sum of single-bit differences. For a fixed target index, let $`a_j,z_j`$ indicate matches with bit $j$ of the selected child address and of the tail respectively. Then

```math
\prod_j a_j-\prod_j z_j=\sum_j
\left(\prod_{i\lt j}a_i\right)(a_j-z_j)
\left(\prod_{i\gt j}z_i\right).
```

Each nonzero middle difference, with the chosen child fixed, gives a wrong multiplexer row after splitting on the unused input. Refine by the other index matches and $`V_i`$. This costs at most four units per bit per leaf counting both possible signs. Only the gate is needed as a source.
* In the recursive term each node is reached with one path of branch literals. These are refinements, with no branching over unrelated children. Summing $`O(1+j2^j)`$ units per internal node of height $j$ over the tree and at most $`2^8`$ per leaf gives $`O(T(1+h)^2)`$ charged mass, at width $`O(1+h)`$.

At the root write $`p,Q,E`$ for the corresponding bit and sums. Use the full-cube equality

```math
1=Q+E+(1-p)P. \qquad (11)
```

The last summand still appears to read old helpers on original terms. Retain every old error term with its added literal. For an old original term with source $`V_i`$, take the path $`v_0=i,\ldots,v_h`$ to the root and multiply that term and its new literal by

```math
1-\prod_{j=0}^h p_{v_j}
=\sum_{j=0}^h (1-p_{v_j})\prod_{a\lt j}p_{v_a}.
```

This is exact because the root is fixed to zero by that literal. A first zero at the leaf contradicts its defining table on $`V_i`$. A later first zero has a child equal to one, so splitting on the sibling supplies a wrong OR row. Relabel all these terms as gate errors. This uses at most $`1+2h`$ times the old original mass and adds at most $`h+3`$ literals to each term. It proves (9). The only remaining original terms are the positive units of $Q$, which read just the root address. Thus a cheap selector under substitution becomes usable with charged errors **given** the old cheap charged identity. Omitting that premise would leave the factor $`1-p`$ in (11) unjustified.

Apply the transformation to the [binary XOR proof](parity.md) with the first-link sources. We get $`O(T)`$ gates in all, depth $`O(\log T)`$, mass $`O(T\log^2 T)`$, $`O(T\log^3 T)`$ literal occurrences and $`O(T\log^4 T)`$ indexed bits. This also works under substitution by dropping the charged errors. At this exposure budget the [affine bound](affine.md) rules out using only affine readings even if assigned arbitrary circuit implementations. Whether optimal linear mass and logarithmic joint exposure can be obtained simultaneously with charged gates remains open here.

## A one-bit test of the colour rule

After the single-clause work I compared [the published alternating colouring](https://github.com/amcnamara/research-complexity/blob/28ee6294d9d490b7db969c7013bbf7fe0fbf6658/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/compare.md) at `28ee6294d9d490b7db969c7013bbf7fe0fbf6658`. Colour the successive switch and comparison rows of the entire chain alternately, starting red. All forbidden patterns of a constraint inherit that colour. Let $`V_c`$ be the union of colour $c$ violations. Call an input pure if it has only one violation colour. Keep the identity requirement on the full augmented cube, with wrong rows still priced separately. Change just the condition on an original cube $C$ carrying a colour $c$.

**Certification for all helper settings.** Require $`C(x,y)=1`$ to imply $`x\in V_c`$ for every $`(x,y)`$. Discard conflicting literal assignments. The original-coordinate part of a nonempty cube must itself certify $c$. The four-way split in the cited comparison therefore applies before reattaching the very same helper literals. Within one colour the constraints use disjoint blocks, grouping comparisons with the same target. A blocked switch has at least three ports fixed alike after complementing the outputs, with constants included. A blocked comparison group fixes two unequal ports. In each case at most one pair remains to complete in the blocked group, giving at most four old cubes. Thus the lower bounds on original mass divide by at most four, with unchanged helper rank. In particular a single exposed affine helper still leaves exponential mass by (2). The charged XOR upper proof for many readings keeps its original terms by labelling each with its clause colour.

**Certification only at consistent settings.** Now require $`C(x,g(x))=1`$ to imply $`x\in V_c`$. This permits a sharp counterexample even if the sum must equal one for inconsistent settings as well. In just the first link let $`e_s`$ be the parity discrepancy of constraint $s$, including final comparisons. For each colour set $`y_c=\bigoplus_{s\text{ of colour }c}e_s`$ on this link. All internal occurrences and target activities cancel in the combined XOR, and the initial total is odd. Hence

```math
y_{\rm red}\oplus y_{\rm blue}=1.
```

Define only the red output $y$ with a binary XOR tree. The positive literal $y$ certifies a red violation on consistent settings, because odd discrepancy forces an actual failure. The negative literal $`1-y`$ certifies a blue one for the same reason. Their real sum is one on the whole augmented cube with **no error terms**. Mass two is optimal, since pure inputs of the two colours exist by the private assignments in (4). On consistent lifts of those two inputs disjoint sets of terms must each supply mass at least one. Inconsistent settings may swap which colour gets credited. Fixing $`y=1`$ on a pure blue input shows exactly why this certificate fails the previous rule.

This uses a single exposed affine direction. Credit [MASS, equation (2)](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/result.md) at `77d71c52ed51a82868366351b5d57d7dd562aa7a` for the same red parity on pure inputs. Every first-link row output occurs in two consecutive constraints of opposite colours. Thus the red XOR is one plus, modulo two, the XOR of all $`2RM`$ lifted wire bits in that link. Target occurrences occur in pairs and cancel.

A balanced tree needs $`O(T)`$ binary gates of depth $`O(\log T)`$. This order is necessary even for a redesigned single Boolean colour output with free mixed answers. At any switch in networks 2 through 511, prescribe input sum one and both outputs zero in the private construction (4). Toggle either lifted bit of either output. The switch becomes valid and the next row acquires the only failure, in the opposite colour. These pure input pairs force dependence on $`2\cdot510(2m-1)M`$ distinct inputs. A connected fan-in-two circuit leading to one output and using $s$ distinct inputs needs at least $`s-1`$ gates by edge counting, and depth at least $`\log_2 s`$. This is a support bound for a fixed synthetic colour promise. It does not force all those bits to be inspected on any single input.

[colour.py](colour.py) checks all 80 such single-bit changes in a small three-network chain, generating the untouched links and checking both pure assignments against the pinned clause groups. These changes of semantics are distinct from merely agreeing to answer arbitrarily on mixed instances. The global identity constraint has stayed fixed.

## Pricing the scalar bit itself

Now consider an arbitrary partial Boolean function on a printed input $x$, with both values attained. The following distinction is important for an application to the sprint. A labelled sum equal to one even on inconsistent inputs need not give the correct **red part** on those inputs. Suppose instead that the scalar bit $`b(x)`$ must satisfy

```math
b(x)=F(x,y)+E(x,y)
```

for each promised $x$ and **every** setting of all helper bits $y$. Here $F$ is a sum of arbitrary literal cubes and $E$ is a sum of refined wrong rows. Values off promise are free. Write $`U,V`$ for the respective absolute masses, and let $J$ be the minimum scalar literal mass without helpers. The new minimum charges $`U+\lambda V`$ with $`\lambda\ge0`$, recording the gate list separately as before.

**Averaging bound.** Consistency at an input of value one gives $`U\ge1`$. Average over independent fair helper bits, without changing $x$. A term fixing $a$ helper bits becomes one original cube times $`2^{-a}`$. Every wrong row fixes its fresh output. Therefore

```math
J\le U+V/2,\qquad
U+\lambda V\ge
\begin{cases}
1+2\lambda(J-1) & 0\le\lambda\le1/2,\\[0pt]
J & \lambda\ge1/2.
\end{cases} \qquad (12)
```

The second branch is exact by ignoring helpers. With uniform pointwise absolute error $`\eta`$ on promised inputs the same averaging gives the exact unextended approximate minimum for $`\lambda\ge1/2`$, since the error interval is convex. For direct equation atoms the row expansion in [the rules](projection.md) gives a constant-factor comparison at bounded arity. Averaging in (12) works because a scalar cube has no source requirement. In a refutation erasing a wrong row can leave a cube with no violated clause, so (12) does not contradict (5).

**Test on actual promised descriptions.** Take the all-address family of [MASS, wiring projection and all address choices](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/result.md#a-wiring-projection-at-the-same-locality) at `77d71c52ed51a82868366351b5d57d7dd562aa7a`. I use its image statement as a local candidate dependency. At locality two with one other endpoint, $h'$ free addresses of $d'$ low bits each are printed literally, all other bits fixed or copies. The bit is parity of the $`p=h'd'`$ free bits and $`p=\Theta(N)`$ in printed length when $`h'=2^{d'}`$. The calculation that follows only needs this literal projection and parity, with $`p\ge2`$.

Here $`J=2^{p-1}`$. Sum with sign positive on odd words and negative on even words. Every cube pulls back to a cube or zero, so contributes at most one in magnitude, while the bit contributes $J$. Listing the odd words attains equality. Under substitution one exposed helper, the output $`y_*`$ of a balanced binary XOR tree, costs one unit, $`p-1`$ gates and logarithmic depth. Under charging, (12) forces $`V\ge 2J-2`$ even for a one-unit $F$. For $`F=y_*`$ the stronger $`V\ge 2J`$ follows by averaging. The single helper averages to a constant, so the alternating sum comes entirely from the corrections.

An explicit error expansion costs at most $`4J-4`$. Start with the output and repeatedly replace an internal name in the current XOR by its two children. With $a$ current names the new bit minus the old bit vanishes unless that gate is wrong. Fix the other $`a-1`$ bits and the two child bits. Each such choice yields one erroneous output setting, costing one signed unit. The tree has distinct names across the current set. Telescoping from root to leaves costs

```math
\sum_{a=1}^{p-1}4\cdot2^{a-1}=4J-4.
```

Thus the minimum is between $`1+2\lambda(J-1)`$ and $`\min(J,1+4\lambda(J-1))`$ when $`0\le\lambda\le1/2`$. Any inverse-polynomial error price retains exponential scalar mass here. [colour.py](colour.py) checks every augmented assignment through six free inputs, obtaining 4, 12, 28, 60 and 124 signed corrections from two through six. This is a price for requiring correctness under inconsistent settings. A small circuit computing the bit on consistent settings has no such obligation.

## What changed and what was checked

* **Prediction.** The pre-comparison checkpoint predicted multiplicative pullback prices, cheap first failure under substitution and a possible obstruction from inconsistent prefixes. The restriction and the charged XOR proof separate those effects. The common-rank test and charged address transformation were developed later. They were checkpointed before their finite checks.
* **Independent evidence used.** [The original review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) at `5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb` covers the original no-extension bound. Its verdict does not apply to these new deductions. The changed interpolation and moments in (7) need separate review.
* **Checks.** [Hardwiring.lean](Hardwiring.lean) and [Absorb.lean](Absorb.lean) check the elimination and block-support lemmas only. The other proofs are by hand. [check.py](check.py) and [affine.py](affine.py) test the local XOR differences and the changed signed cutoff as described in their notes. [address.py](address.py) checks (10) and the first-zero charge on all 32768 assignments of four source indicators and eleven independently set gates. The root discrepancy is nonzero 16384 times. On the 8192 assignments with exactly one source true, the old identity adding the original units gives (11) exactly. The script separately tests the address telescope through width four.
* **First missing transfer.** In (5) every unit carries a specific clause, including on inconsistencies. No argument forces a separator of the explicit colour promise to provide such an identity, still less to keep a bounded common rank of helper readings. A proposed change of basis that keeps the charged XOR construction cheap cannot inherit the exponential obstruction from the old terms. A separate decision for review is to narrow the gap between the necessary $`\Omega(\sqrt n/\log n)`$ common parity rank and the sufficient $`O(n\log n)`$ at polynomial mass on this fixed family.

Replay the four finite checks and math preflight from the root. [Lean replay](projection.md#formal-coverage) gives the exact toolchain and commands.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensions
for script in check affine address colour
do
  python3 -B "$d/$script.py" || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## Prior comparisons and coverage

* [Göös et al., v3, 22 July 2024, §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10) ask the unary versus integer Nullstellensatz simulation question on CNFs. [Braulov, Filmus and Smal, v1, 22 December 2026, Definition 2.1 and Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise language and report the qualitative Signed versus Weighted Hitting separation, credited to Cavalar, Göös, Riazanov, Sofronova and Sokolov by personal communication. That priority is already assigned. Here the priced objects change with auxiliary definitions. [Potechin and Zhang, ICALP 2024, Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=6) use the linear-functional bound on all weakenings. We change the admissible tests and the functional in (6).
* Parity on this first link is a familiar argument. Replace each switch equality by its parity consequence, keeping the final comparisons. Every lifted bit in the link now appears twice and the total charge is odd. This is a bounded-degree Tseitin contradiction, allowing parallel edges for the lifted pairs. [Filmus et al., ITCS 2024, Definition 2.11, Theorem 3.11 and Proposition 3.12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.48/LIPIcs.ITCS.2024.48.pdf#page=13) and [v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) record linear tree-like parity refutations and their conversion to affine partitions, citing [Itsykson and Sokolov, 2020](https://doi.org/10.1016/j.apal.2019.102722). The linear-size statement here is compared via Filmus et al. I checked the original parity convention but did not locate that precise bound in the journal text. One can see the easy affine partition directly by splitting the constraints into halves, testing which half has odd violation parity, then fixing a complete local pattern at the final constraint. The query is affine because each parity discrepancy is affine. This uses linearly many leaves for bounded width. It does not force small common rank or pay for inconsistent definitions.
* [Brent and Kung, 1982, §V and Figure 5](https://www.ece.ucdavis.edu/~vojin/CLASSES/EPFL/Papers/10-Brent-Kung-82.pdf) provide the parallel prefix construction. [Chew and Heule, SAT 2020, pp. 5–7](https://www.cs.cmu.edu/~mheule/publications/SAT2020-XOR.pdf#page=5) reorder conflicting parity encodings with variable reuse in DRAT. Our calculation charges each local change as signed cubes in one static identity, including at wrong gate settings. It exploits the particular switch order to keep at most five prefix names live.
* For a related removal of coordinate blocks compare [Efremenko and Itsykson, CCC 2025, §§2.1–2.2, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11), citing earlier closure work. Their remaining space excludes independent families outnumbering their support blocks. Equation (8) instead excludes every remaining nonzero projected word of support at most $2t$, paying up to $2t$ blocks per dimension. A single supported direction on one block already distinguishes the conditions at positive $t$. The use here is to choose which raw moments to retain in a signed measure.
* I compared published program evidence, the local archive, semantic matches and primary texts under signed hitting, unary Nullstellensatz, parity extensions and affine tests. The offline sources reported S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026 and arXiv metadata through 25 December. I sampled citation and reference links under the available arXiv and DOI records, including the journal and preprint for Göös et al., both versions of the Hitting comparison and the ICALP comparison. The ITCS DOI and December Hitting preprint lacked resolved S2AG links in those lookups. The local history search warned about staleness, some vectors were stale and a broad title search was stopped in favor of exact identifiers. Personal communications, unindexed work and unresolved editions leave priority open for these quantitative statements. None of these comparisons is an extra premise of the new bounds.
