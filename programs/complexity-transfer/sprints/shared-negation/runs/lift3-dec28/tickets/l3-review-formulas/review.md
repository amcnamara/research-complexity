# Independent check of the formula prefix bound

**Confirmed under the three stated premises.** For the fixed labelled Lift2 ordered split family, write $P=16v$ and $`\ell=\log_2 P`$. At every sufficiently large order, for every separator of size $`s\le P^8`$, every topological ordering of its $k$ NOTs and every $`0\le j\le k`$ meeting the formula hypothesis, one family constant $`\gamma\gt0`$ gives

```math
 2^{k-j}\ge 1+\gamma P/\ell-2\sum_{i=1}^j\lfloor\sqrt{L_i}\rfloor .
```

In particular $`j=\lceil\log_2\ell\rceil`$ and $`L_i\le P^{2-\epsilon}`$ for fixed $`\epsilon\gt0`$ imply $`k\ge\ell-O(1)`$. For $`1\le i\le j`$, after every setting of the earlier NOT outputs, the input of NOT $i$ must admit a monotone AND/OR formula valid on the full port cube with at most $`L_i`$ variable leaves counted with multiplicity. Constants, finite fan-in and arbitrary depth are allowed. The circuit need never compute the descriptions separately.

**Scope.** I checked [the proof](https://github.com/amcnamara/research-complexity/blob/69abc1771c4cc9967053ec15ec55f2b5eab2b547/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-formula-front/proof.md) and [the script](https://github.com/amcnamara/research-complexity/blob/69abc1771c4cc9967053ec15ec55f2b5eab2b547/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-formula-front/faces.py) at `69abc1771c4cc9967053ec15ec55f2b5eab2b547`, the [supervisor's designated revision](https://github.com/amcnamara/research-complexity/blob/60cd8ddfa1018a5a47c825b8236b427170b2b9e7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-001629-interleaving.md#the-input-from-the-positive-restriction). Both hashes match the default pin. Only the whole-block claim without previous pins is in this verdict. The stronger socket recovery, scattered inputs and subsequent supplements are separate.

This returning review follows earlier checks of two outputs, short scores, wider windows and the alternating cover. I knew the brief, the shallow restriction and transcript methods. After freezing I read the earlier host and counting proofs and saw the parent commit title. Before reading the two pinned files I derived the forcing rule and the simultaneous estimate and tested both. My adverse case was a zero assignment that kills all legal rows, followed by a restriction selected using the sampled rows. The following check uses a comparison just at the top and counts a specified set of ties directly.

## One block at a time on the same host

Use the [fixed experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). The constants, graph, split trees, request order, matching and first-core-vertex singleton charge precede every budget and circuit choice. Require deterministic nonuniform acceptance on all supersets of a coherent binary row and rejection on all subsets of a common two-entry table column obeying the local parity tests. Gap answers are free. Count physical binary AND, OR and unary NOT once each, including input complements and shared producers. Inputs, wires, fan-out, constants and depth are free.

Use the pinned parameters with skeleton degree bound $`\Delta`$, expansion $h$ and packing fraction $`\rho`$. Put $`q=2^{32784}`$, $`D=\Delta+1`$, $`A=(4D+2)q^3`$ and $`n=\lfloor P/(160A)\rfloor`$. Take

```math
\begin{aligned}
 \lambda&=\frac{h}{3(1+(\Delta+h)/2)},\qquad
 B=768\lceil\log_2(4P^{14}+2)\rceil,\\[0pt]
 T&=2\max\{4,\lceil\log_2 n\rceil,1+\lfloor B/\lambda\rfloor\}.
\end{aligned}
```

Eventually $`\lceil\log_2 n\rceil\le T\le n`$. By simultaneous induced packing there are $`M\ge\rho n/T`$ disjoint sets at this one scale. For example $`B\le13824\ell`$, $`T\le K\ell`$ for $`K=2(5+13824/\lambda)`$ and $`n\ge P/(320A)`$ eventually, so $`\gamma=\rho/(320AK)`$ works. Also $`M\le P`$.

On the socket graph of each set retain all owner cycles and internal links. For a cut of size $d$ with smaller shore $w$, at most $d/2$ cycles split. Round each cycle by its representative. If the smaller representative count is $a$, then $`w\le D(a+d/2)`$ and $`ha\le d+\Delta d/2`$. Thus every inclusive middle-third cut has $`d\ge\lambda T\gt B`$. The source is connected, has at least four vertices and uses one charged reserved socket.

I checked [the direct map](https://github.com/amcnamara/research-complexity/blob/40cdfd0e51d172679391ac8538b1ddabe8a2018e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) with the [original trees](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set). Give each incident address tuple one permission. Pad omitted links by zero. At the corresponding physical vertex allow zero and, conditionally on the permission, the pattern with ones exactly on its retained cell incidences and the chosen unit incidence if present. The common bit is that tuple's coefficient. Unused tuples have zero coefficients. Even internal parity on each retained tree is feasible precisely for even leaf sum by leaf elimination. This equates coefficient sums at both ends for each edge and address. The unit tree's anchor is one, imposing odd sum at its socket. Unused incidences are zero.

A coherent address choice sets one coefficient per socket and works also at the permission top. A logical column enables precisely the tuples with the required socket parity under one common table of $q$ bits per edge. It cannot work. Weight each allowed tuple's parity by its coefficient and sum. Each cell contribution cancels and the charged socket contributes one. Thus all-positive blocks give a physical row. One negative block makes the combined binary affine system inconsistent. Summing a contradictory set of its local equations gives equal coefficients at both ends of every edge and local right sides of odd total. Use those coefficients as table slopes. The right sides plus the fixed host charges have even total, so a spanning tree supplies edge offsets with exactly these incidence sums. One common table then covers the whole word. Only the witnesses change. Every physical port is a constant or one permission wire.

A monotone separator of these logical rows and columns with $`g\le P^{14}`$ gates would give a rectangle at each node of its output cone, taking address inputs yielding one times tables yielding zero. The root is full. OR uses a true child, AND a false child, and a differing permission names a violated socket. Empty sinks pose no constraint. Connectivity and at most $2g$ wires give $`S\le2g+1`$ nodes including sinks. The assumed [Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) with [these rectangle rules](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L23-L35) gives rational degree $`d_0\le256\lceil\log_2(2S)\rceil`$. Since $`3d_0\le B`$, the [connected exclusion](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L66-L79) with the [inclusive shore condition](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L23-L27) contradicts this. I checked the statements at the linked revision. The packing and both rational implications remain premises.

## A test needing only the top word

Fix every other block at any positive setting. Read the actual NOT inputs most significant first as a binary word $p$. On comparable inputs it is nondecreasing because at a first difference earlier NOT outputs agree and the current producer is monotone with those constants.

Let $u$ be this word at the block top. Freeze all uses of each NOT output to the complement of its corresponding digit of $u$. AND the frozen output with the frozen producers at positions where $u$ has a one. If $p=u$, the entire cut circuit is accurate and all those producers pass. Otherwise $p\lt u$ and the first differing producer is still accurate and zero. The test therefore rejects every column and accepts exactly the coherent rows tying the top. The chosen exterior fixes the top word before the varying block input is given. The binary charge is at most $`(s-k)+k=s`$ with all original sharing retained, even if the output is itself a NOT.

Here is an integer version of the one-sided covering argument. On one logical block start with its finite set of coherent rows. While a monotone test of size at most $`P^8`$ rejecting every column accepts at least a $`P^{-4}`$ fraction of the remainder, remove the rows it accepts. After $`P^4`$ such steps the remainder shrinks by a factor at most $`e^{-1}\lt1/2`$. There are at most $`2^P`$ distinct rows since each permission has a distinct physical port. Exhaustion would thus give an OR of at most $`(P+1)P^4`$ tests costing less than $`P^{14}`$ eventually, impossible. The uniform law on the final nonempty set works simultaneously for every fixed positive exterior. The probability of a tie is below $`P^{-4}`$.

The pinned proof compares to the largest column word by the [backward guard](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches). It rejects at or below that word on columns and accepts a superset of the tied rows. Its uniform estimate also works. Independent permutations of each edge alphabet at both ends preserve all columns and act transitively on coherent rows. The stated number of copies leaves expected uncovered count at most $`e^{-1}`$ and charges every OR. The pin also gives the greedy alternative used above. All these auxiliary circuits concern individual logical blocks.

## Why the restriction may depend on the rows

Choose one independent low row per block using those laws. A switch chooses that row at zero and the all-permissions word at one. Every port becomes a constant or an uncomplemented switch. This avoids the frozen objection. Setting a switch to zero keeps an entire legal row, whereas zeroing all permissions at a socket can destroy every row.

Fix a face of codimension $c$ and expose its fixed rows first. Start every free coordinate high and lower them in index order. Just before a free step, the exterior is fixed given the history and that step's row is fresh. Thus any $c+1$ specified steps all tie with probability at most $`P^{-4(c+1)}`$ by iterated conditioning. The events may be dependent. For failure on any face the union bound gives

```math
 \sum_{c=0}^M \binom Mc 2^c\binom{M-c}{c+1} P^{-4(c+1)}
 \le P^{-3}\sum_{c=0}^M (2/P^2)^c\lt1 .
```

Fix a successful sample. Every such face now has at least $`1+M-2c`$ distinct words, since the chain is nonincreasing with at most $c$ ties on $M-c$ steps. The initial word supplies the one. This direct count suffices for the assigned inequality. In equation (2) of the pin, $`N_c=2^c\binom Mc`$ counts the faces and $`e_c=\lfloor\log_P(2(M+1)N_c)/3\rfloor`$. Taking $`d=e_c+1`$ makes $`P^{-3d}\lt1/(2(M+1)N_c)`$ and $`e_c\le\lfloor(2+2c)/3\rfloor\le c`$. Both arguments choose the successful cube before deciding which positions to pin.

At each step simplify the next formula on the current cube. A constant needs no pins. In a nonconstant binary tree consider costs to force zero with zeros and one with ones. At an AND use the smaller zero list and concatenate the one lists. At an OR reverse the roles. In both cases the new product of lengths is at most the sum of the child products. A variable starts at one. Binarizing changes no leaf count, and repeated pins of the same sign agree. The shorter list thus uses at most $`\lfloor\sqrt{L_i}\rfloor`$ new switches for formula $i$. This also covers zero leaves.

Once an input to a NOT is fixed, its actual output is fixed on this entire face. Use that complemented bit for the next description, including when many consumers share it. Only one reached setting is used at each step. Full-cube correctness of the descriptions after every earlier setting suffices. Thus $`c\le\sum_i\lfloor\sqrt{L_i}\rfloor`$ and the words share a prefix of length $j$. They fit in $`2^{k-j}`$ slots. Substituting the lower bound for $M$ proves the claim even if the resulting bound is vacuous. At $j=k$ there is just one slot. At $j=0$ the estimate already guarantees enough NOTs for the specified logarithmic prefix eventually.

Finally $`jP^{1-\epsilon/2}=o(P/\ell)`$ for $`j=\lceil\log_2\ell\rceil`$. The right side eventually exceeds $`\gamma P/(2\ell)`$. Multiplying by $`2^j\ge\ell`$ proves the stated consequence. The order threshold may depend on $`\epsilon`$. The family constant does not.

## Checks and prior work

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-formulas
git show 69abc1771c4cc9967053ec15ec55f2b5eab2b547:programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-formula-front/faces.py | python3 -B -
python3 -B "$d/test_faces.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  for f in Forcing.lean Top.lean
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f" || exit 1
  done
)
```

* [Independent tests](test_faces.py) checked all 168 monotone functions on four switches under all 81 partial assignments, using minimum tree costs. In a four-block example the last low label changes the exceptional label at every earlier step. Of 4,096 samples, 2,744 had all drops on the unrestricted chain but only 2,611 met the tie bound on every face. With all labels one, fixing the last block low makes the other three steps tie. A good first chain alone is insufficient. This tests the selection argument independently of graph hardness.
* The pinned script reproduced 6,866 functions, 87 tight products, 194,481 sample-face chains, 175 joint tails and 39,366 adaptive paths.
* Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked [the tree invariant and forcing result](Forcing.lean) with `propext`, `Classical.choice` and `Quot.sound`. [The top test](Top.lean) uses `propext` and `Quot.sound` for `tie` and `charge`. It takes monotonicity of the frozen producers against top, accuracy under a matching prefix and accuracy of the frozen output at equality as premises. The physical implementation, graph, counting argument and asymptotics remain hand proofs.

[Sheshadri v2, Theorem 17 and (35)](https://arxiv.org/pdf/2608.07611v2#page=30) uses directed discrimination on disjoint OR copies and conditions on a common prefix. [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) interprets negations by adaptive monotone queries. [Lift2's earlier review](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/review.md) used bounded-depth descriptions. The present deduction uses one-sided coverage, all faces of a single positive cube and a variable-leaf charge at arbitrary depth.

I searched the program and historical indexes lexically and semantically and checked academic titles and both citation directions for `2608.07611` and its DOI and for `2301.00136` and `10.1007/978-3-030-58150-3_23`. S2AG CS v2 of 10 November 2026 returned zero and one citing records and five and 23 references respectively. Citing years start in 2020. Crossref to arXiv dates to July 2026, arXiv metadata to 25 December. The 26 December OpenAlex update returned two citations for the first preprint. Local history warned of staleness. Coverage and edition matching are incomplete. Priority remains open.

**Remaining test.** Show that arbitrary shared producers admit comparably cheap restrictions on this positive cube, or exhibit a producer needed by a cheaper separator that evades them. Charging the leaves of an unfolded circuit as physical gates would leave that question unanswered.
