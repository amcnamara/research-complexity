# Locating one of two hidden charges

This is a query lemma for a rectangular array of **integer** currents. Each query returns the entire signed current on a chosen edge. A deterministic verifier receives the public sizes, a proposed output bit and a word from a set of $M$ possibilities. Each word permits a separate adaptive tree of depth at most $`Q\ge1`$. This includes preprocessing and final checks. Arbitrary computation between probes is free. Some word must accept on each input on the proposed side. No word may accept on the other side. Repeated queries are allowed. There need be no relation between the trees.

Use $`2r`$ columns and $r$ rows of sites with nearest-neighbor edges. Number from zero at the lower left. Assume

```math
 H=4Q(2Q+1)^2,\qquad r^2\ge2H .
```

There are $`r^2`$ choices of a hidden address $`z=(i,j)`$ with both coordinates from zero through $`r-1`$. Its two sites are

```math
 x_0(z)=(r-1-i,j),\qquad x_1(z)=(r+i,j).
```

Let $K$ be a power of two at least $`32Q^2`$. Either of the two types of current field below may be queried, using the same $z$ and answer $b$. A query specifies its type. Each type has its own heights.

**Claim.** A verifier correct on the fields described below satisfies

```math
 r^2\le 4MH=16M Q(2Q+1)^2 . \qquad (1)
```

It suffices that every transcript of at most $Q$ probes to a field of the specified family be realizable with the same bit on a legal input, **and** that the distribution on the proposed side used below be realizable up to $Q$ probes by a distribution on legal inputs. The distinction matters in small descriptions. In the second condition the same source distribution must work for all the separate trees.

## Fields

Orient the edges east and north. Count incoming minus outgoing, including the public inlet when present. Write $`p=x_b(z)`$ and $`n=x_{1-b}(z)`$. A unit from one site to another follows a horizontal segment then a vertical segment, contributing $`-1`$ on edges traversed against their orientation. Zero-length segments contribute nothing. Use the following base currents.

* The first type has one unit entering $`s=(r-1,0)`$ from below. Send one unit from $s$ to $p$ and one from $n$ to $p$. The two charges are $`+2`$ at $p$ and $`-1`$ at $n$.
* The second type has no inlet. Send just one unit from $n$ to $p$. Its charges are $`+1`$ at $p$ and $`-1`$ at $n$.

This includes coincidences with $s$. All internal base currents have magnitude at most two. View the sites as unit cells, with integer heights at grid corners, zero on the outer boundary. On each internal primal edge add the difference of heights at the indicated dual corners, final minus initial.

| Primal edge from $`(x,y)`$ | Initial corner | Final corner |
|---|---|---|
| East | $`(x+1,y)`$ | $`(x+1,y+1)`$ |
| North | $`(x+1,y+1)`$ | $`(x,y+1)`$ |

These terms telescope around every site. They preserve its charge and do not change exterior data. Heights range in $`\{0,\ldots,4K-1\}`$. In particular the final edge magnitudes are at most $`4K+1`$.

## A change invisible on given edges

Call an address hit by a probe when **either** of its two sites is at Chebyshev distance at most $Q$ from an endpoint of the queried primal edge. At most $`4(2Q+1)^2`$ addresses are hit by one probe. The bound is deliberately loose. Thus any complete trace hits at most $H$ addresses across the two types.

Fix a transcript prefix of at most $Q$ probes. Suppose both $z$ and $`z'`$ have escaped hits. We compare a source with address $z$ and bit $b$ to a reference with address $`z'`$ and bit $`1-b`$. For each type, delete the queried edges of that type.

**Connectivity.** There are at most $Q$ rows with a deleted horizontal edge and at most $Q$ columns with a deleted vertical edge. The remaining intact rows are all connected by one intact column. The size assumption implies $`r\gt Q`$. Each hidden site can reach an intact row by moving vertically at most $Q$ steps. Take any interval of $`Q+1`$ rows containing its row. No edge on this short vertical segment could have been deleted. Thus all four sites belong to a single component, with no need for the inlet to lie in it.

**Integral correction.** Subtract the reference base currents from the source base currents. The inlet cancels. The charge difference is supported on the four sites and sums to zero. Route that charge difference along unqueried edges in their common component, for example by sending units from negative to positive sites on a tree. Subtract this auxiliary flow. The result has charge zero everywhere and agrees with the original difference on all queried edges. The auxiliary flow is only used to prove consistency of equations. No capacity requirement is imposed on it.

A zero-charge integer current with zero boundary data has a height representation in the table above. To see this, treat all exterior currents as zero and integrate the east currents upward from zero on the bottom boundary along each vertical line of corners. The differences across a row then give the specified north currents by conservation, inductively from the zero bottom currents. The top boundary is constant by the zero top currents, and the two sides are zero. This gives an integer solution on all corners.

**Small correction on touched corners.** Keep only the dual edges of the queried primal edges. Identify all exterior corners with one zero vertex. In each connected component subtract the potential of a root, using the exterior as root if present. This preserves the required differences. Each retained difference has magnitude at most four since it is the difference of two base currents. A simple root path has at most $Q$ edges. Thus the shifts on touched interior heights are integers in $`[-4Q,4Q]`$, with at most $`2Q`$ touched variables total, counting the two types separately. The shifts depend on the prefix and the two addresses and bits. They are independent of the sampled heights.

Adding these shifts to the source heights on touched corners gives reference heights yielding exactly the same answers on all queried edges. Unobserved heights can be assigned arbitrarily. This also reproduces the same adaptive choices, by induction on the prefix.

## Count a prefix before it hits

Fix a proposed bit $b$. For each $z$ use source law $`P_z`$ with this bit and independent uniform interior heights in the integer interval $`[K,2K)`$. As common reference law $F$ take the opposite bit, a uniform $`z'`$, and independent uniform interior heights in $`[K-4Q,2K+4Q)`$. Both intervals fit the allowed range. Independence on any $`2Q`$ distinct interior corners including their type suffices on the source side. A fixed prefix tests at most this many variables, regardless of how its queries were chosen. Reference probabilities can be counted using the full product distribution, provided its individual transcripts are possible on legal opposite inputs.

Fix a word and one prefix $`\tau`$ avoiding $z$. At least half the $`z'`$ avoid the prefix since $`r^2\ge2H`$. For each such $`z'`$ the shift just constructed translates the source assignments on the touched variables injectively into reference assignments realizing $`\tau`$. The outer zero is not a variable. Writing $`u\le2Q`$ for the number of variables, this gives

```math
 P_z(\tau)\le
 \left(1+\frac{8Q}{K}\right)^u F(\tau\mid z')
 \le 2F(\tau\mid z').
```

Indeed $`2u(8Q)\le K`$ and $`((K+d)^u-K^u)K\le ud(K+d)^u`$ by the power difference formula. This pays for the number of touched heights only. Averaging over all $`z'`$ gives

```math
 P_z(\tau)\le4F(\tau). \qquad (2)
```

No word can accept with positive source probability on a leaf that avoids $z$ throughout. Formula (2) would yield a possible accepting transcript for the wrong bit. This uses soundness on **all** opposite inputs. The position in the opposite completion may be different.

For fixed $z$ take the prefixes **just before** a first hit of $z$. The next query at each such prefix is already fixed. These prefixes are mutually exclusive, and (2) applies before seeing the answer to that query. Therefore for each word $w$,

```math
 P_z(w\text{ accepts})\le 4 F(w\text{ hits }z).
```

For one realized reference trace there are at most $H$ choices of $z$ it hits. This is true for every adaptive tree. Completeness, the union bound and switching the finite sums now give

```math
 r^2\le\sum_z\sum_w P_z(w\text{ accepts})
 \le4\sum_w\sum_z F(w\text{ hits }z)
 \le 4MH.
```

This proves (1). The same estimate holds after swapping bits. A successful word need only certify the answer. We did not require it to return a location or a rank.

## Verification and comparison

[Counting.lean](Counting.lean) checks the interval-size ratio, the particular $`32Q^2`$ budget, the average over the compatible half and the final count over words and traces. For `cover` clear common probability denominators. Its `M` is the common mass, while the number of words is `words.card`. The four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The grid connectivity, integration, transcript translation and the interpretation of the probabilities are hand arguments.

[currents.py](currents.py) tests every set of up to three observed edges on a four by two array for both field types and all ordered pairs of addresses at opposite bits. It checks consistency of the touched potential equations against zero total difference on every remaining primal component. Of 5,632 comparisons, 4,192 keep all hidden sites connected and 1,440 are obstructed. This is a test of the local step, independent of the large-array size hypothesis. In 221 additional sampled cases it directly checks equality of observed currents after shifting heights, integral charges and the size ratio.

The [path adversary of Gerbner et al., v2, proof of Theorem 1.2](https://arxiv.org/pdf/1211.3000v2#page=8) and the [earlier fixed-pair test](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#a-fixed-witness-and-an-exact-cost) retain possible terminals in a connected region. Compare also [Göös and Pitassi, v2, Tseitin search, p. 18](https://arxiv.org/pdf/1311.2355v2#page=18) for relocating violations along paths. Here the currents carry integer signs, and we compare probabilities of complete prefixes across one adaptive tree per guessed word. Preserving some completion alone would not bound the fraction of inputs covered by each tree. This is a candidate argument without independent review.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets
python3 -B "$ticket/currents.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Counting.lean"
)
```
