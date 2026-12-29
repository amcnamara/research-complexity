# Fixed positions, shared gates and the price of a label

The [adaptive lower bounds](tradeoff.md) allow even the *set of positions read* to depend on the replies. Circuits made of ordinary bounded fan-in gates have an extra constraint. The set of all input positions wired to the output cone is fixed. A multiplexer can select a different wire each time, but the cost of the cone includes all its possible inputs.

## A sharper inequality

Use either [construction](compact.md) or its [common-parity variant](colour.md), with the corresponding dimension and $d$. Allow any set of $R$ print positions fixed before the input, however scattered across both maps, in combination with $q$ witnessed calls and $L$ ideal attempts. Even reveal all $R$ bits up front. The labels and attempts may still be adaptive. In role $i$ let $`p_i`$ count the variable digit suffixes for which **all** $\ell$ bits are supplied. Ignore fixed colour digits. If all $`p_i\lt d`$, then

```math
q\ \ge\ 3d-2-\sum_{i=1}^3p_i.
```

Indeed fix a jointly feasible assignment to the exposed bits, for example by starting with words of a public fixed colour. Every unfinished address is freely completable to either parity. The three word pools remain independent. If $a$ is the dimension, pool $i$ contains at least $`2^{a-p_i}`$ possibilities. Its budget for fresh calls is $`d-1-p_i`$ majority cuts while keeping more than $L$ possibilities, since $`2^{a-d+1}\gt L`$. Give each fresh label to a role with budget left, and replay every repeated answer. If all three budgets cover the calls the strategy can be made to miss, just as in the [one-witness argument](tradeoff.md#two-adversaries). This proves the inequality. It allows full knowledge of how the fixed observations are divided between the roles. For a per-execution bound on adaptive reads alone, the final division need not be known in advance.

Since the suffixes occupy disjoint positions,

```math
R\ \ge\ \ell\max\{0,\min(d,3d-2-q)\}.
```

In particular, when $`q\le2d-2`$, $`R\ge\ell d`$. Direct inspection already attains this on a fixed-colour slice, using no calls. With one fewer position the strategy needs at least $`2d-1`$ calls. For example on the compact slice, $`n=128`$, $`L=16{,}384`$ and $`\ell=4`$ give $`d=114`$. Direct lists need $456$ reads. At $455$ reads the elementary adaptive bound gives $58$ calls, [the weighted estimate](weighted.md) gives at least $66$, and the bound for a fixed set of positions is $227$. Indeed $\log_2((1+\sqrt5)/2)\lt0.695$ and $\sqrt{195}\lt14$, so $65$ calls give a right side below $113+1.39\cdot65+1.695\cdot14\lt228$ in the weighted inequality. These are lower bounds in two models. They do not separate their optimal costs.

## Accounting for the circuit

For specificity consider an acyclic Boolean circuit with $m$ output wires for one proposed endpoint, $s$ ordinary fan-in-at-most-two gates and $q$ additional single-bit witnessed label gates. Each label gate uses a fixed public function of its input parameters and one endpoint. The parameter wires can include prior answers and arbitrary computed wires. The promise on the output is the [one-bit rule](tradeoff.md) conditional on these parameters. Identical induced questions must accept the same bit. With syntactically distinct queries allowed to disagree our consistent adversary is still legal. Count all incoming parameter pins of all label gates with multiplicity in $t$. Constants and fan-out are free. If an implementation uses a circuit to build a label or its parameters from the print, include its gates and input positions. A stored lookup table depending on the input is also subject to these charges. A fixed input-independent function at a label gate may even be arbitrarily expensive internally for the lower bound.

Trim unused gates. Let $R$ count distinct physical print inputs in the output cone, including every parameter and setup input. There are at most $`2s+t+m`$ gate argument and output positions. Each retained gate and every one of the $R$ distinct inputs must occupy at least one such position. Hence

```math
R+s+q\le 2s+t+m.
```

Evaluate in topological order, giving the strategy all $R$ inputs, and call the label rule on each induced function of one vertex. Correctness for every reply rule implies the fixed-position lower bound for $L=1$. In particular, on the compact public-colour family,

```math
s+t+m\ \ge\ \ell n\qquad(q\le 2n-2).
```

This counts each physical ordinary gate once regardless of reuse. Since $`\ell n\sim N/4`$ and $`m=o(N)`$, even a linear number of calls in the indicated range still requires $`s+t\ge(1/4-o(1))N`$. Large fan-in at a parameter gate must be charged. Conversely, $`n(\ell-1)`$ binary XOR gates and $`n\ell`$ distinct input positions suffice for the compact single answer with a supplied common colour, by reading the first role. With physical gate addresses printed in binary, a straightforward layout takes $`O(n\ell\log N)`$ bits. Its XOR trees can have depth $`\lceil\log_2\ell\rceil`$, and the addresses follow from the public format. For the second family replace the dimension in the lower bound by $`n-1`$, and use the $n$ raw digits and $`O(n)`$ further XOR gates for an upper bound including all auxiliary output fields. No lower bound of order $`N\log N`$ on compressed circuit descriptions follows.

With explicit candidate-test gates one may add their input pins to $t$ and count each trial toward $L$. If several final words are output, use their full output width in the pin inequality. A random-access machine instead pays the adaptive read bound, with every inspected bit charged. A word read can reveal several bits, and the bit count must then include all of them.

## Scope of the implication

This calculation concerns recovery of one **name**, including all its digits. It does not force an ordinary colour separator to produce such a name or to use a particular completion. In the compact image a single colour suffix suffices for agreement. On the second image the [diagonal restriction](colour.md#consequences-for-names-and-colour) separately gives a linear ordinary gate bound on the common bit. Both images allow inexpensive computations at full access. A proof about arbitrary polynomial-time separators would need to survive reading the whole print and processing it with arbitrary polynomial sharing. There is also no reduction here from arbitrary full search to the exactly-three agreement promise.

A proposed implementation of the label interface by calling a separator on a transformed print must pay for synthesis, every read of the original input, the separator's gates and any decoding. In particular the transformed input may depend on information invisible to the label-only strategy. This analysis cannot charge the separator for revealing an endpoint when it was asked for only one bit.
