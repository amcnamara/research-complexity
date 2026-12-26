# Positive cost and the scalar consequence

The lower bound (10) is independent of circuit implementation. The following uses exact nonuniform binary AND and OR, unary NOT including at inputs, free constants, wires and fan-out. Count each shared gate once. Use all $`n=\binom v2`$ bits and constant zero at other lengths.

## A fixed polynomial for the entire pool

Both [coordinatewise increasing scores](proof.md) and [increasing incident-bit scores](unions.md) are nondecreasing in the order (12) on attained tuples. Write $`m=v-2`$ and $`J=2(m+1)^3`$. The two external row lengths and the intersection size are integers between zero and $m$, the union follows from them, and the central bit has two choices. Thus each pair has at most $J$ attained tuples. This bound is independent of the magnitudes of the real values.

For each pair form the $m$ ANDs and $m$ ORs for individual intersection and union bits. Count every threshold in these two lists and in the two external rows. Prefix counts use at most two positive binary gates per entry. The total across all pairs is at most $`n(2m+8m^2)`$. The shared bit itself is a wire.

For a given pair map list its distinct attained values $`a_1\lt\cdots\lt a_l`$. Express it as

```math
a_1+\sum_{i=2}^l(a_i-a_{i-1})[f\ge a_i].
```

Each upper cut is the OR over accepted tuples of the AND testing domination in (12). The actual tuple itself is among the choices on acceptance, and domination of any accepted tuple suffices. At most $`5J`$ binary gates per cut suffice. Move the constants to the outer cutoff. We now need one nonnegative weighted threshold of at most $nJ$ Boolean features per comparison.

Use [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7), for monotone weighted thresholds. With a nondecreasing polynomial gate bound $P$ there, take $`B(l)=P(l)(l+P(l)+2)`$ to allow for binary fan-in after removing repeated predecessors. Constants cost nothing. For real coefficients take a cutoff inside the strict gap between the largest rejected and smallest accepted sum on the finite Boolean cube of features. Approximate the positive weights and cutoff by rationals with total error less than the smaller margin, then clear denominators. A constant on this cube uses a constant wire. This is a nonuniform existence argument.

Consequently a joint positive upper price for $N$ tests is

```math
S_0=n(2m+8m^2)+N\big(5nJ^2+B(nJ)\big).
\qquad (16)
```

It is polynomial of a single fixed degree for any fixed polynomial pool bound. For rank cuts explicitly given as ORs of altogether $Z$ conjunctions of at most $b$ such tests, add $`(b+1)Z`$ gates. With fixed $b$ even all distinct terms per cut number at most $`\sum_{i=0}^b\binom Ni`$. The one-sided certificate hypothesis only on the relevant yes inputs does **not** imply that these ORs compute the actual cuts everywhere. In general pay their actual joint positive cost $S$, including all tests used.

## Same-length conditional receiver

For this implication **assume** ordinary size $`s\le n^A`$ eventually for a fixed $A$. Take $K$ levels with positive cuts $`E_i=[R\ge i]`$, constant endpoints $`E_0=1,E_K=0`$, and $Q$ raw entries $`(i,T,j)`$ with $`D=\sum |T|`$ input occurrences. Use the [directional price calculation](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/price.md#the-tie-and-the-selector).

At weight $j$ the complement of a bit equals the threshold for $j$ ones in the list omitting that bit. Pay $`2n^2+2n(n-1)^2`$ gates for all full and omission prefix tables and $`2(n+1)s`$ for positive copies $`C_j`$ correct on their respective layers. Carry both signs of each source gate and exchange them at NOTs. For $`w=|x|`$ take

```math
D_j=[w\ge j+1]\lor([w\ge j]\land C_j),\qquad
G_i=\bigvee_{(i,T,j)}\left(D_j\land\bigwedge_{e\in T}x_e\right),
\qquad A_i=E_{i+1}\lor(E_i\land G_i).
```

At the actual rank $i$, the directional names and the exact tie give $`G_i=A_i=F`$. Pay $`2(n+1)+D+2Q+2K`$ gates. Bisect the ranks. At each depth OR the midpoint bits masked by the active internal flags, invert once, and split the flags by the two signs, retaining already finished leaves. The unique active flag selects the correct midpoint whenever a split is required. Pay at most $`4(K-1)`$ binary gates. Mask and OR the leaf answers at price $`2K-1`$. Altogether this is

```math
S+D+2Q+2(n+1)s+O(n^3+K)
\quad\text{binary gates and at most}\quad
\lceil\log_2 K\rceil\quad\text{NOTs}.
\qquad (17)
```

## One actual surviving schedule

Follow [SYNTH's anchor splits and (4)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#a-polynomial-number-of-schedules) using the increasing weights in [equation (7)](graph.md#exact-weights-and-synchronization) with the applicable initial count. Anchor bins cannot decrease and interior bins cannot fall outside their bracketing anchors. No threshold rejection occurs. At least one pair survives. The retained yes and no domains contain every graph of their designated type at the respective specified weights. [The induction](proof.md#induction-through-retained-pairs) counts the **new** indices while spending the original advances, as in [the retained-pairs comparison](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md). Thus the theorem precludes this leaf even with an independently supplied pool, rank and guards.

In a hypothetical successful scheduled construction with $L$ leaves and maximum leaf price $U$ through the positive answer cuts, pay $`2KL(1+\max(2n^2,U))+2K`$ gates before the same bisection and output. This includes separate wirings, threshold failures, gluing and prefix conjunction. A single fixed exponent must cover all leaves. Equation (16) pays the comparisons even on this reading. Neither it nor the ordinary source assumption supplies the missing rank.

## A necessary condition on circuits

For any exact circuit with $q$ NOTs read their input bits as a binary integer $R$ in topological order with the first bit most significant. This rank is nondecreasing. On comparable inputs a first difference can only be upward because the earlier NOT outputs agree. Suppose that on each yes of rank $i$, one can choose at most $b$ true tests of the stated kind that imply $`2R+F\ge2i+1`$ on every input. Every no preserving them then has larger rank. Apply the scheduled theorem without a raw guard, with $`K=2^q`$, to obtain

```math
2^q b^2=\Omega(n),\qquad
q\ge\log_2 n-2\log_2 b-O(1)
```

in the range (10). Short certificates of these particular odd cuts are the additional premise. The argument gives no such condition on arbitrary positive circuits.
