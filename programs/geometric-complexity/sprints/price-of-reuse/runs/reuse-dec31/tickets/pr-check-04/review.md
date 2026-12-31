# From a fixed list of directions to physical payments

**Independent CHECK of `pr-cut`, [recourse](../../../../../../OBLIGATIONS.md).** I checked the assigned adaptive assertions at `92a8267235a01ff0534638d90531eafc3a34b97e`. The local comparison covers [the statement and rate](../pr-cut/result.md), [the unit graph and (27)](../pr-cut/adaptive-cut.md), [the cost and (34)–(36)](../pr-cut/paired.md), [advance lists, §1](../pr-cut/groups.md) and [the interval argument, §§1–2](../pr-cut/cut.md). No verdict on the other constructions in the pin.

| Question | Verdict | Scope |
|---|---|---|
| Cost and simultaneous choices | **Confirmed** | The supplied lifts cost $`a+2b`$. For any allowed redesign and advance lists, paths of probability at least $`1-2^{-\Omega(d)}`$ admit common starting data per stage and one switch per source. Every unit row qualifies and the distance bound holds against every allowed span. |
| Minimum and cap | **Confirmed** | Each minimum is finite and attained. For each permitted $s$ the claimed $`2^{32}\widehat C_s`$ threshold suffices. The independent argument below also works with $`2^{17}\widehat C_s`$. |
| Physical payments | **Confirmed** | At least $`IL_s/2`$ distinct pairs obey the two degree caps. One reselection and split pays strictly more than $`2^{d/256}`$ per selected pair. In fact the construction below can pay the entire unit graph before selecting the capped subset. |

The estimate leaves open a uniform bound on the reconstruction cost after charging for the presentation. Section 6 gives the resulting rate.

**Exposure and first test.** I previously reviewed the historical register consequences, two diagonal claims and the adaptive stage separation and deletion claims. I knew the sprint and program records, some references and commit titles, the component identities, interval and common-data arguments and the capacity cut formula. I recorded this before seeing the new proof. I tested near-dependent lists, free corrections that might escape to infinity, a small set of saturated recipients, nested intervals and the endpoint cases of the quota. Before opening the pin I recorded a net count, a simultaneous cut across all poorly represented rows, and a length argument using averages of normalized summands and a maximal edge selection. The net count agrees with the parent. I give a second count using coordinate restrictions. The averaging proof is independent of the parent's projection and flow argument.

## 1. Physical accounting

Use the binary singles and distinct unordered pair products hull $`C_n`$. For nonempty $Q$, real lifts of $Q$ and $`R=Q+C_n`$ of sizes $a,b$ with $`a+b\le n^3`$, and $`\lambda=n^9`$, convexity gives

```math
 Q_*=Q+\lambda R=(1+\lambda)Q+\lambda C_n,\qquad
 R_*=(1+\lambda)R=Q_*+C_n.
```

The product projects by adding outputs on the negative side and uses $`a+b`$ inequalities. Rescaling the positive output uses $b$. Now take **any** presentations of these bodies of total size $`a_*+b_*\le2n^3`$. Count physical inequalities once per lift, allow all real prices, affine outputs, arbitrary sharing, free equations and unbounded fibers. For a minimization price $w$ the gap on a sum is the sum of the gaps on any decomposition. The optimal dual expresses the gap at every feasible preimage as the sum of multiplier times slack products. Equality residuals vanish. Bounded projected polytopes suffice for finite attained optima.

Use the question's dimensions for sufficiently large $n$,

```math
 d=2\lfloor n/6\rfloor,\quad m=\lfloor n/3\rfloor,\quad
 r=\lceil\log_2(d+1)\rceil,\quad t=\lfloor n/(3r)\rfloor,\quad
 I=tm,\quad k=\lfloor d/(256\log_2 n)\rfloor .
```

At stage $h$ put $`z=\sum_{i\in A}x_i-u_h`$ for the current mask $A$. On words the payload reading is $`(z-y_j)(z-y_j+1)/2`$ and the closing reading is $`z^2`$, with bit squares reduced. These are nonnegative and vanish on matched registers. The new reading has coefficient one in the cumulative price. Earlier prices have the prescribed positive scales implementing successive minima.

At each leaf $V$ use the fixed preimages over $`(1+\lambda)q_V^0+\lambda c_V(X,y)`$ with matched counts throughout, zero spares, data size at most two at zero payload and at most one at each unit payload. There are

```math
 N=1+d+\binom d2 + m(d+1)
```

labels. Each component wins all prefixes by gap additivity and nesting. In particular any decomposition of a prefix winner uses winning summands. This justifies using the old optimizer even when successive minimization is specified on the enlarged bodies. The average of the preimages wins and has the componentwise average slack. Keep one such column per leaf across all prices and all positive preimages over its translates fixed too. All cross entries remain available.

For a disjoint probe with earlier counts matched, current register one, later registers zero and payload $`e_j`$, the present $`z=-1`$ gives gap one at step $j$ and zero at previous prices. A fixed retained physical payer exists with payment at least $`1/(2b_*)`$. Its positive multiplier forces zero slack on every later probe below that node, since those probes win the earlier price. This gives a unique paying step per mask and position at a prefix, even across continuations, and $I$ distinct payers on a path.

If the retained end data hit the earlier mask once, the current $z$ there is zero. The end probe has zero target gap at the start price. Its positive column is fixed and the earlier multiplier on this source is at least the end multiplier. For such a switch $e$ to $V$ the actual end payment and negative entries satisfy

```math
 \frac{1}{2b_*}\le p_e\le1,\qquad
 p_e\le\sum_\ell Y_{\ell e},\qquad Y_{\ell e}=\beta_{e\ell}\bar z^V_\ell ,
```

where $`\beta`$ is the negative multiplier at the start and $`\bar z^V`$ is the fixed vector of average slacks. Later allocation will use individual capacities.

## 2. A simultaneous graph for all the costs

**Exceptions at one end.** Fix a stage and all other masks, including the entire suffix. Every end mask $v$ then determines one leaf $V$. Each of its step lists is common to all possible predecessors there. Write $M$ for the maximum length, $`M=O(n^3)`$ uniformly. Call $A$ exceptional at $v$ if for some current step and some span of at most $k$ listed vectors,

```math
 \mathbf1_A-\mathbf1_v=y+e+r',\quad y\text{ in the span},\qquad
 \|e\|_\infty\le1/4,\qquad \|r'\|_2\lt \sqrt d/256 .
```

At most $`d/1024`$ coordinates of $`r'`$ exceed $`1/8`$ in magnitude. Specify the bad coordinates and their bits of $A$. On the remaining coordinates the approximation by the restricted span has maximum error at most $`3/8`$. Its approximants have maximum norm at most $`11/8`$ and different remaining bit strings give approximants separated by at least $`1/4`$. Open balls of radius $`1/8`$ in that subspace are disjoint and fit inside radius $`12/8`$. Volume comparison in dimension at most $k$ allows $`12^k`$ choices, including the trivial zero-dimensional case.

Counting the list subsets by padded sequences, the number of exceptional starts per end is bounded by

```math
 m(M+1)^k\,12^k\sum_{i\le d/1024}\binom di 2^i
 \ \le\ 2^{(25/1024+o(1))d}\ \lt\ H,\qquad H=2^{d/32}.             \qquad (1)
```

Indeed $`\sum_{i\le d/1024}\binom di\le 2^{10d/1024}(1+2^{-10})^d\le2^{12d/1024}`$. The list cost contributes $`3/256`$ to the exponent and the exceptional coordinates at most $`13/1024`$. This uses neither a lower bound on angles nor normalization of the listed vectors.

As a separate check of (27), the span component has Euclidean norm at most $`2\sqrt d`$. A net of radius $`\sqrt d/256`$ in that ball has size at most $`1025^k`$ by half-radius packing. Rounding a net point plus the end indicator at one half costs at least $`1/4`$ in residual magnitude per wrong bit after the cube allowance. The remaining Euclidean error is at most $`\sqrt d/128`$, again allowing at most $`d/1024`$ wrong bits. Both arguments require the list fixed before sampling. The chosen end itself can depend on the path.

**Unit entries with long lists.** At one fixed step and fixed other masks, consider all disjoint cells $`(A,J)`$ of mask and probe data. For each physical positive payer use its given order. Keep just the switches between such cells with this payer, at this step, using the fixed suffix. Set

```math
 T=2^{d/128},\qquad R_0=\lceil 2b_*T\rceil .
```

For each negative row consider the intervals with raw entry at least one on this row. If its maximum number of disjoint intervals is below $`R_0`$, cut all these intervals using fewer than $`R_0`$ gaps in that order. Indeed take an interval of smallest right endpoint, mark the last gap before that endpoint and discard all intervals crossing the gap. Repeat. Each next interval starts at or beyond that endpoint, so the witnesses for the cuts are disjoint. The use of gaps handles half-open intervals.

Within each payer's order take the union of the cuts for these short lists. Color a cell by its payer and the block of its mask between cuts. This uses at most $`b_*(1+a_* R_0)`$ colors. For a forward single hit of the same color, **every** unit entry of the switch has a disjoint list of at least $`R_0`$ unit entries for its own physical row. A short list would have separated the two masks. Each interval on a long list contributes its full demand to the clipped sum since $`p_e\le1`$. The maximum in the question is over a superset of these lists, hence is at least $`R_0/(2b_*)\ge T`$.

**Finding a forward hit.** A failed cell has no forward single hit to a same-color cell with the start nonexceptional at that end. Fix a color. Write $F$ for its failed cells, $`F_v`$ for the data sets of these cells at mask $v$, and $`n_J`$ for the number of masks at data $J$ in $F$. The common-data count I used in the previous adaptive review gives

```math
 |F|^2\le 2^d\sum_J n_J^2
     = 2^d\sum_{A,v}|F_A\cap F_v|
     \le 2(H+1)2^{3d}.                                              \qquad (2)
```

Here is the full argument. Cauchy gives the first inequality. Charge pairs toward the later mask and include equality, with a factor two for symmetry. At $v$, any earlier nonexceptional $A$ with a failed cell misses single hits on **all** data in $`F_v`$. The same holds at equality by disjointness. Thus the rectangle of those masks against $`F_v`$ contains at most $`2^d`$ disjoint pairs, bounding the sum of their overlaps. The exceptions add at most $`H2^d`$ overlaps per end.

The rectangle estimate is the valid-set bound in [Kaibel and Weltge, v6, 25 February 2016, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Split the counted pairs by last bits $`00,10,01`$ and drop those bits. The first two projected sets together and the first and third together still avoid single hits on crosses. The second and third projections are disjoint, since an overlap would give a single hit on the last bit. Thus the two union sizes sum to at least the original count. Induct from one pair on zero bits.

The total failure count at this step is at most $`2^{(3/2+1/64+1/128+o(1))d}`$, strictly below $`3^d`$ by an exponential factor. Sample one uniform subset of the complement at each stage, shared by all steps. Conditional on the other masks the cell is uniform among the $`3^d`$ disjoint cells because each bit is in the mask, in the data, or in neither with equal probabilities. Union over $I$ steps along the random path. The error is $`2^{-\Omega(d)}`$ without a union over all possible prefixes or suffixes. A path admitting no choice fails for every data draw. Therefore the same probability bound holds over paths for existence of the common choices.

Select one successful switch per source $`p=(h,j)`$ and fix $`x_p=\mathbf1_{A_h}-\mathbf1_{v_p}`$ and $`E_p=\{\ell:Y_{\ell e_p}\ge1\}`$. Each end differs only at the current mask. A unit entry requires a positive negative-side multiplier. Every later stage's end still wins this earlier start price, so the corresponding row has zero slack there. The sets $`E_p`$ are disjoint across stages. The entire graph and all witnesses are now fixed, before $s$, the representation or the cap is chosen.

## 3. Feasibility and attainment

Let $`D_{p\ell}`$ be the unnormalized signed slack sum on the four component labels in the question, in order $`+,-,-,+`$. The absolute value of each coordinate is at most the sum of those four nonnegative slacks, hence at most $`N\bar z_\ell^{V_p}`$. On a singleton the register mismatch at the start is the corresponding coordinate of $`x_p`$. Switching the payload from zero to $`e_j`$ subtracts this mismatch from the newest reading and leaves every earlier reading unchanged. Empty data give zero mismatch. The old point and the optimal value cancel in the four dual identities. Thus

```math
 \sum_\ell \beta_{p\ell}D_{p\ell}=-\lambda x_p,\qquad
 \left\|x_p-\sum_{\ell\in E_p}(-\beta_{p\ell}/\lambda)D_{p\ell}\right\|_\infty
 \le a_*N/\lambda\lt1/4.                                           \qquad (3)
```

In fact $`a_*\le2n^3`$ and $`N=O(n^2)`$. This estimate works at zero average slack and drops small terms only from the reconstruction. Choosing zero free space and one listed vector per incidence proves feasibility at every allowed $s$. In particular $`|E_p|\gt k`$, since otherwise (3) contradicts separation.

Write $`w_{p\ell}=\|b_{p\ell}\|_2`$ on edges and zero elsewhere. The total cost before dividing by $`Id`$ is $`W=\sum_\ell(\sum_p w_{p\ell})^2`$. Each finite sublevel bounds every charged vector in norm by the square root of the sublevel value. Feasibility bounds the uncharged term as well,

```math
 \|b_{p0}\|_2\le\|x_p\|_2+\sqrt d/4+\sum_\ell w_{p\ell}.
```

For each choice of generator subsets only closed subspaces and closed error constraints occur. There are finitely many choices, even allowing separate extra generators on each incidence. Thus the nonempty feasible sublevel from (3) is compact in the vector variables. Continuity gives an attained finite minimum $`\widehat C_s`$. Coefficients in dependent lists need no bounds.

## 4. Independent proof of the cap

Set $`L=L_s=\lfloor k/(4s)\rfloor\ge1`$ and fix a feasible reconstruction. For any source, remove any set $J$ of fewer than $L$ of its neighbors. The remaining vectors must satisfy

```math
 \left(\sum_{\ell\in E_p\setminus J}w_{p\ell}\right)^2
       \ge Ld/2^{16}.                                              \qquad (4)
```

The factor $L$ is essential. Applying separation just to the uncharged term and the removed edges would miss it.

**Averaging.** For vectors $`v_i`$ with sum $z$ and $`M_0=\sum_i\|v_i\|_2`$, a span of at most $L$ of the vectors contains a point within squared distance $`M_0^2/L`$ of $z$. This is the Euclidean form of Maurey's empirical method. Compare [Barman, v3, 12 April 2015, Theorem 2](https://arxiv.org/pdf/1406.2296v3#page=8) for a general approximate convex-hull bound. Here is the precise estimate used.

If all vectors vanish take zero. Otherwise give each nonzero $`v_i`$ weight $`\|v_i\|_2/M_0`$. The weighted mean of $`u_i=M_0 v_i/\|v_i\|_2`$ is $z$. With current error $e$ after summing representatives, some $`u_i`$ has inner product against $`e+z`$ at least that of $z$. Therefore

```math
 \|e+z-u_i\|_2^2\le \|e\|_2^2-\|z\|_2^2+M_0^2 .
```

Begin at zero and repeat $L$ times. The final error relative to $`Lz`$ has square at most $`LM_0^2`$. Divide the sum of representatives by $L$. Repetitions do not increase the generator count.

Apply this to the remaining incidence vectors. Include the uncharged correction and the actual removed vectors unchanged. The approximant then lies in a span of at most

```math
 \lfloor k/4\rfloor+s(|J|+L)\le \lfloor k/4\rfloor+2sL\le k
```

listed directions, since the common space is counted once. Add back the original cube error. Separation forces squared error at least $`d/2^{16}`$, proving (4). This applies to every choice of the spaces made after the graph was fixed.

**Counting edges.** Use a minimizer, so $`W=Id\,\widehat C_s`$. Take an inclusion-maximal set of distinct edges with degrees at most $L$ on sources and $B$ on recipients. Suppose it has fewer than $`IL/2`$ edges. The set $P$ of deficient sources has size greater than $`I/2`$. The set $`H'`$ of saturated recipients satisfies $`B|H'|\lt IL/2`$. For each deficient source remove its selected neighbors. Every remaining neighbor belongs to $`H'`$, since otherwise its edge could be added. Sum the lower bound on lengths in (4) and apply Cauchy on $`H'`$,

```math
 \frac{I^2 Ld}{2^{18}}
 \lt \frac{|P|^2 Ld}{2^{16}}
 \le \left(\sum_{\ell\in H'}\sum_{p\in P} w_{p\ell}\right)^2
 \le |H'|W .
```

In particular $W$ and $`|H'|`$ are positive. Substitution gives $`\widehat C_s\gt B/2^{17}`$. This contradicts the hypothesized cap, even with $`2^{17}`$ in place of $`2^{32}`$. The bound applies separately for every integer $B$ in range and every permitted $s$ on the same graph. A different edge subset can be used for each.

**Check of the pinned estimates.** The parent's proof of (36) projects onto a span plus the cube. This sum is closed by compactness of the cube. If $r$ is the residual, projection gives $`r\cdot(x-e)\ge\|r\|_2^2`$ for every cube error $e$, and $r$ annihilates the span. Beginning with at most $`k/2`$ generators, each correlation exceeding the stated threshold gains more than $`2sd/k`$ in squared distance and consumes at most $s$ new generators. Starting distance squared is at most $d$. Thus fewer than $`k/(2s)`$ additions suffice, even when local generators differ from incidence to incidence. The remaining length at each of the parent's surviving sources is at least $`\sqrt{dk/(2^{33}s)}`$, giving (36) by Cauchy. A cut below $`IL/2`$ would have more than half the sources surviving and fewer than $`Ik/(8sB)`$ recipient vertices on its source side. Substitution gives the pinned contradiction $`\widehat C_s\gt B/2^{32}`$. The independent argument above needs only maximality.

## 5. A single physical split

For a source take any $q$ desired unit rows, even all of $`E_p`$. For each take $`R_0`$ disjoint unit intervals from §2 in their actual order. Divide into $q$ consecutive groups of $`\lfloor R_0/q\rfloor`$ intervals each, ignoring any leftover. Their hulls within a list are disjoint. Choose the hull with earliest right endpoint, remove its list and discard hulls intersecting it. Every intersecting hull contains the last gap of the selected hull. Thus at most one is lost in each remaining list. Induction supplies one disjoint hull per row. This is the interval case of [Aharoni, Briggs, Kim and Kim, v1, 28 September 2019, Theorem 3.20](https://arxiv.org/pdf/1909.13143v1#page=12), since the intersection graph is chordal by the earliest-endpoint property.

Use the actual switches in the chosen groups. Assign **the whole end demand** of each to that group's recipient. Its own raw entry is at least one and the demand is at most one. There is no remaining demand. Every desired pair gets at least

```math
 \frac{\lfloor R_0/q\rfloor}{2b_*}
   \ \ge\ \frac{2^{d/128}}q-\frac1{2b_*}
   \ \gt\ 2^{d/256}
```

eventually, since $`q\le a_*\le2n^3`$. This is also why the groups are nonempty. Sources are distinct and interval disjointness is required within each source order. The families and splits coexist. With $`q=|E_p|`$ the same split suffices for all the selected subsets. The degree caps apply to the **counted subset**. If desired, keep just the groups assigned to its rows. A vector direction that is a nonedge receives no credit. Neither assigned signs nor vector lengths specify payments.

The parent's alternative selection from clipped sums also works. Stop each of $q$ consecutive groups at weight $`T/q-1`$. Since each summand is at most one, each group uses at most $`T/q`$. The same hull argument applies. Pay the chosen clipped share first and complete any residual demand by the remaining capacities, using §1. The unit-list proof avoids that completion step. Both proofs permit reselection away from the original path starts. Neither asserts a guarantee for arbitrary splits.

## 6. Rate after charging the presentation

Distinct positive sources give $`b_*\ge I`$. Each counted recipient occurs at most $B$ times. If $`a_*+b_*\le K(a+b)`$ within the stated budget, then

```math
 a+b\ \ge\ \frac{I}{K}\left(1+\frac{L_s}{2B}\right).
```

Take $`B=\max(1,\lceil 2^{32}\widehat C_s\rceil)`$. Uniformly in the allowed range $`L_s\ge k/(8s)`$, including the endpoint where the quota is one. Since $`I=\Theta(n^2/\log n)`$ and $`k=\Theta(n/\log n)`$,

```math
 a+b=\Omega\!\left(\frac{n^3}{K s(1+\widehat C_s)\log^2 n}\right).
```

For the supplied product and scaling one can take $`K=2`$. A redesign pays its actual factor. To beat the [sprint benchmark](../../../../SPRINT.md#the-decision) by this test one still needs compatible choices with $`K s(1+\widehat C_s)=o(n/\log^3 n)`$ on every potential benchmark sequence, including subsequences. Finite attainment supplies no such upper estimate. There is no exhibited cheap initial pair or stronger unrestricted lower bound here.

## 7. What was checked

* [Mixed.lean](Mixed.lean) proves the signed four-term equation and unit-threshold error from the component inequalities and four gap values. [Averaging.lean](Averaging.lean) proves the Euclidean length estimate. [Caps.lean](Caps.lean) proves the finite edge selection with constant $`2^{17}`$ from the surviving lengths.
* [Certificate.lean](Certificate.lean) links the last two proofs. `DirectionCheck.certificate` takes per-source lists, admissible generator subsets, the actual reconstruction equality, distance for the actual remainder and a squared-load budget. It produces distinct edges with the prescribed quotas and cardinality. Using separation for all cube errors gives the required distance for that remainder.
* [Intervals.lean](Intervals.lean) verifies cutting short lists and simultaneous disjoint hulls, including touching intervals. The 15 printed review declarations pass Lean 4.19.0 at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The lift and sign evaluations on words, exception count, probability and choice of graph, compactness, passage to actual group payments and rate are hand proofs.
* [control.py](control.py) uses exact arithmetic at $`n=18`$ with two registers, six payloads, six data bits, $`N=64`$ and the prescribed $`\lambda`$. The path mask is the first bit at both stages. Each sibling order is tied in consecutive pairs $`(2c+1,2c)`$ for $`0\le c\lt32`$ using integer bit masks. Start probes have empty data, end probes the first bit. The old body is the sum of two matched-word segments scaled by $`10^{40}`$. Each has the first data bit active and zero payload, with registers matched to the history having only the corresponding mask replaced by the empty mask.
* In this control use interval lifts for the old part and simplex lifts for target copies. The negative simplex splits each word's mass between two coordinates, assigning proportion $`10^{-90}`$ to the second in each fixed component preimage. The positive simplex uses the average and probe weights in the replay. Add a nonnegative scalar at each of the 12 prefix and step choices, bounded above by all 64 sibling gaps there. Zero is always feasible. At a listed price, multipliers one on the lower and corresponding upper bound express the gap. Use the product dual elsewhere. Fix each scalar to its minimum upper bound at the output across prices. This gives physical costs $`4+2\cdot 2^{18}`$ and $`4+2^{18}+12\cdot65`$. These **exceed the cap** and $`k=0`$ at this size. This tests the identities and simultaneous payments, separate from the asymptotic probability and cap proofs.
* The replay checks 384 switches, 2,304 mixed coordinates, 144 crosses per side and 308 whole demands paying each of 154 unit pairs twice. Tiny nonzero products stay in the table. Separate checks cover 1,089 ordered samples in 15 signed second moments with repetitions and near cancellation, a zero case, 8,128 floor and generator budgets, and numerical bounds on the exceptional count. I also replayed eight pinned declarations in `AdaptiveCut.lean` and `Paired.lean` and the 21,952 scalar restrictions in `adaptive_cut.cuts`. No other parent findings are certified by these replays.
* For attribution I used the public semantic index and inspected references and citations under the three linked preprints and their publication identifiers for [Kaibel and Weltge](https://doi.org/10.1007/s00454-014-9655-9), [Barman](https://doi.org/10.1145/2746539.2746566) and [Aharoni et al.](https://doi.org/10.1002/jgt.22989). Coverage includes the 10 November 2026 CS snapshot, July Crossref links and arXiv changes through 29 December. The reference slices were sparse, including empty S2AG results. The theorem numbers refer to the preprint versions checked. Priority remains open.

### Replay from the repository root

Use the matching Mathlib build. The two imported modules compile into a temporary directory.

```sh
set -eo pipefail
ticket=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-check-04
python3 -B "$ticket/control.py"
python3 -B - "$ticket" <<'PY'
import os, subprocess, sys, tempfile
from pathlib import Path
ticket = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as build:
    libs = sorted((Path.cwd().parent / 'math/.lake/packages').glob('*/.lake/build/lib/lean'))
    os.environ['LEAN_PATH'] = os.pathsep.join([build, *map(str, libs)])
    lean = [str(Path.home()/'.elan/bin/lean'), '-j2', '--trust=0', '-DwarningAsError=true',
            '--root=' + str(ticket)]
    for mod in ('Averaging', 'Caps', 'Certificate', 'Intervals', 'Mixed'):
        files = ['-o', str(Path(build)/(mod+'.olean'))] if mod in ('Averaging', 'Caps') else []
        subprocess.run([*lean, *files, str(ticket/(mod+'.lean'))], cwd='lean', check=True)
PY
rev=92a8267235a01ff0534638d90531eafc3a34b97e
parent=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B - "$rev" "$parent" <<'PY'
import subprocess, sys, tempfile
from pathlib import Path
rev, parent = sys.argv[1:]
with tempfile.TemporaryDirectory() as tmp:
    source = subprocess.check_output(['git', 'show', f'{rev}:{parent}/adaptive_cut.py'])
    (Path(tmp)/'adaptive_cut.py').write_bytes(source)
    subprocess.run([sys.executable, '-B', '-c', 'import adaptive_cut as a; print(a.cuts())'],
                   cwd=tmp, check=True)
PY
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for mod in AdaptiveCut Paired; do
    git show "$rev:$parent/$mod.lean" |
      "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
node graph/github_math.cjs "$ticket/review.md"
```
