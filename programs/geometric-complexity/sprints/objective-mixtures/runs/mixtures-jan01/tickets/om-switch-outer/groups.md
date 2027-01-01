# A polynomial shrink from label readings on overlapping groups

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · proper subfamily of the [known-winner model](menu.md#model-and-first-adverse-tests). Use $`k=3r,\ r=\lfloor n/12\rfloor\ge3`$, [the same fixed outer body and comparison premise](trace.md#1-what-the-outer-geometry-must-supply), with $`L=r(r-1)`$, $`b_x=L a_x`$ and $`C=16H_0+2`$.

**Claim.** One $`Q\subseteq H`$ of polynomial real lift cost retains the support of $H$ on the union below. There is one finite $`\gamma\ge1`$ with $`\gamma q-a_x\in\gamma H`$ for every point and word. The [single dictionary](prefixes.md#what-the-lift-retains) of width $2g$ thus pays every actual deficit and tie on this union. This includes mixtures of arbitrarily weighted masks with a private label for each, but also mixtures with many overlapping groups and no such labels. There is no lower bound on a positive weight or cap on the number of distinct label frequencies.

## 1. A cone using counts

A group has disjoint label sets $K,E$. Its data are nonnegative mass $c$, singleton values $p_i$ and unordered pair values $z_{ij}$, with all entries involving labels outside $`K\cup E`$ zero. They need not satisfy marginal identities. Define $J(K,E)$ by these conditions and the following tests.

* On $E$, use $`\alpha,\beta\ge0`$ with $`p_i\le\alpha`$, $`z_{ij}\ge\beta`$ for all distinct pairs there and
  $`c-m\alpha+\binom m2\beta\ge0`$ for all integers $`0\le m\le k`$.
* For each $`l\in K`$, repeat on $`(K\cup E)\setminus\{l\}`$ with new parameters, replacing $c$ by $`c-p_l`$ and $`p_i`$ by $`p_i-z_{il}`$. Keep the pair entries.

These inequalities imply

```math
              c-\sum_{i\in V}p_i+\sum_{\{i,j\}\subseteq V}z_{ij}
                          \ge0 \qquad(V\subseteq[k]).                 \qquad (1)
```

Discard inactive labels. If any member $l$ of $K$ occurs, use its test at the count of the other members of the word. Otherwise use the first test. The cone is preserved under discarding any subset of $E$ and all entries involving them, with the same $c$. In particular the count tests need no information about which optional labels were discarded.

## 2. Which mixtures are covered

Use the pair, singleton and mass readings $`y,P_i(y),M(y)`$ of [the trace proof](trace.md#2-a-certificate-for-one-family-of-words), with $`y_{ii}=P_i(y)`$ in this section. Make the following fixed list of pairs of linear readings, one scalar and one vector. Use all labels $i$ and ordered distinct pairs $i,j$.

```math
         (B,T_l)=(M,P_l),\quad (P_i,y_{il}),\quad
                 (P_i-P_j,y_{il}-y_{jl}).
```

For a pair on this list put

```math
         f_l=T_l-\tfrac34 B,\qquad h_l=T_l-\tfrac1{8k}B .
```

Take laws which are mixtures of at most $k$ component laws with arbitrary positive real weights $`\mu`$ summing to one. Write $w$ for the **overall** pair array. Each component must have its own choice of $K,E$ and a list entry such that its unit-mass moments $`(1,p,z)`$ belong to $J(K,E)$ and

```math
 \begin{array}{lll}
 l\in K &: f_l(w)\ge\mu/8,\\[0pt]
 l\in E &: f_l(w)\lt0,\quad h_l(w)\ge\mu p_l/2\gt0,\\[0pt]
 l\notin K\cup E &: f_l(w)\lt0,\quad h_l(w)\lt0 .
 \end{array}                                                         \qquad (2)
```

All comparisons in (2) refer to the mixture. The weights are used only to give quantitative margins on positive readings.

For example suppose the event of a label $i$ is precisely membership in one component. Its list entry gives $`B=\mu`$ and $`T_l=\mu p_l`$. The difference entry does the same if the event of $j$ is contained in that of $i$ and their difference is the component. Here events may be viewed on the joint space of components and masks. Then (2) holds for an always present core $K$ and optional labels with probabilities between $`1/(4k)`$ and $1/2$, with all other labels absent. For membership in $J$ it suffices that the optional singleton and pair bounds pass the first count test. Every core test passes with both parameters zero.

This covers pure masks with a private label by taking the whole mask as $K$. It also covers the following family of $r$ different masks with arbitrary weights. Use labels $`a_1,\ldots,a_r,b_1,\ldots,b_{r-1}`$. Mask $j$ consists of $`a_j,\ldots,a_r,b_1,\ldots,b_{j-1}`$. Use the event of $`a_1`$ and successive differences of the $a$ events. No interior mask has a private label. More generally the same nested events may separate many component laws using only part of the mask for these labels.

## 3. One system for all groups

Use the [prefix systems](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale) with forced terminal zero. At each live prefix, for every list entry and label use the first nonzero signs on the digits so far. Choose $K$ by strict positivity for $`f_l`$. Choose $E$ by strict positivity for $`h_l`$ among the remaining labels. An unresolved reading has sign zero. Supply one cone $J(K,E)$ per entry and one more $`J(\varnothing,[k])`$. The zero array is always allowed.

Require one nonnegative pair array $y$ admissible in [equation (4)](trace.md#1-what-the-outer-geometry-must-supply). For the cone variables from all list entries and the extra cone, indexed by $a$, require

```math
 \sum_a c^a\le M(y),\qquad
 P_l(y)\le 256k/C+\sum_a p_l^a,\qquad
 \sum_a z^a_{lm}\le y_{lm}\quad(l\ne m).                             \qquad (3)
```

All list entries have polynomial length. The sign of each linear reading at a digit can be forced by binary flags. Multiply by $`16k\binom r2`$ for integral readings and use the three alternatives at most $-1$, equal to zero and at least one, with a separate scaled copy of the prefix bit cube for each alternative. Take their convex hull with total weight one. At a binary prefix every positive-weight copy must equal that prefix after normalization, so exactly one alternative survives. This is the [endpoint calculation](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale). Take first nonzero signs by conjunctions. Use the same linear links for membership and for enabling each count constraint. All moment variables, parameters and multipliers may be bounded in finite boxes retaining the witnesses needed at the finitely many vertices. Implications controlled by a binary flag then cost a constant number of inequalities each. This costs polynomially many inequalities, including copies and declared lengths. There is no list of partitions or enumeration of label sets.

**Soundness.** At a contact every live prefix is binary. By (1) and (3), $`F_V(y)\ge-256k^2/C`$ for every subset, and the other modes are nonnegative. At the first nonzero integer pairing the total one-sided error is at most

```math
                  (H_0+256Lk^2)/C \lt 1 ,
```

using $`C\ge32\binom k2(12r+2)^2`$. Thus all word signs at contact are nonnegative through termination. This proof holds for any choices of group sets at the live prefixes. [The hull and positive minimum slack argument](trace.md#5-one-lift-and-all-its-costs) therefore gives one common dilation.

## 4. Retention through partially visible groups

Fix a covered mixture $w$. Use arbitrarily small perturbations $`w'=(1-\delta)w+\delta u`$ to strict exposures, with $u$ a generic actual law near the uniform one. Use $u$ with all singletons at most $0.35$ and all pairs at least $0.08$. This is possible for $`r\ge4`$ by the uniform frequencies. It fits the extra cone since $`1-0.35m+0.08\binom m2`$ has positive real minimum. The remaining finite size may use the [exposed list](gates.md). Keep for every nonzero reading at $w$ the same sign at $w'$ and at least half its absolute magnitude.

Take the successful copy at $w'$ and at each prefix use $`y=a w'`$ where $`a=(\prod_{j\le i}q_j)/A_i`$. This is admissible. Each $f_l,h_l$ has one-norm at most 16 and is integral on the digits after multiplication by $`16k\binom r2`$. The [residual sign argument](hidden.md#2-comparisons-at-a-true-row) applies since $`16\cdot16k\binom r2\lt C`$. A resolved sign agrees with the true sign. If a nonzero reading $f$ at $w$ is unresolved, all its digit values so far are zero and

```math
                        a|f(w)|\le2a|f(w')|\le32/C.                 \qquad (4)
```

Use $`a\delta`$ times the moments of $u$ in the extra cone. Treat each other component separately.

1. If $`a\mu\le256/C`$, omit it. Each lost singleton is at most $256/C$.
2. Otherwise every core label is recognized by (2) and (4). No further label enters $K$ and no inactive label enters $E$. For each missed optional label (2) and (4) imply $`a\mu p_l\le64/C`$. Restrict this component to its recognized labels, keeping the mass, and multiply by $`a(1-\delta)\mu`$. It fits the indicated cone by section 1.

If a list entry is used repeatedly, sum inside its cone. Since there are at most $k$ components, the singleton losses fit (3) at every label. The other two budgets hold by nonnegativity of every omitted entry. This also explains why the cone variables were allowed to have independent mass, singleton and pair coordinates.

The witnesses retain an exposed vertex at arbitrarily close perturbations. At fixed size there are finitely many such vertices, so finite caps can be chosen by keeping one witness per vertex. Continuity gives support equality at every promised mixture, including ties.

## 5. The previous lower-bound row and comparisons

Apply the scalar entry $`(M,P_l)`$ to one component on the neighborhood in [DUAL, section 1](../om-dual-losers/tilt.md#1-an-open-neighborhood) at `e705c3d52`. That note gives an earlier polynomial count argument for tilted contacts on the negative side, handles certain strict losers and identifies the role of the demand cap. Here the point is that the **fixed outer shrink** above handles those actual prices and mixtures of distinct visible groups.

Explicitly take $`64\le t\le r`$, $`u=t/(2r+t)`$, a core of size $r-t$ and a tilted outside layer of size $t$. Take any actual pair array within $`\epsilon=u^2/1000`$ in maximum norm. By the cited marginal formulas and a change of at most $`4\epsilon`$ in a singleton, the outside frequencies lie between $`0.9u`$ and $`1.1u`$. Every pair is at least $`0.85u^2`$. The first count bound follows from

```math
               1-1.1um+0.85u^2\binom m2\ge0
```

by completing the square, since $`(1.1+0.425u)^2\lt1.7`$ for $`u\le1/3`$. For a core label $l$ we have $`1-p_l\le4\epsilon`$ and $`p_i-z_{il}\le1-p_l`$ by the probability of a miss at $l$. Use $`\alpha_l=\beta_l=1-p_l`$ in its count test. All signs in (2) follow from these same bounds and $`u\ge1/k`$. This includes the entire neighborhood needed in [the separate leaf obstruction](leaves.md) for large $r$. No summed singleton cap is imposed on these sets.

[DESCENT's private-label result](../om-descent/private-labels.md) pays a much smaller explicit cost on a grid. The argument here permits arbitrary weights on a different fixed geometry. [The earlier moving-core proof](hidden.md) allowed an arbitrary law on boundedly many extra positions per mask and boundedly many additional masks. The present proof permits a growing number of groups with their own count tests. Conditions (2) need not follow just from having a law. The first gap is control of mixtures with no such simultaneous grouping at polynomial cost. The unrestricted estimate [from the third hit](charges.md) is unchanged.

## Checks

[Exact controls](groups.py) test the integer margin at 2,046 sizes, nested event differences through $r=24$ with highly unequal weights, 23,040 word readings, 12,099 tilted parameter choices and 4,165 count tests after restricting a uniform layer. These are checks on implications and moments. They do not evaluate the supplied comparison geometry. [Lean](Groups.lean) checks the count implication, summation across groups, two omission bounds, integer margin and two quadratic inequalities. Seven trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The transfer, label recognition and geometric containment are hand arguments under the original comparison premise. No new priority or review claim.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/groups.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Groups.lean")
```
