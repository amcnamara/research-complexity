# Checking the cost of direct block access for exact decision

**Confirmed in both directions under `merge`.** I checked the [resource statement](../mag-merge-mixing/result.md#matched-costs), [lower proof](../mag-merge-mixing/lower.md) and [upper proof](../mag-merge-mixing/upper.md) of `mag-merge-mixing` at `584f270cc5aa0108cfe9d90b2cfc9d8d01c32570`.

Write $`N=2^n`$, $`s=n^2`$, $`\ell=\log_2 s`$, $`H=s\ell`$, $`B=2^m=\Theta(s^2\ell)`$ and $`L=N/B`$. All logs below are binary. Let $Y$ consist of tables on $n$ address bits computed with at most $s$ paid gates. Binary AND, binary OR, unary NOT and each constant cost one. Wires, input references, output choice and fanout are free.

The outer circuit is a fixed nonuniform DAG of arbitrary one-bit gates. It decides membership in $Y$ on all inputs. Each gate reads raw table bits in at most $r$ prefix blocks, plus earlier answers without a block limit. There is no other computation. Count each physical gate once and every input pin with multiplicity. For integer $`1\le r\le B`$ put

```math
F=\frac{\ell}{\log(1+r/s)},\qquad G=\frac{\ell}{\log(2+r/s)}.
```

| Resource at arity $`O(B)`$ | Necessary | One simultaneous construction |
|---|---|---|
| Gates $Q$ | $`\Omega(LF)`$ | $`O(LF)`$ |
| Pins $W$ | Even raw pins cost $`\Omega(NG)`$ if $`Q=O(LF)`$ | $`O(NG)`$ including earlier answers |
| Gates per longest path $J$ | $`\Omega(n/\log n)`$ | $`O(n/\log n)`$ |

All constants are uniform in $r$ for fixed size-scale and arity constants and, where used, a fixed gate-budget constant. Only the decision bit is required.

**Prior exposure.** I previously checked the deterministic affine, depth, error, linear De Morgan, capped cut, balanced affine, menu, incidence projection and hybrid statements in this run. I knew sparse patches, the parity incidence comparison, shared cuts, transcript arguments and the distinction between decision and full projection recovery. I had no recalled proof of this tradeoff. The freeze records the adverse test. My main concern was that a few mixed gates or concentrated scans might suffice once earlier answers could be reused. I tested simultaneous variations on many blocks, and counted all candidates on fixed pins in the converse.

## Independent lower comparison

Here is a proof of the requested orders using 64 blocks and a sample of fixed size. This avoids needing the leading constant in the two-block lookup.

### Catalogue and depth

The elementary description of an inner program with two references per gate gives $`\log |Y|\le 3H`$ eventually. For the upper construction the sharper bound $`H+O(s)`$ also holds. Visit gates backwards from the output in a fixed pin order. With $j$ reachable gates, $`j-1`$ of at most $`2j`$ references discover new gates. Use a flag per pin, constant space per type, and at most $`j+1`$ explicit references of length $`\lceil\log(n+s+1)\rceil`$. Discovery order gives the new names. Include the length and the raw-output case.

If $b$ raw bits do not affect the decision, the nonempty positive set has at least $`2^b`$ tables. Thus at least $`N-3H`$ positions must affect it. At arity at most $`cB`$, the output cone has at most $`(cB)^J`$ distinct raw inputs. This proves the depth bound independently of the other resources.

### One set of blocks with two simultaneous cost bounds

Assume $`Q\le C LF`$, with $`C\ge1`$ fixed. This is the pin hypothesis. For the gate lower bound take $`C=1`$, since larger counts already suffice. Let $`W_0`$ count raw pins. At each block count its distinct direct readers and its raw pins. The sums are bounded by $`Qr`$ and $`W_0`$ respectively. At least half the blocks have both counts at most four times their respective global averages, by discarding the two heavy sets.

Join two blocks if one gate directly reads both. There are at most $`Qr^2/2=o(L^2)`$ edges, uniformly since $`F=O(H)`$, $`r\le B`$ and $L$ dominates every polynomial in $n$. A uniform set of $`q=64`$ distinct remaining blocks has an expected $`o(1)`$ edges. Fix one with none. Write $A$ for the number of direct readers in their union and $U$ for the total raw pins in these blocks. Then

```math
 A\le4qQr/L,\qquad U\le4qW_0/L.
```

Every gate sees raw data from at most one of these blocks. It can still read earlier answers depending on all of them.

### Varying words and crossing the transcripts

Take any set $S$ of at least $`B s^{-1/4}`$ suffixes. Use words with exactly $`t=\lfloor s/8\rfloor`$ ones there and zeros elsewhere. Repeat a word on all $q$ chosen blocks and put zeros outside them. Each such diagonal table is positive. Indeed $`m\le5\lfloor\log n\rfloor`$ eventually. Make equality indicators for each of at most five chunks of suffix bits by shared partial conjunctions and negations in $`O(n)`$ gates. Each listed suffix costs at most four ANDs and one OR into the result. Mask it by the disjunction of the $q$ prefix equalities, at additional cost $`O(qn)`$ including the final gate. The cost $`5t+O(qn)`$ fits. The word count $R$ satisfies

```math
 \log R=\log\binom{|S|}{t}\ge t\log(|S|/t)\ge H/16.
```

Here $`|S|/t\ge s^{3/4}`$ and $`t\ge s/10`$ eventually. No regularity of $S$ was assumed.

Record the answers at any $k$ gates covering all direct readers of these variable positions. At least $`R/2^k`$ diagonals agree on the record. Choose the word of each block independently from this same class. At an unrecorded gate, every raw pin is fixed. At a recorded gate, the raw pins coincide with those of one class member. Inductively the earlier answers agree on every class member and the mixed input. In both cases the gate agrees too, including the designated output. In particular the circuit accepts every such mixture. This uses exactness, without asserting that a positive answer specifies a local word.

All these tables are distinct. Consequently

```math
 (R/2^k)^q\le |Y|,\qquad
 k\ge\log R-3H/q\ge H/64.
```

Taking all suffixes and all $A$ gates proves $`A\ge H/64`$. It follows immediately that $`Q=\Omega(LH/r)`$, sufficient when $`r\le s`$.

### Fixed-size sampling

For a suffix count its distinct readers across all $q$ blocks. These counts sum to at most $U$, including when some raw inputs repeat. At least half the suffixes have count at most $`D=\lfloor2U/B\rfloor`$. In particular $`D\le8qW_0/N`$. Take $`k=\lfloor H/128\rfloor`$. If $`2D\gt k`$ the desired pin bound follows already, since $`G\le\ell`$.

Otherwise choose a uniform $k$-subset of the $A$ gates. A light suffix is covered if all its readers were chosen. Pad its reader set to size $D$ to get the lower bound

```math
 \Pr[\text{covered}]\ge
 \frac{\binom{A-D}{k-D}}{\binom{A}{k}}
 =\prod_{i=0}^{D-1}\frac{k-i}{A-i}
 \ge \left(\frac{k}{2A}\right)^D .
```

Every sample covers fewer than $`B s^{-1/4}`$ suffixes, since otherwise the crossing argument on those very suffixes forces $`k\ge H/64`$. Count light suffixes against samples, with no independence between suffixes required. Hence

```math
 \frac B2\left(\frac{k}{2A}\right)^D\lt B s^{-1/4},
 \qquad D\log(2A/k)\gt\ell/4-1 .
```

For $`x=r/s`$, the gate budget bounds $`2A/k=O_C(x/\log(1+x))=O_C(1+x)`$. The last step uses $`\ln(1+x)\ge x/(1+x)`$. Thus $`W_0=\Omega_C(NG)`$. For $`r\ge s`$, $`F=\Theta(G)`$ and $`W_0\le cBQ`$ give the outstanding gate bound. For $`r\le s`$ the earlier incidence bound used $`\log(1+x)=\Theta(x)`$. These ranges cover the transition even when $x$ approaches one or grows arbitrarily slowly.

**Check against the pinned lower proof.** I also checked the more economical two-block argument as used for these orders. With the fixed choice $`\kappa=1/8`$ its support exponent is $`1/4`$. The affine row counts have variance at most their mean by sampling distinct positions without replacement. In the shared lookup the group and offset indicators, affine map and two prefix masks cost $`O(s/\ell)`$ in total. The subset tables cost $`O(\ell^2 s/\ell^6)`$. The ratio of stored output width to offset chunk length gives the multiplier $`g/u=1+(7+o(1))\log\ell/\ell`$ on the stored row count in (2), within its slack. This gives more than half of $H$ bits of word choice. For two blocks the sum of squared transcript class sizes counts distinct accepted crosses. The Bernoulli sample in (4) needs independence of retained gates only. The reciprocal logarithm in the averaging step is convex on the stated positive-log range. I found no loss from the excluded adjacent pairs. The verdict concerns the orders in the assignment.

## Checking the simultaneous upper construction

I checked the [routing proof](../mag-merge-mixing/upper.md) by listing which inputs each output digit needs, including on negative inputs. All random choices below are existence proofs for fixed wiring and functions.

### Separate the possible local words

Write $`h=\lceil2H\rceil`$, $`v=\max(s,r)`$ and $`d=\lceil16\ell/\log(1+v/s)\rceil`$. A local word is live if it occurs on some positive table. There are at most $`2^h`$ live words per block. A round of $`4v`$ random parity bins fails on a fixed support of positive even size $j$ with probability at most

```math
 (a/(2v))^a\le 2^{-(j/2)\log(1+v/j)},
 \qquad a=\min(j/2,v).
```

Condition on all but $`2a`$ draws. The probability of the prescribed parity vector for the remaining draws is at most that for zero by Cauchy–Schwarz applied to two independent batches of size $a$. For zero the draws admit a pairing with equal bin names. There are at most $`(2a)^a`$ pairings, each with probability $`(4v)^{-a}`$. For $`j\le2v`$ use $`4v/j\ge1+v/j`$, and for larger $j$ use $`(j/2)\log(1+v/j)\le v/(2\ln 2)`$. Odd weight cannot collide.

For $`j\le s`$, after $d$ rounds sum $`2^{-8j\ell}`$ over at most $`B^j\le 2^{3j\ell}`$ supports at each weight. Above $s$ use monotonicity of $`j\log(1+v/j)`$ and sum $`2^{-8H}`$ over at most $`2^{2h}`$ live pairs. The combined bound vanishes. Choose the tests separately per block, avoiding a union bound over $L$. Splitting bins at capacity $`\lceil B/v\rceil`$ refines the result vector, uses at most $`5v`$ parts per round and retains one occurrence per position per round. The circuit will use the fixed subsets directly.

### From a decision input to one short list

Put $`k=4h`$ for the upper construction. Assign independent color bits to block-word pairs and take a random binary linear summary of the $L$ resulting bits into $k$ bits. For two positives more than $k$ blocks apart the colors agree with probability at most $`2^{-k}`$. Conditional on different colors, the two color vectors collide under the linear map with probability $`2^{-k}`$. The union bound $`2^{2h+1-k}\lt1`$ permits a fixed choice for all positives. Fix one positive representative per summary realized among positives. Every positive then differs from its representative in at most $k$ blocks.

Compute one color per block, then the summary by parallel parity trees. Check that the summary is realized. One gate per block reads the full block plus the summary to flag disagreement with the representative. A separate gate checks local liveness. Combine validity flags and form a list of changed names, with length and overflow. Invalid summaries can use dummy data. Reject invalidity or overflow. Every positive passes these checks. Every surviving input has an exact list, even on a negative.

A list fits in $`w=kn+\lceil\log(k+1)\rceil+1=o(B)`$ bits. Combine $B$ flags per first node, then $`\lfloor B/w\rfloor=\Omega(n)`$ lists per higher node, charging a gate for each bit including the length and overflow. The parity trees use $`O(k(L/B+1))`$ gates. All list nodes together cost $`O((L/B+1)w)`$ gates. Both costs are $`O(L)`$.

### Assignment and actual wires

Let $`M=3\lceil L/r\rceil`$ count **all** buckets from the three permutations, each of capacity $r$. If a short list fails Hall's condition, it has a subset of $j$ names with $`1\le j\le k`$ and fewer than $j$ neighboring buckets. Pad that neighborhood to $j$ buckets. In each permutation the available slots number at most $`jr`$. Bounding the sampling probability without replacement and using independence of the permutations gives

```math
 \sum_{j=1}^k \binom{L}{j}\binom{M}{j} (jr/L)^{3j}
 \le \sum_{j=1}^k (6e^2jr^2/L)^j=o(1).
```

Here $`kB^2/L=o(1)`$. Fix the buckets and one matching for every short list. The list determines all tags consistently. Each tag uses $`b=\lceil\log(r+1)\rceil\le r`$ gates on the list, naming a local member or indicating no assignment. This takes $`O(Mb)=O(L)`$ gates.

Per bucket use $`5vd`$ digit gates. Every digit gate has the tag and that digit's fixed positions for **every** candidate in its bucket, using at most $`r\lceil B/v\rceil\le B+r`$ raw pins from at most $r$ blocks. Each returns the requested parity for the named member, or zero if unused. No wire address depends on the input.

The tag and vector suffice for a leaf label because the member's name is local to the bucket and its word is live. Use a label of $`E=h+1`$ bits for the restriction, including a failure code. For a fixed domain there are at most $`2^h`$ possible projected words. An unused bucket has empty domain. Higher nodes receive the list as well as child labels, so they know the disjoint domains. They propagate failure or encode the union restriction if extendible. A positive table witnesses extendibility throughout. At the root, the summary, list and root label specify the input exactly on every surviving path with a valid root. The unchanged blocks equal the representative, and the root identifies the changed ones. The final gate reads these data and the guards, using only $`O(B)`$ pins, and checks membership of this exact table. Testing the selected coordinates alone could instead admit a different completion.

### Charge every bit

Uniformly, $`d=\Theta(G)`$, $`vd=\Theta(rF)`$ and $`H\le vd=O(B)`$. For $`r\le s`$ use $`v=s`$. For $`r\ge s`$ use monotonicity of $`r/\log(1+r/s)`$ and its value at $`r=B`$. The ceiling is harmless because $`G=\Omega(1)`$.

Merge $`\lfloor B/E\rfloor=\Omega(s)`$ labels per node. The number $Z$ of internal nodes is $`O(M/s+1)=O(M/s)`$ as $`M\ge L/B`$. These estimates follow by summing rounded tree widths, with a geometric sum plus at most one extra node per level. The digit and label stages cost $`5Mvd+(M+Z)E=O(LF)`$ gates. The other stages cost $`O(L)`$. All arities are $`O(B)`$, including the separate list input at internal nodes. Each of the constantly many successive trees uses a branching factor of $`\Omega(n)`$ and has height $`O(n/\log n)`$. Label bits at a node are parallel. This gives the asserted path bound.

The digit gates collectively read **exactly** $`3Nd`$ raw pins because each block is in three buckets and each partition uses each position once. Including tag inputs and all repeated inputs to the label bits gives the following upper bound for these stages.

```math
 3Nd+M(5vd)b+ME(5vd+b)+ZE(B+w)
 \le (3+222C)Nd .
```

For this inequality take a fixed $C$ with $`vd\le CB`$, $`Hs\le CB`$ and $`Zs\le CM`$. Use $`Mr\le6L`$, $`b\le r\le v\le sr`$, $`E\le4H`$ and $`w\le B`$. The three extra terms cost at most $`30CNd`$, $`144CNd`$ and $`48CNd`$, respectively. In particular, each routed digit gets a short tag. The full list goes to the tag gates, internal merges and final test. All other stages together cost $`O(N)`$ pins. Thus the same network has $`W=O(NG)`$.

## What was verified

[Mixing.lean](Mixing.lean) proves the induction on earlier answers (`mix`), the largest record class (`largest`), and the resulting finite power inequality (`recordBound`). The latter applies with the positive tuples having all other positions fixed, so distinct tuples give distinct full inputs. `covers`, `coverageRatio` and `sampleCost` prove the fixed-size sampling calculation including the double count for overlapping neighborhoods. [Pins.lean](Pins.lean) proves `rawPins` from the three memberships and one occurrence per round, and `labelPins` under the finite inequalities just stated. Lean 4.19.0 with zero trust reports `propext` and `Quot.sound` for `mix`, `coverageRatio` and `labelPins`. The other five lemmas also use `Classical.choice`. The circuit interpretations, choice of blocks, cheap witnesses, probabilistic existence, routing correctness and asymptotic estimates are hand checks.

[Finite controls](audit.py) tested 64 samples of a three-block network and 529 mixed triples, 408 off the diagonal. A joint equality gate breaks the crossing test if adjacency is ignored. The script also checked 357 fixed-size coverage counts and all 247 lists of size at most six for an eight-block example. One absent word imitates a live word on the split parities. A different example has a live changed word admitting only a completion with a different unchanged block. These test the two separate guards. A dimension sweep checked pin and arity budgets at 789 choices, with $n$ from 256 through 4096 in powers of two and cases around $`r=s`$, $`r=H`$ and the endpoints. The sweep counts dimensions only. Its finite ratios do not set the asymptotic constants.

Replay from the checkout root with the pinned Lean toolchain and adjacent mathlib build.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-mixing
python3 -B "$ticket/audit.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Mixing Pins
do
  file="$PWD/$ticket/$name.lean"
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file") || exit 1
done
```

### Comparison and boundary

[McKay, Murray and Williams, Lemma 3.1](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=6) give a uniform circuit using merge oracles. [Chen et al., Proposition 63, v1](https://arxiv.org/pdf/1911.08297v1#page=52) place the exact case in their oracle resource framework. Neither comparison fixes the number of blocks read directly by each arbitrary gate here. [Golovnev, Gur and Shinkar, v3, p. 3](https://arxiv.org/pdf/2108.05970v3#page=3) discuss sampling vertices to cover hyperedges. Here a suffix needs all its readers across several blocks, and exact decision bounds the number covered via positive mixtures. The earlier incidence comparison in this run dealt with local recovery and ordinary gates. Its parity estimate can be checked directly, as above.

The local comparisons used the program index and the academic graph with partial S2AG computer science coverage dated 2026-11-10, arXiv updates through 2026-12-25 and Crossref links from July 2026. A broad text query hit the local temporary-space limit. I retried with titles and specific identifiers. Some vectors were stale and the ITCS and SOSA identifiers did not resolve in the citation index. I checked the linked primary versions. Priority is open.

**Scope.** This verdict covers only the stated resource orders. It supplies no unrestricted ordinary circuit lower bound. Free preprocessing mixing arbitrary raw blocks would remove the single-block premise of the crossing step on the selected blocks. The pin lower bound was checked under the stated gate budget only.
