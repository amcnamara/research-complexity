# How many forced inputs must a shared correction read again?

**GUARD · reuse · candidate conditional lower bound.** Consider the [single weight selector and shared corrections](receiver.md) for the two-sided residual. A polynomial circuit that explicitly supplies the subset calls of that method must retain access to almost **every** changed raw bit at almost every tested call. This applies even to changing signed cores, interactive access, common positive subcircuits and extra monotone decisions made before invoking a correction. An unrestricted cost for getting the bits back allows a cheap evasion on the test. The result separates a class of shared corrections from an unrestricted decision.

## Objects and price

Use [the fixed graph, closures, reviewed pair and gate convention](receiver.md#comparison-and-goal). Assume the [three Lift2 lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc`, namely simultaneous induced packing, fixed-alphabet rational Index lifting and the connected rational Tseitin degree bound. We use the [core placement](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428` and [the sparse comparison](../l3-short-bands/band.md#finite-comparison) at `38dd1c475a467c036bfe4e2268965a4fefaed5c4`, the latter checked at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5` in [the independent review](../l3-review-band/review.md#three-monotone-comparisons). The review excludes the physical core step. We identify the part needed below.

Choose any fixed polynomial degree $`a_*\ge 8`$, and any interior interval

```math
 [a,a+d]\subseteq[v+\epsilon P,P-\epsilon P],\qquad
 1\le d\le\ell,\qquad 0\lt\epsilon\lt1/4.
```

Use the actual physical weight. This may be part of a longer range. Fix all rank flags for the range. They are constants throughout the argument, including evaluations of the resulting gates away from that range. In addition to the reviewed pair, allow an accepting test $H$ and a continuing test $J$ of size at most $`P^{a_*}`$ each. They are arbitrary increasing circuits in raw inputs, with unrestricted sharing. On the **whole residual** require $`H=0`$ on failures and $`J=1`$ on successes. Accept at $`H=1`$ and reject at $`J=0`$. Constant defer is allowed. These tests may be chosen for this particular range if their respective one-sided guarantees hold on the whole residual. A guard requiring their guarantees only inside the narrow band is a different case.

### Which corrections are tested

Choose a set $Y$ of physical port names by the placement below. Consider calls indexed by $`A\subseteq Y`$ with $`|A|=d`$. Interpret a call as an output $`h_A`$ applied to the **original** raw word. Require, only when both early tests defer and the weight lies in the interval,

```math
 \begin{aligned}
 x\in U\cap Z,\quad x\cap A=\varnothing &\Longrightarrow h_A(x)=1,\\[0pt]
 x\in V\cap Z,\quad A\subseteq x &\Longrightarrow h_A(x)=0 .
 \end{aligned} \qquad (14)
```

Identify a word with its enabled ports. The call must be increasing when just bits of $A$ are increased, with flags fixed. In fact we use only that turning off those bits preserves its zero on failures. A positive post-selector circuit has this property. There is no required agreement on intermediate signs. These are exactly the two induction demands of [the construction](receiver.md#a-concrete-positive-circuit-for-the-remaining-input), before the final step supplying actual literal rails.

Our result works directly if all such calls are supplied. We also allow **adaptive choice of which calls exist** through the following expansion rule.

1. At every reached set of fewer than $d$ forced ones, use any signed core correct on the residual with those ones forced, including all weights, at least where the global tests defer. The signed core is the function before restricting how its complemented inputs are implemented. Give its positive simulation both literal polarities, with size bounded by $`P^{a_*}`$ or any other specified fixed power accounted for when choosing the hard pieces. It can be chosen anew per history. The usual core is the signed total span circuit.
2. For each still used negative literal of a pool bit, provide the next call adding that bit. Arbitrary sharing and extra calls are allowed. Only require (14) at the selected depth. If a gate uses a complementary signal internal to the signed core, expose its underlying literal polarities by the two-rail transformation. A method that pays for that signal differently without providing the child calls is outside this expansion rule.
3. It is enough that the signed cores be correct on the hard-mode tests below. In particular a node may depend on the order of previous substitutions. We use only one history for each chosen set of block names.

This rule models determining the required signs by an exact signed computation, then replacing negative literals recursively. It is not an assertion that every residual separator has such an expansion. If all calls are present no signed-core assumption is needed.

### Alternative raw paths and output sharing

A physical DAG has at most $`S\le P^{a_*}`$ binary gates, plus raw inputs and constants, after fixing the flags. Count a shared gate only once. A call may read a **list of at most $t$ wires** drawn from this common stock, and all raw inputs outside $Y$. Allow even a free, call-specific deterministic decoder on these data, subject to (14) and the required one-sided monotonicity of its answer. Any additional accessed raw pool bit can be listed as a wire. Ordinary materialization of one answer per call, with arbitrary taps and unlimited shared internal gates, has $`t=1`$. Order, repeats and signs of the listed wires can be absorbed into the decoder. We refer to the unordered set as the list.

For a depth-$d$ call $B$, charge the following possible reread of the **original** bits of $B$. The rest of the input, including every bit outside $B$, is available to the reader. A second party has the original bits of $B$. Both know the design, flags, list and $B$. Allow arbitrary deterministic interaction to deliver that list's values at the reader, with no charge for local computations. Let $`r_B`$ be a sufficient worst-case number of transmitted bits. The protocol must give those actual values on the whole placed cube with frozen flags, since they are physical wires. Sending all $d$ bits suffices. This measure allows nonlinear summaries of the original bits, in either direction, and arbitrary alternative raw wiring. In a physical implementation split into two parts, transmitting the distinct values required across the split in topological order suffices, even with unbounded fan-out. Lower bounds apply to every such split. As a second option, allow adaptive individual probes of the original bits, with even the addresses free and no additional summaries. Then $`r_B`$ can instead count probes.

Changing raw data in the input to one invocation of a circuit does not provide all other invocations' wires for free. The list counts simultaneously available physical signals. All the unrestricted computation inside them is allowed in the lower argument. The communication condition constrains what survives of the forced inputs through other paths. It does not limit raw access elsewhere.

## Result

For each sufficiently large order one placement works with

```math
 M=\Theta(P/\ell^3)
```

blocks of distinct pool port names. For every choice of $d$ different blocks, select one depth-$d$ call using one name from each, possibly different choices for different block sets. The expansion rule guarantees these selections exist. Put $`W=S+P+2`$. For every $`1\le u\le d`$, the fraction of the $`\binom M d`$ selected calls with $`r_B\le d-u`$ satisfies

```math
 \Pr[r_B\le d-u]\le\space
 \left(\sum_{i=0}^{\min(t,W)}\binom Wi\right)\space
 \binom d u\left(\frac d M\right)^u . \qquad (15)
```

The probability is uniform counting of block sets, after the circuit and all choices. Evaluation is deterministic. Each version of the reread measure obeys this bound.

At $`S\le P^8`$ with one output per state, $`W=P^8+O(P)`$ suffices. Put $`u=9`$. For $`d\to\infty`$ at most $`O(\ell^{45}/P)`$ of the selected calls can save nine original bits. The exponent on $`\ell`$ just uses $`d\le\ell`$. In particular almost every tested call must be able to recover information costing at least $`d-8`$ bits or probes. More generally any fixed $`a_*`$ and $`t=o(d)`$ exclude uniformly losing a positive fraction of the original bits. Indeed the base-two logarithm of the right side is at most

```math
 t(a_*\ell+O(1))-u(\ell-O(\log_2\ell)) .
```

For $`t=1`$, a uniform saving of $u$ rereads on all selected calls requires $`W+1\ge 2^{u(\ell-O(\log_2\ell))}`$. Thus even a diverging loss of access rules out **any fixed-degree** implementation of this form. There is no multiplication of the prices of shared tests.

## One simultaneous residual cube

Take an abstract hard permission task on $`\Theta(\ell)`$ owners from [the direct equations](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. It is a span test with $`O(\ell)`$ independent column permissions, $`O(\ell)`$ nonzero entries and a unit target. Its monotone price exceeds any prescribed **fixed** power of $P$ by increasing the constant in the number of owners. Indeed the middle boundary grows at least linearly with that number. The two rational inputs exclude a gate count $s$ when the boundary exceeds $`768\lceil\log_2(4s+2)\rceil`$. All promised lifted rows pass the total equations and all lifted columns fail. The lower bound applies to the total permission function.

Take $M$ abstract copies in disjoint coordinate spaces, with columns $`c_i`$ indexed by a pool of $p$ permissions and targets $`b_j`$ in the respective spaces. Choose their hardness above $`10P^{a_*+1}`$, enlarging this if a larger fixed core power is allowed. We use also two independent control tasks with unit targets $`b_L,b_R`$ and Boolean answers $`L_0,R_0`$. Make the right task harder than $`10P^{a_*+1}`$. If it has at most $`C_R\ell`$ permissions make the left task harder than $`10P^{a_*+C_R+2}`$. All constants are chosen before the coefficient in $M$. They do not grow with the desired saving.

Introduce an independent target coordinate $z$ and independent unit vectors $`e_i`$, one per pool permission. Use these columns over the binary field, with target $z$.

| Permission | Column |
|---|---|
| Raw pool $`x_i`$ | $`e_i`$ |
| Selector $`y_i`$ | $`e_i+b_L+z`$ |
| Transfer for index $i$ | $`e_i+c_i`$ |
| Transfer for block $j$ | $`z+b_j`$ |
| Right transfer | $`z+b_R`$ |
| Control inputs | Their own columns in disjoint spaces |

Give each column its own permission. The total count and total number of ones are $`O(M\ell+\ell)`$. Adding $`b_L`$ in every selector has constant cost because it is a unit. Only the following settings of the transfers are needed.

* **Hard mode for block $j$.** Give just its two kinds of transfers, turn off all selectors and the right transfer. A representation must use $`z+b_j`$. Cancellation at $`e_i`$ allows precisely the columns $`c_i`$ with $`x_i=1`$ in that block. Conversely any representation of $`b_j`$ gives the target. The other pool names are arbitrary, including when forced.
* **Intersection mode.** Enable the right transfer and disable all block and index transfers. Cancellation at each $`e_i`$ requires a selected $`y_i`$ to have $`x_i=1`$. The parity of such choices and the right transfer's coefficient sum to one. If the former is odd the left task must succeed. If the latter is one the right task must succeed. Conversely either way suffices with the indicated match. Thus the answer is
```math
 R_0\ \lor\left(L_0\land\bigvee_i(x_i\land y_i)\right) . \qquad (16)
```

This is a single sparse span instance with the **same physical data bits** in both modes. Embed it in the [reviewed sparse reverse construction](../l3-review-band/review.md#three-monotone-comparisons) using one connected socket piece with a sufficiently small fixed positive fraction of the owners. The number of columns plus ones fits $`c'P/\ell^2`$ for a small enough constant in $M$. Each permission affects exactly one tuple position. Keep inactive zero tuples enabled. On success there is a coherent solution, and on failure the routed constraints cannot be repaired by unused permissions, by the reviewed extraction of the binary marginals.

Install this large piece using [the core path](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means). An anchor unit forced along the path gives exactly the direct task. Failure yields an inconsistent affine system, hence a covering column by summing equations and adjusting offsets to the fixed charge. Success gives a physical row. Every small region misses an internal path vertex and permits a common local assignment with the equality dropped there. A response at the source would have to continue along the full path, which no logarithmic region contains. Thus **all** settings lie in $Z$. These statements hold with exterior padding at unused vertices, initially only the zero star and then arbitrary extra ports. The number of vertices used by the path and piece is as small a fixed fraction as needed. Consequently we can arrange a lower baseline and an upper capacity bracketing the entire chosen interval, with $`\Omega(P)`$ padding margin in both directions before the $`o(P)`$ variable permissions are counted. Keep the padding positions in a fixed order for all inputs. It is legitimate to vary their number for lower-bound test inputs. No circuit receives its value.

Alternatively, under [the shared parity construction](../../reports/2026-12-29-011629-shared-parity.md#realizing-the-permissions-on-the-fixed-host) at `618e30dba95f7821e2d2a1b4a6e68f1fcbaa7f43`, use that embedding of the very same matrix. It has the same individual port property and linearly many independent optional padding centers after centering the baseline. All words then also survive its stated consistency promise on $`\Theta(P/\ell^2)`$ edges. This stronger application is conditional on that separate candidate.

### Forcing the calls and keeping both early tests undecided

After setting any earlier forced pool bits to one, hard mode remains available for every untouched block. If a signed core used no negative literal of that block, fix all other inputs in this mode. Its two-rail simulation for the actual output is now monotone in that block. Wrapping it as $`H\lor(J\land\mathrm{core})`$ gives a monotone decision even if the core was needed only on the continuing inputs. This contradicts the chosen block hardness. Therefore we may request a child from any untouched block. Order any chosen $d$ block names, apply this argument at each step, and retain one history. This yields one call for each block set, with no symmetry or common ordering of the cores assumed.

Next use intersection mode. Set every pool, selector and padding bit high. For each fixed failing right word the accepting test $H$ can never fire on a failing left word. Take the OR of those restricted tests over every failing right word. This monotone DAG has at most $`2^{C_R\ell}(P^{a_*}+1)`$ gates. It misses some successful left word by left hardness. Fix that word for **all** failing right words. Now take every pool, selector and padding bit low. The test $J$ must pass on every successful right word. By right hardness it passes on some failing right word as well. Fix this choice.

By monotonicity both tests defer throughout the resulting cube. Its decision is exactly intersection. This fixes the controls once, before any list collisions or pairs of inputs are chosen. It also keeps all intermediate settings of forced pool bits inside the continuing cube. This is why the proof can allow powerful early tests while relying on correctness of the later call only on a narrow interval.

## A collision of two lists

Suppose calls for $A$ and $B$ use the same set of wires. Let $`D=B\setminus A`$, $`q=|D|`$. We show $`r_B\ge q`$ for either access model. If $`q=0`$ this is automatic.

At the party holding the original bits of $B$, choose any $`X\subseteq D`$ and enable exactly these pool bits. The remaining pool bits are off. At the reader, index a setting by $`C\subseteq D`$. Enable exactly the selector set $`D\setminus C`$. Adjust the exterior padding so that without any pool bits the weight is $`a-|C|`$. This uses only the reader's index. Let $`g(X,C)`$ be the answer obtained by using the common wires and **the decoder for $A$**, with flags fixed. No other pool data enter that decoder. It is permitted to read the full exterior, even if its decision depends on every selector.

On the diagonal $`X=C`$, turn on the additional pool set $A$. It is disjoint from $D$ and hence the selectors. The resulting word has weight $`a+d`$, fails (16) and contains all of $A$. By (14) the answer there is zero. Turning $A$ back off preserves zero. In fact the diagonal itself also lies in the interval. On a cross with $`|X|\ge |C|`$ and $`X\ne C`$, some member of $X$ has an enabled selector. All of $A$ is absent and the weight is $`a+|X|-|C|\in[a,a+d]`$. Thus

```math
 g(C,C)=0,\qquad g(X,C)=1\quad (|X|\ge |C|,\ X\ne C). \qquad (17)
```

No output is required for the opposite strict inequality. Adjusting padding in the reader's input makes the full $`2^q`$ diagonal work at just $`d+1`$ weights.

For communication, two diagonal inputs with the same transcript would also have that transcript on both crosses. This follows inductively since the sender of each next bit sees its own side of one diagonal and the shared prefix. On the cross with the larger or equal first set and smaller second one, the reader has exactly the latter diagonal's input and transcript. It must return that diagonal's zero, contradicting (17). Hence at least $`2^q`$ transcripts, or $q$ bits, are needed. This argument allows the reader to know its input at the final leaf. For probes take $`C=\varnothing`$. On the all-zero input every bit in $D$ must be read since enabling it alone changes the answer. This remains true with adaptive addresses and arbitrary computation between probes. More generally an interactive protocol with $b$ free-address individual probes can be simulated with an extra $`b(1+\lceil\log_2 d\rceil)`$ bits by exchanging addresses and replies, for a fixed protocol schedule or charged indications of which operation comes next.

This is a directed use of the classical disjointness fooling set, for example [Bun, Lecture 2, Theorem 1 and Example 4](https://cs-people.bu.edu/mbun/courses/591_F19/notes/lec2.pdf). The additional steps are the same-mask opposed demands, the changed physical weight and the placement surviving arbitrary one-sided tests. We never assume that an internal gate by itself recognizes disjointness on unrestricted inputs.

### From collisions to (15)

For each available list used by the selected calls, fix one representative $A$. Any other $B$ with that list and $`r_B\le d-u`$ must have at least $u$ names in common with $A$. This implies at least $u$ common **blocks**, even if the actual name within a block depends arbitrarily on the whole history. A fixed $u$-subset of blocks occurs in a uniform $d$-subset with probability

```math
 \prod_{i=0}^{u-1}\frac{d-i}{M-i}\le(d/M)^u .
```

Take the union over $`\binom d u`$ choices for the representative, then over the possible lists of physical wires. This proves (15). Polarity or different free decoder choices for the same lists do not affect the argument. For any family of reached masks with one per distinct block set, the same calculation bounds the number of low-cost masks by the right side of (15) times $`\binom M d`$, even if some block sets are missing.

## Which scales and which circuits are excluded?

Consider a single selector of at most $`2^k`$ consecutive weight intervals and arbitrary positive continuation gates once its flags are fixed. Intersect those intervals with a fixed linear-width interior band. One intersection has at least $`\Omega(P/2^k)`$ weights. Use a subinterval of $`d+1`$ weights, taking $`d=\Theta(\min\{\ell,P/2^k\})`$ in a growing regime. For a correction that descends farther one uses the intermediate calls at this depth. Their two sign demands hold on the subinterval if required throughout the selector's interval.

* At $`k\le\ell-L/2+O(1)`$ one can use $`d=\Theta(\sqrt{\ell})`$. The same test at $`k\le\ell-L+O(1)`$ uses $`d=\Theta(\ell)`$. For a single output and saving a fixed positive fraction of $d$ rereads, the necessary wire counts are respectively at least $`2^{\Omega(\ell^{3/2})}`$ and $`2^{\Omega(\ell^2)}`$.
* More generally, for designs satisfying (14) and the call supply above, if $`t=o(d)`$ and the original-bit cost is uniformly at most $`(1-\eta)d`$ for some fixed $`\eta\gt0`$ at every growing tested depth, then $`k\ge\ell-O(1)`$ at **every fixed polynomial degree**. Otherwise take a subsequence on which the saving grows and apply (15). With one output, even a uniformly diverging number of missing bits suffices for this conclusion. A bounded number of missing bits alone is inconclusive.
* Permitting the mask to keep **all** original information defeats this lower inference. In the fixed intersection mode the one wire $`\bigvee_i(x_i\land y_i)`$ is increasing and supplies every demanded sign at once. Sending the $d$ original bits of an erased set to the reader works. Even without those probes a decoder given all **other pool bits for free** could avoid a common-list argument. Those raw reads must be counted as list inputs or occur within the actual common wires. A circuit with no explicit intermediate calls, a guard valid only inside the band, or one choosing an unrelated transcript order is not ruled out.

The conclusion concerns the mechanism of sharing the signed corrections. There is no unrestricted lower improvement, even on a subsequence. Gate price, reread information and the number of actual unary NOTs are three different quantities.

## Evidence and limits

[Reread.lean](Reread.lean) checks the transcript injection with column-local readout, conversion to bits, cross-weight arithmetic, overlap implication and the receiver threshold. Lean 4.19.0 at trust zero with warnings as errors reports `propext`, `Classical.choice` and `Quot.sound` for the first four and `propext` and `Quot.sound` for the receiver. No formal proof of the physical embedding, expansion rule, fixed-degree hardness, communication model or averaging application is claimed.

[reread.py](reread.py) enumerates all 1,024 permission words of a small routed matrix, checking 64 intersection and 16 hard-mode settings. It tests 119 diagonals, 1,035 positive crosses and 35 pivotal probes. It checks 203 overlap bounds on 116,964 pairs with history-dependent port choices, 3,420 receiver cases and 6,567 signed demands among 43,442 simulated calls. It tests the logic with small predicates. It does not establish hardness.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-late-corrections
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Reread.lean")
python3 -B "$d/reread.py"
node graph/github_math.cjs "$d/receiver.md"
node graph/github_math.cjs "$d/reread.md"
```
