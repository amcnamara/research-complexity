# Linear size for the deficiency test and a lower bound beyond the logarithmic gap

The dense [universal host](defect.md) is useful when the source wiring is unknown. If allowed one host per source, the reduction to negatives of deficiency one can also be **linear** in the original number of flags. This preserves an exponential-in-span lower bound up to spans linear in the new arity. The reduction uses the established superconcentrator theorem. The exponential lower bound additionally uses the sparse matching premise below.

## A common set of slots for missing matches

Start with a simple bipartite host on $n$ rows and $n$ columns with $r$ flags, $`n\le r\le3n`$. Write $`\delta`$ for the deficiency of the selected input. We want a fixed second host where, for every $`0\le j\le n`$, one positive substitution with a constant weight offset reduces deficiency to $`\max(\delta-j,0)`$.

Use two disjoint [Pippenger superconcentrators, 1977, pp. 298–304](https://doi.org/10.1137/0206022). Each is a directed acyclic graph with $n$ input and $n$ output terminals and at most $`40n`$ arcs. Any equally sized subsets of input and output terminals can be connected by vertex-disjoint directed paths, without prescribing the bijection. Drop isolated nonterminals and duplicate arcs. Let $v$ count the vertices and $b$ the arcs of the two networks together. We may take $`b\le80n`$ and $`v\le160n`$. Every terminal is incident with an arc.

Keep the old rows, columns and flags. Add a row and column for each network vertex, with their pair high. Use these further positions.

* For each arc put a high edge from the row of its tail to the column of its head.
* Join old row $i$ to input column $i$ of the first network and output row $i$ of the second network to old column $i$, all high.
* Place a bridge from first-network output row $i$ to second-network input column $i$ for each $i$. Set just the first $j$ bridges high.

This is a simple host of side $`h=n+v`$ with
```math
m=r+v+b+3n\le246n,\qquad |x'|=|x|+v+b+2n+j . \qquad (17)
```
No network operation is performed by gates. These are edges in a static graph.

For any matching, its old edges number at most $`n-\delta`$. The non-old edges other than bridges all touch one of the $v$ vertices consisting of the first network's columns and second network's rows. Hence the matching size is at most $`\min(h,n-\delta+v+j)`$.

To see equality, take a maximum old matching and select $`k=\min(\delta,j)`$ unmatched rows and as many unmatched columns. Route the selected rows to the first $k$ first-network outputs. Independently route the first $k$ second-network inputs to the selected columns. The first $k$ bridges concatenate these into disjoint paths. No prescribed pairing is needed between the old endpoints. Match along the path edges, including the terminal contacts and bridges. An internal network vertex uses its column on arrival and its row on departure. Use the high self-pair on every unused network vertex. This gains exactly $`v+k`$ edges over the old matching. Thus (17) gives the required deficiency.

Apply the spliced construction to this fixed host. The new flag count is
```math
M=180m+9h\le45729n .
```
All choices of $j$ use that one graph. Translate the start by (17) and use (6) as before. As long as every source word of interest has deficiency at most $u$, $`1\le u\le n`$, it suffices to AND only the $u$ copies $`j=0,\ldots,u-1`$. As in (11), a negative of deficiency $`\delta`$ is rejected by the copy $`j=\delta-1`$. This costs at most $`uS+u-1`$ for a separator of size $S$. This reasoning needs no information about the locations of the missing matches, even at the level of the circuit designer.

## One family fixed before the gap

For all sufficiently large $n$ choose one original host of side $n$ as follows. Use the [audited degree-three lower bound](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#one-graph-per-side-length). The external premise is a sequence of subcubic bipartite graphs of side $t$ whose matching decisions at every sufficiently large $t$ require $`2^{\Omega(t)}`$ positive binary gates. Using the actual edges as variables costs at most $`3t`$ input nodes in the [pinned all-pairs model](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107), which fits by reducing the exponent. Such graphs must have a perfect matching.

Include one disjoint component for each sufficiently large power of two $`t\le n/4`$ using a hard graph of that size. The sum of their side lengths is at most $`n/2`$. Complete to side $n$ with isolated pairs. The resulting host has $`n\le r\le3n`$. Form the graph of (17) and then its spliced cubic lift once. This fixes one family indexed by $n$, at lengths $`M=\Theta(n)`$. We make no claim of hitting every cubic length.

On this family, ask for a positive separator of price $S$ at the two weights $`W,W+D`$ with the same selected expansion, degree, deletion connectivity, deficiency-one and Hall promises as in [the universal test](defect.md#a-single-sequence-of-tests). Allow [the profile deletions](avoid.md). For every $`0\le D\le n`$ we have
```math
\log_2(S+2)=\Omega(\log_2 M+D). \qquad (18)
```

**The span term.** For $D$ sufficiently large let $t$ be the largest power of two at most $`D/4`$. Then $`D/8\lt t\le n/4`$. Vary just the flags of that component, fixing every other original edge high. The resulting cube fits in at most $`3t+1`$ consecutive weights and every deficiency is at most $t$. Apply the reduction at the lowest weight in this cube. Its entire span fits within $D$. Thus
```math
tS+t-1\ge2^{\Omega(t)} .
```
This gives the span term uniformly as $D$ grows. In particular the selected expanding family can require exponential cost on just two weights, even with the additional deletion rule.

**The arity term.** Put all old flags high with no bridges in (17). Pick the optional prefix of size $R$ as in (5), taking $a$ there equal to this all-high source image weight in the graph of (17). This is a promised yes at $W$. Delete the data flag of any of the at least $`n/2`$ isolated original pairs and increase the optional prefix size to $`R+D+1`$. The new word has weight $`W+D`$, deficiency one, and all properties in (10). Both prefixes are inside the range of (8), since $`R\le8m-3h`$ and $`D\le n\le m`$. Use its common successful ordering. Each chosen flag is the **only** place where the yes word is larger than its corresponding no word. The circuit must read every such flag. A binary single-output DAG of $S$ gates reads at most $`S+1`$ inputs in its output cone, by ordinary undirected connectivity. This proves the arity term, including small $D$. Taking the maximum proves (18).

For the **specific** reviewed [binary monotone real gate premise](https://github.com/amcnamara/research-complexity/blob/01f6f80267d0ba1bcd032cc0aaf2542df618e51e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md), choose the hard components from that sequence, removing unused slots. The same deduction works with exact real gates and a final threshold. Each copy has the same threshold, so AND of its decisions is obtained by a binary minimum tree followed by that threshold. This variant uses the stronger premise separately. The Boolean lower bound alone would not imply it.

## Where the bound stops

For $`D/\log M\to\infty`$ in this range (18) rules out every fixed polynomial. The range includes all $`D\le M/46000`$. At $`D=c\log M`$ it gives only a fixed power. [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives a general positive upper bound polynomial for constant $D$ from ordinary polynomial matching size, with a degree growing with $D$. The sharper [profile circuit with zero floors](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/profiles.md#counting-above-a-fixed-profile) gives $`M^{O(1)}2^{O(D\log_2(2+M/D))}`$ for $`D\ge1`$. These estimates leave the logarithmic question open. The improvement over [the older interval lower bound](https://github.com/amcnamara/research-complexity/blob/3ee68ff566fa0ee343ac216b8bf286c9705c682e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/bands.md) concerns the shape and number of **promised inputs** and their active structure. The older statement also treats randomized circuits with NOT gates. No transfer of that signed conclusion through the positive comparison (6) is asserted.
