# How many labels can a quick rejection use?

For this comparison put $T=Q^2$, the number of original seed bits. Fix $`0\lt\varepsilon\lt1/4`$. The leading budget for a predeclared list of common cut rules and product labels is $`Z-T`$ on typical seeds, in the following precise sense.

* One can protect the [joint selection](pool.md) against budgets of $`Z-T-\varepsilon Z`$ bits while forcing $`\Omega_{\mathcal M,\varepsilon}(ZL^2)`$ moves after the selected cut. Use sufficiently few pins as a function of $`\varepsilon`$. This is an additional comparison on the same negative as the stronger movement estimate for smaller menus.
* For typical seeds $`Z-T+O_\mu(S)`$ bits suffice for a family of genuine comparison cuts giving a quick match on **every** negative after unrestricted paid preparation. The same budget suffices for a product cover supporting a computed verdict at arrival.

Here one label specifies one rule giving a single configuration on each comparison input. The rule's cut time can depend on that input. The [more permissive menu argument](trace.md) allows witness indices to vary even for one target, without a shared selector rule, and gives a smaller sufficient constant. The upper example works there too. No claim of matching leading constants is made for those more permissive menus.

## Fine blocks and their price

Use $`\ell=\lceil\log L\rceil`$, $`w_0=2^{2\ell}`$ and $`v_0=L-8\ell`$. Use cyclic blocks of this width instead of $Q/4096$. The product hypothesis in [the synthesis lemma](pieces.md) still allows arbitrary local sets. The following variant gives a sharper circuit price for this grid,

```math
\frac{T+\Delta}{v_0}+O_\mu(S/L). \qquad (7)
```

Use the same [first-hit rule](pieces.md#a-prefix-that-pays-for-its-selection). For each start within a block, prepare $`4L\,2^{v_0}`$ independent fair templates extending through the block end. Test all offered lengths. The success probability per template is at least $`2^{-v_0-1}`$, and a start cannot recur in one construction. Failure probability per attempt is at most $`\exp(-2L)`$. Union over all attempts as before, without conditioning one block on successes of others.

The wires for **all** right truncations from **each** start now fit, using at most
$`4Lw_0^2 2^{v_0}=O(S/L^3)`$ gates. Each selected piece is already zero off its exact interval. OR at a cost of one gate per nonfinal piece, hence at most $`\Delta/v_0`$. All comparisons and block combinations cost $`O_\mu(Qn+kQ/w_0)=O_\mu(S/L)`$. For the seed apply the same construction to singleton sets on $Q$ rows of length $Q$, with deficit $T$. The two index fields are the low argument and the projected seed index, obtained by the original field evaluation in $`O_\mu(n^2)`$ gates. Mask with the high address bit and combine by XOR. Both constant conventions fit (7). In particular a product with $`\Delta\le Z-T-\varepsilon Z/3`$ contains a YES for large $n$.

## Joint price of cut rule and summary

Fix the machine and its comparison family. Use the names, weights, ordered strips and pin stability of [the trace count](trace.md#what-counts-as-an-eligible-cut) with at most $`Q/n^2`$ copies per row. Take at most $`\rho Z`$ pins for a fixed $`0\lt\rho\le1/4096`$ satisfying
$`\rho\log(68\mathrm e/\rho)\lt\varepsilon/8`$.
For each profile and shift, predeclare at most $`2^{Z-T-\varepsilon Z}`$ labels, each specifying both

1. a product of allowed logical block sets, intersected with the slice, and
2. one rule assigning a genuine marker configuration to each input where the rule applies.

For every shift there must be a label containing the target and designating its actual chosen cut. On all members of that product agreeing with the pins, the rule must give a configuration satisfying the same eligibility condition for this target. Use the same target cut, layout and pins across shifts. This can simply be one fixed cut rule with many labels for extra data. Alternatively the product can be the entire slice and the label can name a cut rule.

The number of negatives in the $M$-bit cube with any such eligible rejection taking fewer than

```math
\frac{\varepsilon Z w_0}{256i}
```

subsequent moves is less than $`2^{M-\varepsilon Z/4}`$. To see this, repeat [the grouping](trace.md#group-the-executions). Placement in the reached range, row names and weights cost $o(Z)$. Block weights cost $`O((kQ/w_0)\log w_0)=o(Z)`$. Pins cost at most $`\varepsilon Z/8`$ in log count eventually. Use one shift with fewer than $`\varepsilon Z/(256i)`$ crossings on boundaries of that color. The known reached interval determines the visited copies of complete blocks away from start and halt, by unit motion. Include a delimiter only on each **visited** copy's nonempty list. Even charging twice per boundary crossing, this costs at most $`12\varepsilon Z/256`$. Naming the label for that shift gives total log count at most $`Z-T-3\varepsilon Z/4`$ eventually.

If the claimed strict bound fails, some group has log size at least $`M-Z+T+\varepsilon Z/2`$. There is a unique designated configuration per input for that label. Agreement on all used symbol values follows by taking the donor itself as a comparison word. There is no sample cost. Freeze the words in the end, wrap and head blocks at a loss of $`(3k+2)w_0=o(Z)`$ bits. The product of the remaining block projections has deficit at most $`Z-T-\varepsilon Z/3`$ on the active rows. The visit proof rejects every mixture while (7) supplies a YES.

To include this exclusion in the same selection choose $`\alpha=\min(2^{-16},\varepsilon/4096)`$ in [the pool proof](pool.md#retune-the-two-losses-separately). Its deficit is at most $`99\alpha Z\lt\varepsilon Z/32`$. Thus even after a polynomial number of these tests there is ample room. The choice of fixed $`\varepsilon`$ precedes the law. No vanishing loss is inserted into the earlier movement bound.

## Matching upper control on the scale of the label

The [output-cone traversal](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md#building-the-words) gives at most $`2^{Z+O(S)}`$ positive tables. For a planting $P$ let $Y_P$ count the positives within distance $kQ$. The [separation and multiplicity calculation](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/profiles.md#uniform-and-typical-conclusions) gives
```math
Y_P\le 2^{Z-T+O_\mu(S)}
```
outside original seed mass $`2^{-\Omega(S)}`$. Distinct plantings are more than $`2kQ`$ apart. A planting has multiplicity at most $`2^Q`$. Sum $Y_P$ over seeds and apply Markov's inequality after dividing by $`2^T`$. This event is independent of which names or counts are later selected. For every individual seed use the coarser $`2^{Z+O(S)}`$ bound.

Fix a profile with a negative and list the actual mask coordinates in increasing order, total length $`m'\le kQ`$. Take the binary prefix tree of the compatible positive masks. There is a positive by the [row-prefix construction](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/masks.md). A negative has exactly one first absent child along its path. At most $`m'Y_P`$ such absent children exist, since only nonterminal positive prefixes can be their parents and each has at most one missing child. These absent prefixes partition the negatives into disjoint cylinders relative to the slice. With the positive singletons they give at most $`(m'+1)Y_P`$ product labels for **every** shift. Any cylinder fixes literals separately in each block.

Two consequences hold with all preprocessing charged.

* At marker arrival this many labels suffice for the [unrestricted verdict-bit control](limits.md#one-unconstrained-bit-can-defeat-the-assertion). The bit is fixed on every label. Thus charging product labels restores a meaningful price for one bit even though the number of bit values is only two.
* In [the later comparison schedule](limits.md#the-boundary-for-arbitrary-late-conventions) replace individual negative targets by the absent prefixes. Compare a prefix on the second track, marking its endpoint. Visit all nonmatching prefixes first and the matching one last, if present. At every prefix the comparison cut is reached throughout the profile. On a matching input its layout and initially used exterior are fixed under this rule, and the scan rejects in $O(Z)$ moves. Since each negative matches one prefix, a menu indexed by the absent prefixes covers every negative. It is enough to use the nonzero row names, determined by canonical recovery. This is an actual uniform, possibly very expensive preparation. No free choice of missing patterns or supplied length enters it.

Both log counts are at most $`Z-T+O_\mu(S)`$ on the stated typical seeds and $`Z+O_\mu(S)`$ without exceptions. The lower comparison applies to a shared choice of negatives, whereas the upper controls work on all of them. They constrain the leading label budget as a family of results for arbitrarily small fixed $`\varepsilon`$. They do not give an efficient procedure for preparing the labels.

[rates.py](rates.py) tested the prefix partition and last-match schedule for all 65,808 nonempty abstract catalogues through length four, covering 1,050,666 inputs and 377,076 missing branches. It also tested the fine list construction on 600 sets with 4,202 nonfinal pieces and 16 budget examples. These are combinatorial checks with arbitrary marked subsets. The profile interpretation, circuit and machine costs are hand arguments.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool
python3 -B "$d/rates.py"
node graph/github_math.cjs "$d/rates.md"
```
