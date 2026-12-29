# One uniform model recovers the smaller separator cost within five gates

**Candidate for the [circuit obligation](../../../../../../OBLIGATIONS.md).** Take the full locality-two [forced endpoint promise](../../../../../../CONTROL.md) in the [ordered printed format](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#printed-bits). Let $`m_0=2^{w_0}`$, $`m=64m_0`$ and $`w=w_0+6`$. For all sufficiently large $`w_0`$, write

```math
N_0=2w_0+1+2m_0(2w_0+6),\qquad
N=2w+1+2m(2w+6)=\Theta(N_0).
```

Denote the two promised domains by $`D'`$ and $D$ in order of increasing length, with forced colours $`f'`$ and $f$. There is a **single** model $M$ at length $N$, fixed by one rule independently of the labels, with

```math
C_{D'}(f')\le H_D(f;\{M\})\le C_{D'}(f')+5. \qquad (11)
```

The costs use [the same AND, OR and NOT basis](replay.md#domain-witness-and-price) with free fan-out and free mixed answers. The lower bound holds even with an order selected separately for every row. The upper bound uses one circuit in every order. In fact, from any witness smaller than the number of tags below, a **single hardwiring** of it computes the answer on the whole smaller promise.

Every binary operation in $M$ is inexact, and negation is exact. At **every** promised row some circuit of size $`O(N/\log N)`$ already has a local error there. This is below the known linear separator lower bound. Each gate needs only a group of $`r=\log_2 N-\log_2\log_2 N+O(1)`$ rows, closed under the rule. Membership in a group and its rows are specified by syntax. Neither an answer oracle nor a test of the promise occurs in the operations.

## Padding the smaller problem

For a general power of two $`m\ge 2m_0`$, prefix the base data with the new header, meaning replace the old header by the fixed new one. Zero-extend every old name, retaining arities and tables. Keep the old coordinates first. Append the new records in each of the two map sections. Set every new predecessor output to zero. Each added successor output is the AND of the bit at a name in $`[m/2,3m/4)`$ and the bit at the fixed name $`3m/4`$. All these coordinates are in the new part. Thus the low $`w-2`$ bits of the first name of each new record give

```math
P=(m-m_0)(w-2)
```

independent printed positions. No changes there alter any old coordinate's record. Write $`S_0,P_0`$ for the base proposals and $z$ for the added coordinates. The new proposals are

```math
S(v,z)=(S_0(v),F(z)),\qquad P_{\rm map}(v,z)=(P_0(v),0),\qquad F(0)=0.
```

A mutual tail has added part zero by the predecessor. Its head therefore has added part zero. Every base edge lifts, and there are no other edges. This preserves the source conditions in both directions and all colours, including sources, sinks, loops, cycles and components away from the distinguished path. A mixed input stays mixed. Conversely, for a promised printed row of this syntactic form, the extracted base is promised. Transferring between the two descriptions for fixed padding uses constants and projections only. This is why the circuit ledgers do not include a decoding overhead.

## Tags and the gate operation

Put $`R=\lfloor\log_2 N_0\rfloor`$, take $d$ to be the least power of two at least $`4N_0/R`$, and set $`a=\log_2 d`$, $`r=a+2`$. Reserve $d$ of the new positions as data. Use another $`(d-1)a`$ positions as a tag. They fit for large lengths, since $`P/N_0\to63/4`$, $`d\lt8N_0/R`$ and $`a\le R`$ eventually. Set the remaining new positions to zero.

A tag specifies a permutation $`(i_1,\ldots,i_d)`$ of the data positions with $`i_1`$ fixed to the first. Print the remaining indices, zero-based, in $a$ bits each. There are $`q=(d-1)!`$ legal tags. For every base word in $`D'`$ and each tag form a group of $r$ rows.

* The target row $u$ has all data positions zero. It is a copy of the base word with that tag.
* In position $`i_j`$ the column of the $r$ rows is the mask $`A_j`$ of the [exact-NOT rule](blocks.md#a-matching-family-with-no-immune-rows), with $u$ occupying the top bit. In particular $`A_1=2d-1`$ has top bit zero and all lower bits one. The other $`A_j=j-1`$ distinguish the auxiliary rows. All non-data positions are common within the group, including the whole tag.

These masks specify distinct printed rows and disjoint groups. Use that exact-NOT rule on each group. In detail, a binary result defaults to the constant mask equal to the ordinary operation at the target. AND can also advance the chain of masks $`B_1=A_1`$, $`B_j=d+j-2`$ for $`2\le j\lt d`$. For inputs $`B_{j-1},A_j`$ in either order it emits $`B_j`$ until the last step, which emits all ones. The last step is the only possible local violation at the target. On every exterior row, including unused syntactic forms within $D$, complement the ordinary binary operation pointwise. Use exact NOT everywhere. These rules are operations on all Boolean columns of $D$.

To determine which rule applies, check the header, record layout, fixed padding positions, tag and data pattern. Check the old portion for syntactic form only. For a target or auxiliary row, change only the selected data bits to form the other group rows. The padding argument guarantees these rows are in $D$ when the queried row is. Each operation has a fixed finite program with dimensions taking $`O(\log N)`$ bits, uses polynomial work in $N$ to compute row names and at most $r$ bit lookups per operand. On explicit column tables one may first index by the printed word. No list of the $q$ tags is stored. A model on the whole cube can apply the same syntactic rule on every such group whether promised or not. No promised group mixes with any unpromised one.

The model has full VC dimension. Even generated states realize every Boolean function on the targets if size is unbounded. Apply OR with zero to raw inputs to get constant masks within each group, correct at the target. The ordinary Boolean operations on those constant masks are exact there. Different target words are distinct Boolean inputs, so point indicators suffice. This does not prevent a raw-input chain of $`d-1`$ ANDs from violating any specified target, or a single gate from violating any auxiliary or exterior row.

## Why one original gate can reach only one tag

At a target, every non-data terminal projects to a constant mask. The raw masks and the proper intermediate masks are distinct apart from $`A_1=B_1`$. None is constant and all have top bit zero. Their complements have top bit one. Therefore a signal carrying $`A_j`$ up to sign must come from the raw position $`i_j`$ up to intervening NOTs. A signal carrying $`B_j`$ up to sign for $`2\le j\lt d`$ must come from combining the two indicated shorter signals by AND, also up to intervening NOTs. OR and all default results give only constants. In particular constants derived from tag bits cannot be spliced into a productive pair.

Start at an offending AND. Erase NOTs when following the two input references. Until the first pair is reached, one input is a raw position and the other is a chain with at least two leaves. Record the raw position and descend through the chain. The first unordered pair decodes uniquely because it contains the distinguished first position $`i_1`$. Reverse the recovered order. The result is precisely the permutation in the tag. It is determined by the offending gate's **syntax**, independently of the base word, the ordinary computed answer and any choices on mixed rows.

Equivalently, assign a partial parsing result once to each physical gate in topological order. Use a singleton for a raw input, pass through NOT, join the initial pair using the distinguished position and then append the unique singleton. Malformed cases cannot be productive. Reusing this result at many consumers does not give a second permutation to the same gate. [Assembly.lean](Assembly.lean) verifies uniqueness under the indicated chain rules and charges tags to physical indices.

## Both cost directions

A witness with $s$ physical gates can have target violations at at most $s$ distinct tags. For $`s\lt q`$ choose a missing tag. Every target with that tag has a completely correct trace. By [the criterion without orders](replay.md#a-criterion-with-no-orders) the ordinary witness must give the correct answer on all of them. Hardwire the padding at this tag, retaining the same wiring on the smaller input bits. This gives $`C_{D'}(f')\le s`$. The same inequality holds if $`s\ge q`$ since

```math
\log_2 q\ge (d/2)\log_2(d/2)\ge (2-o(1))N_0,\qquad
C_{D'}(f')\le 3N_0\,2^{N_0}\lt q
```

for large $`N_0`$, by taking the last $`d/2`$ factors and by a disjunction of point indicators. This use of a missing tag is nonuniform and does not ask a separator to recognize one.

For the reverse direction run a minimum smaller separator on the projected base input and XOR its answer with the single gate $`x_{i_1}\lor0`$. At every target this gate is zero and the initial answer is correct. At every auxiliary row it is one but becomes zero under the rule. At every exterior row it flips by definition. At its replacement step the other operand of XOR does not change, and all four XOR gates are still exact because each depends on this single gate. A root flip occurs. If the final answer is wrong, the last flip has the required direction. The five added gates prove (11). No assumption on any exterior answer is needed.

## What this comparison settles

The proof of (11) applies unchanged to any smaller labelling repeated on the targets, with arbitrary labels even on the other rows in $D$. For a labelling with exponential smaller cost by counting, it gives exponential directed cost at $`r=\log_2 N-\log_2\log_2 N+O(1)`$. Conversely the [universal bound (9)](blocks.md#closed-groups) has subexponential overhead whenever $`2^r\log N=o(N)`$. With no immune rows this is a sharp transition scale for the possibility of exponential cost **over arbitrary labels**.

For the actual bit, a superpolynomial lower bound for this model would give one for the smaller separator by the upper direction of (11). The other direction explains why proving it remains difficult. This is a quantitative equivalence at comparable printed lengths. No superpolynomial estimate for the forced colours is inferred.

One can instead omit the printed tags and use one model per permutation on the same smaller embedding, with all unneeded padding fixed. The identical parsing argument forces accuracy on the single embedded target copy for a joint witness of size below $q$. The same exterior gate gives the upper direction. Each model individually then has an everywhere-violating generator of at most $d$ gates and hence directed cost at most $`9d+4`$ even for arbitrary labels. In this alternative there are $q$ universally quantified models, each specified by $`O(d\log d)`$ bits. With printed tags, there is **one** model and the wrapper has paid for the extra input bits.

## Checks

Use the [Mathlib replay setup](shifts.md#verification) with `Assembly.lean` in place of `Shift.lean` and run `python3 -B "$here/blocks.py"`. Lean 4.19.0 reports `propext` for `source` and `recover`, adding `Classical.choice` and `Quot.sound` for `edge`, `endpoint` and `physical`. This checks preservation of source, edges and endpoint tests for an arbitrary new block mapping zero to zero, and the parsing and counting consequences of the productive-chain grammar. The printed positions, mask rules giving that grammar, gate construction and asymptotic estimates are hand proofs.

[blocks.py](blocks.py) checks 192 doubled graphs with four-bit bases by enumerating all mutual edges. There are 64 blue, 32 red and 96 mixed cases. It also checks 288 distinct tagged words with 16 vertex bits, four data positions and six permutations, and 144 ordered chain and final-sign cases. These small parameters test syntax and transitions, not the asymptotic factorial inequality. The [local operation checks and literature comparison](blocks.md#prior-comparison-and-verification) apply here as well. No independent review is claimed.
