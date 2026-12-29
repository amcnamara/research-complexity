# An error triggered by reusing a binary value

**Candidate for [circuit](../../../../../../OBLIGATIONS.md).** A uniform guard cost of $`o(N)`$ fails for [preserving ordinary signals](guards.md). We build an example where every unprotected binary feeding another unprotected binary produces the same set of local errors. A physical guard can still serve *all* consumers of one value. The common error set is small, yet its prescribed answers depend on almost the entire explicit print.

## Model

Use all [promised ordered locality-two prints](../../../../../../CONTROL.md) $D$. Put $`m=2^w\ge4`$, $`V=\{0,\ldots,m-1\}`$, $`I=V\setminus\{0\}`$ and $`n=m-1`$. The header is $w$ ones, zero and the $w$ bits of $`m-1`$. The $m$ successor and then $m$ predecessor records each have two arity bits, two ordered $w$-bit names and four lexicographic truth entries with zero padding. Thus $`N=2w+1+2m(2w+6)`$. A mutual edge from $x$ to $y$ requires $`S(x)=y`$ and $`P(y)=x`$. The source has $`P(0)=P(S(0))=0\ne S(0)`$. Take the common colour (coordinate zero) of endpoints other than the source on one-colour inputs. Endpoints have precisely one incident direction. Mixed answers are entirely free.

Charge each physical AND, OR and NOT once in a deterministic nonuniform DAG. Constants, printed bits and fan-out are free. In approximate evaluation each wire holds a Boolean column on $D$. NOT remains exact and each binary gate applies a fixed commutative replacement to its two generated columns, with no access to the generating graph. A local hit is disagreement with the ordinary gate applied to the **same approximate parents**. The total operations commute with permutations of coordinates fixing zero, acting by renaming the outputs and re-encoding all used names in their original slots. The short implementation only has to agree on jointly generated operands, at all sizes. Its probe choices may use the numerical labels.

We extend the [47-probe construction](https://github.com/amcnamara/research-complexity/blob/02e2a825b48e84a37b6d01fa855d61b54dd5764c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes/cube.md) including its [address packing](https://github.com/amcnamara/research-complexity/blob/02e2a825b48e84a37b6d01fa855d61b54dd5764c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes/law.md#actual-addresses). We use its full reachability and sparsity conditions even though the obstruction below only needs a few of the addresses.

## Common errors on sensitive pairs

Let $G$ denote the region where the predecessor is identically zero or all successor records are nullary. Define $E$ as the union of the following two families. Unspecified outputs are nullary zero. Use $`i,j\in I`$ distinct. In both families set $`S_0=x_i`$ and $`S_i=1`$.

| Family | Further records | Ordered choices | Forced answer |
|---|---|---|---|
| Successor | $`S_j=x_a\land\neg x_0`$, $`P_i=y_j`$ | $`a=i`$ or $`a=j`$, either slot for $a$ | $`[a=i]`$ |
| Predecessor | $`P_i=y_a\land y_i`$ | $`a=0`$ or $`a=j`$, either slot for $a$ | $`[a=0]`$ |

The successor table is adjusted to its slot order. Both arguments are essential in every binary record. In each family $`S(0)=e_i`$ and $P$ vanishes at zero and $`e_i`$. The only other possible tail is $`e_i`$. In the first family $`S(e_i)=e_0+e_i+[a=i]e_j`$, so the extra edge is present exactly for $`a=i`$. In the second, $`S(e_i)=e_0+e_i`$, giving the edge exactly for $`a=0`$. The edge extends the path to a terminal of colour one. Without it the terminal has colour zero. Thus $`E\subseteq D\setminus G`$ is invariant and $`|E|=4n(n-1)+2n^2=6n^2-4n`$, counting the choice $`a=0`$ only once per predecessor slot and index.

For each digit $`0\le d\lt w`$ and either slot, set $`i=j\mathbin{\mathrm{xor}}2^d`$ in the first family, omitting $`j=2^d`$. The two choices of $a$ differ only at that digit of that slot of $`S_j`$. In the second use $`j=2^d`$ and omit $`i=2^d`$. These opposite-label pairs witness

```math
L=4(m-2)w=(1-o(1))N \qquad (1)
```

distinct necessary physical input positions on $E$ alone. This uses actual padded prints. A count of abstract name queries would give a different unit.

## Detecting constants without a gate oracle

Keep the earlier control set $`T'\subset G`$, including its three tag rows, five phase rows and flip row. Every binary output has tag $010$, hence its negation has $101$. No signed raw bit has either tag. Between the first two rows only the colour successor changes, and between the last two only the other successors change. This also excludes constants.

For the total operation call a column a **literal constant** when it lacks both tags and is constant on the union of the renaming orbits of the following seven prints. Write $`a=m-1`$ and $`k=1`$.

* Four prints have nullary zero predecessors. Use successively the constant successor $`(0,1,\ldots,1)`$ and the three rules $`\neg x_a`$, $`\neg(x_0\land x_a)`$, $`[x_a=x_0]`$ repeated at every output, in the displayed argument orders.
* Three have nullary successor $`e_0`$. Use $`y_a`$, $`y_a\land y_k`$, $`y_k\mathbin{\mathrm{xor}}y_a`$ repeated at every predecessor output.

All seven are promised one-edge prints in $G$. The orbit union has $`O(m^2)`$ elements, by substituting distinct noncolour coordinates in the two roles. On generated columns just the seven displayed rows suffice. After excluding tagged columns only signed terminals remain. The header and first predecessor truth entries are fixed on $D$. Every other raw position takes both values among these prints. Each name slot can have all ones or padded zeros, both arity bits vary, and the binary tables $1110,1001$ for successors and $0001,0110$ for predecessors together with the nullary rows cover the variable truth entries. This also proves the test for complemented terminals. It follows that every detected constant in an actual generation is an ordinary constant on $D$ reached through zero or more NOTs from a terminal. Even a binary gate ordinarily computing a constant is excluded by the tags.

## Operation

Decode a tagged column by complementing the five phase bits first if its tag is $101$. Call it protected precisely for decoded phase $31$, unused by the old operation. Call every other tagged operand unprotected. Untagged operands have neither status. Apply the following rule in order.

1. If either operand is a literal constant, call the gate a **guard**. Use the old reset with zero data, pending and losses, except write phase $31$. In particular write $010$ at the tag, complement the ordinary result on the flip row and use the ordinary result everywhere off $`T'`$.
2. Otherwise apply the old operation, with one override. If either operand is unprotected, on **all** of $E$ write the complement of the ordinary gate on the two local operand bits. Override any old value there, so an old flip cannot cancel this one.

These instructions define total symmetric equivariant operations. The tests use invariant sets, fixed control rows and the old equivariant rule. Recognizing $E$ by parsing or enumerating its templates and implementing the orbit test take polynomial time per output. For generated pairs the old 47 fixed additional addresses already budget the tag and phase tests on both operands. Adding seven yields **at most 54 other rows per output**, both bits per row, with duplicates and the requested row removable. There is no randomness, advice, history or uncharged recognition.

To verify the short implementation, recall the old machine. Ready is phase zero. Phases one through sixteen write a record, then the machine can return to ready. Phases seventeen through twenty collect axes, validate, mark indices and match patterns. These instructions require a positive state and a signed raw selector or name digit. Any phase above twenty resets. A guarded state followed through NOTs therefore cannot start an instruction, and an ordinary reset restores the original ready state. A guard cannot masquerade as a selector. The added overrides are disjoint from the control, match, validation and name probes, all in $G$. Outside those probes the old rule only uses the local operands and any relevant fixed control or match bits. Fresh launches ignore stale auxiliary data. Hence induction along each generated positive state history gives exactly the old valid history since its last ordinary reset, or an inert guarded state. This proves applicability of the [union and face tests](https://github.com/amcnamara/research-complexity/blob/02e2a825b48e84a37b6d01fa855d61b54dd5764c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes/cube.md#certifying-all-the-axes) even when the DAG reuses parents.

## Hits and budgets

Every binary gate still errs on the flip row. The guards $`0\land0`$ and $`1\lor1`$ together hit all of $`T'`$. For a ready start in the old targeting sequence use $`p\land p`$ with a nonconstant raw token $p$. All later tokens and colour name digits are nonconstant. The old sequence therefore reaches the same targets outside $`T'\cup E`$. For $E$ use this same first gate $u$ followed by $`u\lor u`$. In contrast $`u\lor0`$ guards $u$. Thus every print admits a hit within the original $`18m+3w+2=o(N)`$ gates.

Outside $`T'\cup E`$ every hit still needs the old validation, match or outside history. In particular a flip outside $`G\cup E`$ needs distinct marking gates for all $n$ indices plus a launch and the hitting gate. Each such gate has a single frozen base. Two distinct prints cannot have identical complete records there. For face matches a given mark at dimension $d$ still serves at most $`16\binom wd`$ patterns at its frozen base, with at least $`2^d/2`$ marks per hit. The [physical incidence count](https://github.com/amcnamara/research-complexity/blob/02e2a825b48e84a37b6d01fa855d61b54dd5764c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes/cube.md#a-bound-charging-real-marks) therefore gives at most $`\lfloor s/(m+1)\rfloor`$ distinct hits off $`G\cup E`$ and at most the following many everywhere, for one size $s$ DAG.

```math
4m^2+14m+12+n^2+n+32s(3/2)^w+\left\lfloor s/(m+1)\right\rfloor+6n^2-4n . \qquad (2)
```

For $`s=o(N)`$ this is at most $`(11+o(1))m^2`$. The change from the parent is substantive. The old outside count off $G$ alone fails already with two gates. The construction retains sparsity, common sublinear coverage budget and total equivariance.
