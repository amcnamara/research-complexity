# Preserving a small run count while prescribing the endpoint ranks

The [weight example](weight.md) pays one run per fixed number of weights. Here start from **any** small occupied count, even $`M=o(d)`$ if attainable. The replacement may change the original keys. Its own keys can all survive on many faces at once. We give the general sufficient conditions and the exact query, then apply them to graphs separately.

## Input and result

On all words of total weights from $P$ through $`U=P+d-1`$ suppose one signed source gives the required bit $f$. Use the [same model and order](weight.md#inputs-and-promise). Write $s$ for the total gates, $q$ for its NOTs and $M$ for one plus the output falls in its attained key list. Put $`m=M-1`$ and $`p=\lceil\log M\rceil\le q`$.

Supply two positive circuits $A,B$ of total size $g$ and an ordinary circuit computing a $p$-bit integer $`c\in[0,m]`$ at cost $z$. For $`M=1`$ use zero. Require on the promise only

```math
A\le f\le B. \qquad (5)
```

Call a restriction covered if for **each** integer $`0\le i\le m`$ it contains a word of weight $P$ with $`A=1,c=i`$ and a word of weight $U$ with $`B=0,c=i`$. This can be the same pair of layers for arbitrarily many restrictions. Each restriction is a subset of the promise. It can be given as the image of a map.

**Claim.** One redesigned source still agrees throughout the promise, has exactly $p$ NOTs and costs

```math
O\big((p+1)(s+q+1)+M(q+p+1)+g+z+n\log^2(n+2)\big). \qquad (6)
```

On every covered restriction its distinct keys consist of both answers at every $p$-bit word representing $`0,\ldots,m`$, in that order. There are no additional keys on the promise. Thus if at least one restriction is covered, the run count is **exactly the old $M$**, on the new source and on every covered restriction. Every single NOT passes the [individual fault test](weight.md#reading-the-rank-with-essential-negations) there.

The hypothesis is about the existence of representatives for each color at two extreme weights. We require no positive test of $f$ on an interval and no special form of the old transcript on the representatives.

## Updating the cuts

For each word let $r$ count the original falls through its key, starting at zero. Then $`2r+f`$ never decreases in key order. Its cuts $`H_t=[2r+f\ge t]`$ are suffixes. This uses only attained keys. It does not require that every address or every score is present.

Use $`D=[|x|\ge P+1]`$ and $`E=[|x|\ge U]`$. Define a new rank by

```math
r'=
\begin{cases}
c & A=1,\ D=0,\\[0pt]
m & A=1,\ D=1,\\[0pt]
c & B=0,\ E=1,\\[0pt]
0 & B=0,\ E=0,\\[0pt]
r & A=0,\ B=1 .
\end{cases} \qquad (7)
```

On $`A=1`$ the answer is one, so the rank can take any value at the bottom if we send every strictly higher word in this set to the maximum. The dual rule works on $`B=0`$. These two regions cannot overlap on the promise. In particular $`0\le r'\le m`$.

Only two special-purpose negative values are needed. Let $a$ agree with $`\neg A`$ at weight $P$, and $b$ agree with $`\neg B`$ at weight $U$. For the first color test below use the code evaluated at the proposed bottom weight, and for the second use the proposed top weight. The two evaluations may be wrong off their respective layers. For $`1\le t\le2m+1`$ use

```math
\begin{aligned}
[2r'+f\ge t] ={}&
 (A\land(D\lor[2c_{\rm low}+1\ge t]))\\[0pt]
&\lor(B\land H_t\land(D\lor a))\\[0pt]
&\lor(E\land b\land[2c_{\rm high}\ge t]).
\end{aligned} \qquad (8)
```

If $`A=1`$, then $`B=1`$. At the bottom $a$ is zero so only the first term can accept, and higher up the first term is true. If $`B=0`$, then $`A=0`$ and only the last term can accept, with the top test exact there. In the remaining case the middle term equals $`H_t`$ and the others vanish. This includes $`P=U`$. Larger thresholds give the constant zero. There is never a need for disjointness outside the promise.

### Positive evaluation at two endpoints

Use the [single-read candidate's endpoint inversion](https://github.com/amcnamara/research-complexity/blob/391e003041076de22bac42a6783f68590b2a9cbd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/singleton-read.md#gate-construction) and [the sorting check](https://github.com/amcnamara/research-complexity/blob/cadc70ac4be213ecc789aabcdf39ca8b27cbf729/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-splice/review.md#recovering-every-seed-at-the-final-address). Sort the input bits once with a padded descending bitonic network. Its sorted wires supply both thresholds. For each proposed weight independently give sorted position $j$, numbered from one, the constant complement $`[j\gt\text{proposed weight}]`$. This is exact on that layer. Running the comparators backwards with the recorded inputs recovers every input complement there, since

```math
\neg x=\neg(x\lor y)\lor(y\land\neg(x\land y)).
```

Swap the roles for the other operand. Both traversals and the forward sort cost $`O(n\log^2(n+2))`$ gates. Evaluate the gate duals for $a,b$ on their appropriate rails. Evaluate both polarities of the ordinary code for each proposed weight by De Morgan, exchanging the two wires at NOTs. All these circuits are positive in the raw data and together cost $`O(g+z+1)`$. No truth condition on a wrong set of rails is used in (8).

## Sharing the readout and recording its actual NOT inputs

Use the [reviewed query construction](https://github.com/amcnamara/research-complexity/blob/5e30bcb7f6efc77df2b69d245d7721f5a0650e67/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/review.md#reading-a-variable-cutoff) with the new positive processing (8). The previous review concerns its pinned full-cube claim. Here the first retained key in each suffix of the **promised** list is nonuniform advice. For an empty suffix disable the old query. Given the complements of the address and answer of that key, replace every old NOT output by its supplied complement. Call the frozen incoming wires $`u_j`$ and the frozen answer $y$. OR into $y$ the supplied last complement. In reverse order with $`z_j`$ the supplied complement of address bit $j$ update

```math
y\ \gets\ (u_j\land z_j)\lor((u_j\lor z_j)\land y).
```

At the first differing address bit the two operands agree on the strict comparison. Earlier gates pass it through. With no difference the last comparison is exact. This uses only positive gates, one old evaluation and $`O(q+1)`$ extra gates per level.

Take a complete tree of $`2^p`$ leaves. A node splitting at rank $i$ selects the modified threshold $`t=2i`$, and leaf $i$ selects $`t=2i+1`$. Start with one root flag high. At each depth use the ORs of flags selecting each control bit. Include the old cutoff complements and enable for $`H_t`$, a valid-query bit for the new cut, and the needed color thresholds. Constant-threshold comparison of a $p$-bit word is positive in its bits by folding from low to high, using AND at required ones and OR at zeros, starting at one. Use one such test per node and per color evaluation, masked by its flag. Disable out-of-range nodes. Thus the reply is positive in the flags at this level and equals (8) when exactly the requested flag is high. Mask the final answer also by the OR of all leaf flags.

Feed each internal reply to one NOT, then split every flag by AND with the reply and with its complement. Inductively there is one active flag whose interval contains $`r'`$. The NOT inputs are exactly the bits of $`r'`$ from high to low. The active leaf returns $f$. The tree has fewer than $`4M`$ nodes and $`p+1`$ query depths. The controls and color comparisons cost $`O(M(q+p+1))`$ and the split costs $`O(M+p)`$. With the shared circuits already counted this proves (6). This derivation does not build $M$ source copies.

At the prescribed witnesses, (7) realizes both answers at each rank. The individual NOT tests still work with shared evaluation. On the bottom yes at rank zero a zero output or bypass at the tested NOT kills every flag, leaving the final mask off. On a top no at rank $`2^j`$, forcing bit $j$'s NOT output high activates the spurious left alternative. Every further reply is positive in the current flags. As long as a particular wrong flag remains active the reply is at least the one on just that flag. The splits down the rightmost path of the left alternative all compare true, and its leaf $`2^j-1`$ also compares true. Extra flags cannot destroy that path. The faulty circuit thus accepts a no. Padded requests contribute no problem because the path lies below a genuine rank.

**Scope.** The new gate order, rank and keys belong to one physical signed circuit. A positive clipping of scores alone would not prove this actual-key statement. Optimizing a DAG after fixing its pins, replacing the readout, or using its raw inputs as well as suffixes are separate questions. Individual gate faults do not certify that the DAG is smallest. In particular the construction spends its size overhead explicitly.

## Checks

[Endpoints.lean](Endpoints.lean) checks the score formula, rank range, endpoint prescription and comparator reversal in Lean 4.19.0 at trust zero. Only subsets of `propext` and `Quot.sound` occur. [endpoints.py](endpoints.py) exercises a signed source with seven attained keys and three runs, including a missing answer and unused transcripts. It evaluates sorting and reversal, the selected frozen address and the modified readout on six promises. The 2,268 evaluations and 11,340 threshold checks include 428 raised and 243 lowered ranks, 36 prescribed representatives and 36 faults. The graph coverage and asymptotic circuit bounds are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight
python3 -B "$dir/endpoints.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Endpoints.lean")
node graph/github_math.cjs "$dir/endpoints.md"
```
