# Moving the reads after seeing the labels saves a linear number of calls

For [either print family](thresholds.md) put $`L=n^2`$, $`a=n`$ in the compact construction or $`a=n-1`$ in the clock construction, $`d=a-\lfloor\log_2 L\rfloor`$ and $`r=\ell d-1`$. This is one bit below the old direct threshold with the colour supplied. Let $`q_{\rm move}`$ and $`q_{\rm fixed}`$ denote the respective minimum worst-case label counts for a hit with movable or fixed print positions. Both permit adaptive labels, arbitrary computation, full setup charged against the read budget and ideal trials including outputs. Then for sufficiently large admissible $n$,

```math
d+1\ \le\ q_{\rm move}\ \le\ d+12,\qquad
q_{\rm fixed}\ \ge\ (1/\log_2(5/4)-o(1))d\ \gt\ 3.1062d .
```

The lower bounds are [restoration and counting](count.md) and [the per-role likelihood bound](channel.md). The upper bound uses no reads until the labels have chosen **one of three roles**. It uses no answers to trials for control except stopping at a hit. It actually leaves $`\ell-1`$ physical reads unused. With either common colour allowed and unknown at this same budget, add at most one call to the upper bound. All lower bounds persist by restriction. The separation thus holds on the whole agreement promise. [The threshold with no supplied colour](thresholds.md#direct-thresholds) is higher. At one bit below that higher threshold both minima are exactly one.

## Simulating a pair of roles with an exception

Use private coordinates of length $a$ for each role. For clocks take the first $`n-1`$ raw digits and reconstruct the remaining one by parity. The tags and raw digits are available on **the one vertex given to a label**. A Boolean question may specify three different functions, one on each role.

Consider fixed Boolean values $u,v$ specified by functions of two respective names. In the third role let $`x_1,\ldots,x_t`$ be a chosen prefix of its private coordinates. Make $t$ witnessed calls for $`1\le t\le a`$, giving replies $`y_1,\ldots,y_t`$. In every call use the original two functions on the first two roles. In call $j$ on the third role, find the first $`h\lt j`$ with $`x_h\ne y_h`$. If it exists give the value $`y_h`$. Otherwise give $`x_j`$. This describes the question using only public choices and past replies.

If there is a first discrepancy at $h$, the response there had to be $u$ or $v$. Every subsequent response is also $u$ or $v$ because the third role now supplies $`y_h`$. Consequently

```math
y_t\in\{u,v\}\quad\text{or}\quad (x_1,\ldots,x_t)=(y_1,\ldots,y_t).
\qquad (1)
```

This works when the witness changes on every call. In particular it works with any identical functions answered consistently. The prefix in (1) is **reported** by the response sequence, without exposing the print.

## Two short tests before the long simulation

Call the roles $A,B,C$. Let $b,c$ be the first private digits of $B,C$ and let $`x_1,x_2`$ be the first two of $A$. We want a witnessed bit for each of the pairs

```math
(b,c),\qquad (b,1-c).
```

Exactly one of the two pairs is unanimous. Fix one pair $`(u,v)`$ and one digit $`x_j`$. Make two calls with role values

```math
(x_j,u,v),\qquad (1-x_j,u,v),
```

in the order $`A,B,C`$. Denote the replies by $`h,k`$.

* If $`h=k`$ then $`h\in\{u,v\}`$. Only one of the two role-$`A`$ values equals $h$, so the pair must explain at least one reply.
* If $`h\ne k`$ and $`u=v`$, then $`x_j=h`$. Otherwise the first reply forces $`u=v=h`$ and all three values at the second call would equal $h$.

Apply this test to each of the two pairs at each of the two digits, costing at most eight calls.

**If there were no equal replies within any test**, form two length-two strings, one from the first replies of each pair in digit order. The string belonging to the unanimous pair is the true role-$`A`$ prefix. Read digits $3$ through $`d+1`$ of $A$, using $`d-1`$ direct probes. Try all completions for both prefixes. This is at most $`2\cdot2^{a-d-1}=2^{a-d}\le L`$ names. This branch is finished.

**If a test gave equal replies**, we have a genuine answer for one pair. Take the first such answer in a fixed order. For the other pair use the long simulation (1) with the first $`d+1`$ private digits of $A$. This fits since $`\lfloor\log_2 L\rfloor\ge2`$. Let $S$ be the set of role-$`A`$ names with the prefix reported by that simulation. Thus $`|S|=2^{a-d-1}\le L/2`$. Outside $S$ we now have two genuine pair replies. This uses **one** long block.

## Choosing a role

Write $y,z$ for the replies in the order $`(b,c),(b,1-c)`$, regardless of which came first. If $`y=z`$, choose $B$ and predict $`b=y`$. Otherwise choose $C$ and predict $`c=y`$. Indeed, outside $S$ the two last replies are genuine pair replies. Equal replies cannot both come from opposite values $`c,1-c`$. If the replies differ and $`c\ne y`$, the first forces $`b=y`$ and the second cannot differ. Rename the chosen role $D$ and the remaining one of $B,C$ by $E$. Write $g$ for the indicator that the predicted digit in $D$ is right, and $s$ for the indicator that the true role-$`A`$ name lies in $S$. We have proved

```math
s\lor g .
```

One might spend trials on $S$ and also try every completion in $D$ consistent with the prediction and $`d-1`$ reads. At powers of two that latter list alone can exhaust the budget. This issue occurs throughout the signed-clock sequence.

## Three calls to respect the exact trial budget

Use (1) again for two calls on the pair $`(1-s,g)`$, with a two-digit prefix of $E$ as the third input. This is a legal pair of functions because membership in $S$ is tested on the role-$`A`$ vertex alone, and $g$ on the role-$`D`$ vertex alone. Let $u$ be the last reply and $e$ indicate that the true role-$`E`$ name matches the reported two-digit prefix. Then $`e\lor (u=1-s)\lor (u=g)`$.

* If $`u=0`$, we know $`s\lor e`$. Indeed $`g=0`$ would itself imply $`s=1`$.
* If $`u=1`$, a wrong prediction implies **both** $`s=1`$ and $`e=1`$. Ask one last witnessed question with the functions $`(1-s,g,1-e)`$ in roles $`(A,D,E)`$. A one proves $g$. A zero proves $`s\lor e`$.

There are two ways to finish.

1. Given $g$, read $`d-1`$ other private digits of $D$ and try at most $`2^{a-d}\le L`$ completions.
2. Given $`s\lor e`$, read $`d-1`$ private digits of $E$ outside the two prefix positions. Try $S$ and all role-$`E`$ completions matching the reported prefix and those reads. Their total number is at most $`2^{a-d-1}+2^{a-d-1}\le L`$.

In either case the trial list contains an entire true name. The count is $`8+(d+1)+2+1=d+12`$ witnessed calls at most and $`(d-1)\ell`$ paid read bits. Clock helper fields are computed from the completed word and the known colour. Every branch is deterministic and works for every legal total rule.

## A single physical implementation

Use three banks of raw positions. In every role choose digits $3$ through $`d+1`$ inclusive as the bank of possible paid digits. The controller selects the bank after the labels. For each of $`(d-1)\ell`$ requested positions there are three known addresses and two selector bits shared by all. A read port charges one accessed position per operation. For a **fixed wiring** implementation using binary multiplexers, the union has $`3(d-1)\ell`$ input positions. The multiplexers cost $`O(d\ell)`$ binary gates and the XORs cost $`(d-1)(\ell-1)`$. This union is larger than the original budget for large $d$. The fixed-position lower bound even permits changing which of the wired inputs are used and when. Their physical union induces predetermined role caps, regardless of any gate reuse.

A question can compute the first disagreement by a linear scan of the prefix with a found flag and stored response. Its size is $`O(m)`$ in binary gates including tag selection, comparisons with earlier prefixes and deterministic values off the three tags. Prefix constants are earlier reply pins on the controller. Over the whole dialogue this uses $`O(dm)`$ gates and pins in addition to the witnessed calls. With $L$ candidate slots, public completions, branch selection and computation of all helper fields cost $`O(Lm)`$ further gates and pins, even reconstructing a separate XOR tree per slot. Fill any spare slots by duplicating candidates. Outputting the list entails $`Lm`$ bit slots or their serial equivalent. Ideal testing and selecting a verified name can use at most $L$ membership calls on $m$ pins each and $`O(Lm)`$ selection gates. If tests themselves inspect a printed map those accesses would also be charged. No implementation of either ideal primitive by ordinary gates is assumed.

In a direct indexed description, with $`G=dm+d\ell+Lm`$, the joint layout uses $`O(G\log(N+G))`$ bits for bounded-input gates, indices and pins, apart from the internals of those primitives. Fan-out is allowed. Conversely, prune a joint acyclic circuit to the output cones. With $R$ distinct print inputs, $j$ ordinary gates of fan-in at most two, $k$ single-output special gates with $T$ incoming pins in all, and $o$ output slots, one has

```math
R+j+k\le 2j+T+o .
```

Every retained node has an outgoing wire or output slot. A shared input is counted once on the left. Each gate specifying a question must use only already paid data and its vertex argument. In a topological evaluation, a joint circuit with $`R\le r`$ thus gives a strategy with fixed available positions and the same calls. In the reverse direction a per-path read bound does not bound this union by $r$, even for the three banks above. General decision-tree expansion could also duplicate exponentially many histories. At the higher one-call boundary the $d$ suffixes fit in one bank and the same parity and listing costs apply with no bank selection.

For comparison one can do without any paid positions in $A$. Skip the short tests and perform (1) for both pairs, using $`d+2`$ digits of $A$ each time. The union $S$ of their two exceptional prefix classes has size at most $`2\cdot2^{a-d-2}\le L/2`$. The same choice and three final calls work verbatim. This costs at most $`2d+7`$ calls and two possible banks, with just one used per execution.

## Verification

[Dialogue.lean](Dialogue.lean) proves (1) for Boolean histories of arbitrary length, the complementary tests and their two prefixes, the chosen digit implication, and the last three calls' logical guarantee. Lean 4.19.0 reports `propext` alone for `pairReply` and `selectDigit`, `propext` and `Quot.sound` for `twoPrefixes`, and no axioms for `single` and `repair`. Positions, list sizes, clock reconstruction and circuit costs are hand deductions. [dialogue.py](dialogue.py) checks the label transitions, branch choices and exact list budgets on finite examples. These are author checks.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Dialogue.lean")
python3 -B -Werror "$d/dialogue.py"
```
