# What the simultaneous premises buy

Use the [three-block CNF](product.md) at `0678f4e969e162e882d25e0ae2932376702c2740`, with $`N=\Theta(n^3)`$ variables. The short proofs all concern the same formula. This note gives explicit size bounds including arbitrary-width lower bounds. Logarithms are base two.

**Candidate comparison.** Ordinary reversible Resolution has a polynomial size proof of width at most 14. With exact terminals its minimum size is $`2^{\Theta(n)}`$, even allowing unrestricted width. Now allow an extra rule deleting $r$ identical copies together, for any integer $`r\ge2`$. No rule introduces a free batch. Require $`1\le c\lt r`$ empty clauses at the end and every other clause a weakening of an input clause. Writing $`M_r`$ for minimum size with this rule,
```math
\log M_r=\Theta(\log n+\min\{n,\log r\}). \qquad (6)
```
The constants are uniform in $r$. A polynomial modulus gives polynomial size. Arbitrary polynomially many such modular proofs can coexist with the exponential lower bound for exact terminals.

## Conventions and lower bounds

Identify a clause with its falsifying cube $U$. A split replaces it by its two extensions on a fresh bit and a merge reverses this. Premises are consumed. Arbitrary input multiplicities are allowed, with no free Copy. An ordinary proof may leave arbitrary clauses beside an empty one. Exact terminals permit only weakenings there. We allow any positive empty multiplicity in that lower bound and produce exactly one for the upper bound. This covers [Göös et al. v3, §6.3](https://arxiv.org/pdf/2205.02168v3#page=27) and [Alekseev and Gaevoy, Definitions 9, 17–20 and §5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.8/LIPIcs.ITCS.2026.8.pdf#page=7). The deletion convention is [Li, Pires and Robere, Definitions 11 and 33](https://doi.org/10.4230/LIPIcs.ITCS.2024.74). Import of an input weakening, if allowed, counts as a new source occurrence.

Count individual premise and conclusion occurrences, including empty clauses. Each split or merge costs three, a deletion costs $r$. Upper bounds also account for the starting occurrences. An explicit name at constant width costs $`O(\log n)`$ bits, with another $`O(\log(2+s))`$ bits for a position in a size-$`s`$ proof. Summing the sizes of all boards costs at most a quadratic factor here. The log orders and polynomial versus exponential conclusions hold under these conventions.

**No deletions.** Sum the cube indicators on each board. Splits, merges and excluded middle preserve this sum. Cancel a returned catalyst and untouched clauses. From input occurrences and imports subtract the final weakenings. The result is exactly $c$ on every assignment. Dividing by $c$ gives a real identity whose support and mass are at most the charged occurrences. Even when counting just rules, each net endpoint change is charged by some premise or conclusion. Thus [the two alternatives in (1)](product.md) force size $`2^{\Omega(n)}`$. This argument allows arbitrarily wide intermediate clauses. It also rules out a cheap **catalytic** exact terminal proof. If a deletion is used, at least $r$ occurrences are spent. In particular these two cases give the lower bound from the minimum in (6).

**Many required inputs.** There are $`n(n+1)/2`$ assignments with pairwise disjoint sets of violated clauses. Construct them before XOR.

* On $P$ choose a different starting vertex for each assignment. Set a path from there to the apex false and everything else true. Only the chosen implication fails.
* On $B$ choose a different ordered left-right pair each time. Use every hole. Match the other $n$ left ports bijectively, sending the extra port to the selected hole. Only the selected pair has a mismatch.
* On $A$ take all layer counts equal to $n$. The first link has $2n+1$ left ports and $2n$ active right ports. Choose different ordered pairs as above, plugging the other left ports bijectively into the active right ports. Balance every other link by a bijection of active ports. Use monotone cuts for all these choices, with inactive ports identically zero.

Choose any lifted preimage per assignment. A lifted violation always fixes its own original violation. A refutation must use a violated input on each assignment by soundness, so it must touch $`\Omega(n^2)`$ inputs even allowing deletions. This gives the other term in (6). It also makes the Resolution and unary SA upper bounds sharp in step or unit order when input storage is excluded.

## Building the reversible proofs

**From identities to lists of moves.** Let $[U]$ denote a formal basis vector, with $[1]$ for the unrestricted cube, the empty clause. Put
```math
\sigma(U,x)=[U]-[Ux]-[U\bar x].
```
Any integral vector of cubes through width $d$ that evaluates to zero is a linear combination of these split vectors. Replace $`[U\bar x]`$ by $`[U]-[Ux]-\sigma(U,x)`$ repeatedly. The remaining positive monomials cancel by uniqueness of multilinear representation. This uses fewer than $`2^d`$ split occurrences per unit of initial mass and no larger width. For binary input, the same bound per **listed term** counts weighted instructions, carrying its coefficient without expanding into copies.

If a desired initial board minus a desired final board is such a combination, each positive unit denotes a split and each negative unit a merge. Reserve as a catalyst all premises of these moves. Every move can be performed in order from this augmented initial board, and the net equation restores the entire catalyst at the end. No free catalyst will be used in the final constructions.

**Ordinary proof.** Apply this calculation to the signed expansion in [equation (3)](product.md#one-formula) after XOR. Start with the positive input occurrences from $B$ and end with the negative ones, the $2n$ slack cubes and one empty clause. The calculation gives $`O(n^2)`$ moves and a returned catalyst of $`k=O(n^2)`$ occurrences, all through width eight. Take $`k\ge1`$ by adding a harmless returned copy if necessary. A negative source coefficient simply puts that source on the final board.

Here is the Copy simulation specialized from [Alekseev and Gaevoy, Theorem 21 and Lemma 22](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.8/LIPIcs.ITCS.2026.8.pdf#page=9). For any derived pyramid cube $V$ through width six, $k$ copies of $V$ can yield $k+1$ copies, using $`O(n^2)`$ more occurrences.

1. Split each copy to obtain one specified catalyst cube intersected with $V$, parking the unused siblings. Split the positive input occurrences of $B$ to require $V$ too.
2. Perform the catalytic moves intersected with $V$. Variables are disjoint, so every split is still legal. The empty clause gives one new $V$.
3. Restore the original $k$ copies from the returned catalyst and parked siblings by undoing the first splits. Additional outputs may remain.

Maintain $k$ copies of each fact in the lifted pyramid Resolution proof. Inputs can be placed on the initial board. To consume a derived fact in a tree of that proof, first gain $k$ copies by repeating the preceding operation $k$ times. Form each leaf by splits and use the tree merges on $k$ parallel copies. There are $`O(n^2)`$ tree leaves in total. The resulting proof costs $`O(n^6)`$ occurrences and has width at most 14. All inputs for future steps may be set aside from the start. This also verifies the two input hypotheses for the nonterminal intersection of [Theorems 24–25](https://doi.org/10.4230/LIPIcs.ITCS.2026.8), via their catalytic form. The terminal version requires its own terminal input.

**Exact terminals.** Use the same split calculation on [equation (2)](product.md#one-formula) in unit copies. There is a catalytic conversion from the positive inputs of $A$ to one empty and the negative inputs of $A$ in $`O(2^n n^3)`$ occurrences including the catalyst. Obtain one extra empty per catalyst occurrence by running that many independent copies of the ordinary proof, keeping all their outputs. Split those empties to the required catalyst, retaining the siblings. Run the conversion, restore the borrowed empties and reverse all the ordinary proofs, which use only splits and merges. Their restored initial clauses are legal terminals. This leaves one empty and only input clauses. Width stays at most 14, and the cost is $`O(2^n n^9)`$.

**Deletion of $r$ copies.** Use the binary list of (2) directly. In the free abelian group on cubes it gives
```math
\sum_i w_i[U_i]-[1]=\sum_j h_j\sigma(V_j,x_j).
```
Both lists have $`O(n^3)`$ entries with $O(n)$ coefficient bits. Start with the least nonnegative residues of the $`w_i`$ as input multiplicities. For each nonzero residue $a$ of $`h_j`$, supply $r$ copies of $`V_j`$ and split exactly $a$ of them. To supply the batch, run $r$ identical copies of the ordinary proof, delete all output batches except $r$ empties, then split the empties identically to $`V_j`$ and delete sibling batches. This implements the introduction in [Alekseev and Gaevoy §5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.8/LIPIcs.ITCS.2026.8.pdf#page=14) using only the permitted deletion rule. It costs $`O(rn^6)`$ per batch. Start the ordinary copies with their own input occurrences, separate from the reduced weights.

Every current multiplicity is nonnegative. After the splits, the formal vector is congruent to $[1]$ coordinate by coordinate modulo $r$. Delete complete batches to leave exactly one empty. This costs $`O(rn^9)`$ occurrences at width at most 14, uniformly for composite moduli too. Use the exact proof instead when cheaper. The two upper bounds and the earlier lower bounds prove (6). All these lists can be generated in time polynomial in the explicit input and output budgets, using binary arithmetic for residues.

## Compatible modular Sherali–Adams proofs

There is also an algebraic strengthening of [the earlier modular test](../ge-synth/modular.md). For **each** $`r\ge2`$ we obtain a nonnegative violation list equal to $`1+rJ_r`$, where $`J_r`$ is a nonnegative integral sum of literal cubes. The violation coefficients reduce coordinatewise to **one common binary proof** modulo $r$, extending that proof by zeros on unused refinements. Degree is at most ten and unary cost including the full slack is $`O(rn^4)`$.

Let $`a_i`$ be the least nonnegative residue of $`2^i`$ modulo $r$. Then $`a_0=1`$ and $`a_i=2a_{i-1}-r b_i`$ for $`b_i\in\{0,1\}`$. Replacing the powers in (2) by these residues gives
```math
\sum_{i=1}^n a_{i-1}(C_{i-1}+n-2C_i)+a_n(C_n-n)
=1+r\sum_{i=1}^n b_i(n-C_i).
```
For each carry add $`r C_i`$ times the violation expansion of (3). The corresponding slack inside the sum becomes $`n+C_i J`$. Each carry now costs $`O(rn^3)`$ units including all $2n$ activity factors used to multiply the matching proof. In the resulting list, each negative occurrence has magnitude at most $r$. Add $r$ copies of its cube to both sides, making the occurrence nonnegative and adding the cube to $`J_r`$. This preserves all residues. The largest raw product uses one activity and four matching bits from disjoint blocks. XOR therefore costs at most 32 preimages, and full expansion into ordinary literals before collection costs at most a further $`2^{10}`$ per occurrence. Products are multilinear with disjoint factors, so the equality holds formally after ordinary expansion. The construction is polynomial in $n$ and the **value** of $r$.

This uses [Li, Pires and Robere, Definitions 16 and 26](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) with target constant one. Compare [Alekseev and Gaevoy, Theorem 37](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.8/LIPIcs.ITCS.2026.8.pdf#page=18). Their proof uses $c+J$ on the right, while the display in Definition 33 places positive slack on the left. We use the former throughout. The charged nonnegative lists may differ with $r$. A single short exact lift is excluded by (1).

## Query costs

Let $S(F)$ return the index of any violated **lifted** clause on an arbitrary assignment to the $N$ bits of this formula. There is no promise on cut consistency. The query reduction computes the target coordinates and decodes **every** valid answer by decision trees. Charge maximum depth plus log target length. For the table, take each entire pointer as one coordinate, as in the proof of [Göös et al. v3, Theorem 7](https://arxiv.org/pdf/2205.02168v3#page=21). Proof costs for their characterizations are the minimum of degree or width plus log size. We obtain

| Formulation of $S(F)$ | Cost | Reason |
| --- | --- | --- |
| PLS, PPADS, SOPL | $`\Theta(\log n)`$ each | Short Resolution, unary SA, nonterminal reversible proofs |
| PPAD, EOPL | $`\Theta(n)`$ each | Exact unary and exact terminal costs |
| $`\mathrm{SOL}_r`$, $`\mathrm{EOPL}_r`$ for each fixed $`r\ge2`$ | $`\Theta(\log n)`$ each | Modular SA and deletion proofs |

**Separate pointer bits.** With a separate tree for each bit in [Definition 4](https://arxiv.org/pdf/2205.02168v3#page=12), the PPAD and EOPL bounds shown here become $`\Omega(\sqrt n)`$ and $O(n)$. The cheap rows keep their orders. See the [direct endpoint calculation and separating example](pointers.md) for the corrected accounting.

The first two lines use [Göös et al., Theorems 3 and 6](https://arxiv.org/pdf/2205.02168v3#page=8) and the Resolution characterization recalled there. Theorem 6 pairs Resolution with unary SA for ordinary reversible proofs and with **unary NS** for terminals. This agrees with the second bullet of Theorem 14. The repeated unary SA in the sentence after those bullets would fail on this family.

In particular [Theorem 7](https://arxiv.org/pdf/2205.02168v3#page=21) takes an End-of-Line formulation on $m$ nodes of depth $d$ to unary NS of size $`m2^{O(d)}`$ and degree $O(d)$. Hence $`\log m+d=\Omega(n)`$ even allowing a trade between the two costs. Conversely the degree-eight unit expansion gives depth $O(1)$ on $`2^{O(n)}`$ nodes. The [terminal correspondence in Theorem 9](https://arxiv.org/pdf/2205.02168v3#page=27) has polynomial size overhead with the same exponential dependence on depth in the reverse direction. Replacing node count by encoded input length affects the logarithmic cost by at most a constant factor. These are formulation bounds, with no claim of a linear lower bound on local depth alone.

The last line uses [Li, Pires and Robere, Theorems 27, 32 and 34](https://doi.org/10.4230/LIPIcs.ITCS.2024.74). Their proof-to-formulation directions allow polynomial size and depth linear in degree or width at fixed modulus. We use one empty clause for deletion and no imports. Counting all board configurations still gives polynomial size. The cited query results are for fixed moduli. Equation (6) for growing moduli concerns proofs. At constant proof width, even reading logarithmically many output bits at constant depth each gives logarithmic whole-pointer depth. For any of the cheap formulations the target has polynomially many answer labels in its input length. The decoders for all labels together have to cover the pairwise disjoint answer sets above, and each depth-$`d`$ decoder has at most $`2^d`$ leaves. This proves the logarithmic lower bounds.

The query separation for SOPL intersected with parity against PPAD is already [Li, Pires and Robere, Theorem 39](https://doi.org/10.4230/LIPIcs.ITCS.2024.74). Here the same CNF admits all these fixed moduli **and** a polynomial-bit degree-eight integer proof. No field degree lower bound could witness its unary hardness, since (2) reduces in every field. These statements concern black-box classes only.

## Verification

[The replay](transfers.py) checks a six-bit guarded Copy operation at $n=2,3$. It returns 867 and 4,386 catalyst occurrences respectively, with net gain one in each case. It verifies the integral split expansion on the two binary lists and the batch calculation modulo 2, 3, 4, 5, 9 and 17, starting each batch at the boundary of $r$ supplied empties. It checks 72 nonnegative modular identities before XOR with $`2\le n\le5`$ and $`2\le r\le19`$, including congruence to the original list, and the lifted identity at $n=r=2$. It does not build the whole repeated nonterminal generator or enumerate query formulations.

[Lean](Residues.lean) verifies the integer carry telescoping, the slack substitution and the single-coordinate batch removal given the congruence. Axiom reports for `carries`, `replace` and `prune` use only subsets of `propext`, `Classical.choice` and `Quot.sound`. Move scheduling, bounds, constructions and external correspondences remain hand proofs or cited inputs. Use the [same toolchain](product.md#controls-and-scope).

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous
python3 -B "$d/transfers.py"
file="$PWD/$d/Residues.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file")
```
