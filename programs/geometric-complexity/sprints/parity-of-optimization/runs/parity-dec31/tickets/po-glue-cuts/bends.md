# A deletion test using only the response on required contacts

At a price $y$ with unique word $x$, the [contact](restriction.md) gives one common value

```math
       w(y)=U(p(x)\cdot y,y)=V(p(x)\cdot y,y).
```

A **bend** means this function is not affine on any neighborhood of $y$ within the strict word cone. It is a local property of values on required prices only. Even if the two outputs may be completely changed, a requirement to retain some existing bends can prevent any substantial deletion.

**Test.** Given any supplied size $s$ contact and $`d\ge10`$, take $K=2^L+1$ for $L\ge1$. Use the same two listed words, larger listed score $B$, and middle positive part $W$ as in [the earlier control](coincidence.md#one-additional-equality) at `86b6365faaa8073106c446e5bbce5fef488e772d`. Consider all base prices with

* unique true winner $x$, unique listed winner $b$,
* $W$ given by a strictly positive pair price $`y_q`$ with the other two positive parts strictly above and below,
* $`K(p(x)-p(b))\cdot y=2y_q`$, with a nonzero normal $`K(p(x)-p(b))-2e_q`$ for this equation.

The extra requirement is a bend of $w$ at these base prices. **No agreement away from the prescribed boundary is required.** The minimum with this additional requirement is at most $s+2L+D+30$. For **every** witness meeting it, every bit, side and relative interior center leaves at least $2L+1$ additions, even after arbitrary redesign preserving only the bends on a particular open piece of one residual facet specified below. In particular all minimizers for this changed requirement have the same small fractional loss as in the earlier control. The unrestricted minimum $J(d)$ has no such requirement.

## Why a bend is forced

Here is an unconditional fact for the original model. If $w$ is locally affine at a strict winner, then on an ambient neighborhood of the corresponding price **every** equality of $U,V$ occurs on the required boundary.

Indeed every term active there in either wire, after substituting $`a=p(x)\cdot y`$, agrees with that affine response throughout a neighborhood. Its difference from the affine response is linear up to a constant, nonpositive nearby and zero at the center. By finiteness, all sufficiently nearby maximizing terms were active at the center. If one term from each wire agrees at a nearby $(a,y)$, they also agree at $`(p(x)\cdot y,y)`$. Their height difference is odd, so these prices coincide. This proves the assertion with arbitrary internal terms and ties. Thus extra coincidences accumulating from outside force a bend.

**Cost of imposing the test.** Reverse the sign of the perturbation in the earlier control. With $R,T$ the top-two sum and top value of the three positive parts, put $P=KB+2R$ and $Q=Ka+2T$. On the supplied pair take

```math
       U'=\max(U+P,V+Q),\qquad V'=\max(U+Q,V+P).
```

The first wire has only even heights and the second only odd. The two maxima agree exactly if $U=V$ or $P=Q$, by the four order cases. The work up to $P,Q$ is as in [the previous accounting](coincidence.md#one-additional-equality), followed by just four additions and two maxima. This is a structural perturbation of the pair with no objective wire supplied. At any of the stated test prices the plane $`K(a-B)=2W`$ meets the required facet transversely by the nonzero normal condition. Extra equality points therefore approach from outside. The preceding fact forces the specified bend. Along the prescribed facet each of the two new maxima has both arms strictly winning on respective open sides of the test. A rule allowing a winner to be taken everywhere on the prescribed boundary cannot simply discard one of these arms.

## How every restriction inherits a bend

Use [the chart](restriction.md#the-entire-set-of-centers) at any center $c$. The winning listed word $b$ has the retained bit. Choose two free positions $j,k$ outside positions one through six, with $`b_j=1,b_k=0`$. This is possible even after discarding one position. Take $x$ obtained by interchanging these two bits. Retain all word labels in this discussion, setting the price increments in the discarded fields to zero.

Pick a free listed pair $q$ and give it increment one. If a discarded listed field is positive at $c$, give the other free listed pair increment minus one. If that field is nonpositive, give the other free pair increment two. If none was discarded, give the other two increments two and minus one. The derivative of $W$ is the $q$ increment, with strict order at the perturbed prices.

Freeze all other free bits to $b$ by singles $`\pm10`$ with positive sign for ones. Use singles $2,2+2/K$ at $j,k$, and $-4$ for their mutual product. Other increments are zero except the listed pairs. The four local scores in order $00,10,01,11$ are $0,2,2+2/K,2/K$. The other pair effects have total absolute value at most four. Hence $x$ wins strictly among retained words and beats $b$ by $2/K$. The listed choice stays strict for small steps from $c$ because the other listed word has the discarded bit value. Taking the true winning score as the apex increment, these directions meet all three bend tests for sufficiently small positive steps. The strict inequalities persist on a relatively open piece of the indicated hyperplane of increments. In particular, the three normal coordinates at $j,k,q$ are

```math
                                -K,\quad K,\quad -2.                     \qquad (8)
```

Both words have zero product on $q$ because the listed pairs join opposite classes and the exchange uses none of those positions.

**Projection of a bend needs proof.** On the specified full-dimensional word cone first substitute the winning score into one wire. This leaves a maximum of finitely many linear forms. At generic points of an open piece of a bend hyperplane, two maximizing forms have different slopes with difference parallel to its normal. Exclude all other proper equality hyperplanes on that piece. At *every* point of this open piece such a pair exists by taking a subsequence from the generic points, using finiteness. This includes the special prices just chosen, even when the ray lies on further ties. The test conditions are relatively open on the full base hyperplane.

Along the short ray, the two selected terms at the perturbed price must already be active at the original center, by finiteness. Their slopes after the substitution and deletion of fixed directions differ on (8). The same two terms therefore witness a genuine bend in the residual response on its required facet. A bend with zero projected normal would give no such conclusion.

## A bend charges additions in the graph that remains

Even if the full pair is changed, keeping these residual bends requires a graph with at least $2L+1$ additions. On the residual strict $x$ cone substitute $`a'=p(x)\cdot y'`$ for the proof only. Fix one generic price on the indicated open piece avoiding accidental equalities among projected formal slopes of **all** wires. The bend requires at least two different maximizing projected slopes somewhere. Take the first such physical wire in topological order. It cannot be a sum, since the sum of two singleton slope sets is a singleton. Its two maximizing child slopes differ, each is unique, and they are available together in a single shared trace. Their difference is parallel to (8).

The projected slopes are nonnegative and integral. The difference in a single has magnitude at least $K$, since the ratio to the $q$ difference is $K/2$ in magnitude and $K$ is odd. The other single has the opposite change. On $j,k$ even the apex input is just a unit vector after substitution. The [simultaneous minor bound](coincidence.md#one-price-forces-both-large-coordinates) applies unchanged. It charges $2L+1$ additions to **one actual comparison**, without assuming an odd change there.

In particular, cleanup that preserves the response on the prescribed prices, or even just this set of bends, cannot give the proposed fraction on all supplied graphs. Changing just one output while keeping equality also preserves the response. Arbitrary alternating rewrites that may erase the bends have no such guarantee. For the displayed perturbation, returning to the two supplied ancestor wires jointly is an explicit inexpensive escape. This identifies why contact minimization differs from preserving the given response.

## Checks

[Exact checks](bends.py) use 14,641 crossed-gap evaluations, both formal parity classes, 2,208 exchange witnesses on ten through thirteen bits and 6,624 local side checks. [Lean](Bends.lean) proves the local two-equality implication for two linear heights, the strict chord test, the integer crossed comparisons and their parities, the scaled exchange inequalities, the readout of the two singles and the singleton-sum rule. The real comparison identity follows by ordering both differences. Finiteness, genericity, the projection proof and the physical trace argument are by hand. This is an author candidate. The determinant argument and comparison sources are recorded [separately](coincidence.md). Priority and independent review remain open.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue-cuts
python3 -B "$d/bends.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Bends.lean")
node graph/github_math.cjs "$d/bends.md"
```
