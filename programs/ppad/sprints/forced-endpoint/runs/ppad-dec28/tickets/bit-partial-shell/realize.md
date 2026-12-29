# Realizing the missed tests on a single description

Use the [position test](windows.md#a-test-on-the-positions-alone) for one square-corner shell of the original rim. A fixed selection fails if it misses an entire difference between a yes and a no word for one type. We build **one graph at each size**, chosen before the scan, in which the two pictures appear at different addresses with the same selected bits. The unobserved address data select which picture appears. The [scan argument](segments.md) will charge the cost of recognizing the picture. There is no change of graph between the two answers in this argument.

## Two groups of data

Let $G$ be a simple graph on $n$ indices with $f$ edges and bounded degree. Use two independent bit vectors $U,V$ of length $n$. For an edge $`e=\{i,j\}`$ define

```math
p_e(U)=U_i U_j,\qquad
A(U)=[p(U)=0^f],\quad B(V)=[p(V)=0^f].
```

Each test asks whether the indicated set of vertices is independent. We will only require a yes when $`(A,B)=(1,0)`$ and a no when $`(A,B)=(0,1)`$. No joint condition on the other two cases is needed for the lower bound. Those cases still give legal graphs and addresses.

Pick a missed inclusion-minimal difference for a type $`(a,b,o)`$. [views.py](views.py) supplies two patterns $`E_1,E_0`$ producing it. Each pattern lists the directed edges incident with at least one local index from $`-1,0,1`$ and uses $`\pm2`$ for the remote ends. An edge whose two ends are remote cannot affect the three by three array, since all its horizontal segments are in its own row and all its vertical segments in its destination column. The two patterns fall into one of the cases below. The checks use every difference per type, so they also cover a list before the union over types.

Use vertex fields from most to least significant

```math
(c,g,U,V,z,r),\qquad |z|=2f,\quad |r|=3,\quad m=2+2n+2f+3.
```

Fields $c,g$ are bits. Both proposals copy $`c,g,U,V`$. A flag word $`\sigma`$ will be all zeros or all ones, fixed for the chosen patterns. The proposed vertex is

```math
v=(0,1,U,V,\sigma,4).
```

At its diagonal tile use the address $`(X,Y,o)=(48N+16v+a,1+16v+b,o)`$, with $`N=2^{m-1}`$. The nearby indices $`-1,0,1`$ are tags $`3,4,5`$ in the same block. Use distinct tags from $`1,2`$ for remote lower ends and $`6,7`$ for remote higher ends. Identify common edges first. Shared local row and column indices are allowed, but there is at most one successor per row and one predecessor per column. The orientation change in the second case below takes place before assigning tags.

## Two ways to use the flags

The rules here are for $`c=0,g=1`$. Tags denote the same fixed partial injection in every block of data and flags. The successor writes the specified destination tag and the predecessor writes the specified source tag. An unused output tag is the input tag. All nontrivial mutual edges must follow these tag arrows unless the flags alone can give a nontrivial mutual change. We exclude that possibility below.

**Compatible patterns.** Use the union of $`E_1,E_0`$ as the tag arrows, with $`\sigma=0^{2f}`$. For every input tag $r$ let $`F_r`$ be

* $`\sigma\oplus(p(U),0^f)`$ at the tail of an edge only in $E_1$,
* $`\sigma\oplus(0^f,p(V))`$ at the tail of an edge only in $E_0$,
* $`\sigma`$ otherwise.

The successor writes $`F_r`$ in the flag field, independently of the old flags. The predecessor copies the flags. Thus an arrow out of tag $r$ is mutual precisely from block $`z=F_r`$ to the **same** block. In the observed block the common arrows are present and the other arrows are gated by $A$ or $B$ respectively. A self tag can only yield a loop or no mutual link. Under the two exclusive outcomes the window is exactly $E_1$ or $E_0$. The other flag blocks have no endpoints in the local interval.

**One moving end.** Here a local edge $`u\to v'`$ in $E_1$ changes to $`u\to h`$ in $E_0$ with $h$ remote. If the common end is the head, reverse all the arrows in both patterns for this construction, then exchange the two proposals on the entire $`g=1`$ part. This reverses all mutual links back. Use the first pattern for the tag arrows in the chosen orientation. Let $s$ and $q$ be the tags of $u$ and $`v'`$. Use $`\sigma=0^{2f}`$ for the higher remote side, $`\sigma=1^{2f}`$ for the lower side. The successor writes $`F_s=\sigma\oplus(p(U),0^f)`$ at $s$ and $`\sigma`$ elsewhere. The predecessor writes $`\sigma`$ at $q$ and copies flags elsewhere.

The moving arrow is mutual precisely from $`(z,r)=(\sigma,s)`$ to $`(F_s,q)`$. It ends at the local tag in the observed block if $A$ holds. Otherwise the flag change moves the entire destination above or below the three local indices as required. It cannot remain within one step of the centre tag four. No second arrow enters that head tag. Every common arrow appears exactly in the observed block. An unused tag cannot introduce a nontrivial mutual change of flags since either the predecessor copies flags or both prescribed flag outputs there are $`\sigma`$. Thus the window depends on $A$ alone, which suffices on the exclusive outcomes.

**Global completion.** For $`c=1,g=1`$ use the same flag outputs including any exchange of the two maps, but leave tags fixed. At every tag either one map copies flags or both set them to the same constant. This gives only loops or isolated vertices. On $`g=0`$ write all flags zero in both maps. Keep tags fixed at $`c=1`$. At $`c=0`$ the successor sets the low tag bit to one and the predecessor to zero, preserving the other tag bits. In particular $`P(0)=0`$, $`S(0)=1`$, $`P(1)=0`$. Every nontrivial edge has blue ends. These extra components have no local end, whatever the data. Hence they do not change the observed window. All full triangles have the same first bit. The construction does not use any computation of that bit.

Every tag output depends on at most the two header bits and three tag bits. A flag output of the first kind uses only $g$, the three tag bits and the **two** data bits of one edge in one group. Using separate flag arrays avoids a choice between two different pairs of data inputs on one row. A copying or constant flag output uses at most $g$, the tag and its own flag bit. Reversing the maps on $`g=1`$ respects the same cap because at $`g=0`$ both flag outputs are fixed zero. Thus the instance has locality **six**, with $`O(m\log(m+1))`$ printed bits including wiring. Once $G$ is known these tables are printable by direct enumeration of at most 64 entries per row. This bound is independent of the degree constant chosen in the scan argument.

## What the scan actually gets

Use the common selected word of $`E_1,E_0`$ as a **fixed** suffix for *all* data. On either exclusive outcome these are precisely the true selected labels and the answer is the required one. On the other two outcomes the suffix is allowed to be false in this extension. The deterministic machine can be run on those inputs with no assumption at all about its output. We will use them only to count transcripts. All conclusions forced by correctness will use an exclusive outcome.

The raw address contains two copies of every data bit and constants elsewhere. Indeed the high horizontal field adds $`3N`$ to $v$ with $`v\lt N`$. Any carry from the vertical offset changes only the low tag. The same calculation applies if an absolute horizontal or vertical coordinate of **any fixed shell site** is appended. Neither $`a+i`$ nor $`1+b+j`$ for $`|i|,|j|\le9`$ can change the tag by more than one, and tag four is buffered on both sides. The sites are inside the board on this whole slice. Charge $`m+7`$ bits per coordinate and a fixed outside indicator when provided. The new coordinate is another data copy with constants around it. The proof allows a fixed number of these copies, including the coordinates for the whole chosen shell.

[switches.py](switches.py) realizes all witnesses with one graph edge in each group on eleven-bit vertices. It builds the complete proposal tables, checks each output's actual dependencies, source, colours of all nontrivial edges, both exclusive outcomes and every site displacement. This also tests the orientation reversal, true signs, remote turns and the possibility of unintended mutual edges in other blocks. [Flags.lean](Flags.lean) verifies mutual flag equality for a fixed enabled tag arrow, strict movement outside the three indices on failure, and stability of high bits above the tag under the stated offsets. The routing, assignment of arrows and assembly of the whole graph from these facts are by hand.
