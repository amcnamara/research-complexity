# One upper comparison for many actual lower lifts

Assume eventual ordinary polynomial size at all native HC orders when proposing a simulation. The following necessary test makes no use of the premise. Keep [the direct layout](faithful.md), [the two computations](calls.md) and the single required false weight $`q=w+g`$. Choose constants

```math
 0\lt\epsilon\lt1,\qquad 0\lt\alpha\lt\min(1,p\epsilon/2),
 \qquad V^{-1+\epsilon}\le\beta\le1.
 \qquad (12)
```

For example take $`\epsilon\lt2/p`$ to include every rate in the question with $`\beta(d-1)\ge 2(g+\ln(2r/\delta))`$. The order defining the rate is $`V=v^p`$. There is no challenge.

## The old population

Let $f$ be **any increasing bit** on $m$ inputs with an ordinary description of size $s$, where $`m+s=O(v^\alpha)`$. Fix any nonempty subset $U$ of its yes words of one weight $b$. Use $c$ rows of markers, each with alphabet size $B$, and $R$ labels altogether, where

```math
 c=\lfloor g/2\rfloor,\qquad B=\lfloor v^\alpha/c\rfloor,\qquad
 R=cB+m,\qquad l=\lfloor v/(32R)\rfloor .
 \qquad (13)
```

A marker pattern is $`\sigma\in[B]^c`$. Its flags in row $j$ are one except at $`\sigma_j`$. The other $m$ flags are the bits of $`y\in U`$. Use the following old graph.

1. For each marker make a part with a candidate and a backup. No two backups in the same row are adjacent. A candidate requires the corresponding flag.
2. Use [LIMIT's local records](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) for the computation of $f$. One part per input chooses a bit of $z$, one part per gate a consistent local assignment, and a singleton demands output one. Join records agreeing on all common wires, respecting constants (use a separate singleton with a forbidden link for constant false). Selecting value one on input $i$ requires flag $`y_i`$. Thus the records can be filled exactly when $`f(z)=1`$ for some $`z\le y`$, equivalently $`f(y)=1`$.
3. For **each** flag add two independent private parts of $l$ real vertices each. Their $`l^2`$ real pairs are the slots of this label. Include just one uniformly chosen slot edge for a high flag, none for a low flag. Add one skip vertex to the left part, adjacent to all of the right part and incompatible with the activating vertex in step 1 or 2. This implements the requirement exactly. All other cross edges are present unless excluded above. No part has internal edges.
4. Add joined singleton parts to make exactly $`k=\lceil v/2\rceil`$ parts. There are $`k+2Rl+O(v^\alpha)`$ or fewer vertices, fitting within $`n_0=\lfloor3v/4\rfloor`$. Complete those $`n_0`$ positions by isolates and uniformly permute them. In a disconnected component on the remaining vertices, encode the image of each of the first $`n_0`$ vertices in fixed-length binary (use labels starting at zero). For each bit use $`g+1`$ distinct pairs of edges, one edge per pair high according to the bit. All these pairs use distinct edges. There is room since $`O(gv\log v)=o(v^2)`$. All other edges there are absent.

A clique of size $k$ must take exactly one vertex per part. In each row the missing flag forces the backup at that column, hence all other candidates. Every true **subgraph** requires a slot edge in every other column, so its occupied columns determine the pattern. With all markers restored the graph computes $f$ just as before. The disconnected component has fewer than $k$ vertices and contributes no such clique. The permutation is only needed for the [support test](depth.md).

Draw the pattern and $y$ uniformly and independently, with all high slot choices and the permutation independently uniform. This gives the uniform measure on a **set of distinct old words** of weight $`a=C+c(B-1)+b`$, where $C$ counts the fixed and encoding edges. Indeed the encoding determines the permutation, the occupied slots recover all other choices, and the number of occupied slots is constant. Each lift also has the same multiplicity. This construction uses [BAND's forced choices](https://github.com/amcnamara/research-complexity/blob/876c7027c52d003a1984936c3c4e0ca2482ce41f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-separator/packing.md#a-family-of-incompatible-witnesses-inside-k3) with a private flag for each and [the supervisor's two-part slot construction](https://github.com/amcnamara/research-complexity/blob/bfcfe2e10563864c362e346dc29c8dd9fb3f4f52/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-225218-hour-09.md#first-placement-and-the-test-distribution), also used in [SYNTH (16)](https://github.com/amcnamara/research-complexity/blob/fd37c144062ebc018315b3bec494d48888b902f3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-supply/copies.md#a-small-variable-graph-and-many-copies-per-flag). Here the population is chosen before **any** response.

## The physical comparison

Independently of $`y,\sigma`$, draw one common seed. It includes the permutation, one uniform distinguished slot for each of the $R$ labels and a uniform live position among the $D$ data positions of that slot. Independently put $d$ uniform other highs in each distinguished group, $d$ uniform highs at every other slot, and the ordinary lift elsewhere. Keep the prescribed $`r-a`$ high dummies, reserve low and fixed outside. For the genuine lower lift make the live positive equal to its flag. This has exactly the required conditional law by symmetry, including in a low flag whose distinguished slot is invisible.

For comparison define $`W(y)`$ with all marker flags high and data flags $y$, **zero negative at every live position** and genuine rails elsewhere. It is independent of the pattern. For arbitrary $y$ its positive weight is

```math
 w+c+|y|-b.
 \qquad (14)
```

Include one more independent choice in the seed and in $`W(y)`$. Blank $`g-c`$ further negatives at uniformly chosen zero positions **pooled** across the groups of edges between joined singleton padding vertices. There are $`P_0=\Theta(r(d-1))`$ such positions. All these groups are already high. For $`b\le|y|\le b+g-c`$, turn on exactly $`g-c+b-|y|`$ marked positions and restore all remaining genuine signs. This dominates $`W(y)`$, has weight exactly $q$ and keeps the threshold word unchanged. Hence $`F(W(y))=0`$ if $`f(y)=0`$ in this range, by (10). No rejection on any other layer is used.

For each low flag, conditional on the pattern, the data, the permutation and the genuine lower lift, the live zero is uniform on $`dl^2`$ zeros. In fact the slot remains uniform, each balanced group has $d$ zeros, and conditioned on its positive set each position among those zeros is equally likely. This holds independently between labels. For a high flag no live negative needs to be erased.

In each low array start a uniform ordering of its zeros with the chosen live zero. Likewise start a uniform ordering of the padding pool with the chosen marked subset in random order. For each ordering use an independent binomial prefix length with rate $`\beta`$ and count parameter its total length. Erase negatives in these prefixes and independently at rate $`\beta`$ elsewhere in the data. This is the exact independent mask given the lift, since the orderings after averaging over the distinguished zeros and marks are conditionally independent uniform permutations. The mask need not be independent of the comparison seed. No success bit has been observed.

Except with probability at most
```math
 \eta=R e^{-\beta dl^2}
        + \exp(g-c-\beta P_0/2)=N^{-\omega(1)},
 \qquad (15)
```
the resulting lower rails $L$ are dominated by $`W(y)`$. Indeed each low flag needs one hit and the pool needs $`g-c`$ hits. Use the union bound and the binomial exponential moment at $-1$. By (12)–(13), $`\beta dl^2=\Omega(v^{p\epsilon-2\alpha}/\log v)`$ and $`\beta P_0=\Omega(v^{p\epsilon}/\log v)`$. The comparison may retain all other negatives. In particular the dummies and reserve are untouched.

## What the remaining circuit must do

Suppose the entry has mean $`\delta`$ on this population. Fix the seed and $y$. If $`F(W(y))=0`$ and a dominated lower input succeeds, use (11). For an exact call the word it supplies at $`W(y)`$ determines the entire pattern. With the extension allowing $h$ absences, its occupied marker columns contain those of a true lower subword, plus at most $h$ extra columns. On every row except the completely occupied rows the unique vacancy still determines the missing label. At most $h$ rows can be full. Thus per call at most $`B^h`$ patterns are possible, even when the call depends on earlier answers. More generally it suffices that at most $h$ **rows** can be completed by the extras.

The pattern is still uniform given the seed and $y$. Count patterns without conditioning on domination or success. Then

```math
 \mathbb E_{\text{seed},\,y\in U} F(W(y))
 \ \ge\ \delta-\eta-J B^{h-c}.
 \qquad (16)
```

Take $`h=0`$ for complete or robust calls, or any $`h\le c`$ with $`c-h\to\infty`$. The last term is negligible for polynomial $J$. For $`\delta\ge N^{-C_1}`$ with a fixed $`C_1`$, some fixed seed gives a positive circuit on $y$ covering fraction at least $`\delta/2`$ of $U$ while rejecting every false $y$ in the displayed weight range. Only the positive wires of $y$ vary. Including the guard $`[|y|\ge b]`$ rejects all lower weights too, at total size
```math
 S+O(Jr+m^2+1).
 \qquad (17)
```
All seed choices have become constants. Neither HC answers nor a selection procedure occur in (17). In (17)–(18) use $`JN`$ in place of $`Jr`$ for the [mixed physical-order version](calls.md#calling-at-physical-order).

Suppose this proposed interface supplies every old subfamily with common polynomial size and a common inverse-polynomial lower mean. At each start $b$, apply the argument to the remaining subsets of true words. At most $`\lceil2(m+1)/\delta\rceil`$ copies suffice since $`2^m e^{-m-1}\lt1`$. OR over these and all starts in a desired band of span at most $`g-c`$. The $`m+1`$ possible starts and every OR are covered by
```math
 O\big((m+1)^2\delta^{-1}(S+Jr+m^2+1)\big).
 \qquad (18)
```
An empty true layer uses zero. For $`m+s`$ growing take for instance $`v=\lceil(m+s+1)^{1/\alpha}\rceil`$. All costs are polynomial at one degree in $`m+s+1`$, and $`g-c=\Omega(\sqrt{\log(m+s+1)})`$. One may use **any** $`c\le g`$ with $`c-h\to\infty`$ in the construction, in particular $`c=o(g)`$ for complete calls.

Thus the price of the **second computation alone**, under substitutions, lower guards and polynomial ORs, has to purchase positive bands even for arbitrary small increasing computations. This is a comparison for the actual low distribution with only one false layer. The [depth test](depth.md) gives an unconditional failure of a broad class of such proposals on one explicit population. Without a restriction on $F$, the necessary condition leaves open the desired ordinary-size implication. A positive band at physical order would itself supply the entire answer without any calls.
