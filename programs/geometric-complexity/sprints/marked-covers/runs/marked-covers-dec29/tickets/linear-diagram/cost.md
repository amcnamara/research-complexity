# Which costs are forced?

Use the [stabilized word](proof.md#construction) $W$ with $b$ pairs, length $L$, and minimum disagreement count $r$. Compare alternating **knot plats** on those same positions, with adjacent caps, preserving the order of all $L$ slots. Each slot stays a contiguous block on its own original index, with total signed exponent congruent to its letter modulo $P$. Additional slots can occur anywhere, each on one index and of total exponent zero modulo $P$. Cuts may lie inside a twist. Assume diagrammatic primeness. Let $h$ count the indices in $`3,5,\ldots,2b-3`$ absent from $W$.

**Lower bound in this class.** Every such output has at least

```math
L+(P-2)r+Ph
```

crossings. For the particular layout $`X\,Y\,W\,X`$ with all three added rows required to have every slot nonempty, the sharper bound $L+(P-2)r+3P(b-1)$ holds and is attained.

* Fix the exact sequence of unsigned indices in the output. Since the wiring gives a single knot, choosing over or under at one encounter forces alternation on the whole tour. The parity rule in the proof realizes both choices on this very sequence. Thus every occurrence at index $i$ has sign $`\delta(-1)^i`$ for one global $`\delta`$. In particular a nonempty slot cannot cancel internally. An original letter with this sign costs at least one crossing. A disagreement costs at least $P-1$. There are at least $r$ disagreements.
* The source knot visits every even index from $2$ through $2b-2$. Otherwise there is a partition into two nonempty closed subplats, since a missing even index separates entire pairs of caps. These visits persist because each retained exponent is odd. A missing interior odd index in the output would allow a separating circle through two cap arcs with vertices on both sides, violating primeness. Each of the $h$ missing indices must therefore occur in a new nonempty slot. Each such slot costs at least $P$ by the sign rule. Requiring all $3(b-1)$ added slots of the specific layout to be nonempty gives the sharper bound by the same argument.

If some interior odd indices already occur in $W$, one can even omit their slots from the added $Y$ row. Keep its index-one slot for the three-neighbor check. The cut criterion, the sign convention and all original ports still apply. This optional layout uses $P(2(b-1)+h+1)$ added crossings. The [printer](linear.py) uses the fixed three rows to simplify indexing.

## Adverse families

* Take two pairs and repeat the signed list $(2,-2)$ exactly $s$ times, followed by $2$. The caps give a knot since the word reduces to the middle transposition. Every retained slot has index two and $r=s$. The lower bound is $sP+1$. The printer uses $sP+1+3P$. Discarding inverse pairs before printing would lose their cuts.
* Take $k+1$ pairs for $`k\ge2`$ and repeat **each** of $`2,4,\ldots,2k`$ three times positively. Lines between positions $2j-1$ and $2j$ for $`2\le j\le k`$ meet only top and bottom caps. Closing each separated part along the cut or cuts leaves two strands twisting three times and returning on their respective outer sides, a trefoil diagram. Hence this is a line of $k$ connected summands. Here $r=0$, $h=k-1$ and $L=3k$. Even retaining both even rows and omitting the odd row leaves every one of those cuts. The lower bound is $3k+P(k-1)$ and the printer uses $(3P+3)k$.

These examples force worst-case order $P(t+m)$ in the stated alternating class. The [older rectangular argument](../one-filling/scope.md) instead charges $2(L+b)(2b-1)-b$ mandatory boxes with its own, differently stabilized $b,L$. No global lower bound for nonalternating replacements, recoding old ports by words, different widths or minimum knot crossing numbers follows.

## The fixed based family

In the [published source](../based-plat/plat.py) at `9d1a19ddd6e66811604dcea96859f04cf56db2f9`, set $k=n+1$. The $k$ torus summands use $b=2k+1$ pairs and $10k$ triples of the form $(-(2j-1),2j,2j-1)$. Thus $L=30k$, $r=10k$, and the printer gives

```math
N=6Pk+30k+(P-2)10k=(16P+10)k.
```

This is $970k$ crossings at $P=60$ and $1930k$ at $P=120$. The lower bound on the same width retaining those slots in alternating diagrams is $(10P+10)k$ even without charging for any new row. These counts exclude the marked words and any conversion to a triangulation. The output diagram for fixed $P$ uses only $k$ through the given plat.
