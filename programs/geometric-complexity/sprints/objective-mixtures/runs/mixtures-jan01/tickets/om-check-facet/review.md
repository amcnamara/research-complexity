# One prescribed facet and the indicator price

CHECK of [om-outer-incidence, anchor §§1–3](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/anchor.md) at `3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a` for the [faces obligation](../../../../../../OBLIGATIONS.md). The verdicts cover only the two statements below.

**(i) Confirmed.** For every admissible choice in the question and all sufficiently large $r$, the face $`F=P^{w_A}`$ is a facet. For the prescribed pin, matching, lift, preimages and certificates, put $`m=\lfloor(r-2)/3\rfloor`$. Then

```math
         h_A\le h,\qquad B(12m)\le h_A+4p_A+1.
```

**(ii) Confirmed.** With $`f(r)=r^2\log r`$, the uniform $`\omega(f(r))`$ statements for $`h_A`$ and $h$ are equivalent when each ranges over every fixed budget constant in $`p\le K f(r)`$. In the reverse comparison the size, budget constant and polytope can all change. Neither growth statement has been established by this equivalence.

I froze the adverse test and disclosed 23 earlier reviews in the run before opening the source for this ticket. These included earlier mask, support, mixture and lift arguments. The full exposure and test are in `results/om-check-facet.json`. I tried to force extra codimension, lose a forbidden support by projection, exploit an unbounded fiber and break the reverse implication on a sparse sequence of sizes. The independent cost check below links the indicator coordinates directly to lift slacks.

## Geometry at the prescribed mask

Work in the pair coordinates on $`[3r]`$. The price $`w_D`$ indicates pairs inside the $r$-subset $D$, and all mixtures use these same coordinates. For a word $`x=(s,t,V)`$ with two bits, write $`v_i=\mathbf1_{i\in V}`$. The coefficient vector is uniquely determined by its readings. Indeed if a symmetric edge array sums to zero on all masks, exchanging $i$ and $j$ gives a zero sum of $`b_{ik}-b_{jk}`$ on every $`(r-1)`$-subset outside them. Exchanging again forces these differences to be constant in $k$, hence zero. There are enough other labels for both exchanges. By symmetry all edges agree, and one mask sum gives zero. Thus the prices span. In particular

```math
 (a_x)_{ij}=\frac{t(1-s)}{\binom r2}
       +\frac{(s-t)(v_i+v_j)}{r-1}+v_iv_j .
```

Summing over $D$ gives the required loss at $`k=|D\cap V|`$. It is $`(k+s-t)(k+s-t-1)/2`$, always nonnegative. The family includes zero and every pair unit.

Write $`h_Q(w)=\max_{q\in Q}w^\top q`$. The price $`B(12r)`$ minimizes the sum of the lift size of a nonempty polytope $Q$ and the nonnegative rank of the table with entries $`w^\top a_x+h_Q(w)-w^\top q`$ over all mixtures against every word and every vertex $q$ together. Lift size counts real inequalities with equations free.

Let $P$ be full dimensional. Distinct vertices cannot tie throughout the simplex by spanning. Off finitely many proper tie hyperplanes there is a unique winner. The vertices $Z$ winning on nonempty relatively open regions therefore supply support at every mixture by continuity. Conversely each such vertex has a strict win. For every mixture $w$, the exposed face at $`(1-\theta)w_A+\theta w`$ is $`F^w`$ for sufficiently small $`\theta\gt0`$ by finite gaps outside $F$. Hence $`Z_A=Z\cap F`$ is nonempty and supplies the support of $F$ on **all** mixtures. A single perturbation size uniform in $w$ is unnecessary.

Mark a facet with outward normal $y$ if $`y^\top a_x\lt0`$ for any word. Assume $Z$ avoids every mark. Fix the mask $A$, a pin in it and a perfect matching of its complement in advance. Take $`z\in Z_A`$. By the avoidance hypothesis every incident facet has nonnegative reading on every word. Each nonincident inequality is strict. For a word satisfying $`w_A^\top a_x=0`$, the segment from $z$ a small distance in direction $`-a_x`$ stays in $F$.

Here is a direct spanning test. Write $u$ for the vector constant $`1/\binom r2`$ and $`d_i`$ for the star at $i$ divided by $`r-1`$. Every pair unit outside the pairs of $A$ is already a tight word of mode $00$. For an inside pair $`ij`$, mode $01$ gives the following three tight directions from its two singletons and their union.

```math
 u-d_i,\qquad u-d_j,\qquad u-d_i-d_j+e_{ij}.
```

Subtracting the first two from the last gives $`e_{ij}-u`$. Any vector with zero sum on the inside pairs is recovered by using its entries as coefficients of these adjusted units and the outside units, since the corrections cancel. The direction space is exactly $`w_A^\perp`$, proving the facet assertion. This uses a single point of $`Z_A`$.

Each facet of $F$ is a ridge of $P$ and gets its inequality from the other incident facet $G$ of $P$. Indeed the normal cone of a ridge is pointed and two dimensional, with two extreme rays. Adding a multiple of $`w_A`$ to its normal leaves tight word readings unchanged. Every designated mode $01$ word takes the pin and one endpoint per matched pair, so its hit count at $A$ is one. The retained neighbors are exactly the facets of $F$ where one of these translations can move outward.

## Local indicators and a common column for every price

In a lift with $p$ inequalities choose any preimages for the listed vertices and any supporting certificates for the marks. Let $`J_z`$ denote the positive slack support and $`I_G`$ the positive multiplier support. The price $h$ minimizes the lift size of a polytope in $`[0,1]^p`$ containing all $`\mathbf1_{J_z}`$ and disjoint from each face $`\sum_{i\in I_G}\xi_i=0`$.

In this lift restrict to the preimage of $F$ by an equation. Keep exactly the $`p_A`$ rows in $L$ having positive slack somewhere there. Replace the other inequalities by equations. Every feasible preimage over $F$ survives, and feasibility in the original lift follows in reverse. Each listed positive support $`J_z`$ for $`z\in Z_A`$ lies in $L$. A supporting certificate of a neighboring facet still represents its slack exactly after deleting terms outside $L$. Equality is attained at the ridge, so there is no excess constant. This argument permits free equations, repeated rows, lineality and unbounded fibers.

Define $`h_A`$ by the same indicator test on $L$, intersecting both supports with $L$ and keeping just $`Z_A`$ and the retained neighbors. Intersect any full indicator polytope with $`\xi_i=0`$ outside $L$ **before** projecting to $L$. These equations keep the listed indicators. On this section the sum over $`I_G\cap L`$ equals the sum over $`I_G`$, which is strictly positive for every retained mark. Thus $`h_A\le h`$. Both indicator minima exist. The required supports intersect at each tested incidence by positive physical slack, so the convex hull of the listed indicators is feasible.

### Independent margin check

Take an optimal local indicator polytope $H$ and its lift. Write $`s_i(u)`$ for the slacks of a lifted point $u$ over the face. Choose a single $`d\gt0`$ no larger than the least positive live slack in the finitely many prescribed preimages over $`Z_A`$, or one if none. Use the equations of the face lift and replace the live constraints by

```math
          s_i(u)\ge d\,\xi_i \quad(i\in L),\qquad \xi\in H .
```

The physical projection $R$ is polyhedral and lies in $F$ because the indicators are nonnegative. Thus it is bounded. It contains $`Z_A`$ by the chosen preimages and indicators, so $`h_R(w)=h_F(w)`$ for every mixture. This system costs at most $`h_A+p_A`$ inequalities.

For a retained neighbor the certificate has positive coefficients on $`I_G\cap L`$. Its slack on $R$ is bounded below by $d$ times the least such coefficient times

```math
              \min_{\xi\in H}\sum_{i\in I_G\cap L}\xi_i\gt0 .
```

Compactness gives strict positivity. Only finitely many ridges and designated words occur. Choose a single $`\tau\gt0`$ with $`\tau(-y_G^\top b)`$ below that slack whenever the reading of a designated word vector $b$ is negative. If there are no such readings, any positive step works. All other ridge constraints are preserved and the affine hull is unchanged. Hence

```math
                      R-\tau b\subseteq F
```

for every designated word and zero. In particular the step works even for extra points introduced by the indicator lift.

The [pinned proof](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/anchor.md#2-what-one-projection-at-the-facet-pays) uses a different cost calculation. I checked the [shift comparison](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/incidence.md#1-which-supports-are-charged) as well. On the retained supports, compactness supplies one positive shift for all indicator intersection counts. Dual multipliers on $H$ and one excess constant give the shifted counts width at most $`h_A+1`$. For a multiplier vector $u$ and slack vector $v$ with indicators $`i,j`$, take $`t\gt0`$ small enough over their finite lists that both differences in

```math
   u^\top v-t^2 i^\top j=(u-ti)^\top v+t i^\top(v-tj)
```

are nonnegative. This adds at most $`2p_A`$ columns of factors and scales the shift by $`t^2`$. The other ridges use the $`p_A`$ original slacks. The resulting slack equations with nonnegative auxiliary variables contain $`Z_A`$ in projection and enforce all ridge inequalities in the affine hull, including a positive margin on retained ones. Thus this version pays at most $`h_A+3p_A+1`$ before the joint factors. The empty retained list needs no shift.

### Restriction to the smaller pair space

Reserve $`3m`$ matching pairs for data and two for the bits. Orient each pair once. Take a fixed set $D$ of $`r-m-2`$ labels in $A$ other than the pin, plus the first endpoints of the two bit pairs. A smaller mask $S$ maps to $D$ together with the first data endpoints indexed by $S$. There are at most two unused pairs. For the word $`(s,t,V)`$ take the pin, first data endpoints precisely on $V$, and first bit endpoints according to $s$ and $`1-t`$ separately. Select the second endpoint on every pair not yet represented. This choice is independent of $S$. For $`k=|S\cap V|`$ the hit count is $`j=k+s+1-t`$, giving

```math
      1-j+\binom j2=t(1-s)+(s-t)k+\binom k2 .
```

For a physical point $y$, let $c$ be its sum on pairs in $D$, $`l_i`$ the sum from the first data endpoint $`b_i`$ to $D$, and use the linear projection

```math
       (\pi y)_{ij}=y_{b_i b_j}
          +\frac{l_i+l_j}{m-1}+\frac{c}{\binom m2}.
```

Summing over pairs of $S$ gives exactly the reading on its mapped mask. Hence the transpose maps every smaller mixture $`w'`$ to a physical mixture $w$ with the same weights, including at ties.

Use $`Q=\pi R/\tau`$ at the smaller size. Fix a preimage $`y_q\in R`$ for every vertex $q$ of $Q$. For each smaller word $x$ with designated physical vector $b$, choose **once** a face-lift point over $`y_q-\tau b`$. Its $`p_A`$ slacks form the column. For each $w$ take any supporting multipliers on the face lift and divide by $`\tau`$. Strong linear programming duality applies since the support is finite and attained. Their pairing with the column is

```math
   \frac{h_F(w)-w^\top(y_q-\tau b)}{\tau}
       ={w'}^\top a_x+h_Q(w')-{w'}^\top q ,
```

where $`a_x`$ on the right uses the smaller size. This is one factorization on the entire continuum, with every losing column included. Projection and scaling cannot increase lift size. Adding $`p_A`$ for the factorization to either projection count proves (i).

## Returning to the global indicator question

For clarity I checked the [capped lift step](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-any-successful-table-to-a-shifted-matrix) directly. At any sufficiently large size $m$ take a minimizing negative polytope $Q$ with cost $a$ and full joint factors of width $b$. Such a minimum exists by integrality and the finite column set, with a point body as a finite-cost option. Write $`c_w`$ for a row factor. Form the projection $P$ onto $y$ of

```math
    u\ge0,\qquad \mathbf1^\top u\le M,\qquad
    w^\top y+c_w^\top u=h_Q(w)\quad\text{for every mixture }w .
```

Choose $M$ to keep all finitely many word and vertex column factors. Only a basis of the augmented equations is needed. The cap bounds $u$, so the spanning pure readings bound $y$. This is a polytope with lift size $`p'\le b+1`$. Each column witnesses $`q-a_x\in P`$ at its vertex $q$, and convexity extends this to every $`q\in Q`$. Zero and the pair units give containment of $Q$ and full dimension of $P$. Nonnegativity forces $`h_P=h_Q`$ on all mixtures, so $`Z\subseteq Q`$ by strict wins. For any mark with witnessing word $x$, every point of $Q$ has physical slack at least $`-y_G^\top a_x\gt0`$. Hence the new body is admissible.

For any chosen preimages of these winners in this lift, take a finite $`M'\gt0`$ dominating their slacks. For the global indicator polytope use the joint projection onto $`\xi`$ of

```math
     y\in Q,\qquad (y,u)\ \text{in the outer lift},\qquad
     0\le\xi\le1,\qquad s_i(y,u)\le M'\xi_i\quad(1\le i\le p').
```

Here $`s_i`$ lists the outer slacks including the cap. This time the inequality on slacks goes in the opposite direction. Every prescribed indicator is included. If all coordinates on a certificate support vanished at some feasible $`\xi`$, the corresponding physical slack would be zero, contradicting the positive margin on $Q$. Thus the global charge satisfies

```math
       h'\le a+4p'\le5B(12m)+4,\qquad p'\le B(12m)+1 .
```

This independent argument needs no bound on the original fibers. Only the finitely many chosen witnesses enter $`M'`$.

**Uniformity.** The local rate implies the global rate by $`h_A\le h`$. For the converse, failure locally means that for some fixed positive $`K,C`$ there are arbitrarily large $r$ with $`p\le K f(r)`$ and $`h_A\le C f(r)`$. For $`r\ge17`$ we have $`5\le m`$, $`r\le5m\le m^2`$ and $`1\le f(m)`$. Hence $`f(r)\le50f(m)`$. Put $`U=50(C+4K)`$. Part (i) yields $`B(12m)\le U f(m)+1`$. The construction above gives

```math
         p'\le(U+2)f(m),\qquad h'\le(5U+9)f(m).
```

The values of $m$ are unbounded even for a sparse sequence. This contradicts the global rate at the fixed budget constant $`U+2`$. No claim about completion of a particular supplied lift or preservation of its budget constant is needed. This proves (ii).

## A failure of projection alone

The order of slicing and projecting matters even for the given family. Impose $`w_D^\top y\le0`$ on every mask and $`y_f\ge-1`$ on every edge. This body is bounded since each edge occurs in a mask. It has interior at the constant vector $`-1/2`$. Its only open winner is zero by spanning and strict positivity of a generic mixture's weights. The pure inequalities have nonnegative word readings and the marked lower facets avoid zero.

Take $`r\ge3`$ and an exterior edge $e$ joining first endpoints from two different matched pairs. Its lower bound is retained. The designated transversal selecting all first endpoints has coefficient $`(r-2)/r\gt0`$ there. Set the edges inside $A$ to zero, $`y_e=-1`$ and all other edges to $`-1/2`$. Only the anchor and the selected lower inequality bind, proving ridge incidence.

Write the selected slack as $`1+y_e=u+v+t`$ with nonnegative summands and $`t\le-w_A^\top y`$. The projection is unchanged. Use the sum of the three summands as the certificate. On $F$, $`t=0`$, and both $u$ and $v$ are live. At zero take $`u=1`$. At the interior constant vector put $`t=1/2`$ and $`u=v=0`$. The segment between the two support indicators avoids every forbidden face. Other lower inequalities have positive slacks at both ends. Projecting this segment directly to $L$ leaves the second endpoint zero on the restricted certificate. The prescribed section eliminates that endpoint. This tests the argument for (i), with no counting-budget premise.

## Verification, comparisons and limits

* [Tied.lean](Tied.lean) proves equality with the mask kernel from the listed direction memberships and checks its codimension. [Matching.lean](Matching.lean) proves the four-mode identity, redistribution over ordered pairs, the all-row rescaling with fixed columns and the floor bounds.
* [Coupling.lean](Coupling.lean) proves the slice identity, positive ridge margin, reverse support exclusion and uniform translation inequality. [Rates.lean](Rates.lean) proves the logarithmic comparison and both uniform implications assuming the stated geometric cost inequalities. All twelve new axiom reports and the twelve in the pinned [Anchor.lean](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/Anchor.lean) and [Incidence.lean](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/Incidence.lean) replays use only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19 at trust zero with warnings as errors. The geometry, lift constructions, duality applications and assembly are hand proofs.
* [controls.py](controls.py) checks 162 combinations of witnesses and certificates in the projection example, including scaled duplicates, an unbounded ray and free lineality. It compares 237,456 projected coordinates for 6,984 matched words, 3,564 readings on a segment and 1,800 mixed slacks with fixed columns, both strict winners and a tie. The segment test checks the accounting identity. The pinned [anchor.py](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/anchor.py) replay passed 13 spans and 527,616 direct entries. Finite tests do not establish uniform rates.

[Hrubeš, §3.4 and Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=21) compares monotone separation for a total Boolean function with shifted nonnegative rank. Its directed distance on $`\mathbf1_{J_z}`$ and $`\mathbf1_{I_G^c}`$ is exactly $`|I_G\cap J_z|`$. Here the listed supports are partial data, the separator lies in the cube, and the required exclusions concern entire coordinate faces. [Hrubeš and Talebanfard, Theorem 2.1](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=3) concerns prescribing the entire Boolean intersection. [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) gives the finite nested-polyhedra comparison with a possible additive unit. The shared columns, change of size and passage to all mixtures were checked here directly. None of these comparisons supplies a rate lower bound for this prescribed facet.

The program semantic search located the parent and the [facet shrink report](https://github.com/amcnamara/research-complexity/blob/3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md). The history index reported stale data. The public semantic, title and citation checks have partial coverage. The local snapshots cover arXiv through 2026-12-29, S2AG CS v2 of 2026-11-10 with citing years from 2020, linked Crossref through 2026-07 and selected updates. I checked both citation directions. S2AG gave the following citing and reference counts.

| Identifiers | Citing | References |
|---|---:|---:|
| `10.1007/s00037-020-00196-6` | 2 | 26 |
| `arxiv:2105.11996`, `10.1007/s00454-022-00419-3` | 4 | 19 |
| `arxiv:1204.0957`, `10.1287/moor.2014.0694` | 17 | 0 |

The linked Crossref records are incomplete. The conference identifier `10.1109/FOCS.2012.10` did not resolve in the local identifier lookup. The title-only retry succeeded after a broader bulk query hit a temporary storage limit. Edition coverage and priority remain open.

The unresolved step for the faces obligation is to prove or defeat the uniform growth condition on **all** admissible cheap lifts. This review gives no verdict on the other refinements, counting claims or broader objectives.

Replay from the checkout root with the shared Lean dependencies available.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-facet
python3 -B "$d/controls.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Tied Matching Coupling Rates; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
p=3ef3e6b9d84ca07d6f35da3989de1c5cdeeb640a:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/
python3 -B - "$p" <<'PY'
import subprocess,sys,types
def source(name):
    return subprocess.check_output(["git","show",sys.argv[1]+name+".py"])
incidence = types.ModuleType('incidence')
sys.modules['incidence'] = incidence
exec(compile(source('incidence'),'incidence.py','exec'),vars(incidence))
exec(compile(source('anchor'),'anchor.py','exec'),{'__name__':'__main__'})
PY
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Anchor Incidence; do
    git show "${p}$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
node graph/github_math.cjs "$d/review.md"
```
