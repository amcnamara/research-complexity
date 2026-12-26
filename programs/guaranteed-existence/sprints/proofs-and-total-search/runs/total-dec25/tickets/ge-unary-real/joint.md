# All three blocks at once, with no restriction on real support

**Candidate.** For the unmodified two-bit lift of $`A\land B\land P`$ in [the width-eight construction](../ge-synth-simultaneous/product.md) at `0678f4e969e162e882d25e0ae2932376702c2740`, every real pointwise identity satisfies

```math
\boxed{\displaystyle L=\sum_W|c_W|\ \ge\ 2^n.}
\qquad (8)
```

Here $`n\ge32`$. Each $W$ fixes a violated input clause and may specify any additional literals on any of the three blocks, at arbitrary degree. The single vector of coefficients must work everywhere, with no extensions. The proof uses one signed functional fixed independently of the list. In particular no small-support alternative is needed in (8).

The [count argument](count.md) proves this for $A$ alone. A real proof on the conjunction need not use any terms from $A$. To include the other blocks we need two estimates on **each** signed test. Any lifted subcube has absolute value at most one, and any refinement of that block's violation has absolute value at most $`2^{-n}`$. All tests have total mass one. Their product then has the same two properties, since any cube is a product of cubes on disjoint inputs. Evaluating the identity proves (8).

In the following, $k$ counts entire parity pairs read on the indicated block and $p$ counts individual bits on partially read pairs. For a fixed lifted cube the raw conjunction $W$ on the $k$ decoded bits has its value multiplied by $`2^{-k-p}`$ under uniform parity completion, by (3) of [the count argument](count.md). We allow arbitrary positive and negative literals in $W$.

## The optional link

Use $n+1$ constant-one left ports and $n$ right ports of activity $`z_v`$, with the cuts and descent mismatch rules in [the formula](../ge-synth-simultaneous/product.md#one-formula). Give an edge monomial of $s$ distinct edges moment $`1/(n)_{\underline s}`$ if it is a matching and zero otherwise. Include the whole range through $n$. This is a normalized signed law by inversion, supported on partial matchings. Use the edge sum incident to $v$ as $`z_v`$, and the sum in slots strictly after a cut bit as its value. On the left the initial bit is always one. Thus ascents vanish, and only an unmatched left port can cause a mismatch, at its first slot.

**Generic tests.** Take a uniform injection of the right ports into the left. On the $n$ chosen edges place a symmetric signed law of retention bits with moments

```math
\eta_s=\frac{n+1}{n+1-s}=(n+1)\int_0^1 t^{n-s}\,dt .
```

The probability of including $s$ specified compatible edges before retention is $`1/(n+1)_{\underline s}`$. Multiplication by $`\eta_s`$ gives exactly the prescribed inclusion moments. With the injection fixed, any raw bit is a constant or a single retention bit. A consistent restriction to $h$ positive and $d$ negative retention bits has value

```math
(-1)^d(n+1)\int_0^1 t^{n-h-d}(1-t)^d\,dt
=\frac{(-1)^d(n+1)}{(n+1-h)\binom{n-h}{d}} .
\qquad (9)
```

Indeed expand the negatives by inclusion-exclusion and integrate the resulting polynomial. Its magnitude is at most $`h+1\le2^h\le2^k`$. Averaging and charging the parity bits gives the first estimate. The construction allows negative weight on slack. For example $`\mu_B(1-z_v)=-1/n`$.

**Violation tests.** For a left port $u$ let $`R_u=1-\sum_v e_{uv}`$. The two facing descents differ by $`R_u`$ when the opposite port is first for $u$, and are equal otherwise. The next identity holds for every function $f$ on partial matchings. Let $E$ be a uniform perfect matching of the right ports with all left ports other than $u$. Use $S$ to denote the assignment retaining precisely the edges of a subset of $E$. Then

```math
\mu_B(R_u f)=
\mathbb E_E\sum_{S\subseteq E}(-1)^{n-|S|}f(S).
\qquad (10)
```

To prove this, test an edge monomial. A conflict or a requirement incident to $u$ kills both sides. For $`s\lt n`$ compatible required edges avoiding $u$, the left side vanishes since the $n-s$ unused right ports each give relative extension weight $1/(n-s)$. The right side vanishes by cancellation on a free edge. At $s=n$ both sides equal $1/n!$. Edge monomials span the functions, proving (10).

A raw mismatch refinement has its value unchanged upon multiplication by $`R_u`$ on this support. For fixed $E$, each tested raw coordinate is constant or reads one edge of $E$. Its entire conjunction restricts to zero or a single cube in $S$. The inner sum vanishes unless this cube fixes all $n$ edges. If it fixes them all, its absolute value is one. This proves the second estimate, since survival requires $`k\ge n`$.

In fact $`k\ge n+2`$ is necessary for $`n\ge2`$. The first left step reads an internal bit of the missing row, constant on $E$. The two bits of the corresponding right step together read at most one edge. If that step is last, its only nonconstant input position in the formula is the penultimate cut bit, which tests just the absent edge and is constant on $E$. This wastes a second observation in either case. For the natural common ordering, choose the first left and first right ports. Require the first internal left bit zero, the first internal right bit one and all $`z_v=1`$. This is a mismatch and (10) keeps only $S=E$. Thus the price $`2^{-n-2}`$ is attained with no partial pairs. The weaker bound suffices for (8).

## A path criterion for arbitrary DAGs

Consider a finite acyclic directed graph with one sink and an input bit at each vertex. Require each source true, all immediate predecessors true to imply the vertex true, and the sink false. Direct paths from sources toward the sink. Given a set of marks $M$ delete those vertices and let $Q(M)$ be the set of sources still connected to the sink. Define a signed test by prescribing **all** positive monomial moments

```math
\mu_P\left(\prod_{v\in M} x_v\right)=[Q(M)\ne\varnothing].
\qquad (11)
```

This is the open-path test of [the width-eight review](../ge-check-ten/review.md#a-separate-pyramid-test) at `89ab9a7ee8178a91e761f0398da423635e6df894`, used here beyond the reviewed budget. Marks index monomials. They are not an alleged probability distribution of set bits. The empty set gives value one. A raw cube on $k$ coordinates has value of magnitude at most $`2^k`$ by expanding negatives. Sink violations vanish at every width. Internal rule violations also vanish at every width, since when all predecessors are marked, marking their successor cannot change the existence of a path.

For each source $i$ put

```math
d_i=1+\min\{|M|:Q(M)=\{i\}\}.
\qquad (12)
```

The minimum exists by marking every other source. This is exactly the first possible width of a nonzero source violation moment with positive extra literals. **Claim.** After the two-bit lift the peak absolute value of this functional on all refinements of the violation $`1-x_i`$ is exactly $`2^{-d_i}`$. The claim concerns this specific functional.

Write the raw test with positive set $T$, negative set $U$ in addition to the negative requirement at $i$, all disjoint. Thus $`k=1+|T|+|U|`$. Inserting $i$ as a mark removes just the paths originating there. By (11) the raw value is

```math
\sum_{H\subseteq U}(-1)^{|H|}\,[Q(T\cup H)=\{i\}].
\qquad (13)
```

If the indicator is always zero we are done. Otherwise, independently of $H$, let $D$ consist of the first vertices of $`T\cup U`$ encountered along all source-to-sink paths starting at sources other than $i$. Every such path meets the tested set by the existence of at least one contributing $H$. The set $D$ blocks all these paths and leaves some path from $i$. To see the latter, take a surviving path in any contributing configuration. If it met $D$, the untested prefix from a different source to that meeting point followed by the open suffix would give a second surviving source. Hence $`Q(D)=\{i\}`$ and $`|D|\ge d_i-1`$.

Starting at the sink examine all vertices accessible in the reverse direction, stopping at each marked vertex after querying it. This determines $`Q(T\cup H)`$. For each $H$ with some unqueried bit of $U$, flip the first such bit in a fixed order. The whole exploration is unchanged. This involution cancels the two terms of (13). In every remaining nonzero term all of $`D\cap U`$ must be marked. Indeed an unmarked queried vertex there has an open suffix to the sink, and by definition of $D$ has an untested prefix from another source. This contradicts the indicator.

The number of contributing masks after pairing is therefore at most

```math
2^{|U|-|D\cap U|}\le 2^{|U|+|T|-(d_i-1)}=2^{k-d_i}.
```

Multiplying by $`2^{-k-p}`$ proves the upper price. For equality take $`T=\varnothing`$ and $U$ a smallest set in (12). Only $H=U$ contributes to (13). Fix one full parity pattern for each requirement. This also shows exactly where the estimate fails **without the lift**. The same raw cube has absolute value one, for any $`d_i`$. This rules out exponential rescaling of this raw test, without making a claim about other duals.

### Evaluate the rank on the pyramid

Use all intervals of $[n]$, with the two immediate subintervals as predecessors and singleton sources. The sink is $[1,n]$. Here $`d_i=n`$ for every $i$. To prove the lower bound take $M$ with only $i$ connected and an open path from $i$. For each $`j\ne i`$ follow intervals starting at $[j,j]$, keeping $j$ as an outer endpoint until joining the open path at the first interval containing $j$. Each prefix strictly before joining needs a mark. These prefixes are disjoint. On one side of $i$ the fixed endpoints differ. An intersection across sides at $`[j,\ell]`$, $`j\lt i\lt\ell`$, would require $`\ell`$ already present before $j$ first enters the open path and $j$ already present before $`\ell`$ first enters. Thus at least $n-1$ marks are needed. Marking every other source suffices.

This supplies the two desired estimates on $P$. More generally (12) converts a local insertion threshold directly to an all-width price for this class of tests. The raw signed test need not be nonnegative on arbitrary cubes.

## What the product proves

Each lifted test on $A,B,P$ has generic charge at most one and violation charge at most $`2^{-n}`$, with each partially tested pair giving a further half. Thus even $`\sum_W 2^{-p(W)}|c_W|\ge2^n`$, where $p(W)$ counts incomplete pairs across all three blocks. This proves (8), and the product test's peak is exactly $`2^{-n}`$ by the pyramid example. No optimality claim for the full dual program follows. The binary chain alone gives $`O(n^2 2^n)`$ unary units. The same proof holds for $A$ with either extra block alone.

The competing small upper proofs are unchanged from [the reviewed formula](../ge-check-ten/review.md). The optional link gives the signed violation identity $`(n+1)-\sum_v z_v=1+\sum_v(1-z_v)`$, using $`O(n^2)`$ unary Sherali–Adams units after the constant lift and formal completion. Turning all activities $`z_v`$ into constants one gives a polynomial exact unit identity instead. This actually destroys (8). Each false parity pattern at a pyramid vertex can be excluded in Resolution using all 16 predecessor-pair assignments, giving width six and $`O(n^2)`$ steps. Neither proof is an exact signed identity of small mass on the stipulated input.

## Checks

[Joint.lean](Joint.lean) checks the involution and compulsory-set counting estimate for (13) given the pairing properties, and the final signed sum inequality. Both print `propext`, `Classical.choice` and `Quot.sound`. [joint.py](joint.py) verifies (9) and compares (10) as full signed measures through five right ports. It checks every refinement on the two smallest links and every mask in selected panels of sizes nine and ten on the next two. It verifies (11)–(13), pairing and the exact peak for all 340 ordered one-sink DAGs with two to five vertices in a fixed topological order, and the pyramids through side four. On the fourth pyramid it tests 78,732 source refinements, with 50,176 contributing masks paired away. The graph arguments, identification of the measures, lifting and asymptotic claim are hand proofs.

```sh
python3 -B joint.py
file="$PWD/Joint.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
