# Unrestricted probes with two directions of return

Use the [single-positive square](cone.md) with $`H=4a=2W`$, $`F=3a`$. There is no restriction on the probe locations. Put

```math
g=\left\lfloor\frac{2a-12}{7}\right\rfloor,\qquad M=a-3.
```

**Theorem.** The worst-case deterministic number of vertex colours needed for the side of the unique positive triangle is at least $`W+g`$. In particular the leading fraction is now $`4/7`$, improving the [first delayed turn](bridge.md). There is no supplied triangle, and the observations are colours without access to their circuit. Every strategy using at most $`W+g-1`$ probes receives identical answers on two grids whose only full faces are positive and in opposite halves. Their complete colour tables differ only at one unread seam site.

## Candidate turns

Take the [moving bands and words](tilt.md#three-bands) with $`Z=W+1`$, through distance $M$, using $`B_M`$ clamped to the right boundary thereafter. These geometry formulas apply for arbitrary $`M\le a-3`$. The linear strip budget of that result is replaced by the following argument.

For now fix a single admissible middle path $`i_d`$ through all layers $`0\le d\le M`$. A candidate consists of a distance $D$, a band and a height $j$.

* For upper returns take all $`D=g-1+4t\le M-6`$ with integer $`t\ge0`$. Put $`j=F+1+t`$.
* For lower returns take all $`D=2g-3+4t\le M-6`$ with integer $`t\ge0`$. If the number of these choices is $l$, put $`j=l-t`$.

There are at least $g$ candidates in total. Each list has size at most $`a/4`$, and for **every** layer the entire height interval $`[j,j+g-1]`$ is inside the selected band. These bounds follow by substituting the endpoints, using `quantity` in [Overlap.lean](Overlap.lean). In particular the constant return $j$ is allowed. Use that return provisionally from layer zero through $D$. The seam may also have the corresponding switch at $j$. Between $D$ and $`D+6`$ use the join below, with the reference farther right.

## A join whose changed sites can overlap in column but not in height

Write at layer $d$ and height $y$
```math
k=\lceil d/2\rceil,\quad A=-y,\quad T=y-H,\quad P=y-W-1+k,\quad N=H-y-k,\quad B_d=\max(A,T,\min(P,N)).
```
For $`D\le d\le D+6`$ put $`r=D+6-d`$, $`s=\lceil(D+6)/2\rceil-k`$ and $`C=C_d(i_d,j)`$. This uses the same middle path and constant return even in the join. For a lower return use the lift
```math
\min(C,V^+),\qquad V^+=\max(A+r,T,\min(P+s,N+r-s)).
```
For an upper return use
```math
\max(C,V^-),\qquad V^-=\max(A,T-r,\min(P-r+s,N-s)).
```

The extra terms are one-Lipschitz on the grid. Indeed $`k+s`$ is constant and $r$ decreases by one per column. This gives the edge bound including the down-right diagonal. In the lower case $`B_d\le C\le B_d+3`$, and in the upper case $`B_d-3\le C\le B_d`$. At $`r=6`$ the displayed words equal $C$ by the [profile bounds](tilt.md#twelve-columns-to-replace-the-return). At $`r=0`$ they equal $`B_d`$. They lie between $C$ and $`B_d`$ throughout. Hence they retain the exterior and introduce no full face.

**Disjointness.** For each candidate mark every site where its provisional pair or join changes the reference colour, including the optional seam switch. Ignore all sites of the shared middle path, including its seam position. The remaining marked sets are pairwise disjoint.

First, at each layer the lower join can differ from the background only between $j$ and $`i_d`$, and the upper join only between $`i_d`$ and $j$. This separates the two lists. For candidates in the same list the provisional constant return sites are distinct. A later return is farther from the middle than an earlier one and so its provisional row misses the earlier join.

Only two joins with start distances four apart can still conflict. In a shared column the later parameters are $`r+4,s+2`$ compared with $`r,s`$ for the earlier one. If the earlier lower join changes a colour then $`V^+\gt B_d`$. The term $T$ cannot account for this. The other two arguments of the outer maximum increase by four and two respectively for the later join. Thus the later upper bound is at least $`B_d+3`$ and the later join is exactly its own pair word at this site. For upper returns a change implies $`V^-\lt B_d`$. The later lower bound is at most $`\max(A,B_d-3)`$, again leaving its pair word unchanged since $`C\ge A`$. The later pair differs in colour only at the middle path and at its more distant return site. Both are excluded from a conflict. The declarations `hidesUp` and `hidesDn` check the two scalar implications. This proves disjointness.

## Adaptive replies

Use the [left path](collar.md#all-the-first-crossings) and the right background initially. Classify the probes as follows.

* Count in $u$ those at possible left sites, including $`I_0`$ on the seam.
* Count in $b$ those at possible middle sites in the right layers from zero through $M$.
* Count all others in $c$.

Use the left forbid-unless-forced rule on the first class and give reference answers elsewhere. This is the initial rule. If $`b+c\ge g`$ while still using it, there can be at most $`W-1`$ left probes in the entire budget. In that case keep the rule forever. If the reader stops without a commitment this way, or before reaching the following trigger, use the two original left stops with the right background. At most $`W-1`$ left probes have occurred.

Otherwise, just **before** the $W$-th request in the first two classes combined we have $`u+b=W-1`$ and $`b+c\lt g`$. Commit as follows.

1. At least $`W-u=b+1`$ possible initial sites remain from the left. The [backward count](tilt.md#counting-possible-starts) for the middle band to distance $M$ excludes at most $b$ initial sites, including forbiddances in layer zero. Each middle interval has more than $g$ sites. Select a compatible path through the seam and the whole right strip. No earlier right probe and no earlier seam probe touched its shared middle sites.
2. At most $`b+c`$ earlier probes can rule out any candidate by hitting its marks outside those shared sites. Each rules out at most one by disjointness. Choose a remaining candidate, fix its join and use its constant return as evidence of feasibility.
3. Retain **all** return paths in the chosen band from $j$ at $D$ to layer zero, constrained to $`[j,j+g-1]`$ and avoiding previous probes at their possible sites strictly before $D$. Treat a seam probe at a possible return height as a layer-zero probe too. The constant path works, and at most $c$ probes incurred these initial restrictions. The triggering request is in the left or middle class and cannot be at a return site. Answer it using the selected fixed data.

At each later request at a possible return site forbid it and give the reference answer if any complete path remains. Otherwise it is common to every remaining path, so give its switched colour. Elsewhere answer from the fixed labels, with the middle switch on the seam.

There are at most $`g-1-c`$ requests after the triggering one. The return heights propagate to the left by staying or increasing by one. In the upper band every step permits an increase. In the lower band only the steps whose left layer is even do so. There are at least $`g-1`$ such opportunities in either case, since $`D\ge g-1`$ or $`\lceil D/2\rceil\ge g-1`$, respectively. In the first $`g-1`$ opportunities the top of the interval cannot remove the new site above the maximum. Each contributes a gain of at least one before deleting the forbidden sites. Later steps always allow staying. Applying this count to the current nonempty family leaves at least $`g-c-v`$ terminal sites after $v$ further requests. In particular no reply on the seam or in layer zero can be forced to switch.

Choose any surviving return path. Its last site, at layer zero, is also unread on the seam. The [two return stops](collar.md#all-the-returns) give exactly one positive each with identical answers. This includes the last allowed request, with no assumption on how many reads occur away from the seam.

## Cost and replay

List the path sites, band, distance and fixed turn height. The join formulas use the same arithmetic as the bands. Each grid costs $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits with $`P=\lceil\log_2(H+1)\rceil`$. This is polynomial in a polynomial side length and may be exponential in coordinate length.

[Replay](overlap.py) uses 24 full-budget transcripts at $`H=1152,2304`$, including retaining just $g$ candidates and marking all but one of them, probes in overlapping joins, repeated forced upper steps, and a wall one column off the seam. The 20 commitments include eight lower returns. There were 7,844 off-seam probes, 956 candidates excluded across the runs, and 238 forced return replies. Both completions were checked against each transcript and the entire signed face set, 48 grids and 318,504,960 triangle positions with multiplicity. [Overlap.lean](Overlap.lean) verifies the scalar overlap, count and endpoint inequalities. The global disjointness, adaptive choices and resource argument are hand proofs using [the local moving-band tests](Tilt.lean).
