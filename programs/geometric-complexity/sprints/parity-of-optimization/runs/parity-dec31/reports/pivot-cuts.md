# Paying for simultaneous comparisons after cutting shared wires

**Supervisor test on [signed reuse](../../../../../OBLIGATIONS.md).** Suppose a graph of polynomial size covers the simple apex walls on $k$ bits. At **one price** there are on the order of $`k^2/\log k`$ tied comparisons with the following property. Resolve ties coherently. For every $j$ of these comparisons, even if we stop at any $`\lfloor j/2\rfloor`$ shared wires, the winning traces into their two inputs together use at least order $`j(\log k)^2`$ **distinct physical maxima** that have become strict since a common price. One can take a single resolution for all subsets and cuts. In fact the property holds with high probability under fair tie choices at a suitable center.

The resulting lower bound for all the pivots together is of order $`k^2\log k`$ in the no-cut case. The gain over the earlier counts is the simultaneous requirement for every subset, with actual strict choices on one trace and a choice of which shared work to discard. A local countertest passes every selected patch in polynomial size. **The unrestricted size question remains open.**

## Model and finite statement

Use the [simple apex wall test](../tickets/po-sum-centers/sections.md) of `3383abdb236b32a7d2bcea2534994f72bce66141`. A word has a bit vector, and its score is the linear form on prices of its singles and unordered products. The apex has score $\alpha$. At every generic price tying the apex and exactly one word above all others, some physical maximum must expose a nonpoint face. The direction is then parallel to the difference of those two score forms. Inputs are the $`N=1+k+\binom k2`$ raw prices and zero. Charge $s$ binary additions and maxima, of which $g$ are maxima, with arbitrary depth and sharing. There is no output condition.

Let $`t,b\ge2`$, $`L\ge1`$, $`B=b+1`$, $`m=b+LB`$, $`t+m\le k`$ and $`r=tb`$. Use $t$ selector bits and $m$ payload bits. Unused bits will be strictly penalized. The construction below gives $`(B!)^{tL}`$ centers near a common price. Each has $r$ designated tied maxima, called pivots. They are determined by the center and a fixed topological order before tie choices.

At one center give every tied maximum an independent fair bit choosing one of its inputs. All uses of that physical maximum share this choice. At strict maxima use the true winner. From both inputs of each of $j$ selected pivots trace backwards, following both inputs of additions and the selected input of maxima. Stop on reaching any of up to $h$ marked wires, including at a starting input. Count the union of the visited maxima that were tied at the common price and are strict at this center. Marked wires themselves are free and no work behind them is charged via that occurrence. The same wire may still be reached by a route avoiding a mark.

Choose a uniform center and random tie bits. For $`0\le h\lt j\le r`$ the probability that **some** selection and **some** marks give count at most $d$ is at most

```math
              2^d\,g^j (s+N+2)^h
                    \left(\frac{e}{B}\right)^{L(j-h)} .                        \qquad (1)
```

Here $e$ denotes the base of natural logarithms. The selection and marks may depend on the tie bits. There is no assumption that all simultaneous tie choices are exposed by a common nearby perturbation.

## Prices with independently permuted blocks

At the common price set the apex at one and give a selector set of size $u$ score $`2u-u^2`$. Payload fields are zero. Penalize each unused bit by one. Let $v$ be the payload weight and write the selector and payload bits as $`a_i,z_j`$. Perturb the score by a small positive multiple of

```math
                        v^2-u-\sum_{i,j} c_{ij}a_i z_j .
```

In each selector row fix payload positions $`1,\ldots,b`$ as anchors, one in each of $b$ blocks. In each of $L$ disjoint rounds of $B$ further positions put a permutation of $`1,\ldots,b,0`$. A nonzero symbol puts the position into that block. Zero means that the position is in no block. All permutations are independent. The zero symbol will matter for reading even one direction.

Each block has size $`D=L+1`$. On block $p$ take $`c_{ij}=(2p-1)D`$, subtracting $`1/D`$ on the first block. At unused positions of the row take $`2m+2`$. At $`u\ne1`$ the common gap persists, since the perturbing expression is at most $`m^2`$. For one selector, at a fixed number of payload ones the smallest total coefficient uses the earliest blocks. Between block endpoints $`a,d`$ the excess of the uncorrected sum over $`v^2`$ is

```math
                    a^2+(v-a)(a+d)-v^2=(v-a)(d-v).
```

The subtracted first-block amount is at most one, exactly compensating the selector penalty once the first block is complete. Beyond the last block the extra cost per position exceeds every remaining increment of the square. Thus the apex ties exactly the $r$ nonempty complete prefixes, one series per selector. Each prefix of that size is unique because successive blocks have strictly increasing coefficients.

Project their differences from the apex onto the mixed selector times payload coordinates. They are the prefix indicators up to sign. Successive differences give the block indicators. Their span $W$ consists of vectors constant on each block within each row and zero elsewhere. The $r$ anchor coordinates identify the vector, and the projected rank is $r$.

Choose the centers generic within their tie spaces, close enough to the displayed prices to preserve strict inequalities. This means avoiding every equality of formal wire slopes that is not forced by the tie equations. There are only finitely many. One can even fix all nonmixed fields in common. Indeed the tie equations solve for the mixed anchor fields by triangular matrices with unit diagonal. Every additional proper equality either cuts a proper hyperplane on the free mixed coordinates or excludes a proper hyperplane of the common fields. Avoid the latter first for all assignments together. All choices can be rational. Take the whole family close enough that every strict maximum at the common price stays strict with the same orientation. This adapts the [fixed slice argument](slice.md#a-family-of-centers-on-the-same-slice) to the weaker all-wall hypothesis.

## Why the pivots work for every resolution

Realize the chosen trace by assigning slopes of selected inputs at maxima and adding slopes at sums. These slopes attain at the center, even for choices that would be incompatible at nearby prices. At each tied maximum record the difference of the two input slopes in fixed slot order, projected to mixed coordinates. All records belong to $W$ by genericity.

For every initial segment of the topological order, their span equals the span of **all** projected exposed differences at wires so far. One inclusion follows since the two selected slopes occur on the tied face. Conversely compare any other exposed term with the reference. At a sum the changes add. At a maximum use the change within the other selected input when needed and then the recorded difference to switch inputs. At a strict comparison only one input can contribute. Taking spans also covers convex combinations. In particular whether a row increases the span is independent of every reference choice.

The final span is $W$. For each tied prefix refine the price slightly to expose just that word and the apex. A direction penalizing Hamming distance from the prefix, with the apex adjusted to tie, suffices. Make the refinement generic in this simple wall. Some physical maximum then has a nonzero difference parallel to the target difference. For sufficiently small perturbations each new exposed face lies in the old one, by finiteness. This argument obtains all $r$ directions at the **same original center**. Only the spanning assertion uses the refinements. No gates at the refinements are charged. The pivots are precisely those tied maxima increasing the initial-segment span.

## Counting surviving rows

Fix $j$ physical pivot names and up to $h$ marked wire names. Freeze a full string of binary choices, overriding strict choices at the common price. Form the formal difference at each of the $j$ comparisons in fixed slot order using these choices upstream. When an input path hits a mark, replace that entire wire by its own formal variable. This gives two known linear maps on real combinations of the $j$ rows, $P$ into the mixed coordinates and $R$ into the at most $h$ mark coordinates.

Suppose these choices agree with a true selected trace on its counted comparisons and on the ties of that center. Substituting the true projected slopes of the marked wires recovers the actual rows, by induction along the trace. The resulting map has the form $`P+ZR`$ with some substitution $Z$. It is injective by the pivot property. Consequently

```math
                         U=P(\ker R)\subseteq W,\qquad \dim U\ge j-h .              \qquad (2)
```

The **same** $U$ works for every successful center with these names and choice string. Values inside the removed subgraphs need not agree across centers. This is the shared correction principle of [shared-face](shared-face.md#removing-a-common-space-of-changes) used after resolving a single trace.

In row $i$ partition its $B$ symbols by equality of the corresponding coordinate functionals on $U$, assigning zero to symbol zero. Write $`p_i+1`$ for the number of classes. Then $`\sum_i p_i\ge j-h`$ because there are at most $`\sum_i p_i`$ such readings and they must separate a space of dimension at least $`j-h`$.

In each round the functional at each new position is fixed by $U$. A compatible permutation must put a symbol of that class there. With class sizes $`n_1,\ldots,n_c`$ there are at most $`\prod n_i!\le (B-c+1)!`$ choices. To see the inequality, merge two sizes by $`a!\,b!\le(a+b-1)!`$ for positive integers. Thus the fraction of compatible permutations is at most

```math
                    \frac{(B-p_i)!}{B!}\le (e/B)^{p_i}.
```

Indeed the geometric mean of the largest $`p_i`$ factors is at least that of all $B$, which is at least $`B/e`$ by integrating the logarithm. This also gives the trivial bound one for $`p_i=0`$. Multiplying over rows and rounds proves the factor in (1). Had we permitted a constant nonzero functional across every symbol without the spare zero reading, one surviving direction might have restricted no permutations at all.

### Why a charged bit is a physical comparison

Use two independent uniform strings of $g$ bits. The first supplies tie choices. If a cheap selection exists, fix one after seeing the center and this first string. Require the second string to agree with the actual winners just on the counted comparisons. This has conditional probability at least $`2^{-d}`$. Combine the strings by keeping the first string at ties of this center and the second elsewhere. The combined string is uniform for every center and independent of which center was sampled. This follows also by swapping the complementary bits to obtain a bijection on pairs of strings. Override the common strict choices as before.

On success all traced choices up to the marks agree. The combined string need not be globally attaining. For a fixed combined string there are at most $`g^j(s+N+2)^h`$ choices of names, padding the marks by a blank. Apply (2) and the permutation estimate to each and sum. Dividing by the conditional success bound proves (1). This avoids encoding the locations of the counted comparisons and does not pay for tied choices.

## Rates and a failure test

All logs below are base two. Let $`L=\lceil\log k\rceil`$, $`b=\lfloor k/(2(L+1))\rfloor-1`$ and $`t=k-m`$. Then $`t\sim m\sim k/2`$. Except with probability at most $`1/k^2`$, simultaneously for all $`1\le j\le r`$ and $`0\le h\lt j`$, every such count is at least

```math
      (j-h)L\log(B/e)-j\log g-h\log(s+N+2)-6\log k .                               \qquad (3)
```

For each pair of parameters apply (1) at the largest integer strictly below this bound when it is positive. There are at most $`k^4`$ pairs. Some one center has conditional failure probability at most $`1/k^2`$. For polynomial $s$ and $`h\le j/2`$ the bound is $`\Omega(j\log^2 k)`$. In particular with no cuts and $`j=r`$ it is at least $`k^2\log k/4-O(k^2\log\log k)`$. The all-subsets statement with no cuts also permits disjoint allotments of order $`\log^2 k`$ strictly resolved ancestors to each pivot, by the finite marriage theorem applied to copies of each pivot.

For a sufficient new premise one can instead use $`L=\lfloor\sqrt{k}\rfloor`$ and the same formula for $b$. Suppose every supplied size $s$ witness admits a polynomial-cost redesign and topological order for which, at every such center, at least half the tie choices allow some $j$ pivot rows with $`h\le j/2`$ and at most $`j(1+\log(s+2))^a`$ counted ancestors for a fixed $`a\ge1`$. For $`\log(s+2)\le k^{1/(4a)}`$ this contradicts (3) at large $k$. The upper bound would imply stretched exponential cost. It is unproved. A failure under every allowed redesign and order would defeat this premise.

**Adverse control.** A polynomial family of comparisons already passes the test at one relatively open patch of every indicated tie space. Use the displayed template before the generic perturbation. For selector $i$, prefix through $p$ and payload position $j$, let $w$ be the mixed price there plus $`2pD`$ times the first payload single price. Its sign is positive exactly on the prefix and its magnitude is at least the perturbation scale. For a payload single or the corresponding mixed price $z$, take the difference

```math
                   \max(Mw+z,0)-\max(Mw,0),\qquad M=4(m+2) .
```

It equals $z$ on the positive side and zero otherwise throughout a neighborhood, by the strict margins. For a payload pair take the smaller of the two tests for $w$. Sum these masked fields with the selector single and compare to the apex. Each comparison has the required full prefix difference on an open neighborhood. This uses only the [signed slot identities](../tickets/po-transfer/audit.md) with binary sums, comparisons and repeated doubling. Even separate scalings cost $`O(tbm^2\log(k+2))`$ physical gates. All comparisons can feed a doubled sum. This is a test of specified local rows. No selector-selector price occurs anywhere, so generic simple walls of words with two selectors are missed. It rules out a size inference from one such patch per face alone.

## Verification and scope

The earlier [slice](slice.md) and [shared corrections](shared-face.md) use projected rows. Here the distinguishing steps are the independent permutations with a spare symbol, the invariance of the span for **each fixed initial segment** when reference choices change, and the simultaneous charge after tracing and cutting. The choice of topological order is fixed before sampling. The pivot names themselves can depend on that order.

[Lean](PivotCuts.lean) checks the factorial merging and permutation bound, elimination of arbitrary marked outputs by rank-nullity, bit swap and finite incidence count, and local price identities. [Exact replay](pivot_cuts.py) checks 24,128 permutation classes, 4,608 word slacks at 36 centers, 144 prefix contacts, 2,880 strict margins, 103,072 independent two-row substitutions and a tie-dependent trace. Fan geometry, application to the graph, asymptotics and the whole size count are written proofs. Independent review and priority remain open. No unrestricted exclusion or class result follows.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/pivot_cuts.py"
node graph/github_math.cjs "$r/pivot-cuts.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/PivotCuts.lean"
)
```
