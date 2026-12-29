# One constant-depth grid circuit per printed length

GEOMETRY · Candidate proof for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

**Claim.** Fix $K\ge1$. There is a polynomial-time uniform family of unbounded fan-in AND/OR, unary NOT circuits with two label outputs. It takes the entire endpoint description and the two coordinates as simultaneous inputs. Depth is at most $32$, counting every NOT. At vertex length $m$ it has $`O_K(m^2)`$ gates and input wires in total. The printed circuit including wiring has length $`O_K(m^2\log(m+1))`$. Specialization sets one literal slot per description bit. No gate type, gate count, wire name, or slot location depends on the instance.

On every source-valid description this circuit agrees at **every grid vertex** with the [parent construction](../bit-simplex/geometry.md) at `64e8ee8daecb756571a0202b1e0dd341d5f2e679`. Thus each noninitial genuine endpoint gives exactly one full triangle of the same bit and sign, including on mixed instances. The parent is a candidate, and the new proof is a pointwise transfer of its labelling. No hardness or novelty assumption is used.

## Encoding and actual occurrences

Use [the program convention](../../../../../../CONTROL.md). Let $`h=\max(1,\lceil\log_2 m\rceil)`$. Each of the $2m$ consecutive output rows (all of $S$, then all of $P$, most significant first) has $K$ unsigned $h$-bit names in $`[0,m-1]`$, followed by $`2^K`$ table bits. Name zero reads the most significant vertex bit. Within a name use little endian bits. The first selected bit is the low digit of the table index. Short rows ignore padded inputs, allowing repeated names. This fixes

```math
N=2m(Kh+2^K).
```

For fixed $K$ the value $N$ determines $m$. No syntax recognition or test of the common bit is needed. An out-of-range name may read zero. On malformed strings the task has no output requirement.

The specialized print has a slot containing each description bit exactly once. As a map of strings each output position is a constant or one named input bit, and no input bit is used twice. The circuit treating slots as variables also uses each slot on just one outgoing wire, into a NOT followed by a NOT. All later branching, including making literal polarities, starts from gates. This is an incidence convention with sharing. Wire and fan-out costs below include this distribution. Moving the copy point one gate downstream by itself gives no bound on reads in a tree.

## Proof of the depth and cost bounds

Take $`M=2^m`$, $`L=64M`$, $`a=24M`$. Grid addresses $x,y$ are unsigned with $`q=m+7`$ bits each, allowing $L$ itself. In the gate descriptions below integers use low bit first, with a fixed reversal when reading vertex names.

**Coordinates.** Form $`u=x-a`$ and $`v=y-1`$ modulo $`2^q`$. When subtracting the constant $c$ from $w$, the borrow into position $k$ is

```math
\bigvee_{\ell\lt k,\ c_\ell=1}
\left(\neg w_\ell\ \land\!
\bigwedge_{\ell\lt t\lt k}[w_t=c_t]\right).
```

Indeed the highest differing bit below $k$ decides the comparison of the lower parts. Each constant has at most two set bits. The total cost across all borrows is $`O(m^2)`$ wires, even when the borrow crosses nearly the entire word. XOR the bit, constant digit and borrow using equality or its complement. The circuitry for each difference has depth at most seven.

Enable the rectangle when all bits of both differences at positions $`m+4`$ and higher are zero. Underflow wraps to values outside this range. This tests $`a\le x\lt a+16M`$ and $`1\le y\lt1+16M`$. The excluded top and right walls have only zero labels by the parent construction. At an internal seam choose the tile to the right or above. The low four bits of $u,v$ are offsets and the next $m$ bits are the column $i$ and row $j$. The rectangle has coordinate sum at most $`56M+1\lt L`$ even including its far corner.

**Variable wiring.** For each printed name split its $h$ bits into two parts of lengths differing by at most one. For each part make a bank of all equality tests to constants. For a vertex word $z$ let $`z[k]`$ mean its bit at name $k$. Write $`D_0,D_1`$ for the banks and $`k_0,k_1`$ for the two pieces of the index $k$. The named read is

```math
\bigvee_{0\le k\lt m} D_0[k_0]\land D_1[k_1]\land z[k].
```

A zero-length part has just the true test. Every legal name selects exactly its desired bit. The banks take $`O(\sqrt m\,h)`$ input wires per name, which is $O(m)$. Selection adds $O(m)$ wires per use. Explicitly this charges the distribution of each name bit to its bank, every bank-to-term connection and each data operand. A flat comparison with the whole name in every term would cost $`O(mh)`$ instead. The same banks serve both uses of each map. Each output is the OR, over all table indices, of the corresponding printed bit AND the $K$ required selected polarities. This last step costs $`O(K2^K)`$ wires.

The bank depth is at most four from the printed inputs. Selection adds two levels after the banks and data are ready. The table adds at most three. Use the maps first for $`d=S(j),\,p=P(i)`$, then for $`P(d),\,S(p)`$. With all wiring supplied live the two rounds finish by depths $12$ and $17$. If names are instead hardwired separately for each instance, selection is free wiring and the rounds finish by $10$ and $13$. Freezing the bits of the fixed layout does not itself delete the selection gates.

**Mutuality and cuts.** Let $`R=[P(d)=j]`$, $`C=[S(p)=i]`$. For each side the following tests give its incoming and outgoing flags. In the first cell include the external entry. All tests involving a failed mutuality are disabled.

| Side | Incoming | Outgoing |
|---|---|---|
| Bottom | $`[i=j=0]\lor(C\land[p\lt j\le i])`$ | $`C\land[i\lt j\le p]`$ |
| Right | $`R\land[d\le i\lt j]`$ | $`R\land[j\le i\lt d]`$ |
| Top | $`C\land[i\le j\lt p]`$ | $`C\land[p\le j\lt i]`$ |
| Left | $`R\land[j\lt i\le d]`$ | $`R\land[d\lt i\le j]`$ |

For example a crossing from $p$ to $i$ through the cut below row $j$ is upward just when $`p\lt j\le i`$. These are exactly the four signed cut expressions of the parent. Strict inequalities avoid subtracting one from a zero tile index. Loops never cross. An unused column creates no vertical route. At a junction retain all four flags of the two routes, without choosing one lane first.

Equality uses at most four further levels. Strict comparison is an OR over possible highest differing positions of a conjunction testing that bit and equality at every higher bit. It adds at most five levels and $`O(m^2)`$ wires. There are constantly many such word comparisons, on data of depth at most $12$. The flags including the external entry are ready by depth $23$.

**Labels.** Match the eight flags against the $19$ balanced and $8$ one-sided words and the offsets against the $256$ offset pairs. For each word and nonzero label take the OR of the matching offsets with that label in the parent's tile, then AND with the word test and OR over words. This fixed table can be generated from the parent's integer filling using constant work independent of $m$. In particular the four-sided case inherits the absence of any full triangle there. Output the two indicator bits for labels one and two. On $`y=0`$ use label one for $`x\le a+7`$ and two otherwise. Above the base outside the rectangle output zero. The tests are disjoint, and the only contact with the base strip uses the two prescribed marks. Word matching adds at most two levels, followed by four to select the offset sets, OR over words, gate the rectangle and include the base. The total is at most $29$, within the stated bound. The direct wiring control saves up to four levels in the two map rounds.

This proves equality at each vertex, independently of promise colour. In particular it preserves the signs of sinks and sources, the inverse $`\lfloor(X-a)/16\rfloor`$ and side bit $`[X\ge L/2]`$ for minimum triangle abscissa $X$. It uses no locational hint or label advice about endpoints.

## Printing and copying

[layout.py](layout.py) generates a topologically ordered gate list. There are two implicit constant nodes, the coordinate pins, the $N$ slots, and $G$ logic gates with $W$ inputs counted with multiplicity. Use width $`b=\lfloor\log_2(2+2q+N+G)\rfloor+1`$. The gate opcodes take two bits, the arity and each predecessor ID take $b$ bits each, and the output IDs take $2b$ bits. A self-delimiting header for $`m,K,N,G,b`$ uses the binary length code of each field plus one (write its binary digits preceded by one fewer zero than digits). The total is

```math
B=\text{header}+N+2b+(2+b)G+bW=O_K(m^2\log(m+1)).
```

The displayed construction has $`W=\Theta_K(m^2)`$ just from selection. No compression of fixed wires is assumed. Converting all large gates to binary trees if a different format requires it costs $O(W)$ extra gates and loses the constant-depth guarantee. With unbounded fan-in, a fan-out cap $F\ge2$ is possible by distributing each gate value through a balanced $F$-ary tree of double negations. Charge $O(W)$ additional gates and wires. For depth $D$ the new depth is at most $`(D+1)(1+2\lceil\log_F(W+2)\rceil)`$. Any fixed positive power of $m$ as cap (rounded up, at least two) retains constant depth. The single outgoing wire at each parameter slot is untouched.

For a tree with no sharing one can instead unfold. One map output costs $`O_K(mh)`$ parameter leaves. One composed output uses $`O_K(m)`$ first-round outputs with repetitions and therefore $`O_K(m^2h)`$ parameter leaves. Equality consumes linearly many composed outputs. The comparisons use quadratically many first-round outputs, including repeated higher-bit tests. The final table has constant multiplicity. Thus the unfolded trees use $`O_K(m^3h)`$ parameter leaves and at most $`O_K(m^2)`$ copies per parameter by the same calculation for one slot. Each extracted coordinate digit has an $O(m)$-leaf formula, giving $`O_K(m^4)`$ total leaves and $`O_K(m^4\log(m+1))`$ bits for ordinary explicit gate records. No claim of optimality is needed.

## Checks and provenance

I previously derived the parent in this run. Before comparisons I predicted a fixed shallow layout with $`O_K(m^2 h)`$ wires, counting flat name tests. The split banks improve that accounting. [Finite checks](check_layout.py) compare the two wiring modes against the [parent tile tests](../bit-simplex/tiles.py) at the revision above. The common tile table is reused. Address computation, both map compositions, cut tests, boundary and selection logic are exercised by actual gates.

* Five whole meshes give $338373$ vertex comparisons per wiring mode, with blue, red, mixed, cycle and disconnected controls. The parent test also checks every triangle against its signed endpoint.
* Another $29742$ sparse comparisons per mode cover widths up to $65$, opposite choices of incident tile, the far walls, an unused incoming column, long borrows and a two-lane crossing where the horizontal coordinate reaches the midline. At $`m=65,K=2`$ the fixed layout has $52885$ gates, $197612$ wire inputs and $4116173$ printed bits by the above format. The measured structural depths are $28$ from coordinates, $26$ from parameter slots and $24$ in the direct wiring control. Each raw slot has one outgoing wire.

Replay from the repository root with the pinned sibling present.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shallow-labels
git diff --exit-code 64e8ee8daecb756571a0202b1e0dd341d5f2e679 -- "$d/../bit-simplex/tiles.py"
python3 -B "$d/check_layout.py"
node graph/github_math.cjs "$d/layout.md"
```

[Chen and Deng, TR06-037](https://eccc.weizmann.ac.il/report/2006/037/download/), Section 5 through Theorem 1, already give all-triangle decoding with a polynomial-time machine. [Liao, Sotiraki and Zampetakis, arXiv:2612.13413v1](https://arxiv.org/pdf/2612.13413v1#page=11), Theorem 3.11, concern fixed-locality exact search. The comparisons do not supply this fixed parameter layout. The selector and borrow formulas are elementary. The pointwise comparison above is a hand proof with executable checks. No independent verification, external hardness premise or claim of priority is involved.
