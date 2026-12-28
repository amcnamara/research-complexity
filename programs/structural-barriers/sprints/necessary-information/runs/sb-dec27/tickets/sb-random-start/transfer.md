# Three initial preparations suffice

**Universal transfer at error one third.** Keep the [signed tasks and full profile](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md#model-and-idea) with
```math
 m=2^a,\qquad w=a^2,\qquad k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor .
```
Let $A,B$ have equal profiles. If a fixed exact reader for $A$ uses worst-case movement $`O(m)`$, a fixed reader for $B$ has pointwise error at most $`1/3`$ and worst-case movement
```math
 O\big(m(\log a)^4\big)
```
over **all** preparations and finite inputs through halt. One target permutation is fixed before the random choice. The distribution is uniform on three labelled common preparations, and no further coins are used. There is no restriction on the number of differing columns. The linear paid gate hypotheses may be retained and are unnecessary for this conversion.

## The common permutation

Use $`c=a+1+w`$ base columns consisting of the $a$ address digits, zero and $w$ data bits, distinct up to complementation. Logical field lengths are $`2m,2c,m,2c,2m`$, with total $`N=5m+4c`$. Require a single signed row $`(x,\alpha)`$ and signed column $`(z,\beta)`$ in the first two fields with their exact reversals in the last two, and payload parity equal to $`B_z(x)\oplus\alpha\oplus\beta`$. All other words reject, including lengths different from $N$. Each reader has a pausable one-way input with permanent marker, one local two-way writable work head and deterministic finite control after preparation. There is no position test, reset, clock or jump. A unit work move costs one.

Color a row red when its data words differ and blue otherwise. In the source permutation keep every blue, column and payload slot in place. Keep also the **set** of red slots. Reorder just its subsequence by increasing red address, then sign zero before one, then the two copies of that signed row together. This is the [red permutation](https://github.com/amcnamara/research-complexity/blob/0b529cd51652c473ec1f9ab40eecd84b99dda749/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interleaving/transfer.md#model-and-inherited-information). Consecutive slots in this subsequence can be arbitrarily far apart on the actual input.

For a physical word $u$ write $S(u)$ for the original reader's verdict on exactly those bits, in its original layout, and $T(u)$ for the target decision in the new permutation. Put
```math
 D(u)=\mathbf 1\{|u|\ne N\ \text{or some red slot is one}\}.
```
When $`D(u)=0`$, the row selectors in all moved slots are zero for either interpretation. Every structural condition is the same, and the only possible selected row is unchanged. Thus $`S(u)=T(u)`$ even on malformed words in this case.

## Pointwise calculation

Prepare one copy of the old reader and two versions of a direct check with default $`e\in\{0,1\}`$. Its specified output is
```math
 C_e(u)=
 \begin{cases}
 T(u)&D(u)=1,\\[0pt]
 e&D(u)=0.
 \end{cases}
```
Each of the three labels selects an initial state and work contents independent of the word. One finite control can take the disjoint union of the two fixed programs, with two possible default states in the second program. The start position can be translated to a common origin.

| Condition | Old start | Default zero | Default one | Number correct |
|---|---|---|---|---|
| $`D(u)=0`$ | $T(u)$ | $0$ | $1$ | Two |
| $`D(u)=1`$ | $S(u)$ | $T(u)$ | $T(u)$ | At least two |

The reader runs just the chosen branch. For wrong lengths both direct checks reject and so does the old reader. For invalid selectors with no red one the default-one start can accept a negative. Taking probability separately on each word makes that error affordable. Even in the weight-four test family there can be many such false positives on the same start. There is no need for a start that answers all selected tests correctly at once.

## Cost of a direct check

The target may use the [aligned descriptions of complete changed words](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md#model-and-local-requirement). Here is the precise input from that result. Put
```math
 b=\lceil40\log_2 a\rceil,\qquad q=2^{a-b},\qquad R=1+\lceil(\log_2 a)^3\rceil .
```
For each aligned block of $q$ addresses with its high $b$ digits fixed, $`O(qR)`$ cells give all red flags and both data words on the red rows. Given the address within the block and a data index, a fixed control reads the requested bit with $`O(a^{24}(q+1))`$ moves there. The [storage and lookup calculation](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md#recovering-complete-words) uses equality of the named digit and data patterns, included in this profile. At the specified deviation the squared deviation divided by $a$ is $`\log_2 a`$. Thus its storage factor is $`O(R)`$. These are fixed descriptions in preparation. The random choices in their existence proof add no error or additional preparation labels.

**Placement.** Cut the physical order every $q$ slots and additionally just before the first red slot of each nonempty address block. Each resulting piece has at most $q$ slots and uses at most one aligned red block. There are $`O(m/q)`$ pieces even if the red subsequence is sparse. Lay out in sequence for each piece

* a strip of slot tags, including the sign and copy number on red slots, and named signed column and copy on column slots,
* the appropriate block description if needed, including the red flags in address order,
* a header with the high digits, the number of red **slots** in that block before the piece, delimiters, and polynomial-size scratch and directories.

There is no need to label blue slots by name. Column tags may use $`O(\log a)`$ cells. All pieces together occupy $`O(mR)`$ cells, because even full duplicate descriptions fit this bound and the number of pieces is polynomial in $a$. No relative distance between physical red copies appears in the description size.

**Scan.** Traverse the strips once in order. Keep the default bit, payload parity, whether a blue one occurred, a red selector state and a signed column status. Check that any column ones are precisely one matched pair by remembering the first signed name and copy and requiring the other copy of the same name, rejecting a third. For red slots use the sorted subsequence. At its first one mark the tag and remember its sign. It must be a first copy. The very next red slot must be a one at the second copy, and no further red one is permitted. This handles a pair split by a piece boundary. Keep errors as flags until the default case is known. Column zeros, blue ones and other malformations must not suppress the default on a length-$`N`$ input without a red hit. A blue one is fatal if there is a red hit.

Require the marker at exactly $N$ bits, rejecting on a premature marker or an extra symbol. No overlong suffix needs scanning. If there was no red hit, return the default. Otherwise reject on any failed check or missing required pair. On surviving words return to the marked piece with the signed column, red sign and total parity. The register needed on both traversals has $`O(\log a)`$ bits. It can be moved one site by a sweep and return on a scratch track. Comparing column tags and reading polynomial headers costs polynomially many extra moves in total because there are polynomially many such tags and headers. These traversals, including crossing the intervening descriptions, cost $`O(mR\log a)`$.

**Lookup.** Within the marked piece count red slots strictly before the mark and add the header count. Divide by four rounding down. This is the zero-based rank of the selected red address among red addresses of this aligned block, since the count includes both signs and both copies of each earlier address. Select that rank among the set flags and count all preceding addresses to obtain its low digits. The high digits are in the header. Use these digits, zero, or the local data lookup as specified by the column, then test the exact parity equation. All long registers and counts are confined to one piece. Even scanning that piece with $`O(a)`$ mobile bits costs $`O(aqR+\mathrm{poly}(a))`$. With one lookup this adds $`O(aqR+a^{24}(q+1)+\mathrm{poly}(a))=o(m)`$. This proves the direct check and the claimed worst-case bound. Finitely many smaller admissible sizes can be hardwired.

## Sharpness in the number of starts

If an atom has probability strictly above the allowed pointwise error, that preparation must be correct on **every** finite word. Otherwise its single error violates the guarantee on that word. In particular any distribution on at most two preparations at error one third supplies an exact preparation at each size, for the same control and permutation. The same holds on at most three preparations with error strictly below one third. Thus the [previous exact separation](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md) forces a superpolylogarithmic loss under either of those support restrictions. Three labels suffice universally at the specified error. This does not determine the cost at smaller two-sided errors with larger support.
