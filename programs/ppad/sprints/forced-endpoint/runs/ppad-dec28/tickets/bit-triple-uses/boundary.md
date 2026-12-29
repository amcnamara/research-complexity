# What knowing the count buys

Keep deterministic unary observations, and charge a coordinate's readers across both maps together. At joint bound two the following thresholds are sharp, and they stay sharp for every larger bound. Each number is the first positive batch count allowing linear total map-bit cost for the **common bit**. Smaller positive batch counts cost $`\Theta(m\log m)`$. From the threshold the cost is $`\Theta(m)`$, unless the answer is given for free. The count in the table always excludes zero.

| Information about the count | Hidden | Public |
|---|---:|---:|
| Exactly one | 3 | 2 |
| Exactly three | 3 | 2 |
| Multiple agreeing answers guaranteed, count otherwise unknown | 3 | 2 |
| Either one or three, with the choice unknown | 4 | 3 |
| Any count, but the truth of uniqueness supplied | 3 | 2 |
| Unrestricted agreeing count | 4 | 3 |
| Known to exceed three | Free | Free |

Supplying just the uniqueness flag saves one batch for the colour. The full-search lower bound with [three blue answers](search.md) survives that disclosure.

## The easy direction

Use the affine slice observation of [bit-conjugacy](../bit-conjugacy/orders.md#the-boundary-at-one-input-per-row) at `056a5f8f2de073760d56d0f90ef81303dc610d91`, also in [the answer spectrum](../bit-parallel-labels/width.md#how-many-answers-fit-at-locality-one) at `0eb6bbbcb294ec30b0b4eff356935c8220f2d589`. In a common red instance the blue slices of the tails and heads differ exactly by the known source. For affine maps their common ambient size is $`2^k`$ on each side, and the two blue sizes each belong to $`\{0,2^{k-1},2^k\}`$ if $`k\ge1`$. Their difference can be one only for $`k\le1`$. Thus there are at most three other endpoints on red inputs. This restriction is prior work.

Consequently the [exact-three rule](colour.md#the-resulting-decision) works on the entire multiple-answer promise. If the first successor $U$ is a sink, return its colour. Otherwise a red outcome requires uniqueness. Indeed at exactly three it contradicts the rule, and larger red counts are impossible. Even a promise excluding **only** the unique red case is sufficient for this shortcut.

If told the input is unique, the additional fact needed is that a continuing $U$ leads to a sink $`V=S(U)`$. If both were internal, $`U\oplus V`$ would be a nonzero source by ternary closure, in addition to the source path's sink. So the same three observations suffice for either branch once the uniqueness flag is supplied. The matching unique lower bound at one joint use is [bit-bounded-unary](../bit-bounded-unary/costs.md) at `731db365827c149f2fdf31544c79d83bf3826cdd`. For multiple answers the [exact-three pair](pair.md) remains available.

## Matching the unrestricted threshold at the same two uses

Without count information [bit-unary-batches](../bit-unary-batches/batches.md) at `b69c129030a0a7d4738e10e327be5a515ccaa1bb` gives four hidden lists or three public lists as an upper bound. Its earlier construction gives that lower bound with unrestricted reuse. Here is how to attain it with **two** readers at most, already comparing one red answer with three blue ones.

Take just the [first block](search.md#first-block), with $`n\ge2`$, prepending a colour coordinate $s$ ignored by every record. For two distinct fixed core indices $i,j$ write

```math
S_s=\neg v_i,\qquad P_s=v_j.
```

Each of these $v$ coordinates previously had just one reader. This adds two names, stays within the joint bound and gives width $`1+(3+3H+M+L)n`$. The two new records are fixed, even their names. They cannot signal a change of address. There are no additional copies or dummy coordinates.

Write the first block's tails as $`eU\oplus fR`$ with bits $e,f$, where $`f=0`$ is required in the broken case. Mutuality forces the tail colour to be $e$ because the successor's $`v_j`$ entry copies $`c_j`$. Its head has colour $`1-f`$. The uncoloured head remains $`U\oplus eR\oplus fW`$. Every old mutual edge lifts exactly once, and a vertex with a different leading bit cannot introduce another edge. The known source stays valid, since the first head has all $v$ bits zero and the source predecessor is zero.

* With the cycle intact the other source $`(0,R)`$ and the sinks $`(0,U\oplus W)`$ and $`(0,U\oplus R\oplus W)`$ are blue.
* After a spare change the sole answer $`(1,U\oplus R)`$ is red.

The [three-list estimate](hiding.md) for a single system preserves the transcript between these two inputs, so the colour now requires four hidden batches for linear cost. All varying public data are the $`Hn`$ live constants, so it requires three public batches. Fixed masks give the tight low-batch upper bound and the exact-three family supplies the linear adaptive lower bound. For the unrestricted count, one-use inputs already have a linear upper bound in three hidden or two public lists by [the support argument](../bit-bounded-unary/costs.md#why-the-first-colour-matters-at-one-use) at the revision above. Thus two is also the least joint bound yielding the **unrestricted** bit threshold when the count may vary.

The comparison concerns what a query tree is told. It gives no lower bound on deciding uniqueness as a separate problem with the full description available.
