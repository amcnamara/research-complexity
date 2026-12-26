# All vertex permutations and faults in the half-clique score decoder

**CHECK verdict — confirmed.** I checked the [one-extra-NOT construction](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/result.md#each-not-has-two-fault-witnesses) and its [alternating rows](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md) at the requested `lb-global-orbits` revision. No hardness premise is needed. The conclusion concerns one redesign of a given circuit, with a reader restricted to the specified data. The other claims at that revision are outside this verdict.

The [review record](../../results/lb-check-orbits.json) gives the frozen test, exposure and eleven source hashes. I previously checked the disjoint ceiling, two native half-clique statements and a multislice bound. I knew the inversion bound and fixed transcript comparisons. My tests asked whether different permutations could jointly reveal the answer and whether either constant could bypass a particular NOT. The independent construction below separates the rank ranges even when every old rank occurs in the upper region.

## Quantifiers and cost

Let $`N=\binom v2`$, $`k=\lceil v/2\rceil`$ and $F$ test for a clique of size at least $k$ on all labelled graphs. Given any exact circuit with $B$ binary AND/OR gates and $q$ unary NOTs, assume $`K=2^q=O(N/\log_2 N)`$. The redesign below has exactly $`q+1`$ NOTs, all $`2K`$ transcripts attained and total size

```math
O\!\left(N^2+K(B+q+1)\right).
```

Count input complements and all other gates once. Wires, constants and fan-out are free. The construction permits arbitrary sharing, depth and nonuniformity. Its integer transcript $T$ reads the inputs of its NOTs in a fixed topological order, most significant first.

For every sufficiently large $v$, the **same** redesign works on every integer weight $`\lceil N/3\rceil\le t\le\lfloor2N/3\rfloor`$. A reader may depend on $t$ and have unbounded size. It receives only an encoding of the weight and every wire

```math
[2T(\pi x)+F(x)\ge a]
```

for all vertex permutations $`\pi`$ and all integer constants $a$. A weight encoding is a function of weight alone, hence fixed on the layer. The tests are free inputs to the reader. The cost above builds just the identity column for the redesigned circuit. Every reader with at most $q$ NOTs errs on at least $`2^b`$ distinct labelled words of that layer, where $`b=\lfloor N/64\rfloor`$.

## The reader argument also proves fault sensitivity

For a fixed $t$, suppose every $b$-bit tag indexes $K$ pairs of graphs

```math
Y_0,\ Z_0,\ Y_1,\ Z_1,\ \ldots,\ Y_{K-1},\ Z_{K-1}
```

on that layer, with answers alternately one and zero. Require the full reader inputs to be coordinatewise nondecreasing in the displayed order. Require graphs belonging to different tags to be distinct. There is no demand that the graphs themselves be nested.

Let a reader have $r$ NOTs and actual NOT-input rank $U$. At two ordered inputs the first differing NOT input can only rise. All previous negated outputs agree and the operations producing that next input are then positive. If the full ranks agree the same argument applies to the output. Thus $`2U+\mathrm{output}`$ is nondecreasing. This proof works for arbitrary DAGs. Being correct on one tag would force $K$ strict increases of $U$ between the two members of its pairs. But $`0\le U\lt 2^r\le K`$ when $`r\le q`$. Selecting an erroneous graph for every tag gives the claimed number of distinct errors. The comparison wires alone determine the order, so seeing all the permutations together cannot help on these sequences.

In both constructions the full identity column is produced by a **positive** circuit independent of the decoder. All $`q+1`$ NOTs are in that decoder. Freeze the output of any one of them to either constant at all uses, keeping the other wires and gates intact. The unchanged column still describes the original $T$. The faulty decoder is now a reader of just that column with at most $q$ NOTs. The preceding argument forces errors for each choice of gate and constant. The reader need never be supplied a recomputed score of the faulty circuit.

## Building the score table and decoder

**Old cuts.** Let $R$ denote the original circuit's rank in any topological order of its NOTs. To compute $`[2R+F\ge 2a+e]`$ for $`0\le a\lt K`$ and $`e\in\{0,1\}`$, substitute the complement of each fixed address bit for the corresponding NOT output everywhere. Keep the binary gates with their original sharing. Start the comparison at the frozen answer if $`e=1`$, and at one otherwise. Sweep the frozen NOT inputs backwards, combining by OR for an address zero and AND for an address one. Up to the first discrepancy in forward order those inputs equal the true ones. At that discrepancy the sweep fixes the right answer regardless of the remaining suffix. Earlier agreements pass it through. Full agreement uses the exact initial comparison. This works for unattained addresses too and costs at most $`B+q`$ binary gates per cut.

**Positive regions.** Mark vertices of degree at least $`k-1`$. Let $H$ mean at least $`k+1`$ marked vertices. Let $A$ mean at least $`\binom k2`$ present edges with both ends marked. On $`H=0`$, $A$ equals $F$, since any $k$-clique requires $k$ marked vertices and all possible edges among them. All these tests are positive.

Let $`r_0\lt\cdots\lt r_{m-1}`$ be exactly the old ranks attained on $`H=1`$. The complete graph ensures $`1\le m\le K`$. The list is fixed nonuniformly. Set $`P=2K-m`$. For the independent construction use

```math
T(x)=
\begin{cases}
J(x) & H(x)=0,\\[0pt]
P+i & H(x)=1,\ R(x)=r_i,
\end{cases}
\qquad 0\le J\lt P.
```

The statistic $J$ below attains every integer in its range and has positive threshold tests. Thus all $`2K`$ ranks occur. For $`0\le d\lt2P`$ the new score cut is $`H\lor[2J+A\ge d]`$. At $`d=2(P+i)+e`$ use $`H\land[2R+F\ge2r_i+e]`$. The latter equality uses only order on the attained list. Cutoffs outside the range are constants. All tests are positive, including an odd local comparison at $`2j+1`$, computed by $`[J\ge j+1]\lor([J\ge j]\land A)`$.

**Decoder.** Begin with one active flag for the interval of ranks $`[0,2K)`$. At each of $`q+1`$ levels, OR the flags ANDed with their respective even cuts at twice the rank midpoint. With a unique live interval this yields its upper-half decision. Feed that bit into one NOT. For every interval gate its flag with the decision for the right child and with the shared NOT output for the left child. Exactly one child flag survives overall. At the leaves OR the active flags ANDed with their respective odd score tests. The bits supplied to the successive NOTs are the digits of $T$ and the output is $F$. There are $`O(K)`$ flags and binary gates altogether in this decoder. This includes $`q=0`$, with two leaves and one NOT.

**Total size.** Prefix threshold tables for $n$ bits need at most $`2n^2`$ binary gates by the recurrence for seeing at least $j$ ones after one additional bit. Tables for degrees cost $`O(v^3)`$, the marked-vertex count $`O(v^2)`$, and the marked-edge count including its indicators $`O(N^2)`$. The statistic below uses one more table on $`O(v^2)`$ degree indicators. Share every table. The $`O(K)`$ new tests use at most $`2K`$ frozen copies and $`O(K)`$ additional gates. This proves the stated total without charging any new negations outside the decoder.

## Independent graph construction

Write $`w=v-k`$, $`h=\lfloor v/32\rfloor`$ and $`s=\lfloor7v/16\rfloor`$. For large $v$ we have $`s+h\le k-2`$ and $`2K\le h^2`$, the latter because $`K=o(N)`$. Use a clipped sum

```math
D(x)=\sum_{i=1}^v\sum_{a=1}^h [\deg_x(i)\ge s+a],\qquad
J(x)=\min\{P-1,\max(0,D(x)-kh)\}.
```

Each nontrivial threshold of $J$ is just a shifted threshold of $D$. It is invariant under all vertex permutations.

Partition the vertices into a core of size $k$, a set of $h$ adjustable vertices and a remaining set of size $`w-h`$. Choose two designated core vertices and a fixed subset of $s$ core vertices containing both. In every row, each remaining vertex may join only this subset. Force two edges from one remaining vertex to the designated pair. Among the other $`(w-h)s-2`$ slots reserve $b$ disjoint pairs. For each tag, include exactly the edge indicated by each of its bits in its respective pair. These common slots make different tags distinguishable on labelled inputs. The reader never receives the tag.

**Low rows.** Choose $`0\le j\lt P`$ and either answer. Fill the core completely for a yes, omitting only the edge between the designated vertices for a no. Split $j$ as a sum of $h$ integers $`a_i\in[0,h]`$, possible since $`j\le h^2`$. Adjustable vertex $i$ joins exactly $`s+a_i`$ core vertices. The outside vertices are independent. Exactly the core is marked. The two forced edges compensate for the missing edge in the no case. The core contributes $`kh`$ to $D$, the adjustable vertices contribute $j$, and the remaining vertices contribute zero. Thus every permutation gives $`T=j`$ with the chosen answer.

**Final negative row.** Enlarge the core by one adjustable vertex. Take all edges of this larger core except two disjoint edges. Allow each of the other adjustable vertices to use the same $s$ core neighbors as the remaining vertices. Leave the outside independent. Exactly $`k+1`$ vertices are marked. Removing any one leaves at least one missing edge, so $`F=0`$. Under every permutation $`H=1`$ and $`T\ge P`$. The old ranks on these graphs need not agree across permutations.

**Exact weight.** Every integer in the following common interval can be realized by filling the appropriate number of unused slots.

```math
\binom{k}{2}+h(s+h)+2+b \le t \le \binom{k}{2}-1+ws-b .
```

For the low rows these are the worst mandatory count and the least capacity, respectively. For the last row the available interval begins at $`\binom{k+1}{2}+b`$ and ends at $`\binom{k+1}{2}-2+(w-1)s-b`$. The lower endpoint fits since $`h(s+h)+2\ge k`$ eventually, and the upper endpoint has slack $`k-1-s`$. There are enough pairs because $`(w-h)s/N\to105/256`$ and $`2b/N\to1/32`$. Dividing the common endpoints by $N$ gives limits $`151/512\lt1/3`$ and $`43/64\gt2/3`$. The strict margins absorb all rounding for either parity of $v$.

For each tag take $`Y_i`$ from the low yes row of rank $i$, for $`0\le i\lt K`$. Use the low no row of rank $`i+1`$ for $`Z_i`$ when $`i+1\lt K`$, and the final negative row for $`Z_{K-1}`$. In every column the scores are $`1,2,\ldots,2K-1`$ followed by a value at least $`2P\ge2K`$. These are precisely the simultaneous inequalities needed by the reader argument, including when $`K=1`$. For $`m=K`$ the last row supplies the descent that would be missing from the low rows alone.

## Checks specific to the pin

The parent uses a different invariant, summing positive degree excess above $`v-1-h`$ and truncating at $L$. I checked the following possible failure points.

1. **Simultaneous permutation order.** Among the $k$ core vertices the pin reserves two with no outside neighbors. Its $h$ special vertices have $`w-h+c_i`$ outside neighbors, where $`0\le c_i\le h`$. Their degree excess is exactly $`c_i`$. The $`a=k-h-2`$ ordinary core vertices have from one to $`w-h`$ such neighbors, so none adds excess. Only ordinary vertices can lose a core edge. The outside degrees are at most $`k-2`$. Exactly the core is marked, the answer has the prescribed value, and all permutations retain the same rank on every low row.
2. **Multiplicity.** After $a$ mandatory slots the $`a(w-h)`$ ordinary slots can accommodate $b$ disjoint pairs, since $`a(w-h)/N\to225/512`$. Forcing one per pair permits all weights from $`\binom k2+hw+a+b`$ through $`\binom k2-1+(k-2)(w-h)-b`$. Their limiting fractions are $`19/64`$ and $`45/64`$. Each tag therefore supplies distinct labelled words on every required layer. This counts words even if two belong to the same orbit.
3. **Occupancy and the odd cut.** If $`m\lt K`$ the parent uses the disjoint ranges above with $`L=P-1\ge K`$. If $`m=K`$ it instead uses $`L=K`$ and shares rank $K$ between the top low row and the bottom high row. All ranks are attained in either case. In the shared case put $`J_*`$ for its truncated statistic. At cutoff $`2K+1`$ the prescribed wire is

```math
[2R+F\ge1]\land\bigl(H\lor([J_*\ge K]\land A)\bigr).
```

On the low side, where the second factor is one the first is automatic because $`A=F=1`$. On the high side the first factor is exactly the desired answer at this cut. Dropping it would let a high no word of old rank zero pass. Lower cuts through $`2K`$ accept the high side automatically and use the local score otherwise. Higher cuts starting at $`2K+2`$ require the high side and shift the old cutoff down by $`2K`$.

4. **Fault witnesses.** The pin realizes both answers at both ranks $`K-1,K`$ on each layer. The two codes are bitwise complementary. Forcing a NOT output to zero on the yes row with that input digit zero kills both child flags. Forcing it to one on the no row with input digit one keeps the lower interval live alongside the true path. All its rank midpoints are below the true rank. Their tests therefore keep the shared decision high and propagate a lower leaf whose odd cut succeeds. Thus the direct witnesses agree with the independent reader argument.

## Prior work and verification

The necessary direction of [Markov's inversion theorem](https://doi.org/10.1145/320941.320945) gives the drop bound. See also [Blais et al., p. 2](https://cs.uwaterloo.ca/~eblais/assets/pdf/few_negations.pdf#page=2). [Fathi v1, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) gives the frozen comparison. I also checked the [earlier local comparator](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md). The extra work here is realizing enough ordered rows simultaneously in every vertex-permutation column on each layer, filling the rank range and checking physical signal replacements.

Priority is open. I compared the shared program index, public source text and academic records. Semantic searches had lexical fallback on stale shards. The S2AG CS snapshot of 10 November 2026 linked 11 citing works to Markov and had no resolved entry for Fathi. Crossref links run through July 2026 and arXiv updates through 25 December. I used the indexed Fathi text and the Blais et al. statement of Markov's theorem when the direct web fetches failed.

| Evidence | Coverage |
|---|---|
| [Readout.lean](Readout.lean) | A register program allows arbitrary reuse. `bound` and `ordered` check the NOT-input rank and order for the actual gate sequence. Given the tagged rows, `miss` and `errors` give an injection into erroneous words. `stuck` replaces the specified NOT by a constant without renumbering subsequent registers. |
| [Encode.lean](Encode.lean) | `compareFrozen` verifies the cut for arbitrary dependent NOT histories at a fixed input. `active` and `transcript` verify the packed NOT inputs and final answer for the live intervals of the decoder given valid tests. |
| [graphs.py](graphs.py) | Capacity at 99,841 orders, 452,302 row budgets covering every central weight at orders 160 and 161, and 594 concrete tagged graphs before and after permutation. |
| [decoder.py](decoder.py) | 6,048 frozen comparisons, 667,880 endpoint and compression cases, 2,044 intact scores, and 90 single faults through nine NOTs. |

The pinned chain checks passed, as did the pinned occupancy and fault tests for 274 high-side supports and 182 faults. Lean 4.19.0 at zero trust reports `propext` and `Quot.sound` for the eight printed review theorems, with `Classical.choice` additionally for `miss`, `errors` and `stuck`. No `sorryAx` appeared. The graph arguments, asymptotic room, identification of the register inputs with comparison wires and physical gate counts are hand proofs. The result gives an obstruction for the specified score interface after redesign. The given source itself has only $q$ NOTs with raw edge access. Reassess if a reviewed source or the interface changes.

### Replay from the repository root

```sh
set -eo pipefail
t=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets
d=$t/lb-check-orbits
pin=7a8bca6f263f14e0f60292f762b636d20254eb9e
python3 -B "$d/graphs.py"
python3 -B "$d/decoder.py"
git show "$pin:$t/lb-global-orbits/chain.py" | python3 -B -
git show "$pin:$t/lb-global-orbits/votes.py" | python3 -B -c '
import sys
scope = {"__name__": "check"}
exec(sys.stdin.read(), scope)
scope["faults"]()
scope["high_support"]()'
(
  cd lean
  for f in Readout Encode; do lean --trust=0 -DwarningAsError=true "../$d/$f.lean"; done
  for f in Chain Votes; do
    git show "$pin:$t/lb-global-orbits/$f.lean" | lean --trust=0 -DwarningAsError=true --stdin
  done
)
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```
