# Separating the input blocks at a growing copy count

We prove the three-way comparison in [the statement](statement.md#equivalent-hypotheses-at-the-prescribed-number-of-copies). The key is to preserve a **group of still independent inputs** in (3). Restricting down to one block would let us charge the entire witness length to that block. Repeating such a witness on every block loses the fixed degree.

## From mixed tests to many sparse maps

Use (1) and take $`D=rn+m+c+1`$. Choose $`N=D^C`$ for a sufficiently large absolute integer $C$, and $`q=\lceil\sqrt{\log_2 N}\rceil`$. Then $`q\ge2`$, $`d\le q^2`$ and $`\lceil\log_2(m+1)\rceil\le q^2`$. We give presentation 3 with $`K=3`$.

If an end of the [restriction proof](axes.md#the-two-ends) works at depth zero, we can compute $f$ positively at cost at most $`2c`$. Repeat its output $`3q+1`$ times per block. Prescribe zero on the all-empty tuple and leave other sparse tuples unspecified. This covers the case $`d=0`$.

Otherwise $`r=2+\lfloor\sqrt d\rfloor\ge3`$. In the union procedure of (3) choose each step to maximize the number of **new** labels over all remaining blocks and all their false inputs. Let $`z=\lfloor r/2\rfloor`$ and $`u=r-z`$. Examine the first $`z+1\le r-1`$ steps, with union sizes $`M_i`$. If $`M_1\le a`$ or $`M_{z+1}\ge a+d`$, a depth-zero end works. In the high case use any block still free and fix any other unused inputs at zero.

Return to the prefix after just $z$ choices. Its union is $R$. Each remaining maximum can only decrease when labels are added to the union and a block is removed from consideration. Thus for $`k_0=M_{z+1}-M_z`$,

```math
z k_0\le M_{z+1}-M_1\le d,\qquad
k_0\le3q,\qquad
|S_i(x)\setminus R|\le k_0\quad\text{if }f(x)=0
\qquad (10)
```

for each of the $u$ live blocks. Here $`z\ge r/3`$ and $`\sqrt d\lt r`$. This simultaneous bound holds because we examined the global maximum at the next step.

For each of the $u$ blocks let $`B_i(x)=S_i(x)\setminus R`$ and $`T_i=[|B_i(x)|\gt k_0]`$. The output map consists of the outside bits ORed individually with $`T_i`$, followed by $`3q+1`$ copies of $`T_i`$. These maps are positive and send zero to zero, since the all-zero image is contained in the nonempty prefix union. The full word occurs only on a true input. Otherwise the map gives exactly the sparse outside bits and trailing zeros.

**One pair of verifiers.** On a tuple of sparse words ignore the extra positions and let $Z$ be $R$ together with the union of all displayed outside labels in their original numbering. The same original position may appear in several blocks. Count it once in this union. We have $`|Z|\gt a`$. At $`|Z|=a+i`$ for $`1\le i\le d`$, use [SYNTH (1)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-short-proofs-to-the-band). The two respective conditions are

```math
\begin{aligned}
&\exists E\subseteq Z,\quad |E|=i,\quad U(Z\setminus E)=1,\\[0pt]
&\exists F\subseteq\bar Z,\quad |F|=d+1-i,\quad V(\bar Z\setminus F)=1.
\end{aligned}
\qquad (11)
```

A present short proof can be padded within the available set to the budget, giving the asserted deletions. Conversely the retained word is short. For $`|Z|\gt a+d`$ prescribe the bit $`V^*(Z)=1-V(\bar Z)`$ directly. A zero in this region has a short right proof. These prescriptions are ordered. The middle prescriptions use the disjoint upward and downward tests, the high prescription is increasing and a middle one below a high zero would give disjoint opposite proofs. The union operation preserves order on tuples. The two inclusions (3) give coverage on every all-sparse image tuple, even when the mixed tests add other bits at the actual input.

Each side uses at most $`d\lceil\log_2(m+1)\rceil`$ witness bits for the **whole group**. Encode lists by indices with zero blanks. Check distinctness, range, membership and length, then mask positions by index equality before evaluating the circuit. These are ordinary circuits of polynomial size, charging all NOTs. No witness is given to a positive circuit.

**Adjusting the group size.** Use $`B=\lceil q/u\rceil`$ groups with disjoint raw inputs. Fix unused places in the last group to the zero input, whose sparse output is empty and whose answer is zero. A left witness for some group certifies the OR, and a right witness for every group certifies its negation. One may allocate all $B$ slots on either side. Order follows in the group certifying a one. Since $`u\ge r/2`$, each total length is at most

```math
B d\lceil\log_2(m+1)\rceil
 \le (1+2q/r)dq^2\le 3q^4 .
\qquad (12)
```

This also covers $`d\ll\log_2 m`$. Pay for every restricted axis circuit, prefix count, label, extra bit, list check and verifier. One group costs polynomial in $D$ and $q$, with absolute degree, as does replication at most $q$ times. There is no circular size assumption. For example if all these costs together are at most $`c_0(D+q)^{c_1}`$ for absolute constants, then $`q\le1+\sqrt{C\log_2 D}`$, and choosing a sufficiently large fixed $C$ gives $`c_0(D+q)^{c_1}\le D^C`$ for every $`D\ge4`$.

## From joint witnesses back to short proofs

Take presentation 3 with fixed integer $`K\ge1`$. The new parameters in this direction are given by

```math
\begin{aligned}
A&=8K,\quad r=Aq,\quad d=(r-1)^2-1,\quad m=2^d,\\[0pt]
w&=rKq,\quad g=AKq^2=w,\quad v=q^2,\quad J=2^v,\\[0pt]
D_L&=g,\qquad D_R=d+1-w-D_L .
\end{aligned}
\qquad (13)
```

Equation (1) holds exactly. Take $A$ independent groups of the $q$ blocks. The core is the concatenation of their output words, of total length $`\ell\le AN`$. Add one marker per block by AND of that block's whole word. A marker certifies a true block on the image. Every nonconstant feature reads only one block.

When no marker fires, the core has weight at most $w$. On general core words of weight at most $w$ require each block to have weight at most $`Kq`$ for either prescription. Use ordinary verification of a one in some group or of a zero in every group, with separate witness slots for the $A$ groups. Each concatenated witness length is at most $`AKq^4=gv`$. There is no prescription if neither sign is verified. No prescribed one can be contained in a prescribed zero.

**Capacity.** Add $p$ constant-one labels and $z$ constant-zero labels to the left bank and dualize the whole bank for the right. Choose

```math
\begin{aligned}
p+z &= m-\ell-r,\quad
p\ge g(J-1)+D_L+w,\quad z\ge g(J-1)+D_R+w,\\[0pt]
a &=p-D_L,\qquad b=r+\ell-w+z-D_R .
\end{aligned}
\qquad (14)
```

These are the [marker and omission budgets](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/normal.md#from-sparse-words-to-independent-blocks) with new scaling. Indeed $`7g\le d=8g-2Aq\le8g`$ since $`q\ge2`$, so $`D_R\ge g`$. The required capacity satisfies

```math
\ell+r+2g(J-1)+d+1+w
 \le 4gJ+7g+1\le 12gJ\le 2^{7g}\le m .
```

Use $`N\le J`$, $`A\le g`$, $`q\le N`$, $`J\le2^g`$ and $`g\le2^g`$. Put any surplus in $p$. We have $`a+b+1+d=m`$, $`a\ge1`$ and $`w\lt\ell`$. Most importantly, $`m\le N^{4A^2}`$ by $`q^2\le4\log_2 N`$. The degree depends on $K$ alone.

**Gates and support soundness.** Use [the omission construction of SYNTH (2)–(4)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-a-band-to-short-proofs). A left marker is sufficient. Any accepting right set must have all markers. In the remaining tests OR over $`i=0,\ldots,w`$, requiring the following counts and the corresponding ordinary core verification.

| Side | Core | Own auxiliary labels | Required markers |
| --- | --- | --- | --- |
| Left | $i$ | $`p-D_L-i`$ | None |
| Right | $`\ell-i`$ | $`z-D_R-(w-i)`$ | All $r$ |

The tests impose lower bounds. On short accepting sets the counts are exact since they sum to the budget. In the auxiliary group of length $l$ with deductions $D$ and $h$ (respectively $`D_L,i`$ or $`D_R,w-i`$) take $g$ disjoint groups of $J$ labels, require $`J-1`$ per group, and require a fixed $`l-D-h-g(J-1)`$ other labels. The last count is in $`[0,l-gJ]`$ by (14). For each position, AND of the other positions of its group detects its omission when the count is tight. Each absent index therefore supplies $v$ witness bits in both polarities by ORs of these conjunctions.

For a supplied core of exact weight $j$, the threshold of $j$ on the remaining core positions gives the complement of each bit. On the right swap the polarities to recover the left core. Propagate both signs through every binary gate, and interchange them for a NOT. This implements the verifier positively at every tight count. There is no reliance on its behavior at an incorrect count.

A short left set with a marker meets every accepting short right set. Otherwise disjointness would put the certified left core inside the complement of the certified right core. This contradicts the order of opposite prescriptions, including off the image. A true input with a full block has a marker. With no full block, use the actual core or its complement according to the sign, and the associated omissions and fillers. At a false input all right markers are available. This proves both coverages.

Per layer one may use $`O(m^3)`$ gates for threshold tables and core complements, $`O(gJ^2+gvJ)`$ for omitted indices and signs, and $`O(AN+m^2)`$ for the ordinary verifiers in both polarities and the per-block caps. The total cost including banks, markers, all labels and padding is $`O(m+AN+(w+1)(m^3+AN))`$. This proves 3 implies 2. The implication from 2 to 1 requires no operation.

## What the comparison preserves

The [earlier fixed-copy construction](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/normal.md#return-and-scope) repeated a single sparse map and could concatenate a long witness for every block because their number was fixed. Here entire groups carry the witnesses. Individual maps can differ. Neither an identical map on all copies nor a short individual right witness follows from this argument. The number of copies is linked to the new deficit in both proof presentations. We have changed neither the raw function nor its input length. Thus the question about unrestricted positive deletion with a separately supplied one-NOT circuit is equivalent under all three presentations.

## Checks

[Joint.lean](Joint.lean) checks the decrease of gains, the bound on the last gain, the count and price of the groups, the two inclusions for an arbitrary family of axes, preservation of order across groups and the capacity estimates under the displayed parameter conditions. The rounding, implementation and general size estimates are hand arguments. See also the earlier [tight-row checks](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/Blocks.lean).

[The finite replay](joint.py) checks 38,070 forward scale choices, 235 reverse scale choices and 193 prefixes of the banks in [the axis experiment](axes.py). There are 876 all-sparse tuples, including 460 strict upper inclusions, and 2,212 tuples with a full output. A compact instance of (14) uses $`r=4,m=256,d=8`$ with two groups of two blocks, different maps in the two positions, and one joint witness bit per group. After the exact count constraints, it checks 2,544 opposite pairs of supports and all 256 raw words. The compact instance uses (14) directly, with smaller padding than (13).
