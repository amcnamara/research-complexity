# A control with one answer that the full direct budget misses

[Assigned experiment](../bit-redundant-seeds/prediction.md#the-experiment) · [Information bound](online.md) · [Local path](prefix.md) · [Finite tests](check_six.py) · [Six rows](Six.lean)

## Result and limitation

For the actual redundant printing there is a sequence of synthetic maps with all of the following properties.

* Target locality two, fixed target width per size, input-independent common coins, valid source and **one genuine nonzero answer on every word**.
* In printed bits, shared setup $p=0$, each **whole** proposal $q=o(N)$ in the worst case and reporting $e=0$ by reading the first answer bit.
* On the single-sink controls a predictor given the ordered choice, side, seed, setup, complete exterior, up to $`a=\lfloor w/4\rfloor`$ extra direct address bits and any bounded number of chosen labels returning both proposals has success $o(1)$ at predicting the accepting name. The conclusion holds for every consistent selection, even with the additional transcripts described below.
* The map can report red on every input. It then succeeds on every red promise, including all red spare extensions of the controls, and fails on every blue promise. Alternatively it can use a fair coin shared across all inputs to achieve success exactly $1/2$ on **each** promised print.

This refutes the prediction implication from the observation bounds, locality, independence and even universal uniqueness **on their own**. It does not refute the implication with the two-thirds success guarantee on both colours. The latter would require an actual sublinear two-colour transformation. In particular nothing here contradicts the [earlier prediction inequality](../bit-redundant-seeds/prediction.md), which uses precisely that extra guarantee.

## Parameter order

The independent input for the [adaptive bound](online.md#claim) at `af1502039d40d40201c88a8fcc4566f4be56288c` has $B$ blocks with $M$ bits per block. Fix a stage $D$ tending to infinity and use [its disjoint contests](online.md#a-choice-of-contests), record parameters and cut cost $Q$. In particular $`Q/M\to0`$. At each stage take the source width $k$ (a multiple of 32) sufficiently large and put
```math
B=\left\lfloor\frac{k}{4M}\right\rfloor,\qquad t=BM .
```
Require $B\ge15$ and the last error term of (1) in the adaptive bound at most $1/D$ for this and all larger $B$. Also take $k$ larger than the number of edges and the size of the ordered contest circuit. Then
```math
15k/64\le t\le k/4 .
```
All these requirements hold eventually at fixed $D$. Choose strictly increasing thresholds and use the largest stage reached. Thus **one family** works for every fixed label budget. The construction is structural, allowing arbitrary computation and fixed size-dependent choices, with no instance advice. The thresholds can be extremely large.

## Aggregating actual printed positions

Use $`2^k=4n`$, $`w=k/16`$ and the [eight address fields per row](../bit-three-to-one/bits.md#put-many-encodings-on-each-row) at `2b89cf0f1af9475c1a7ffc09e79913031baa5163`. In each of the $4n$ rows use the same list of $t$ sites, chosen from the first $k/32$ positions of each of the eight fields in order. Each site is a low name bit with an actual printed copy after the [aligned projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6`. All variable copies refer back to individual address bits. The charged length including the whole print is $`N=\Theta(nk)`$.

At each of the $t$ indices take XOR over **all** rows. Use this vector of $t$ aggregate bits as the input to the block construction. Its contest orientation is the XOR of the block outputs. One cut costs at most $BQ$ aggregate queries, each implemented by $4n$ probes of actual printed copies. In particular the entire orientation need never be acquired in setup.

## Putting the winners into the only endpoint

Apply the [serial contest gates](contests.md#contests-with-shared-pins), then the [path through gate prefixes](prefix.md#all-mutual-pairs) at `5407b02397d7ee5ac37713a37583e20e7c7e5b4a`. The whole pair of target maps has locality two on target labels. For any supplied word, even off promise, the physical source is valid and the sole nonzero endpoint contains the entire ordered gate trace and therefore every serial winner. For every label, including malformed ones, the whole forward proposal uses at most two cuts and the backward at most one. Implement each cut by the same deterministic record scans, candidate checks and XORs in fixed order. Thus
```math
p=e=0,\qquad q\le 8n B Q,\qquad
\frac{4q}{N}=O\!\left(\frac{B Q}{k}\right)=o(1).
```
Choosing a proposed name is free in this accounting. The decoder reads no further source bit.

By default put the first mask bit in the physical first position as in the path, reporting red. To obtain the fair-coin variant, include a fixed zero gate after gate one and keep the same width on both seeds. The second gate can be XOR of the first gate with itself. With one of the two values of the public coin, put the trace bit for this zero in stage $A$ first instead. Both choices are permutations after complementing the source activity. The terminal mask still makes the endpoint nonzero. All source equations and the cost bound persist. This yields one red or one blue name according to the **same** coin on both controls, both promises and every filling, even when the predictor knows it. On failed seeds the answer has the wrong colour and is still unique.

## Why the hidden data simulate independent bits

Fix **any** ordered choice and either side of [the control exchange](../bit-redundant-seeds/exchange.md#two-controls-two-promised-tables) at `a495f69c2e934b50818f2b03f7206b1288ef1476`. Exactly six distinct rows are hidden. Fix the public seed and every exterior address. The six rows' selected sites are independent fair bits under the uniform control law. Furthermore one may include the up to $a$ arbitrary additional probes outside those selected sites. Indeed, in any one field the total number constrained by the whole selected list and such probes is at most
```math
k/32+\lfloor w/4\rfloor\lt w .
```
Deleting these columns from the address matrix leaves full row rank by its nonzero row-combination weight. The specified sites thus have uniform joint marginals in every fibre. The fields are independent. This argument applies separately to every realized adaptive transcript, without assuming a product law for the entire addresses.

Consequently the aggregate word is uniform independent of the fixed exterior. Given that word, at each index the six selected hidden bits are uniform subject to their XOR being the aggregate bit adjusted by the known exterior. The indices are conditionally independent. We can simulate all observations with just bit access to the aggregate word.

1. Give the fixed exterior, order, side, setup and seed. Simulate the rule's private coins. Answer additional direct probes outside the selected positions by lazy fair bits with repeats remembered. The preceding rank calculation justifies this under conditioning on **all** selected sites.
2. Within one selected index, answer each of the first five distinct hidden bits by independent fair bits. The sixth uses the aggregate query and the known XOR of the other bits and exterior. Repeated copies always return the stored answer.
3. For each chosen label simulate the whole pair of proposals. Whenever the scan computations use an aggregate index, read that bit and if necessary fill all six entries there uniformly subject to the observations and parity. One can thus provide the full actual printed probe transcripts for these calls too. This is at most $3BQ$ aggregate probes per pair. For the optional transcripts of the affine simulation, apply the same rule for each actual pair used in those recipes. There are only constantly many per request for fixed locality.

The first five bits in step 2 carry no information about that index's XOR. The conclusion is exact even after direct probes interleaved with label calls. At a fresh direct charge to the aggregate word all six entries at that index must have been acquired by direct probes, since a scan there would already have revealed the aggregate bit. Such charges are at most $`\lfloor a/6\rfloor`$. With $T$ actual pairs in all, including helper pairs when supplied, the direct simulator uses at most
```math
\lfloor a/6\rfloor+3TBQ
\le t/90+3TtQ/M\le t/80
```
for all sufficiently large $D$ whenever $`TQ/M=o(1)`$. In particular any bounded number of labels is allowed. The simulator can use external randomness independent of the aggregate input. Its output at an exactly predicted name determines every winner. The information bound therefore gives success at most
```math
128\eta/3+2\exp(-D)+1/D=o(1).
```
This holds conditional on every fixed ordered choice, side, exterior and common seed. There is no alternative accepting name, no extra source-failure name and no reliance on unpredictable private randomness of the transformation.

## Scope of the obstruction

[The first adverse example](contests.md#what-fails-at-the-assigned-budget) used too few fresh sites, which the assigned direct probes could read. Here the same target path sits over the record construction and many block XORs. This reaches the actual direct allowance. Both examples are deliberately about controls. The present one also meets the true printed cost cap on *every* input. None of these features certifies the two-colour success premise.

The calculation uses redundant **address bits** that can vary while a whole decoded pointer remains identical. A whole-pointer oracle does not provide them. Arbitrary preprocessing of an explicit print is allowed in the model and every bit it reads is charged to setup. Reading all $N$ bits already leaves the sublinear regime. There is no lower bound here on general explicit polynomial-time preprocessing or a claim about the computational cost of discovering an endpoint.

## Checks

[Six.lean](Six.lean) proves the bijection between opposite-XOR completions of any proper partial six-bit assignment by flipping an unobserved site. It also verifies the rounded $1/80$ budget for the displayed packing and $`720(3TBQ)\le t`$. Trust-zero pinned Lean with warnings fatal reports only `propext` and `Quot.sound`. The projection correspondence, independence across indices, interpretation of the adaptive simulation, choice of stages and overall inference are hand proofs, using the component proofs linked above.

[check_six.py](check_six.py) checks 729 partial assignments and 64 pairs of additional positions on a toy parity field, with repeats. In 512 seeded adaptive trials it checks lazy parity completions and the charge invariant, with 1,036 direct aggregate charges and 5,930 distinct scan grants summed over the trials. It checks 492,287 integer packing and budget cases.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_six.py
```
