# The family size costs at most a constant rescaling

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · author proof using two published convex lemmas.** Let $`B_{\rm all}(u)`$ be the supremum of [the common retraction factor](retention.md) over the sign spaces $`\mathcal H\subseteq V`$ of dimension at most $`u^3`$ and all finite families $`F\subset V`$. Write $`B_{\rm bank}(u)`$ for the same supremum with $`|F|\le u^3`$. There is an absolute integer $L$ such that

```math
             B_{\rm bank}(u)\le B_{\rm all}(u)\le 3 B_{\rm bank}(Lu).
             \qquad (1)
```

Consequently the two $`O(\sqrt u)`$ assertions are **equivalent**, including the issue of an unbounded ratio along a sequence. In the rightmost term one may even require a generating family of the padded space. The new family can be dependent. [The mixed table example](schedule.md) forces polynomial loss on a cubic generating set even though every independent list inside its space admits logarithmic loss. Equation (1) leaves both square-root assertions open.

## A weighted subspace lemma

For an arbitrary finite list of vectors $`v_i`$ of rank $d$ in a real vector space, with arbitrary nonnegative weights $`w_i`$, there are nonnegative weights $`w'_i`$ on at most $`A d`$ original positions for an absolute constant $A$ such that simultaneously for every linear subspace $U$,

```math
      \tfrac{1}{2} \sum_{v_i\notin U} w_i
      \le \sum_{v_i\notin U} w'_i
      \le \tfrac{3}{2} \sum_{v_i\notin U} w_i .
      \qquad (2)
```

Only constant relative precision is asserted. Real dependencies and unrestricted weight ratios are allowed. Discard zeros and zero weights. An empty list needs no argument. The crucial estimate below concerns a one-sided volume on **every coordinate section**.

### Zero patterns along the weight order

On any ordered set of $m$ positions call a subset a trace if it has the form

```math
          Z=\{i:v_i\in U_i\},\qquad
          U_1\subseteq\cdots\subseteq U_m
```

for a chain of subspaces. The collection contains the full set and is closed under intersection, by intersecting the chains position by position. In particular, for any fixed $U$ and any prefix, the complement of the positions **in that prefix** outside $U$ is a trace. Use $U$ through the prefix and the ambient space thereafter.

Scan a trace in order, recording a position only if its vector adds rank to the preceding vectors of the trace. The recorded positions determine the trace. An unrecorded position in the span of earlier records is forced in by nesting. An unrecorded position outside that span is forced out since it would otherwise have been recorded. There are at most $d$ records. Thus the number $M$ of traces, also after restricting to any shorter ordered list, is at most

```math
       \sum_{k=0}^{\min(d,m)}\binom{m}{k}
         \le (em/d)^d \quad\text{when }m\ge d.
         \qquad (3)
```

For the inequality multiply by $`(d/m)^d`$ and use the binomial theorem.

### A large part on which every test has the right sign

Let $`X_i`$ be independent uniforms on $`[-1,1]`$, with $`X(S)=\sum_{i\in S}X_i`$. For some **fixed** trace $Z$ of size at least $`m/2`$, the following event on the coordinates in $Z$ has probability at least $`\exp(-C\log(2M))`$ for an absolute $C$.

```math
                     X(Z\setminus Y)\ge0\qquad\text{for every trace }Y.
                     \qquad (4)
```

Indeed, on the event that $Z$ maximizes $`X(Z)`$ over all traces, compare with $`Z\cap Y`$. It remains to get a large maximizing trace often enough.

Put $`\ell=\log(2M)`$ with natural logarithms. When $`m\lt72\ell`$ take the full trace and all coordinates nonnegative. Otherwise tilt each uniform measure by density $`1+\theta x`$ relative to the uniform measure, where $`\theta=\sqrt{72\ell/m}\le1`$. The new mean is $`\theta/3`$. For any fixed set $S$ with at least $`m/2`$ entries, the probability under the new measure of $`X(S)\le0`$ is at most

```math
             \exp(-|S|\theta^2/18)\le \exp(-2\ell).
```

For example, the second derivative of the log moment generating function of one coordinate is a variance on $`[-1,1]`$, at most one. Integrate twice from zero and apply the exponential bound with parameter $`-\theta/3`$. By union over complements of traces, with tilted probability at least one half every trace smaller than half has sum strictly below the sum of the full set. This event has original probability at least $`\tfrac{1}{4}\exp(-24\ell)`$ by Cauchy–Schwarz, since the second moment of the product density is $`(1+\theta^2/3)^m\le\exp(24\ell)`$. One large maximizing trace therefore has probability at least this much divided by $M$. Passing to the weaker event (4) leaves only coordinates in $Z$.

### From signs to a volume bound uniform in the weights

Order the current positive weights decreasingly. Work first on any nonempty subset of the positions in this inherited order. For the fixed $Z$ in (4), every $U$ and every prefix the sum of $`X_i`$ over positions of $Z$ in the prefix outside $U$ is nonnegative. Hence the **weighted** sum over positions of $Z$ outside $U$ is nonnegative. This follows by multiplying the prefix sums by consecutive weight differences, using zero after the last weight, and adding.

Remove this fixed $Z$ and repeat on the remainder using the order restricted to that set. Each local event (4) involves only its own removed coordinates. They are independent because each set can be chosen in advance from the deterministic list. The number of positions at least halves at every step. Once at most $d$ positions remain, require them all nonnegative, costing probability at most a factor $`2^d`$. The weighted sums over the pieces add. For an initial list of size $`m\ge d`$, (3) bounds the total negative log probability on **any** coordinate section by

```math
         C_0 d(1+\log(m/d))^2 . \qquad (5)
```

Indeed there are $`O(1+\log(m/d))`$ stages and each costs at most $`O(d(1+\log(m/d)))`$. This bounds the probability cost of satisfying all the inequalities $`\sum_{v_i\notin U} w_i X_i\ge0`$ together, with coordinates off the section fixed to zero. In particular (5) has no dependence on the original largest-to-smallest weight ratio.

### Passing to a smaller support

Use the following two statements from Reis and Rothvoss, [their second preprint version](https://arxiv.org/abs/2606.28147v2).

* [Theorem 22, page 12](https://arxiv.org/pdf/2606.28147v2#page=12) applies to a convex body $`K\subseteq[-1,1]^m`$ containing $`[-\epsilon,\epsilon]^m`$. If all coordinate sections have at least fraction $p$ of their cubes and $`m\epsilon^2\ge\log_2(1/p)`$ with $`0\lt p,\epsilon\le1/2`$, the volume of $`K\cap(-K)`$ is at least $`2^{-5m}`$.
* By [Theorem 7, page 6](https://arxiv.org/pdf/2606.28147v2#page=6), for a symmetric convex body inside the cube with volume at least $`(2^{-5})^m`$, a fixed absolute dilation by $s$ contains a point of the cube with at least $`m/2`$ coordinates of magnitude one.

Take $K$ to be the part of the cube satisfying, simultaneously for every subspace,

```math
           \sum_{v_i\notin U} w_i X_i
               \ge -\epsilon \sum_{v_i\notin U} w_i.
```

There are finitely many distinct constraints and the smaller cube is contained. Take $p$ to be the exponential of the negative bound in (5), increasing $`C_0`$ if needed, and

```math
       \epsilon=C_1\sqrt{d/m}\,(1+\log(m/d)).
```

Choose $`C_1`$ large enough for Theorem 22. Apply the step only when $`m\gt A d`$ with $A$ sufficiently large to ensure $`\epsilon\le1/2`$ and the total error bound below. The volume estimate applies by using the stronger zero-tolerance event on every section. Apply Theorem 7 to $`K\cap(-K)`$ and choose the sign of the resulting point $X$ so at least $`m/4`$ entries are $`-1`$. Replacing the weights by $`w_i(1+X_i)`$ keeps them nonnegative, removes those entries and changes every outside weight by at most relative error $`s\epsilon`$.

Repeat with the surviving positions and their current weights, keeping the original $d$ as an upper bound on rank. There is at most one step with $`m/d`$ in each interval $`[A(4/3)^j,A(4/3)^{j+1})`$ since the size drops to at most three quarters. Thus the sum of the relative errors is at most

```math
       \frac{s C_1}{\sqrt A}
       \sum_{j\ge0}(3/4)^{j/2}\big(1+\log A+(j+1)\log(4/3)\big).
```

Choose $A$ to make this at most $`1/4`$. The lower factors multiply to at least $`1-1/4`$ and the upper factors to at most $`\exp(1/4)\lt3/2`$. This proves (2).

## Applying the lemma to weighted deletion

For any fixed weighted family apply (2) to its functions as vectors. The kernel of evaluation at each word is a subspace. Thus the weighted activity $`\sum_f w_f p(f)`$ changes by a factor between $`1/2`$ and $`3/2`$, by averaging **whole vector** hits. The kernel of every retraction is also a subspace. Its hit weight obeys the same inequalities, so minimizing over all retractions preserves the minimum deletion weight within these factors. The new weighting works simultaneously for all these subspaces before choosing the minimizing map.

Set $`v=Lu`$ with integer $L$ large enough that $`A u^3+v^2\le v^3`$ for every $`u\ge2`$. Extend the surviving functions to ignore the extra input signs and pad the outputs with zeros. Write $J$ for this embedding. The padded space is

```math
            \widehat V=J(V)+\mathcal H_v.
```

The subscript indicates the number of inputs and outputs. The intersection of $`J(V)`$ with $`\mathcal H_v`$ is exactly $`J(\mathcal H_u)`$ by sign independence and zero padding. Consequently $`\dim\widehat V=\dim V+v^2-u^2\le v^3`$. The activity of each padded function is unchanged. Any retraction at size $v$ restricts on $`J(V)`$ to one at size $u$ after taking the upper left $`u\times u`$ coefficient block, which can only lose hits. Conversely any original retraction extends by fixing $`\mathcal H_v`$ and using its embedded values on $`J(V)`$ since these maps agree on the intersection. The two minimum costs coincide.

If generation is desired, use the span of the surviving functions and the padded linear basis, adding the latter at zero weight. Restricting to this smaller space leaves the minimum unchanged by linear extension. There are at most $`Au^3+v^2`$ positions. For every original weighting the original deletion cost is at most twice the new minimum, hence at most $`3 B_{\rm bank}(v)`$ times the original weighted activity. The [finite separation argument](../ql-vector/layers.md) gives one distribution for the original family even though the sparsified subset can depend on the weighting. This proves (1).

**Controls and limits.** The proof never bounds a change of activity caused by an arbitrary label mixing. It takes the list after any such mixing and preserves its own kernel counts. It also handles repeated labels, coincident evaluations, exact cancellations and several output coordinates at once. The sign block and checked grid controls in [the first note](retention.md) embed with the same hit costs under padding. No scheme with fewer grid readings follows by deleting weighted test functions. Equation (1) says an opposing example cannot require a supercubic family at all scales. Whether a genuine obstruction exceeds $`\sqrt u`$ even on dependent cubic lists is the first missing step.

## Verification and literature

[Prefixes.lean](Prefixes.lean) verifies independence of the recorded positions, reconstruction for well-founded orders and the intersection argument for (4). The reports contain only `propext`, `Classical.choice` and `Quot.sound`. The probability, volume, padding and separation arguments are by hand, relying on the two cited convex lemmas. [prefixes.py](prefixes.py) checks a rank-three list including proportional rows, with 54 traces in every one of 5,040 orders. Across 2,186 nonempty sections with sign assignments it checks all 2,997 maximizing sets, including ties, against every induced flat with weights ranging from one to $`10^{30}`$. These discrete checks test the deterministic implications, independently of the continuous volume argument. [A separate sampling proof](sampling.md) gives a weaker comparison without the two convex lemmas.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
python3 -B "$D/prefixes.py"
node graph/github_math.cjs "$D/prefixes.md" "$D/sampling.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Prefixes.lean")
```

**Priority is open.** The nearest general comparison found is [Brakensiek, Guruswami and Putterman v1, Theorem 1.2](https://arxiv.org/pdf/2605.01508v1#page=2) and the [ICALP version](https://doi.org/10.4230/LIPIcs.ICALP.2026.44). Their weighted set-system result has logarithmic overhead in the chain length at constant accuracy. In the present outside-subspace set system the union operation intersects the corresponding subspaces. Each strict increase in the union lowers the rank of the vectors remaining, so its chain length is at most $d$ up to endpoint convention. [Lovett, Meka and Wang v2, Theorem 1.11](https://arxiv.org/pdf/2605.08676v2#page=4) bound size in terms of non-redundancy with additional dependence on the number of coordinates. Here a diagonal restriction forces independent vectors, and our constant-accuracy bound is independent of the original list length.

The volume strategy is adapted from [Basu, Kothari, Meka and Tudose v2, Sections 3 and 4](https://arxiv.org/pdf/2607.08261v2#page=5). Their [Remark 1.6](https://arxiv.org/pdf/2607.08261v2#page=3) gives linear size for binary linear codes via finite abelian groups. Here the real subspace test uses a different one-sided volume estimate based on increasing subspaces and successive maximizing traces. For the convex lemmas use the numbering in Reis and Rothvoss v2 above. The symmetrization statement quoted as Theorem 16 in the comparison paper appears as Theorem 22 there.

On 31 December 2026 searches covered the historical and program indexes, weighted support, chain length, code sparsification, rank and volume methods. The local semantic index warned of staleness. Offline coverage included arXiv 316 through 29 December, S2AG CS v2 from 10 November and Crossref links from July. Citation and reference lookups used preprint IDs and the ICALP DOI or arXiv DOIs for the other three preprints. Coverage is incomplete. In particular the Reis and Rothvoss preprint and DOI resolved to different numbers of records, and no separate proceedings versions of Reis and Rothvoss, Basu and coauthors or Lovett and coauthors were verified. The evidence here concerns a fixed-factor real subspace lemma and the two retraction quantifiers only.
