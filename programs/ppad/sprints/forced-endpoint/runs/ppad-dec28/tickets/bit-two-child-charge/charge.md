# Charging the copies outside a two-child block

**Candidate for lift.** For the same fixed three-copy projection of an ordered pair to two locality-two maps, I obtain

```math
\liminf_{k\to\infty}\frac{N}{L}\ge\frac{40}{11},
\qquad
\liminf_{k\to\infty}\frac{m}{s}\ge\frac{20}{11}. \qquad (1)
```

This improves the [previous length factor](../bit-unbalanced-selectors/asymmetry.md) at `554c30bd441df99195af41b76e3e565e9a48e0a0` by $2/55$. In particular no correct layout approaches $18/5$, even if the target is required to give only the first bit on the unique six-edge controls. The obstruction also applies to preserving all signed endpoints and colours on every valid input.

An individual block **can** attain the local counts in both experiments on a print that fails the colour requirement. The [example below](#6-the-local-pattern-and-its-failure) exhibits the price elsewhere. In a tight block the two children have four names between them. About half their slots have to come from gates that need no large additional read. Up to a vanishing exceptional mass, each such gate can protect at most one of these blocks against a paired test. Its other copies have to be accommodated somewhere. The second experiment is needed for a different way to approach equality, in which a child can itself have a weak name.

## 1. Physical cost and guarantee

Use the [ordered model and two guarantees](../bit-unbalanced-selectors/asymmetry.md#1-exact-hypothesis-and-the-two-guarantees) at the revision above. The first three of $`s=2^k`$ wires are label bits. Each later gate has two $k$-bit earlier wire names and a four-bit truth table. The last six wires give $F,G$ on three-bit labels. Edges are precisely $`x\to y`$ with $F(x)=y$ and $G(y)=x$. Validity requires $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. An answer is a nonzero label with exactly one incident direction. A loop has both. A label is red when its first bit is one.

A fixed size-dependent layout prints $S,P$ on $m$-bit labels, with the same edge and validity conventions. There are two names and four truth bits per output record. Each printed slot is a constant or one source literal. Count both signs together with at most three uses per source position. The lengths are

```math
w=\lceil\log_2 m\rceil,\qquad L=(s-3)(2k+4),\qquad N=2m(2w+4).
```

Every auxiliary record, repeated name, dummy slot, constant and truth entry in both lists counts. Evaluations of an already printed record can be repeated without restriction. There is no advice bit computed from the source. Require a legal valid target with **all** answers of the unique source colour when the source graph consists of a six-edge path from zero and one isolated label. There is no target uniqueness condition. A bijection of answers preserving direction and colour on all valid inputs implies this requirement.

We use only the [six-edge switch](../bit-leading-length/six.md#three-tests-on-eight-labels) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211`. Correct demands give the red path ending at $4$. Errors confined to one role give blue paths ending at $2,1,2$ respectively. A red target has a red sink at the end of the path from zero. Its shared witness consists of vertices $u,v$ with $S(u)=v,P(v)=u$, red $v$, and an index $j$ with $`P(S(v))_j\ne v_j`$. A blue target has no such witness. The [joint test](../bit-packed-names/joint.md#2-substituting-outputs-in-a-mutual-pair) at `56ba090e8f2df4f3cb0372718aa3bc0c2ac61364` charges both vertices and pins a bounded number of records for the first bit and failed composition. Randomness below samples tests of a fixed layout. The guarantee is exact.

## 2. Two counts on the same layout

Work along any subsequence with bounded $N/L$, equivalently bounded $m/s$. Put $K=sk$ and $M=mw$. Write $R,J$ for the two lists in either order. In the names of $R$, let $`n_R`$ count copies of source argument bits. Write $`u_R=2M-n_R`$ and similarly for $J$. By [the distinct-record result](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test) at the revision in Section 1 almost every source argument bit is good, with three copies in three different records, all in names. Thus

```math
n_R+n_J=6K+o(K),\qquad w=k+O(1),\qquad w\ge k\ \text{eventually}.
```

Use [the common circuit](bypass.md#1-common-circuit-for-both-experiments) with $`0\lt\epsilon\lt1/1024`$, $`\gamma=\sqrt{\epsilon}`$, $`\tau\le\epsilon^4`$ a positive dyadic fraction and $`t=\tau s`$. Write $`\mathcal E`$ for errors bounded by $`O(\gamma K)+o(K)`$, allowed to change at each use. The big-oh constant is uniform for small $`\epsilon`$ given the bound for $m/s$. The little-oh is for fixed parameters. Constants from degree and sampling estimates enter only those little-oh terms.

A weak name has fewer than $`2\epsilon k`$ copies of source argument bits. A full record has zero weak names and a mixed one has exactly one. Let $`W_R`$ count weak names. Write $`X_R`$ for slots of nonweak names that **do not** copy source argument bits, including any source truth literals. Write $`c_R`$ for argument slots in the nonweak names of mixed records and $`\ell_R`$ for argument slots in full records. With $`q_R`$ argument slots in weak names we have

```math
n_R=\ell_R+c_R+q_R,\qquad u_R=wW_R+X_R-q_R,\qquad
0\le q_R\le2\epsilon k W_R=O(\epsilon K). \qquad (2)
```

Use $`n_R(H),c_R(H),\ell_R(H)`$ for the parts copying from source gates in $H$. These counts refer to the original signed layout, before any restriction.

### Ordered choices

Use the [two cuts](../bit-unbalanced-selectors/asymmetry.md#4-two-legal-cuts-in-the-same-order) at the previous revision. Reserve $256t$ prefix wires and $16t$ suffix wires. In the last $`\lfloor\epsilon s\rfloor`$ middle gates choose $R$ so at least $`(\epsilon-o(1))K`$ good positions have majority $R$. At least $t$ gates there have an argument with $k/4$ such positions. Indeed the other gates together account for at most $`\epsilon K/2`$. The earlier middle gates supply the first ordinary set $H$.

For the second cut, if fewer than $`3\gamma K`$ middle positions are good with majority $J$, set $`H'=\varnothing`$ and use only the first family. Otherwise take the shortest middle suffix containing at least $`\gamma K`$ such positions. It contains at most $`\gamma K+2k`$. At least $t$ gates there have one argument with $`\gamma k/8`$ such positions, since the rest supply at most $`\gamma K/4`$. Here $`\gamma/8\gt4\epsilon`$. The earlier middle interval supplying $H'$ has at least $`\gamma s-1`$ gates.

When both families are used choose $t/2$ selectors from each supply, disjointly. Otherwise use $t$ from the first. Remove all selectors from both ordinary sets. Every selected wire can point backwards to every gate in its own ordinary set. Injections of the two families can overlap in image. Use the same ordinary restriction, selector truth bits and completed choices. Code $11$ disables the other family in each test. No common answer or mutual pair is required across tests.

The complement of $H$ costs $`O(\epsilon K)`$ argument positions. The complement of $H'$ can be large, but except for $`\mathcal E`$ positions there, each position has $`j\le1`$ copies in $J$ and $`3-j\ge2j`$ in $R$. Thus, writing complements among all source gates,

```math
2n_J(\overline{H'})\le\ell_R(\overline{H'})+c_R(\overline{H'})+\mathcal E. \qquad (3)
```

## 3. Keep the slack from each record

Fix the first partial experiment as in [the free choices](bypass.md#free-choices-and-blocks). Each candidate has three occurrences. Its $R$ occurrences are paid when their index is in the list $F$ contributed by weak $J$ fields, and unpaid otherwise. An active gate has at least $`\epsilon k`$ candidate occurrences together at some one unpaid $R$ coordinate. All its candidate positions count as active, including the fully paid ones. Assign every paid candidate slot to one of its readers in $F$. For a repeated index split its slots as evenly as possible between two of its readers. Thus a reader of a repeated full record receives at most $w$ slots and one of a repeated mixed record at most $`\lceil w/2\rceil`$. This is just a count. No slot is assigned twice.

For each $J$ parent record take the following quantities.

| Symbol | Count |
|---|---|
| $d$ | All weak fields of the record, whether or not in $F$ |
| $T$ | Assigned candidate slots |
| $B$ | Assigned candidate slots from mixed children |
| $A,I$ | Active and inactive candidate slots among the assigned slots and the local $J$ slots together |
| $D$ | Local slots counted in $`\ell_J(\bar H)`$ |
| $e$ | $`(A-2k)_+`$ at an ordinary block and zero otherwise |

The row slack is

```math
\sigma=(2+4d)w+e-2T-A-B-D\ge0. \qquad (4)
```

This is [the previous row inequality](../bit-unbalanced-selectors/asymmetry.md#a-charge-for-one-record). To recall the cases, at $d=0$ only $A,D$ contribute to the subtraction and fit in $2w$. In an ordinary block $`T\le2dw`$, $`A\le2w+e`$ and $B=D=0$. In any remaining row with $`d\gt0`$ at least one field receives at most $w$ slots, since it is absent, repeated, has no surviving candidates or reads a child with a weak field. Thus $`T\le(2d-1)w`$. Also $`T+B\le2dw`$ and $`A\le T+(2-d)w`$. These give $`2T+A+B\le5dw\le(2+4d)w`$.

Let $`S_R`$ be the expected sum of (4) in the first experiment, and $`S_J`$ its counterpart with the maps exchanged and $H'$ in the second. With empty $H'$ take all candidate counts zero, $D$ from $`\ell_R`$ at $d=0$ and the same slack formula. In both experiments we average over the common completed injections and the choices of the two selectors to free for each nonempty family.

### Baseline with its losses retained

We get

```math
\begin{aligned}
2n_R+c_R+S_R+4X_J &\le 2M+4u_J+\mathcal E,\\[0pt]
2n_J+S_J+4X_R &\le 2M+4u_R+c_R+\mathcal E . \qquad (5)
\end{aligned}
```

For detail, a candidate with $r$ copies in $R$ of which $a$ are unpaid contributes $2(r-a)$ to $2T$ and, if active, another $3-a$ to $A$ in the sum. Relative to $2r$ the total expected deficits cost $`\mathcal E`$. For inactive gates this follows from at most $`\epsilon k`$ slots at the maximum and the expected $o(K)$ total away from the maxima. For active gates only $`a\ge2`$ incurs a deficit, at most three times the mass away from the maxima, since copies at a single coordinate represent distinct positions. At $a=0$ active positions supply three extra units each. By [the unpaid mixed estimate](../bit-unbalanced-selectors/activation.md#4-unpaid-occurrences-beside-a-weak-field), one of those units per such position suffices in expectation for the unpaid part of $`c_R(H)`$ up to $`\mathcal E`$. Paid ones are in $B$. Candidate omissions cost at most nine each on $`O(\epsilon K+tk/\epsilon)+o(K)`$ positions. The other family's frozen selector names do not vary in this calculation. The symbol $B$ in (4) counts mixed slots and is separate from the set of excluded indices used to form the candidates in [the selector argument](bypass.md#free-choices-and-blocks).

Sum (4), including the expected $o(K)$ ordinary excess, and use (2). This gives the first line by restoring the short omitted interval. In the other direction it gives

```math
2n_J(H')+c_J(H')+\ell_R(\overline{H'})+S_J+4X_R
\le2M+4u_R+\mathcal E .
```

With empty $H'$ this follows by the definition of $`S_J`$ and (2). Apply (3) and drop $`c_J(H')`$ and the unused part of $`c_R`$ to obtain the second line of (5). In particular

```math
S_R+S_J\le20M-36K+\mathcal E. \qquad (6)
```

## 4. The extra constraint across rows

We will prove

```math
2u_J\le4S_R+3S_J+c_R+4X_J+\mathcal E. \qquad (7)
```

All rows in this section are from the first experiment unless explicitly stated. Call a row high when it heads an ordinary block with $`A\ge\epsilon k`$. Use subscripts $h,o$ for sums over high and other rows respectively. For example, $`I_h`$ is a slot count before expectation. Write $`W_h,W_o`$ for their numbers of weak fields, so $`W_h+W_o=W_J`$.

### High blocks

In an ordinary block put

```math
r=2dw-T,\qquad q=2w+e-A,\qquad
\delta=(2-d)w-(A+I-T).
```

These are nonnegative. The last one counts local nonweak slots that do not carry candidates. The identities

```math
\sigma=2r+q,\qquad dw+q=I+\delta+r+e \qquad (8)
```

follow from the definitions. As $H$ leaves out only a short part of the source, $`\delta_h\le X_J+\mathcal E`$ by the candidate exclusions and the three-copy cap.

Let $`L_0`$ count inactive gates in $H$ and $`Y=2w L_0`$. They have $`6kL_0`$ occurrences if we count three for every position before exclusions. After restoring omissions and the unpaid slots of inactive gates at cost $`\mathcal E`$, and using $w-k=O(1)$, we have

```math
3\mathbb E Y\le\mathbb E(I_h+I_o)+\mathcal E,\qquad
\mathbb E I_h\le\mathbb E(Y+q_h)+o(K). \qquad (9)
```

The second inequality is [the one-block bound](bypass.md#3-inactive-occurrences-in-ordinary-blocks). Its crucial point is that higher occupancy of inactive gates at **other** blocks would permit simultaneous testing of one inactive and one active gate. The argument first rules out a trade of the selectors' tasks and then counts successes in a common completed partition.

Eliminate $Y$ to get $`2\mathbb E I_h\le\mathbb E(I_o+3q_h)+\mathcal E`$. Summing (8) and using the ordinary excess estimate gives

```math
2w\,\mathbb E W_h\le\mathbb E(I_o+\sigma_h)+2X_J+\mathcal E. \qquad (10)
```

This is the loss to the rest of the layout even when individual high rows are tight.

### The other rows

Here we need

```math
2w\,\mathbb E W_o+\mathbb E I_o
\le4\mathbb E\sigma_o+c_R+3S_J+\mathcal E. \qquad (11)
```

We charge $2dw+I$ at each of these rows.

* For an ordinary block with $`A\lt\epsilon k`$, we have $`I\le4w`$, $`d\le2`$ and $`\sigma\ge2w-\epsilon k`$. Thus $`2dw+I\le4\sigma+4\epsilon k`$.
* At $d=0$ we have $`\sigma\ge I`$. At $d=1$ outside an ordinary block, $`T\le w`$, $`B\le T`$, $`A+I\le T+w`$ and $`\sigma\ge w+I`$. In particular this last row loses at least $w$ even if its own nonweak field is filled with active slots.
* At $d=2$ outside an ordinary block, $`A+I=T\le3w`$, $D=e=0$. To pay for the row using $`4\sigma+B`$ we need

```math
4w+I-(4\sigma+B)=3(3T+A+B-12w)\le0. \qquad (12)
```

We examine exactly when the last inequality needs help. It follows directly if $`4T+B\le12w`$. This covers $B=0$ or $`T\le2w`$. Otherwise one field carries slots from a mixed child and the other from a full child. If the full child contributes at most $w$ then $`T\le2w`$. If the mixed child contributes at most $`\lceil w/2\rceil`$, then $`4T+B\le8w+5\lceil w/2\rceil\le12w`$ for $`w\ge2`$. In all remaining cases the full and mixed children are both uniquely assigned, by the even split. Both fields contributed to $F$, the parent is usable and the children are distinct, usable and outside the exclusion set since they have candidates.

Here $`T\le3w`$ and $`B\le w`$. The deficit in (12) is at most $`3(A-2w)_+`$ when positive, hence at most $3w$. Consider the weak input of the mixed child.

1. If its name touches a free selector of the first experiment set this row aside at cost at most $3w$. There are $O(k)$ such records per partial experiment because the two varying arguments have at most $6k$ copies. Uniqueness prevents repeated charges.
2. If its fixed address reads a usable full $J$ record, this is an [extended block](bypass.md#4-when-a-child-has-a-weak-input). The expected sum of its deficits over these rows is $o(K)$ by inequality (2) there. The outside record is evaluated on the old vertices in the designated test and separately retained. Merely permitting a freely chosen extra bit in the filter would not give this estimate.
3. Otherwise charge $3w$ against the opposite experiment. The mixed $R$ child now serves as a **parent with one weak field**. For the same completed choices, its weak name still reads the same unusable or nonfull $J$ record, by Section 1 of [the common circuit argument](bypass.md#1-common-circuit-for-both-experiments). If the name was omitted when freeing the opposite selectors, it receives no assignment. If included it cannot read a usable full child. In either event it is outside an ordinary block, so its opposite slack is at least $w$ by the $d=1$ case. This holds also for empty $H'$. Distinct charged rows use distinct mixed records by uniqueness in $F$. Thus the total charge in this case is at most three times the opposite sum of slacks, pointwise in the joint sample.

Finally the sum of $B$ never exceeds $`c_R`$ because candidate slots avoid weak fields and each paid slot is assigned once. This proves (11). The sign of a copy cannot change whether it is weak, assigned or active. In case 3 even its **value** in the fixed name is compared on the same choices, with all control literals excluded at that record.

### Length and width

Adding (10) and (11) cancels $`I_o`$. Using (2),

```math
2u_J\le2wW_J+2X_J
\le4S_R+3S_J+c_R+4X_J+\mathcal E .
```

This proves (7). It permits all the weak names to be in one list. Using $`n_R=6K-2M+u_J+o(K)`$ in the first inequality of (5) and then (7) and (6) yields

```math
12K-6M\le2u_J-c_R-S_R-4X_J+\mathcal E
\le3(S_R+S_J)+\mathcal E
\le60M-108K+\mathcal E .
```

Consequently $`120K\le66M+\mathcal E`$. Let $k$ grow at fixed parameters and then take $`\epsilon`$ arbitrarily small. The argument applies on each subsequence with a fixed choice of orientation and cut case. Since $M/K=m/s+o(1)$ and $N/L=2m/s+o(1)$ on a bounded subsequence, this proves (1). The $4mw$ target name slots can receive at most $3L$ literals including all source truth bits. Thus at linear length at least $(14/11-o(1))sk$ name slots must be constants.

## 5. Density at the old bound

There is a direct answer for the two full children even before using (12). Suppose the layout approached $18/5$. By (6), the sum of expected slacks is at most $`\mathcal E`$. The version of (6) retaining $`4X_J`$ from (5) gives $`X_J\le\mathcal E`$ as well. From (11), $`\mathbb E I_o`$ could still be large if we simply kept the term $`c_R`$. But outside high ordinary blocks, low ordinary rows have $`I\le4w\le 2\sigma+2\epsilon k`$. For $d=0,1$ outside ordinary blocks, $`I\le\sigma`$. At $d=2$ outside an ordinary block,

```math
\sigma-I=10w-3T-B\ge0
```

by $`T\le3w`$ and $`T+B\le4w`$. Hence $`\mathbb E I_o\le\mathcal E`$ without any charge to $`c_R`$. Equation (10) forces $`w\,\mathbb E W_h\le\mathcal E`$. Low ordinary blocks already cost at least $`2w-\epsilon k`$ in slack. Thus in a hypothetical near-equality sequence even the expected density of ordinary two-child blocks in the first experiment would vanish in the successive limits. A positive density of locally tight blocks cannot sustain both global estimates near that factor. The mixed-child and opposite-list arguments above close the possibility of avoiding such blocks altogether.

## 6. The local pattern and its failure

Here is a layout fragment showing what a check of isolated rows can miss. Take four ordinary gates $a,b,c,d$ earlier than both sets of selectors. Let $m=8s$, $w=k+3$. Write $`g_1,g_2`$ for output coordinates $s+g,2s+g$ in the indicated list. Each displayed coordinate holds one copy of **both** argument names of that gate with three leading zero bits per name. Negate the second name's low $k$ bits at index $`g_1`$, and the first name's at $`g_2`$. All these reads therefore stay below $s$.

| Source gate | Full records of $R$ | Full records of $J$ |
|---|---|---|
| $a$ | $`a_1,a_2`$ | $`a_1`$ |
| $b$ | $`b_1`$ | $`b_1,b_2`$ |
| $c$ | $`c_1`$ | $`c_1,c_2`$ |
| $d$ | $`d_1,d_2`$ | $`d_1`$ |

A $J$ parent names $`a_2,b_1`$ in $R$ by constants. A second names $`d_2,0`$. Symmetrically an $R$ parent names $`c_2,d_1`$ in $J$ and a second names $`b_2,0`$. Use distinct parents outside the first three banks. Unused fields are zero. For each selector of either family put its copied source name into a single field in the opposite list with leading bank code $001$, and two separate fields of its majority list with bank code $000$. All these records are distinct. Thus a free choice of $g$ can add a read of precisely $`g_1`$ in the observed list. The other family's own two copies do not enter either child bank.

For illustration leave two selectors of each family free with these four gates available. In the first observation $R$ the unpaid full records at $`a_1,c_1,d_1`$ activate those gates. Gate $b$ has only a paid occurrence per argument bit in $R$. If selected it can bypass the main block at $`b_1`$. Conversely in $J$ the unpaid records at $`a_1,b_1,c_1`$ activate those gates and $d$ can bypass at $`d_1`$. In each family the main parent has two full children supplying $4k$ argument slots, $2k$ active and $2k$ inactive. Its two children as local rows for the opposite test carry only positions active there. In contrast, the two remaining copies of each inactive bit are local in full rows of the other list, where they consume space without contributing to the active count in this test. Thus each main block passes the two **local** saturation tests to within $O(1)$ slots for width $k+3$ in this count. Counting only the low $k-O(1)$ columns changes this by $O(1)$ too. This describes potential incidence counts, without applying an asymptotic sampling theorem to four gates. One can repeat the pattern on disjoint quartets with separate constant parents. The remaining copies still have costs, including the second parents and the inactive occurrences in other full records.

Give all truth entries constant output zero except for the first coordinate of $R=S$, with all entries one. Then $J=P$ is zero and $S$ is the constant red label with just its first bit set. There is a single mutual edge from zero to that label. This target is always legal and valid. On the two [synthetic inputs](fragment.py) a single bit of the second argument of $a$ changes the required colour. It has already used all three occurrences in constant-output records. No assignment to remaining free slots can make the two target graphs differ while keeping those records fixed. This refutes upgrading this local example to a valid colour projection. It leaves open changes to the tables or geometry at **larger** length.

## 7. Scope, comparisons and next test

I authored the earlier [literal transfer](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the successive copy and length bounds through [the two-cut estimate](../bit-unbalanced-selectors/asymmetry.md#5-adverse-order-scope-and-next-decision). I had proposed the half-active block test and knew the old numerical boundary. Before new comparisons I predicted that such blocks could not sustain equality and a strict length gap should follow. The competing possibility was a symmetric layout with the unused copies in active blocks on the other side. The first test paired an inactive gate with an active one. Swapping the selectors' two jobs is a real ambiguity in that test, resolved by the [conditional count](bypass.md#2-the-second-selector-must-usually-supply-its-own-read).

The [earlier construction](../bit-three-copies/three.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072` prints three copies of argument bits and one of truth bits with a larger linear length. The new conclusion raises a lower bound on the physical transformation even for the weaker guarantee. Given a correct projection one could substitute its literals into a target decision computation. An arbitrary separator of explicit strings need never print these local maps. It can inspect the original bits directly, compute new bits, reuse gates and choose any answer on mixed inputs. The observation bound would lose its premise if the printer were given a computed answer bit. The unrestricted decision obligation remains open.

A distinct next test is whether low-activity ordinary blocks with **both** children mostly inactive can be common. Inequality (11) allows them to use up to $4w$ inactive slots at slack about $2w$. Two inactive selections have two free reads, with no active maximum forcing either read away. Test whether assigning their other occurrences in different blocks can keep all shared observations apart for every legal choice of the two selectors. A uniform saving here would improve one coefficient in (11). An overall further gap would also have to address the mixed rows charged at equality.

### External comparisons and priority

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) use projection multiplicity for decision diagrams. [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) treat constant-locality exact search. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives a locality-two endpoint correspondence with a quadratic width guarantee. These results leave the stated cost under a three-use cap open. No external completeness claim is needed here. [Sherstov, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8) provides a norm comparison for the inherited grid argument. The [single-role argument](../bit-promised-copies/roles.md#4-the-signed-estimate-only-on-a-single-role) at `191f8a425603db48e66d077b27dc1308cface816` and [filter estimate](../bit-two-copies/filter.md#statement) at `5ec85498ff1129683dca7d371d44de50a50c6653` are prior author dependencies of the joint test.

On 29 December 2026 UTC I compared the program, historical and semantic indexes, the academic graph and primary sources on local endpoint correspondence, projection multiplicity, shared records and pattern matrices. The historical index was stale. S2AG computer science is dated 10 November 2026, arXiv updates through 25 December and Crossref-to-arXiv July 2026. The Bollig and Wegener [conference](https://doi.org/10.1007/3-540-60922-9_40) and [journal](https://doi.org/10.1006/inco.1998.2710) records had no local citation neighbours. Sherstov's preprint and [journal](https://doi.org/10.1137/080733644) had 14 and 11 incoming S2AG matches, possibly overlapping, and no outgoing ones. The December citation neighbourhoods did not resolve. Two broad searches hit the temporary storage limit. I repeated the title and identifier searches, used the cached Lee statement and relied on the previously inspected ECCC report for its locator. Missing references, unresolved editions and incomplete public indexing limit coverage. Priority is open.

## 8. Verification

Run `python3 -B replay.py` in this directory. These are author checks.

* [The selector checks](bypass.md#5-verification) cover swaps, repeated maxima, the mixed input transfer and overlapping selector families on six-edge paths.
* [The local fragment](fragment.py) materializes all 1,048,576 target slots for $s=2048$, checks three occurrences of each of 132 used source positions including signs, and checks the child-bank reads for all 144 pairs of two-selector injections.
* [The row replay](replay.py) covers 136,992 local counts at widths two through ten. There are 9,617 low-block checks at an illustrative cutoff of $`\lfloor w/3\rfloor`$, 188 cases needing the extra term in (12) and 18 tight at the full opposite charge.
* Under Lean 4.19.0 [Charge.lean](Charge.lean) proves the repeated split, the special row bounds, the ordinary identities, high and low estimates, aggregation and final arithmetic with explicit errors. The reported axioms for `Child.Cost.one` and `ordinary` are `propext`, `Classical.choice` and `Quot.sound`. The other six report `propext` and `Quot.sound`. [Selector.lean](Selector.lean) covers the local read and transfer implications.
* I also checked the pinned source files and reran `python3 -B ../bit-unbalanced-selectors/replay.py`, `python3 -B ../bit-packed-names/replay.py` and `python3 -B ../bit-leading-length/six_check.py`.

The inherited rectangle and concentration bounds, the joint restriction and order argument, the partial-injection probability estimates, the classification of charges and the passage to limits are handwritten. The candidate requires independent review.
