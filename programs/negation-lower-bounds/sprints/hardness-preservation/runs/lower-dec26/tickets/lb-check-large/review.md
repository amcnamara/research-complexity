# Large blocks in the native half-clique problem

**CHECK verdict — confirmed under the stated assumptions.** The projection needs only increasing acceptance and the verifier bound. The size inequality additionally needs the sparse matching hardness premise. I found no missing implication between those hypotheses and either conclusion. This review of `lb-native` covers [the large-block claim at b9299179](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md) and the extraction it uses. The [result record](../../results/lb-check-large.json) contains the eight pinned paths and hashes, the frozen adverse test and prior exposure.

The native input consists of the $`n=\binom v2`$ unordered edges on $v$ labelled vertices. Its single output tests for a clique of size at least $`k=\lceil v/2\rceil`$. Logs are binary. We can take $`K=64`$ for both conclusions. Use

```math
M_v=\left\lfloor\frac{v}{2^{K\log v/\log\log v}}\right\rfloor .
```

For each sufficiently large $v$ and each integer $`1\le m\le M_v`$, the restriction below computes the exact OR of at least $`n/(256m)`$ disjoint copies on the entire joint cube. The restriction can depend on both lengths. Every input of every copy labels exactly one edge positively. All remaining edges are constants.

## Independent test of verifier sharing

I had reviewed the earlier short-block and native integer statements, knew the compatibility graph and disjoint-OR arguments, and used groups and a selector in the previous review. I froze a test of whether all groups could share the verifier, especially with negative occurrences, inconsistent witness guesses and ignored inputs. The proof here uses one selector part. The pinned construction instead locates chunks in a grid. I checked that construction separately below.

Let $`g_m(x)=1`$ precisely when $`V_m(x,y)=1`$ for some bit string $y$. Require $`g_m`$ increasing in the coordinate order. Write $G$ for the number of Boolean gates of fan-in at most two and $W$ for the witness length. Name each input, witness and gate output wire. Constants can be represented by two nullary gates, included in $G$. We allow $`G+W=O(m(1+\log m)^C)`$ for a fixed $`C\ge0`$.

Choose $`R=\lceil v/(16m)\rceil`$ groups and $`S=\lceil v/8\rceil`$ selectors. The copies have inputs $`X_{a,j,i}`$ indexed by group $a$, selector $j$ and bit $i$. Build a graph of independent parts.

1. For each bit $i$ make one part with vertices $`(i,a,b)`$ for every group and bit value. A vertex assigns the value $b$ to input wire $i$. Require equal groups across distinct input parts.
2. One more part has one vertex per selector $j$. The edge to $`(i,a,1)`$ reads $`X_{a,j,i}`$. The edge to $`(i,a,0)`$ is present unconditionally. This places each flag exactly once, including variables the verifier ignores.
3. Give each witness bit a part with both values. Give each gate a part of at most four rows assigning values to its incoming and outgoing wires according to its truth table. Keep only consistent rows if an input wire repeats. One singleton part assigns one to the output wire. It also works when that wire is itself an input or witness bit.
4. Across distinct parts require agreement wherever both vertices assign a wire. Subject to the rules above, every other edge across parts is present. A selector assigns no wires. Thus no compatibility condition modifies a variable edge.

Any clique meeting all parts chooses one selector and one common group, even for $`m=1`$ where the sole input vertex supplies the group. The partial assignments agree pairwise, hence give a single assignment on their union. The gate rows in topological order and the output singleton certify $`V_m(z,y)=1`$ for one witness and the chosen input word $z$. The selector requires $`z\le X_{a,j}`$. Therefore $`g_m(X_{a,j})=1`$. Conversely, given an accepting copy, take its group and selector, put $`z=X_{a,j}`$ and fill the control parts from an accepting evaluation. This proves equivalence even for constant functions. The argument uses monotonicity only after existential quantification over the witness.

The core has $`T=m+W+G+2`$ parts and at most

```math
2mR+S+2W+4G+1\le v/4+2m+2+2W+4G
```

vertices. Uniformly throughout the range, $`2m+2+2W+4G=o(v)`$. Indeed one can absorb the finitely many exceptional lengths into a common bound for all $`m\ge1`$, and

```math
C\log(1+\log v)-K\log v/\log\log v\longrightarrow-\infty .
```

This covers both $`m=1`$ and $`m=M_v`$. Eventually the error is at most $`v/8`$. Add $`k-T`$ mutually adjacent fillers joined to every core vertex, then isolates up to $v$. The fillers are nonnegative in number and fit even when $v$ is odd. A clique reaching $`k\ge2`$ cannot use an isolate or take two vertices from any part. It must take every filler and meet every part. Counting distinct copies gives

```math
B=RS\ge\frac{v^2}{128m}\ge\frac{n}{256m}.
```

Only the two options per input bit are replicated across the groups. The witness and gate parts each occur once.

## Audit of the pinned construction

**Cutoff and density.** Distinguish the parent's cutoff $`M_*=\lfloor D/(4\cdot24^d)\rfloor`$ from $`M_v`$ above. Set $`L=\log v`$, $`d=\lceil8L/\log L\rceil`$, $`p=2^{\lfloor L/d\rfloor-1}`$ and $`D=p^d`$. Eventually $`p\ge2`$ and

```math
v/4^d\le D\le v/2^d,\qquad
M_*\ge v/(8\cdot96^d),\qquad
3+d\log 96\le 64L/\log L .
```

The middle estimate uses that the unrounded cutoff tends to infinity. The last follows from $`8\log 96\lt64`$. Thus the whole assigned interval fits. Also $`4p^4\le4\sqrt L\le d`$ eventually. Each independent coordinate contributes mean $`(p^2-1)/6`$ and variance at most $`p^4`$ to squared distance. Chebyshev excludes at most one quarter of the pairs from the given integer band. Rounding its lower endpoint up loses no integer within $d$ of the mean.

**Free crossed pairs.** The lattice ball of squared radius $`2d`$ contains at most $`4^d(1+2\sum_{r\ge1}2^{-r})^d=12^d`$ points including its center. The resulting greedy coloring separates distinct same-color points by squared distance strictly greater than $`2d`$. In a fixed sum and color class, the mate is unique. The cross distance squared equals the mean of the two paired squared distances minus the squared distance between left endpoints. It lies strictly below the band, even before cutting chunks. At most $`D\cdot24^d`$ classes lose fewer than $m$ edges each to tails. Thus $`Jm\ge D^2/2`$ for the number $J$ of full chunks. Each pair belongs to at most one chunk and offset.

**One complete display.** The member test recomputes the uncut class from the sum and color. The prefix count before a member gives its zero-based rank. Requiring at least $`(z+1)m`$ members makes the rank interval for chunk $z$ full. Both activity masks must be checked for equality. With $`I(x)=\sum_i x_i p^i`$ and $`S_\sigma=\sum_i\sigma_i p^i`$, a selected pair satisfies the integer identity

```math
D-1-I(x)+S_\sigma=D-1+I(y)\in[D-1,2D-2].
```

Carries are harmless because the digits are used linearly and the sum is never reduced modulo $D$. The reflected image is injective. Every partial positive shift stays at or below the final index, so no required entry is truncated. The compacting merge places the second child's bits after the first child's active **count**, preserving order even for active zero bits. An induction on interval length gives exactly the $m$ requested bits.

**Control cost and saturation.** Binary arithmetic with $`O(1+\log D)`$ bits suffices, using signed intermediate differences, enough space for squared distances and full chunk products, and range checks before accepting. There are $`O(\log D)`$ coordinates. Even quadratic multiplication per coordinate costs $`O((1+\log D)^3)`$ per position. Prefix sums can be serial. The shifts and balanced compaction cost $`O(D(1+\log D)^2)`$ together. The display, guesses, verifier and wire and gate parts therefore use $`O(D(1+\log D)^{C+4})=o(v)`$ vertices. This follows from $`D\le v/2^d`$ and holds simultaneously over the assigned lengths. The same wire agreement argument as above applies, with data options assigning display wires and inactive left bits set to zero.

With $`b=\lfloor v/(8D)\rfloor`$ groups per shore the data occupy $`3bD+2D\le3v/8+o(v)`$ vertices in $`2D`$ parts. Hence the total part count is $`o(v)`$ and the same filler argument applies. A full clique names one group per active shore. Its active left ones require their own right mates and no other flags. Conversely the display for an accepting block works on every setting of the other blocks because the crosses are free. Only the left one option and the unique right option at the designated group pair read any given flag. Finally $`b\ge v/(16D)`$ eventually, so $`b^2J\ge v^2/(512m)\ge n/(256m)`$.

## Conditional size consequence

**External premise.** Fix positive integers $c$ and $`m_0\ge3`$. For every $`m\ge m_0`$ suppose there is a simple bipartite host of maximum degree three on both shores, with $`\lfloor m/3\rfloor`$ vertices per shore. Each left vertex has three slots, one per incident edge with unused slots ignored. Ignore the final leftover bits too. Assume that testing perfect matching among the flagged edges needs strictly more than $`2^{\lfloor m/c\rfloor}`$ binary gates in any positive DAG with free constants. The [parent's seed discussion](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#seed-premise) records the external source. This CHECK takes the hardness inequality as a hypothesis.

For each length choose such a host nonuniformly. This function is increasing and rejects the zero word. A witness marks one bit per actual edge. Require every marked edge to be flagged and exactly one mark at each vertex. Each local test has at most three incident bits and a constant-size binary implementation, including rejection at an isolated vertex. Combining them uses linear total gates and witness length. Arbitrary constant functions below the threshold complete the family.

**Circuit accounting.** Fix any exact full-cube circuit of total size $s$ with at most $q$ NOTs. Wires, fan-out and constants are free. Each binary AND or OR and each unary NOT, including at inputs, costs one. No depth, sharing, uniformity or redesign constraint is imposed. Set

```math
m=\min\!\left\{M_v,\left\lfloor\frac{n}{256\cdot2^q}\right\rfloor\right\}.
```

If $`m\ge m_0`$, the restriction has $`B\ge 2^q`$ copies. Keep exactly $`2^q`$ and set all others to zero. This is only a wire substitution. The disjoint-OR extraction of Cruz as presented in [Thompson, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3) works with the original shared gates.

When a NOT remains, split the blocks into halves with target $`F(x)\vee F(y)`$. Each half rejects zero. The input $`p(x,y)`$ of the first NOT in topological order is increasing. Write $`H(x,y,u)`$ for the circuit with that NOT output replaced by $u$.

- If some $a$ has $`F(a)=0`$ and $`p(a,0)=1`$, then $`p(a,y)=1`$ throughout the slice. The circuit $`H(a,y,0)`$ computes $`F(y)`$.
- Otherwise $`p(x,0)\le F(x)`$. Then $`p(x,0)\vee H(x,0,1)=F(x)`$. When the first disjunct is zero the substitution is exact. When it is one the answer is already forced. The prior gates are available for the added OR, which costs at most the removed NOT.

Later negations may use the substituted wire. Each step removes a NOT and halves the block count without increasing total size. If there are no NOTs left, keep one block and zero the rest. This covers $`q=0`$ directly. Thus the positive seed has size at most $s$, forcing $`s\gt2^{\lfloor m/c\rfloor}`$.

**All budgets, including the empty range of usable blocks.** Each edge is essential. Put it in a complete $k$-set and isolate the remaining vertices. Deleting that edge changes the answer. A connected output cone with $b$ binary gates, $u$ unary gates and at least $n$ input vertices has $`2b+u\ge n+b+u-1`$ wires. Consequently $`s\ge n-1`$ regardless of $q$.

Let $`t=\lfloor\log(s+2)\rfloor\ge1`$ and $`A=\max\{m_0,2c\}`$. When $`m\lt m_0`$, including zero, $`m+1\le m_0`$. Otherwise $`\lfloor m/c\rfloor\le t`$, hence $`m+1\le c(t+1)\le2ct`$. Both branches give $`m+1\le At`$. At either side of the floor switch $`\min\{M_v,n/2^q\}\lt256(m+1)`$. Together with the cone bound this proves

```math
\max\!\left\{\log n,\min\!\left\{M_v,\frac{n}{2^q}\right\}\right\}
\le 256A\,\log(s+2).
```

The constant is independent of $v$ and every integer $`q\ge0`$. Only the second term uses the external seed hardness.

## Scope, attribution and replay

[Kardeş, Lemma 4.1](https://arxiv.org/pdf/2612.00464v1#page=8) encodes local accepting choices by clique compatibility. [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=31) packs disjoint increasing tests of growing polylogarithmic length with polynomial circuits, using separate controls per matching. [Nunley v1, section 12](https://hexagonmath.org/pdf/2612.04373v1#page=19) shares a verifier for a specific test and uses the distance-band argument. Here one near-linear existential verifier must serve all copies for every length through $`M_v`$. The direct proof charges the selector and input options explicitly. I used [the earlier local extraction check](https://github.com/amcnamara/research-complexity/blob/8566d740546d9d5bfe7312b3cee0c7b141a73901/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-native/Eliminate.lean) for the disjoint-OR step alone.

Priority remains open. I compared the public text index, program evidence and the primary preprints. Thompson was available in indexed text. The live PDF fetch failed. Semantic searches included lexical fallback in shards with stale vectors. The local S2AG CS snapshot of 10 November 2026, July Crossref links and arXiv updates through 25 December have gaps. In particular the [Alon–Moitra–Sudakov preprint](https://arxiv.org/abs/1111.0253) and [conference record](https://doi.org/10.1145/2213977.2214074) resolved to the same 26 indexed citing works. Thompson and Kardeş lacked resolved S2AG records and Sheshadri's identifier also returned an unrelated title. I used the primary v2 text for Lemma 18.

| Evidence | Coverage |
|---|---|
| [Selector.lean](Selector.lean) | `glue` turns agreement of selected partial assignments into one evaluation. `projected` proves the equivalence for the stated transversal predicates and increasing acceptance. `rounded` and `room` bound the ceilings, capacity and padding given the finite smallness inequality. |
| [Tradeoff.lean](Tradeoff.lean) | `tradeoff` proves the integer bound after clearing $`2^q`$, using $`\lfloor\log n\rfloor+1`$ on the left and $`\lfloor\log(s+2)\rfloor`$ on the right. It assumes the cone count and, for usable lengths, packing with the conditional extraction inequality. |
| [supports.py](supports.py) | Nine verifiers on two groups and two columns agreed on minimal supports and all 8,784 joint assignments. Actual threshold subsets were checked for $`v=12,13`$. Without row equality or a common column, AND falsely accepts masks 18 or 6 respectively. Allowing inconsistent witness bits falsely accepts zero for an existential OR. A decreasing one-bit function fails at mask 15. |
| [routing.py](routing.py) | Base four in two dimensions. Of 1,806,336 descriptor and length guesses, 86 were complete, 39 with a low digit carry. All charged pairs agreed with the sorted edge lists. Reduction modulo the grid size broke 43 shifts. Each of 92 single-mate deletions lost one required flag. These are finite routing tests only. |

Lean 4.19.0 reported `propext`, `Classical.choice` and `Quot.sound` for the four selector lemmas, and only `propext` and `Quot.sound` for `tradeoff`. I also replayed the parent's two Lean files, both Python suites and the earlier `NativeCheck.extract`. No `sorryAx` appeared. The mapping from verifier gates to rows, graph semantics, asymptotic estimates, host verification and cone argument are hand proofs. The external hardness theorem and priority are outside the verdict. Reassess if a reviewed source changes or a cost or model hypothesis changes.

Run from the checkout root with the project Lean toolchain on the path.

```sh
t=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets
d=$t/lb-check-large
pin=b9299179d5636a5f938fc013517374bfea4be87d
prior=8566d740546d9d5bfe7312b3cee0c7b141a73901
set -eo pipefail
python3 -B "$d/supports.py"
python3 -B "$d/routing.py"
for f in arrays.py fixtures.py; do git show "$pin:$t/lb-native/$f" | python3 -B -; done
(
  cd lean
  for f in Selector Tradeoff; do lean --trust=0 -DwarningAsError=true "../$d/$f.lean"; done
  for f in Midpoint Budget; do
    git show "$pin:$t/lb-native/$f.lean" | lean --trust=0 -DwarningAsError=true --stdin
  done
  git show "$prior:$t/lb-check-native/Eliminate.lean" | lean --trust=0 -DwarningAsError=true --stdin
)
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```
