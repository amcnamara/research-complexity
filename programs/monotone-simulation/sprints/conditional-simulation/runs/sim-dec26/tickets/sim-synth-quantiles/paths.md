# An ordered test for rounding positive score cuts

**Candidate.** Test the supplied tail at its own address on each link of an alternating list. With an exact positive answer on each weight band, only certain ordered tuples matter. An inverse-polynomial directed gap on every such tuple suffices to recover a single exact score at the same integer capacity. This permits different thresholds at different addresses and weights. There is an exact converse for that rule, even with real-valued probabilities and unrestricted threshold precision.

## Setup and gap

Use $n$ bits, one target $F$ and $K$ available ranks. Put $`t=2K-1`$. Charge each binary AND and OR once in a nonuniform DAG. Positive tests have no NOT. Count every unary NOT, including on inputs, when using ordinary circuits. Inputs, constants, wires and fan-out are free.

A finite external law independent of the word draws a score $`0\le J\le t`$ with all its nested cuts $`[J\ge i]`$ computed positively, of mean **joint** size $S$. Denote the tail probabilities by $`p_i(x)`$ and take $`p_0=1,p_{t+1}=0`$. Pointwise parity error at most $`\epsilon`$ means $`\Pr[J(x)\bmod 2\ne F(x)]\le\epsilon`$ on every word. Only the probability law and its cost are assumed. Its support size and probability precision may be arbitrary.

Partition the weights into $B$ ordered consecutive bands. Write $`b(x)`$ for the band index. Assume available positive answers correct throughout each band at joint cost $P$, before clipping. Start with singleton weights for an ordinary circuit of size $A$. At weight $w$ the complement of input $j$ is the test that at least $w$ **other** bits are one. Compute both signs of each ordinary gate, swapping wires at NOT. Full weight and all omitted-input counts together cost at most $`2(n+1)n^2`$ gates by the prefix count recurrence. The layer copies cost at most $`2(n+1)A`$ further gates. For increasing $F$ and any fixed band size $d$ one can instead use [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) at $`n^{d+O(1)}(A+1)`$ per band. There is no general growing-width assumption here.

Take a tuple $`x_0,\ldots,x_t`$ with yes words at even positions and no words at odd ones. Call it ordered if

```math
b(x_0)\lt b(x_1)\le b(x_2)\lt b(x_3)\le\cdots\lt b(x_t).
\qquad (1)
```

Strictness is required precisely on the yes-to-no links. Define

```math
\Delta=\min_{\text{ordered tuples}}
 \max_{1\le i\le t} \big(p_i(x_{i-1})-p_i(x_i)\big).
\qquad (2)
```

If there is no tuple put $`\Delta=1`$. The statistic on a link is fixed before choosing the tuple. Each interior word serves both links. This is a different test from [the alternating game](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#finite-statement), which can choose any positive test on a link and uses laws at the positions.

## Exact threshold criterion

Work first with the actual $`p_i`$, abstracting from the cost of thresholding a real probability. Let $`D_a`$ equal the answer on band $a$, zero below and one above. For band endpoints $`[\ell_a,u_a]`$ clip its positive answer $`F_a`$ as

```math
D_a=[|x|\ge u_a+1]\lor([|x|\ge\ell_a]\land F_a).
```

Take boundary tests $`C_0=1,C_{t+1}=0`$. For each $`1\le i\le t`$ consider tests

```math
C_i(x)=\bigvee_a \left( [p_i(x)\ge h_{i,a}]\land
  \begin{cases}
  D_a(x) & i\text{ odd},\\[0pt]
  [|x|\ge\ell_a] & i\text{ even}.
  \end{cases}\right)
\qquad (3)
```

Thresholds are arbitrary, with omission allowed. At even addresses this amounts to a quantile decreasing weakly with weight. An odd address can use its own band answer and all previous thresholds. Require the implications

```math
C_i(x)\le C_{i+1}(x)\quad
\text{if } F(x)=1-(i\bmod 2),\quad 0\le i\le t .
\qquad (4)
```

**Claim.** Such tests exist exactly when $`\Delta\gt0`$. More generally, for necessity we need only that a passing test $`C_i`$ stays true from the earlier to the later word on link $i$ whenever the band order in (1) holds there and $`p_i`$ does not decrease. Formula (3) has this property. For odd $i$, a term accepting the yes word uses a band no higher than its own. The later no word lies strictly above that band. For even $i$ the inclusive lower boundary suffices. A tuple on which none of the tails drops therefore propagates truth by (4) from the constant one to the constant zero.

**Sufficiency.** Set $`C_0=1`$. At link $i$ look at the words of the required sign at position $`i-1`$ that pass $`C_{i-1}`$. In each band with such a word take $`h_{i,a}`$ to be the minimum $`p_i`$ on those words. Omit empty bands. All selected words pass $`C_i`$, giving the implication at position $`i-1`$. A word of the required **next** sign passes exactly when one of these earlier words can precede it with the specified band order and no tail drop. Indeed at an odd link the next word is a no, so the current-band term cannot help. At an even link equality of bands is allowed. Induction makes the passing words of the next sign precisely the attainable ends of prefixes. At $t$ no such no word remains. This proves the last implication. The minima choose wiring nonuniformly and are never evaluated by the circuit.

The tests need not be nested across addresses. For the actual cuts take the prefix ANDs through $i$. The score is the index just before the first zero. It lies between zero and $t$, and (4) ensures its parity is $F$ on the whole cube. Its half rounded down is one nondecreasing rank strictly below $K$. This step uses the [prefix rule](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications). The converse concerns the implications of the raw tests. Other positive gates or a different law need not satisfy this rule.

## Compiling an inverse-polynomial gap

If $`\Delta\ge\delta\gt0`$, use

```math
m=\left\lceil 16(n+\lceil\log_2(t+1)\rceil+4)/\delta^2\right\rceil .
```

For $m$ independent draws, Hoeffding and the union bound on all words and tails give failure probability at most $`2^{n+1}t\exp(-m\delta^2/8)\lt1/4`$ for accuracy $`\delta/4`$. By Markov, total cost is at most $`4m(S+1)`$ with probability at least $`3/4`$. Fix a common successful list. Each ordered tuple still has some empirical drop at least $`\delta/2`$. Use integer counts in (3). No margin from a preselected quantile is needed. Run the minimum construction **after** fixing the list.

All thresholds of each list of $m$ bits cost at most $`2m^2`$ gates by updating the prefix counts with one AND and one OR per entry. A joint sufficient bound for all exact cuts is

```math
4m(S+1)+2tm^2+2(n+1)n^2+P+2B+2Bt+t .
\qquad (5)
```

For singletons take $`P=2(n+1)A`$ since the complement tables were charged. The remaining terms include clipping, masking, union and prefixes. Selector bisection costs $`O(K)`$ binary gates and $`\lceil\log_2 K\rceil`$ NOTs. Split the active rank interval by its even midpoint, combine masked tests before the single inversion at each depth, and read the selected odd cut. The argument works on promises by restricting the tuples, minima and implications to the promise. In that case only correctness there follows.

## Test by error at the assigned addresses

Let $`e_i(x)=\Pr[J(x)=i]`$. At position $i$ of an alternating tuple this is wrong parity mass. For each tuple the exact identity is

```math
\sum_{i=1}^t(p_i(x_{i-1})-p_i(x_i))
=1-\sum_{i=0}^t e_i(x_i).
\qquad (6)
```

Thus if the largest sum of the assigned errors on **ordered** tuples is at most $`1-\eta`$, use $`\delta=\eta/t`$. The sum can be evaluated from the separate worst errors by sign, band and address by maximizing over the orders (1). This retains one word at each position. A word supplies a single difference of its two tails. Independently maximizing the two terms of that difference could lose the bound.

The coarser test $`2K\epsilon\le1-\eta`$ already works without any order or band premise. Use the minima on the whole sign domain, omitting the band factor in (3). The resulting direct bound is also implicit in the [finite sum-of-ranks compiler](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md#exact-count-of-the-falls). The new restriction in (1) can improve both the direct bound and the unrestricted tuple test using these same tails.

### A strict example at the boundary

On six bits set $`w=|x|`$. Below weight three take $`F=x_1\land x_2`$, at three take $`F=x_1`$, at four take $`F=x_1\lor x_2`$, and above four take one. There are four equiprobable draws with scores in $`0,\ldots,3`$. Below weight three use $F$ and above three use $`2+F`$. On weight three form $`z=2+2x_2-F`$. Choose $`r,a`$ as fair independent bits. At and below $`2r`$ keep $z$, at and above $`2r+3`$ use $`z-2`$, and on the two omitted values use $`2r+a`$. This is the [pair deletion rule](https://github.com/amcnamara/research-complexity/blob/82c6610361ff2ce6b634954eccac2f6ebe80e3f6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-coins/examples.md#a-scalar-construction-from-positive-cuts) on that one layer.

Each draw is monotone as a score. A lower yes forces $`x_1=x_2=1`$ on any weight-three extension, where $`z=3`$ gives score at least two. A weight-four no forces both bits zero below it, where $`z=2`$ gives score at most one. The other boundary comparisons follow from the range. Thus the cuts admit positive truth-table realizations. Each word of weight three errs with probability $`1/4=1/(2K)`$ and all other words are correct. Taking $`z=1,2,3,4`$ in order gives an unordered alternating tuple where **every draw** is nondecreasing. All four error maxima in (6) are $`1/4`$. But in (1) with singleton weights at most two positions can occupy weight three. Their maximum sum is $`1/2`$ and the actual minimum maximum drop equals $`1/4`$.

## Checks

Run from here.

```sh
python3 -B paths.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Path.lean
```

[Finite replay](paths.py) compares the threshold recursion with complete tuple enumeration on 22,100 multisets of three nested scores on two bits. It uses all Boolean targets for singleton weights and increasing targets for width two, so every band answer exists. Of 486,200 cases, 455,524 pass and 164,924 need the order compared with the same fixed-tail test on all tuples. The strict example has 100 ordered tuples. [Lean](Path.lean) checks the reachability induction, the link obstruction and transitivity of the extended band order. Link number $i$ there goes from position $i$ to $`i+1`$. Five axiom reports use at most `propext` and `Quot.sound`. These checks leave the circuit realization, costs, probability bounds and asymptotics as hand proofs.
