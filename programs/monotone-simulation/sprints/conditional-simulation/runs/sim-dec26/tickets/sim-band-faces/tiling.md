# Does the lost run count survive tiling?

Use the [nested native restriction](native.md), including its matching premise for the one-unit charge. The answer depends on slack. When the graph has space for every affordable matching test, **extra blocks cannot improve the sum of the certified charges**. The last partial block can benefit. When graph capacity binds, concentrating all slack there can be suboptimal.

## Pricing one tiling

Fix the original central graph interval $I$ of width $w$ with one ignored filling. Let $`m_*`$ denote any uniform run bound $`m_*\ge M_I`$, for example $`M-D`$ from the [branch face](face.md) or [sparse proof](sparse.md). Write $l$ for the actual pruned flag count, $A,t$ as in (7), and $`N=\binom u2`$ for the smaller native length. The mixed range on the new graph is $`[W_u,T_u]`$, containing $`R=T_u-W_u+1`$ weights. Its lower tail is all no, its upper tail all yes.

For each signed block of $`1\le x\le w`$ consecutive mixed weights we can independently place that block inside $I$ by (7), with a new choice of the outside graph edges. The K3 ignored bits stay fixed across blocks. Define

```math
a_*=\min\{At,\lfloor(w-1)/l\rfloor\},\qquad
c(x)=m_*-\min\{a_*,\lfloor(w-x)/l\rfloor\}. \qquad (11)
```

The actual run count is at most $`c(x)`$. Also $`m_*\ge a_*+1`$, by applying (7) to a single mixed weight. We spend just one unit per matching test, even if its true width is higher. A second option is to use an individual weight at charge one, paid for below. We optimize the **sum** of these two kinds of charges. A different circuit, greater width losses, or lack of a drop between two blocks could improve the actual answer.

For $`0\le j\le R`$ signed blocks and as many singletons as desired, the exact minimum sum in this accounting is

```math
C_j=(R-jw)_+ + j m_*
 -\min\{j a_*,\lfloor (jw-R)_+/l\rfloor\}. \qquad (12)
```

Indeed enlarging a signed block by one raises its cost by at most one and can replace a singleton. All starting positions work, so rearrange the lengths as needed. Take total signed length $`X=\min(R,jw)`$. Slack $`S=jw-X`$ can contribute at most $`H=\min(j a_*,\lfloor S/l\rfloor)`$ units. Distribute exactly $H$ units among the blocks at most $`a_*`$ per block, allocating $l$ slack per unit. This respects the limit $`w-1`$ per block. Distribute the remaining $`S-Hl`$ slack arbitrarily within the leftover capacities, possible since $`X\ge j`$. This attains the upper bound on the discount. The empty choice $`j=0`$ costs $R$.

## Rounding and the capacity switch

Write $`R=pw+r`$, $`0\le r\lt w`$. Up to $p$ signed blocks the cost is $`R+j(m_*-w)`$. From $`\lceil R/w\rceil`$ on it is the maximum of

```math
j(m_*-a_*),\qquad
j m_*-\lfloor(jw-R)/l\rfloor. \qquad (13)
```

* If $`m_*l\ge w`$, both expressions are nondecreasing. The floor increases by at most $`\lceil w/l\rceil`$ per step. Thus test only zero, $p$ and $`\lceil R/w\rceil`$ in (12).
* If $`m_*l\lt w`$, the second expression is nonincreasing since the floor increases by at least $`\lfloor w/l\rfloor`$. The first dominates exactly at $`j(w-la_*)\ge R`$, including equality. It suffices to test the integers bracketing $`R/(w-la_*)`$. To check the transition at a nonzero remainder, $`C_p`$ is already minimal up to $p$. If $`p+1`$ is still below the switch then $`C_{p+1}-C_p=m_*-\lfloor(w-r)/l\rfloor-r\le0`$ by $`m_*\le\lfloor w/l\rfloor`$. Otherwise $p$ is the lower bracketing integer. The denominator is positive because $`la_*\le w-1`$.

In particular if $`At\ge\lfloor(w-1)/l\rfloor`$ then $`m_*\ge\lceil w/l\rceil`$, so only the first case applies. At $`p+1`$ blocks for $`r\gt0`$ we may place all slack in one block. Hence

```math
\min_j C_j=p\min(m_*,w)+
\begin{cases}
0 & r=0,\\[0pt]
\min(r,m_*-\lfloor(w-r)/l\rfloor) & r\gt0 .
\end{cases} \qquad (14)
```

If $`m_*\ge w`$ the tail costs $r$ since $`l\ge1`$. Thus this formula also includes the all-singleton minimum. This refines [the constant per-block charge, (13)](https://github.com/amcnamara/research-complexity/blob/52f15469434ce129568fd1548938dc86a1e7d198/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/glue.md#a-signed-central-window-on-k3-gives-full-cube-savings) for this comparison. The result concerns the specified charge (11). There is no lower bound here on arbitrary selectors.

Two integer controls matter.

* $`(R,w,l,a_*,m_*)=(8,6,2,1,3)`$ disproves the initial guess that a full block and one short block always suffice. They cost five. Two blocks of four cost four. This failure of the last-block rule occurs even with $`m_* l=w`$.
* At $`(9,5,2,1,2)`$, two blocks cost four, whereas three of width three cost three. Thus even an extra block can help if capacity binds and $`m_* l\lt w`$.

These examples test the arithmetic. They make no existence claim about the hard hosts or signed circuits at those parameters.

## From these charges to an exact full cube

List the attained keys for each block in order and concatenate the lists in weight order of blocks. Prepend a zero row for the lower constant tail and append a one row for the upper constant tail. Neither tail adds a fall. Every boundary between blocks costs at most one fall. Hence if $K$ is one plus the actual number of falls, then $`K\le\min_j C_j\le R\le N`$ for an optimal choice in (12).

On a signed block $`[a,b']`$ each needed suffix uses a frozen address cut $H$ of size at most $s$ and the clipping

```math
W_{b'+1}\lor(W_a\land H),\qquad W_i=[|G|\ge i].
```

Here $`|G|`$ counts native edges. Tail cuts are single thresholds or constants. For a singleton of weight $y$, the negation of an edge variable equals the threshold $y$ on the other variables **on that weight**. Restrict the same signed circuit to this one weight using (7) with all flags zero. Computing both polarities gate by gate then costs at most $`2s`$ per requested singleton test, plus at most $`N^3`$ gates once for all omitted-variable threshold banks. Indeed sequential insertion of $z$ bits costs $`z(z-1)`$ binary gates for all thresholds, with one AND and one OR per comparison. All positive replacements are exact on the block. The clipping handles their other values.

Rank the new list by its falls and take the $`K-1`$ internal rank cuts and $K$ odd score cuts. Each is a suffix. Use [the ordered decoder](https://github.com/amcnamara/research-complexity/blob/52f15469434ce129568fd1548938dc86a1e7d198/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/glue.md#exact-price-given-the-ordered-comparisons) with live input fixed high since zero now has a row. It recursively halves the list of ranks, using one NOT per level on the union of the active right children. The left children use its complement under their parents. Carry an unpaired parent unchanged. Masks cost $`3(K-1)`$ gates and the final masked OR costs $`2K-1`$. With no singleton replacement the price is at most

```math
\lceil\log K\rceil\ \text{NOTs},\qquad
N(N-1)+(2K-1)(s+2)+5K-4\ \text{gates}. \qquad (15)
```

With singleton replacement use $`2s`$ for $s$ and add $`N^3`$. Only the selected cuts are built, with block starts and addresses fixed nonuniformly. Even an exponentially long original list needs no efficient enumeration. At $`N=\Theta(n)`$, $`s\le n^B`$, $`B\ge1`$, this gives total size at most $`N^E`$ eventually, for instance $`E=\max(3,\lceil B\rceil+1)+1`$. This includes the singleton case and absorbs constant factors.

For comparison one may instead tile the **original** graph mixed range directly with blocks of width at most $d$. For a block of width $x$ the pins in (2) with $`U=V=0`$ suffice. Use one ignored assignment per block and charge $`\min(M,x)`$ or use (1) or (5) to reduce $M$ on that block. With $`T-W+1=p'd+r'`$ and $`0\le r'\lt d`$, the unmodified sum is $`p'\min(M,d)+\min(M,r')`$. Apply (15) with $`N=Q`$. Unlike the nested tiling, different original blocks may move the ignored pins. A loss on the smaller graph should be compared at its own $N$, including the number of copies needed at that length.

## Embedding without tiling

For growing $w$ one can take

```math
u=\min\{\lfloor v/128\rfloor,\lfloor\sqrt{w/2}\rfloor\}.
```

Then $`N=\Theta(w)`$ and $`N+1\le w/2`$ eventually. Use $`J=[0,N]`$ in (7). One placement now gives the entire smaller cube, including the empty and complete graphs. It uses no singleton replacement and retains at most $`M_I-G(w,N+1)`$ runs with (9). With $`w=\Theta(d)`$ this method pays the ambient price $`n^B`$ at native length $`\Theta(d)`$. If $`d\ge n^\delta`$ for fixed $`\delta\gt0`$, the resulting charge in (15) is bounded eventually by $`N^{\max(2,\lceil B/\delta\rceil+1)+1}`$ when the retained count is at most $N$. For larger counts use the singleton fallback and include the cubic bank. If $`d=n^{o(1)}`$, the price estimate $`n^B`$ alone gives no fixed native degree. For instance one may have $`d=\lceil L^2\rceil`$.

The statements hold pointwise at attained lengths. To cover every large triangular length with the constant-fraction construction choose $`n=8(128u)^2`$, hence $`v=128u`$. The direct original construction uses $`n=8u^2`$. Either requires the signed hypothesis at those lengths. For the smaller one-placement construction with $`d\ge n^\delta`$ eventually, one may first take an integer $n$ of order $`u^{2/\delta}`$ with a sufficiently large constant and then **choose** this desired $u$ below the displayed maximum. Here $`0\lt\delta\le1`$ and $`w\ge c d`$ for fixed $`c\gt0`$. A hypothesis only along a subsequence need not reach all lengths.

## What remains conditional

The loss and assembly start from a **given signed window**, including its topological order. Eventual ordinary K3 size $`n^A`$ separately provides a signed circuit by restriction, even at every window. It gives no useful bound here on $M$ beyond the transcript count. It can pay for singleton tests at price $`2n^A`$ independently, or for native HC at $`n=8u^2`$ by fixing the two branches oppositely. It supplies no claimed run saving. A growing saving for the selector at fixed native degree requires $`K=o(N)`$. For the stronger [SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/2dd3882e2c2cb1bb9445ba48af6a63b011f073f8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/budgets.md#test-for-band), put $`h(N)=\lfloor\log N\rfloor-\lfloor\log\lfloor\log N\rfloor\rfloor`$. Its excluded row is reached exactly at $`K\le2^{h(N)-D_{E+1}-1}`$ for the implemented degree $E$ under that external input. A loss of order $`d/L`$ alone implies neither test.

The evidence distinguishes two further questions. For the entire original graph interval, a loss at the logarithmic scale still needs stronger branch widths or a different comparison. For the nested construction the charge already has that scale. When (14) applies, a new gain in the leading tiling term would require more information than (11), such as unavoidable additional missing keys on a full-width block. No conclusion for arbitrary circuit redesign or the family obligation follows.

## Verification

[Tiling.lean](Tiling.lean) checks the total discount upper bound and monotonicity past coverage when $`m_* l\ge w`$. Trust-zero Lean 4.19.0 reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [tiling.py](tiling.py) compares (12) with the direct recurrence for 1,025,973 fixed counts and the rounding rules with 75,998 minima. Of 14,586 cases with $`m_*l\lt w`$, 2,848 strictly prefer more than $`\lceil R/w\rceil`$ blocks. [native.py](native.py) also compares 109,842 uniform block charges, finding 3,282 decreases and 57,742 increases on shortening. Attainment, the decoder, length transfer and the asymptotic implications are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces
python3 -B "$dir/tiling.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Tiling.lean")
node graph/github_math.cjs "$dir/tiling.md"
```
