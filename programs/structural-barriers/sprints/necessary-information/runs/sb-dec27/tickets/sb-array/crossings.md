# A stronger converse using the omitted symbols

In the notation of [the first proof](triangles.md), the real-valued converse $r\le R$ and hence the exact continuous shadow formula hold already for $s\ge3$ and $t\ge2s-1$. The same conclusions hold at $s=1$ with any positive $t$, and at $s=2$ with $t\ge4$ as before. All discrete conclusions based on the real bound extend to this range. In addition, **$`Q=bK`$ for every $`M=t+3`$ with $`t\ge5`$**, including odd rounding at the threshold. We leave the actual choice of the two possible widths at that boundary open.

## A sufficient condition for an integral rainbow matching

Let $j,r\ge1$. Suppose $n\ge2j-1$ (require $n\ge4$ if $j=2$). On the same vertex set take $n$ colors, each a loopless multigraph of maximum degree at most $r$ with **strictly more** than $3r(j-1)/2$ edges counting multiplicities. Then one can select $j$ disjoint edges in distinct colors.

Take a maximum rainbow matching of size $l\lt j$ for a contradiction. There are $u=n-l\ge l+1$ unused colors. In fact $u\ge3$ when $l=1$. In each unused color every edge meets a matched endpoint. Call an edge crossing if it has just one such endpoint. Since the total degree on matched endpoints is at most $2lr$, the number of crossing edges of each unused color exceeds

```math
3r(j-1)-2lr\ \ge\ lr.
```

For each matched pair and unused color count the crossing copies at that pair. Call the color exceptional **at this pair** if its count exceeds $r$. Both endpoints must have outside neighbors, and some choice of the two neighbors must be distinct, since one outside vertex has degree at most $r$. Two unused colors cannot send edges from opposite endpoints to different outside vertices. Otherwise replace the matched pair by those edges.

Thus if two colors are exceptional at one pair, their two distinct outside targets must be exchanged. A third unused color cannot have even one crossing edge at this pair, as its target would have to coincide with two distinct vertices. Call such a pair double and let $a$ count double pairs.

At an ordinary pair allow a baseline of $r$ copies per color and charge one additional unit of $r$ to the unique exceptional color if present. At a double pair allow no baseline and charge two units to each of its two exceptional colors. This bounds all counts by the endpoint degrees. For a given color its baseline is $(l-a)r$. It needs at least $a+1$ additional units to exceed $lr$. But the total available is at most

```math
u(a+1)\le(l-a)+4a=l+3a.
```

For $l\ge2$ this contradicts $u\ge l+1$, since $(l+1)(a+1)-(l+3a)=1+(l-2)a$. For $l=1$ use $u\ge3$. For $l=0$ the positive edge count already contradicts maximality.

**Application.** Remove large omission groups as in the first proof. At the start the required saving is $s$. Removing $g\ge3$ labels spends one coordinate and reduces the saving requirement by $g-1$. Thus $n-(2j-1)$ gains at least three at each step, sufficient also if the process reaches $j=2$. With no groups larger than two left, each coordinate supplies a multigraph of degree at most $r$ and size at least $mr-h$. Applying the lemma above gives $mr-h\le 3r(j-1)/2$. Restoring groups gives $Mr-h\le 3r(s-1)/2$, exactly the bound used there. The [upper construction](triangles.md#construction-with-one-decoder) needs $M\ge3(s-1)$, which still holds.

The strict inequality in the lemma is essential. A common union of $j-1$ disjoint triangles with multiplicity $r/2$ per edge, for even $r$, has no matching of size $j$. The special requirement at $j=2$ also matters. Three distinct perfect matchings of four vertices, one per color with $r=1$, admit no disjoint pair in distinct colors.

**Prior overlap.** [Aharoni, Holzman and Jiang, v2, 6 May 2019, Theorem 1.5](https://arxiv.org/pdf/1805.09732v2#page=2) obtain a fractional rainbow matching of size $w$ from $2w$ colors admitting fractional matchings of size $w$, for positive integer or half-integer $w$. Here dividing multiplicities by $r$ gives fractional size strictly above $3(j-1)/2$ in each color. We use that additional size and require an integral selection. [Aharoni et al., v5, Theorem 1.9](https://arxiv.org/pdf/1611.03648v5#page=2) and [Aharoni et al., v2, Theorem 1.9](https://arxiv.org/pdf/2004.07590v2) allow just a matching of size $j$ in each color with more colors for large $j$. The crossing argument does not settle the version with only $j$ edges in a color.

## Three more labels than coordinates

Let $M=t+3$, $t\ge5$. The formula in [the first proof](triangles.md) has $R=\lfloor h/t\rfloor$ and $H(R)=tR+(R\bmod 2)$. It remains to treat $h=tr$ with $r=R$ odd. If no cover of width $h-r$ exists, width $h-r+1$ with a common array is already available. Suppose one exists. Enlarge its sides to exactly $h-r$, duplicating labels if needed. We give a common array of cost $b(h-r)$ for these enlarged boxes.

Each coordinate gives $M$ missing sets of size $r$, one per label. For that coordinate assign a binary column of height $r$ to each of the $h$ symbols so every missing set is a basis. This suffices by the kernel construction. No symbol omits four labels, as this would save three coordinates. Assign columns of the symbols omitting three labels first. Call these symbols triples, allowing different symbols with the same three labels. Every other symbol belongs to at most two missing sets and can then be assigned greedily, maintaining independence in each set. Two proper subspaces cannot cover a binary vector space because each takes at most half of it and both contain zero.

If a triple $T$ occurs at one coordinate, every symbol in every other coordinate omits **exactly one** label outside $T$. Omitting two would save a further coordinate disjointly. Each of the $M-3=t$ outside labels is omitted $r$ times and $tr=h$, forcing equality for every symbol.

### At least two coordinates have triples

For each coordinate containing triples, use a triple $T$ from another coordinate. Each local triple omits one outside label, called its color here, and two labels from $T$. Divide these columns into three classes by their pair from $T$. Let $N$ count them. The sum of the sizes of any two classes is at most $r$, because those pairs share a label. Each outside color occurs at most $r$ times.

If $N\le r$, use independent columns. Otherwise let $z=N-r$. Every class has at least $z$ columns. Group $z$ columns from each class into $z$ disjoint groups of three, one of each class in every group. Arrange that no group is monochromatic. To verify this, start arbitrarily. For a monochromatic group of color $c$, at least $z$ columns have another color. Swap in any such unused column of the same class as the column it replaces. If none is unused, some other group contains at least two columns of colors different from $c$. Swap one of them with its same-class counterpart. Both groups are now nonmonochromatic. This strictly reduces the number of monochromatic groups.

Give each group its own two dimensions and use the three nonzero vectors there. Give each ungrouped column its own unit vector. This costs $2z+N-3z=r$ dimensions. Every label sees at most two columns per group, either by the three different pair types or by the color condition. Thus it sees independent columns. Finish greedily as above.

### Only one coordinate has triples

Index the triple symbols in that coordinate by a set $I$. Give each label its signature, the subset of $I$ where the label is omitted. If any signature is all of $I$, then $`|I|\le r`$ and independent columns suffice. Otherwise consider another coordinate, where each symbol omits at most two labels. Each omitted pair there has complementary signatures since it omits exactly one label outside each triple. A singleton omission must have empty signature.

All labels of nonempty signature therefore occur in pairs in each of the other coordinates. No full signature exists, so their partners also have nonempty signature. For a fixed triple, each pair uses one of its three labels, which together occur $3r$ times. Thus there are $3r$ pairs and exactly six labels of nonempty signature. They form at most three classes of complementary signature pairs, ignoring order. If there are three, each consists of two labels and these same three disjoint pairs occur in every other coordinate. Take them in three distinct coordinates to save three, impossible.

There are at most two complementary classes. Among signatures from one class, each triple symbol lies in just one of the two different subsets. Identical signatures give identical independence constraints on the triple columns. After ignoring duplicates we therefore have at most two such constraints per column, and the same greedy argument works. This only ignores duplicates during the triple step. For subsequent columns keep all original labels. With no triples anywhere the greedy argument works directly. This finishes the boundary case without deciding whether its smaller width is attainable.

## Checks

[Crossings.lean](Crossings.lean) proves the exclusion of a third color given the absence of a two-edge augmentation and the aggregate counting contradiction given the per-pair capacities and per-color needs. Use the [pinned command](square.md#attribution-and-replay) with `Crossings.lean`. `Crossings.no_third` uses no axioms. `Crossings.excess` uses `propext`, `Classical.choice` and `Quot.sound`. The graph-to-count reduction and the three-extra-label argument are hand proofs.

[exchange.py](exchange.py) checks the case with $N\gt r$ for $2\le r\le5$ and three available outside colors. It tests all ordered positive class sizes with each pair summing to at most $r$, and all indexed color assignments with each color used at most $r$ times. All 16074 cases preserve independence in the six required sets. The initial groupings trigger 1878 exchanges with unused columns and 456 exchanges between groups. Run with `python3 -B exchange.py`. This checks the construction within a coordinate, without assuming that all these patterns arise from covers.
