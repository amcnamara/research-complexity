# A directed update that moves all transversal loss to fillers

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [exact checks](redirect.py)

The [two compulsory labels](../cc-design/simulation.md#plain-padding-and-limitations) already let two different conditional laws cancel their pair errors in the average. The following stronger example works on the actual [fixed-mean slice](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc`. A single directed step can make **all nonfiller branches** tie on every transversal, even when the parent is genuine and has positive transversal loss. This defeats the [earlier extraction](../cc-design-closure/transfer.md#recovering-a-transition) on these inputs. All the smaller cut tests remain in every filler branch.

## Input and requirement

Use the report's notation with $m=3r+2$ endpoint pairs, $R=2m$ slots, $f=3m-1$ fillers, markers $T$, distinguished endpoints $J$ (data and two controls), and $q=r+2$. Write $`\bar i`$ for the mate of $i$. A transversal takes all markers and one endpoint per pair. Brackets mean a fixed nonfiller pattern completed uniformly with fillers to size $R$. All branch calculations here include reinsertion. For a reveal $i$ the total branch mass must be $`Ah_i`$ and the mass at any other label $j$ must be $`Az_{ij}`$. The sums of reinserted pair masses over the branches must be $RAz$. Dividing the branch by its mass and removing the compulsory label then gives the required singleton equations and the averaging weights $`h_i/R`$.

Take any nonnegative old grid array $Y$, including zero. Let $M,b$ be the report's masses, and write $`y_{ij}`$ for $`EY_{ij}`$ on the data, $`b_i`$ on a data-control pair, and $M$ between the controls. Then $`\sum_{j\ne i} y_{ij}=(q-1)b_i`$ and $`\sum_i b_i=qM`$. Split the large array of total mass $A$ into two sets of moments.

* The center law times $A$, adjusted by **subtracting** the report's expression $`\sum_{j\in J} b_j[a,j]+(1-q)M[a]-M[a,c]+M[c]`$ for its designated markers $a,c$. This is a nonnegative law of mass $A-M$. Its patterns meet every transversal once or twice.
* The remaining formal moments on $J$ have mass $M$, singleton masses $b$, pairs $y$, and uniform filler completion as if $q$ distinguished endpoints were selected. No law is needed for this part. For example the total incidence from $i$ to fillers is $`(R-q)b_i`$. The two parts sum to the pinned array by the zero-row-sum completion there.

## Nonfiller children

For each nonfiller reveal start with all atoms of the first part containing it, with their given masses. Only $`i\in J`$ needs an addition. Fix such an $i$ and add the signed expression

```math
 \begin{aligned}
 &\sum_{j\in J\setminus\{i\}} \frac{y_{ij}}{q-1}
 \big([i,\bar i,j]-(q-2)[i,\bar i,\bar j]+(q-2)[i,j,\bar j]\big)\\[0pt]
 &\qquad +(q-3)b_i\big([i,\bar i,a]-[i,a]\big).                         \qquad (1)
 \end{aligned}
```

It has mass $`b_i`$, includes $i$ throughout, and gives $`y_{ij}`$ at $j$ and zero at $`\bar j`$. The mass at $`\bar i`$ is $`(3-q)b_i+(q-3)b_i=0`$. The marker contributions cancel. The prescribed filler means follow by symmetry and total size. Each negative term removes mass from an existing center pattern. All adjustments in absolute value combined are at most $`2^{w+O(r)}`$ for old field width $w$, whereas each center pattern starts with at least $`A/D_0=2^{3w}`$. Thus the complete branch law is nonnegative for sufficiently large sizes. Each pattern still hits every transversal once or twice, including the new whole-pair and marker pattern.

## Filler children

Let $`W_i(j,k)`$ denote the pair masses of those reinserted nonfiller branches. For each fixed filler $u$, give its branch the prescribed mass and singles. For distinct nonfillers $j,k$ set its pair masses to

```math
 W_u(j,k)=\frac{RAz_{jk}-\sum_{i\text{ nonfiller}}W_i(j,k)}{f}.           \qquad (2)
```

Delete $u$ temporarily. In the child of size $R-1$, assign the missing incident mass of each nonfiller row equally to the $f-1$ other fillers so that its row sum is $R-2$ times its singleton mass. Fill all remaining filler pairs equally to achieve the filler row sums. These are consistent by symmetry. Reinsert $u$. Averaged pairs are now correct everywhere. Indeed the summed singleton masses after reinsertion are $RAh$ by the prescribed conditional means. The summed pair rows have the prescribed totals, (2) gives the nonfiller block, and permutation symmetry of fillers fixes all remaining entries.

At the center (2) is true conditioning. Every remaining pair and singleton occurs there. In the conditional law omitting $u$, exactly the transversal cuts have zero loss. To see the strict part, three specified remaining fillers can all be hit. With at most two selected fillers one can avoid them, so the single-marker type forces every marker. The two-marker type then excludes any selected filler. The whole-pair and outside endpoint type forces exactly one choice per pair as in the report. In branch mass units each witness has mass at least $`A/(D_0\,\mathrm{poly}(R))`$ since it needs a center pattern and at most three specified filler decisions. The same bound works for positive entries. The changes in (1), (2), the completed rows and any one cut sum have absolute value at most $`2^{w+O(r)}`$, by polynomially many linear sums with polynomially bounded multipliers on the report's adjustments. Thus every pair remains positive and all other cuts stay strictly positive.

Every transversal misses the chosen filler. On those cuts the nonfiller contributions vanish. The normalized filler child loss is consequently $`R F_{\mathrm{parent}}/(f h_u)`$. All parent ties persist on every branch. All children are safe for genuine inputs, indeed whenever the old cuts are safe. A strictly negative cut survives in each filler child. For example the [two-block perturbation](../cc-design/correction.md#moving-to-any-proper-number-of-positions) has old normalized loss $`-\delta/8`$ and the corresponding transversal, taking neither control, has parent loss $`-M\delta/(8A)`$.

For positive $`b_i`$ the weighted transversal mass on the plus branch is zero instead of the positive value in (3) of the earlier transfer. Individual mate cancellation really can fail. This is one observable rule. The paired data fields of the pinned image recover $Y$ by subtracting the center and dividing by $E$. Formulas (1)–(2) use polynomially many rational operations and polynomial bit size. For instance one may enumerate the center patterns and all affected incidences, with common denominators from $A$, the center counts, $q-1$, filler counts and the report's integer factors. This describes the children. It supplies no inexpensive test of the remaining transversal signs.

## Why this stresses early terminals

Consider just the old unit mask $B$ and let $D$ be the total mass of nonmate endpoint pairs, $C$ that of mate pairs, measured on the whole reinserted state. The parent satisfies $`D-2C=\binom q2 M`$. The whole-pair and outside endpoint type contributes zero to the difference, as do the other center types and their marker adjustments. The selected $q$ endpoints give the right side.

In any genuine representation of this parent, the transversal loss is $M g(j)$ in mass units, where $`g(j)=(j-1)(j-2)/2`$ and $j$ counts selected distinguished endpoints of $B$ and the two controls. For every positive atom, the number of hits on transversals with $j=1,2$ must be one or two. If the hit count at all minus endpoints is zero, toggling any one of the $q$ choices must give a hit, and no other endpoint can occur by the two-choice ties. This atom has exactly those $q$ nonfillers. A count at least three at the origin would require all $q$ active choices to remove a hit and the count to be three, impossible for $q\gt3$. For an origin count one or two, the atom's loss is identically zero. Indeed for fixed inactive bits a multilinear quadratic vanishing at all single and double active choices has its linear coefficients equal to minus its constant and all mixed active coefficients equal to that constant. The latter coefficients are independent of inactive bits, and the constant is zero at their origin.

Thus the active atoms have total mass $M$. Every other atom hits once or twice everywhere. Its number of markers plus whole pairs is at least one and adding the number of lone endpoints gives at most two. Listing those counts gives $`D-2C\le0`$ per such atom, strictly negative for the pattern $`[i,\bar i,a]`$. The parent equality forbids that pattern. Yet (1) assigns it positive weight. If all filler children were genuine, reinsertion and mixing their laws with the displayed nonfiller laws would contradict the equality. The filler children are equivalent by permutation, so each is nongenuine. Any finite safe continuation there has to use some nongenuine terminal. Existence of genuine full-depth trees for other choices of transition says nothing about this cost.

[redirect.py](redirect.py) uses reduced dilation and checks five inputs, all 10,240 transversal readings, singleton identities, pair recovery, margins and the strict defect on the pure input. These finite tests supplement the derivation.
