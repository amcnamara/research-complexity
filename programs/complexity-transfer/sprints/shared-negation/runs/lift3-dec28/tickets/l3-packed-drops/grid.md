# Exact packing after normalizing the positive trial ranks

**Candidate · sharper restricted obstruction.** With $M$ hard trials of scale $t$ we can make the maximum disjoint count across a whole family of products **exactly $M$**, for certified or full intervals and any winner rule admitting a descending path. This covers even the [shared controls and the broadcast construction](ties.md). It permits $`t/\ell`$ to grow arbitrarily at subpolynomial scale. The price per trial need not stay constant, and the numerical union can still be much longer. Use the same fixed graph, physical cost, [promises](packing.md#order-task-and-costs) and three lower premises.

## Positive certificates giving the two extreme levels

Use [the layout](products.md) with $`M=\Theta(P/t)`$ trial sets of size $`t=\lceil CX\ell\rceil`$, one extra slack trial, $`X\ge1`$, $`G=1+\log_2 X=o(\ell)`$. The $M$ may include the first and second factors in the fixed-order version. Use the [parity region and the projection](groups.md#an-interface-with-a-connected-parity-region) at $U$. Require release by all-symbol connectivity on all outside links leaving one of the original trial or probe sets. Use singleton sets for the leftover owners, with the same requirement at their boundaries. These are additional positive support guards.

Within a trial set form the following positive fields exactly as for a catalogue test on that set.

* On an internal skeleton link use the unordered pairs of connected rows. This is **one** position with many possible fields.
* At the inside end of an outgoing outside link use the live row bits, at a contact with $U$ the row and digit bits, and at an unlinked socket its tuple permissions. Each socket in this list gives one position.

Let $`n_i`$ count positions and $`N_i=O(t)`$ the number of fields. Neither depends on the permissions. Require as positive support that at least one field per position is true. On the branch, $`R_i`$, the number of true fields, is at least $`n_i`$. At a trial use the same affine predicate as in [the grouped proof](groups.md#choosing-groups-without-their-names-as-inputs), once per target bit, summing over **all** contacts of the trial. No boundary link is left unaccounted for. The release guards suffice to glue the witnesses.

For a fixed assignment of all internal cycle symbols in a trial set, choose one row per socket accordingly. At each internal link require the particular pair across its ends, at an exterior link the live bit, and at an unlinked socket the specified tuple bit. For the chosen rows at contacts convolve their two available digit bits by XOR. This gives two **positive** sufficient tests for the attainable totals, even on arbitrary field inputs in the guarded domain. OR over the zero assignment and all assignments changing just one cycle edge to a fixed first-digit-one symbol. Let $`D_i`$ be the AND of the two resulting bits. Its cost is $`O(t^2)`$. When $`D_i`$ is true, both sums really are possible, potentially by different completions.

For the additional slack trial require $`D_i`$ by the positive support. Outside all these trials forbid a one digit at any contact by upper violation and require a positive certificate of a solution of contribution zero. For a ring use the OR over its individually available single-repair witnesses. Each specifies fixed cycle labels and checks the same pair, live, tuple and zero contact bits as above. This includes either repair at a shared link and any fixed repair on a calibration or repeated-wire ring. For a leftover owner use the zero cycle labels. These certificates cost $O(Pt)$ together. They **remove the probe contributions from the selector entirely** while allowing the supported subsets to vary. They do not assert that arbitrary failing controls can be ignored by the full circuit.

## Moving products on the same fields

Use the same moving $W$ inside each original trial set as in [the product proof](products.md#how-large-a-class-is-covered), with $`2^{\Omega(P)}`$ choices of their unions. At members of that trial set outside $W$ use a single zero cycle row per socket, repeating it over all outside link symbols except for fixed zero toward $U$. This convention replaces free cycle labels at just the missing owners. The old local extension, middle-cut hardness, clipping and reserve arguments are unchanged. The additional fixed cycle symbols all belong to the initially charged $`E_*`$. An edge from $W$ into the padding still has repetitions at both ends on each retained row. At one contact of $W$ read the first digit of one incident cycle edge. Allow arbitrary other padding functions as in the product proof with at most one variable contact per owner.

* At a designated coherent row there is exactly **one** true field per position. Across an internal link the unique row at each end has compatible symbols, so just that cross pair is present, even with repetition over the whole alphabet. At the other positions the assertion is immediate. Odd totals and the unique fields force one contact sum, so $`D_i=0`$. Thus $`R_i=n_i`$.
* At the full trial top both the zero cycle assignment and the assignment changing the specified incident cycle edge pass. At internal links of $W$ one can choose zero for the other labels. The latter change toggles exactly the designated contact bit because no second variable contact occurs at that owner. All other variable contacts can keep the same retained labels. Thus $`D_i=1`$, for every allowed interior and choice of contacts.
* Every positive probe setting supplies the required zero-contribution certificate, even when other controls are physically repeated onto its links. Failed probe settings need not stay in this branch.

In particular each trial has a positive level at each end independent of the geometry of $W$. The products here use **only** coherent rows and top as the trial positives, with the retained columns as negatives. For the same fixed products [the unnormalized decision](ties.md) can still make the large pooled packing. Its calculation only uses the top trial for the selected paths, the bound on the number of missing permissions on other rows, and the repair changes. The altered padding only changes the initial calibration. It can be fixed before both experiments by first calibrating for that decision.

## Implementing the intermediate levels

Take $`2\le w\le w_0=\lfloor c_0\ell/G\rfloor`$ and a **common** integer

```math
 J=1+\max_i\lfloor(N_i-n_i)/w\rfloor,\qquad
 t_i=\begin{cases}
 J & D_i=1,\\[0pt]
 \lfloor\max(R_i-n_i,0)/w\rfloor & D_i=0 .
 \end{cases}
```

All cuts are positive, using $`D_i\lor[R_i\ge n_i+aw]`$ for $`1\le a\le J`$. For $`t_i=J`$ both parity answers are one. For every other $`t_i`$ on the guarded branch, each monotone local feasibility predicate is needed on just the $w$ weights beginning at $`n_i+w t_i`$. The [cleared-set price](groups.md#size-with-one-actual-selector) applies with the same bound after enlarging its support constant. It gives all these tests with $`O(P^2)`$ gates per predicate including the lookup. No favorable guess at an intermediate level is required.

Select **one** rank $`T=\sum_i t_i`$ with $1+MJ=O(1+P/w)$ values. Given its exact value, test a proposed $`t_i=a`$ by AND of $`[t_i\ge a]`$ with $`[\sum_{h\ne i}t_h\ge T-a]`$. Both can hold just at equality. Compute all these comparisons by positive threshold tables on the unary cuts, one outside count per trial and a lookup on the flags of $T$. Thus every trial can read its own signed index with no extra physical NOT. The total input length to each count table is $MJ=O(P)$, giving $`O(P^3)`$ gates for all counts and lookups. Use XOR convolution to check (11). With [the full route](synchronize.md#full-physical-circuit-and-label-set) and arbitrary full source of size $s$ and $k$ NOTs the joint cost is

```math
                s+O(P^3+k),\qquad
                k'=2+\max(k,\lceil\log_2(1+MJ)\rceil).
```

The masks, local tests and fixed certificates are included. This proves correctness on **both full closures**, even for inputs with no row or top interpretation. The guards certify the local decision everywhere it is used and invoke the full source elsewhere. At width $`w_0`$ the local count is $`\ell-L+\log_2 G+O(1)`$, and the full construction preserves $`2^k=o(P)`$ under this hypothesis on the source. Slack $`P^4`$ suffices for the literal cap with logarithmic $k$. The known source fits, and a saturated source gives the result at any fixed degree above eight instead.

## What all paths can charge

With leading zeros the **only** possible positive words on the designated products are

```math
               2^{k'-2}+iJ,\qquad 0\le i\le M .
```

Here $i$ counts top trials. No condition is imposed on the label of any negative witness. A descent in one fresh factor must go from its trial top to a coherent row. No control-only edit can supply a strict drop. Each packing with covered positive lower endpoints below the initial top has at most $M$ intervals because equal left endpoints cannot both be used. A single path attains $M$ by the backward comparison at each step. Hence the **exact** maximum holds for full and certified intervals over all paths combined, even after arbitrary choices of hard subsets, overlapping products, probes and first ties inside the family. At the literal cap apply the stated trial hardness. If the source is saturated, the routed size $`P^8+O(P^3)`$ is still below $`P^{15}`$, so these particular factor comparisons continue to work. No assertion at a relaxed cap for factors hard only at $`P^8`$ is needed.

One path consumes $MJ$ integers in full drops. For the disjoint packing the sharp price is $`M=\Theta(P/(X\ell))`$ even when $G$ grows. For the **numerical union** the general scale is still $`MJ=\Theta(PG/\ell)`$ at $`w_0`$. At bounded $X$ both exclude every growing gain. The two questions are quantitatively separated by unbounded $J$ at growing $X$. Each path has $m=M$, $j=0$, $`W=\alpha=1`$ and the displayed $k'$. One fixed vector of coherent rows can be used on every factor in every order of a given product, with controls high. All rows at a fresh factor have the same label and some row wins, hence they all win. The initial density price $`d_*\le a`$ suffices, with zero further conditioning.

The same normalization works for $w=1$ by reading individual field complements from the exact local counts and computing signed elimination with both rails. The per-trial gate price is then $`O(t^3)`$, summing to $`O(P^3)`$ since $Mt=O(P)$. This last version requires no small support estimate. It applies to any supplied blocks of size $`t\le P`$ with the stated contacts, guards and hard comparisons. Its selector can use order $P$ levels. The exact packing argument itself did not require subpolynomial size. No such price or sparsity conclusion for arbitrary **additional positive subpromises** between the coherent rows and their tops follows.
