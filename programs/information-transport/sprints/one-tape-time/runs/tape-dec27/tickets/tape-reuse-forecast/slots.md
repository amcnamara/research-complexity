# Receiving the ordered layout for parity

**Disposition.** Conditionally accept the slot expansion and the mask schedule of [SYNTH layout](../tape-synth-layout/layout.md) at `fccc2e69514815ad05e77e43116e76b440af959f`. Use them for the independent-data parity test below. The external expansion input and uniform generation of both sets of masks remain review points. This is a receiving decision by REUSE. The [SYNTH handback](../tape-synth-layout/result.md) at `df549707aa6185660fb5533e25d6086a2b90ee46` records the initial acceptance at 10:26:28 UTC. The [prediction](../tape-reuse-budget/result.md) at `16a31070ece8fccd6558ae2036d27706418ca697`, recorded on 27 December 2026 at 10:03:45 UTC before disclosure, was that two short routes might still have no short common route. Prior exposure included the one-bit parity and joint-positive arguments.

## Input supplied by SYNTH

Use $`d_0`$ fixed increasing partial matching layers on two copies of $`[n]`$. Complete each layer by pairing unused endpoints in order. List first the old and then the added edges, each in increasing order, within each successive layer. Write $`p=d_0n`$. The $`p`$ slots in this order have two permutations $`\sigma_e`$, advancing the layer cyclically and keeping the same left endpoint for zero, right for one.

The source assumption is left neighbor expansion by $`1+\xi`$ up to half size. For this family [Bourgain and Yehudayoff v1, Lemma 1.1 and Theorem 1.2](https://arxiv.org/pdf/1108.2555v1#page=4) supply a fixed collection of partially defined increasing maps and expansion in measure. The matrix entries, inverses and translations are rational. Taking the near-identity parameter sufficiently small bounds the derivative above and below on the unit interval. Positive-length cell overlap therefore gives a sorted list with bounded multiplicity in either index. Cyclic coloring with that bound separates equal indices because all occurrences form a run. The image of a union of cells has measure at most the number of neighbor cells divided by $`n`$, so the discrete hypothesis follows. Completing layers only adds neighbors. This uses the cited theorem as an external premise.

For a slot set $`S`$ of size at most $`p/2`$, let $`x`$ count full left endpoints and $`m_L,m_R`$ count mixed endpoints. The $`x`$ full endpoints touch only full or mixed right endpoints, so

```math
(1+\xi)(|S|/d_0-m_L)\le (1+\xi)x\le |S|/d_0+m_R .
```

Every mixed endpoint cycle has an arc leaving $`S`$. Thus there are at least $`h|S|`$ outgoing arcs counting both permutations, where $`h=\xi/(d_0(1+\xi))`$. This uses the outgoing version pointed out in the SYNTH handback.

## Substitution into the distance proof

Use $`K\le\lfloor\sqrt p\rfloor`$ blocks, with the same slot system each time. The header $`1^p0`$ specifies the size. Each block contains a triple $`z_0,z_1,z_2`$ per slot and then an array $`y`$, both in slot order. All $`4Kp`$ physical data bits are independent and fair. The block answer for selector $`e`$ is

```math
\bigoplus_v\big(z_0(v)y(v)\oplus z_{1+e}(v)y(\sigma_e v)\big).
```

Return the XOR of these answers for the late selector list, with the same machine and independence premises as [the grid theorem](forecast.md).

At a coarse offset with no majority tile, color slots by the tile of their identity port. Sum outgoing expansion over colors. At least $`hp`$ arcs change color. Discard at most $`2a_i`$ arcs from internally changing bundles. Each remaining differing arc forces a split in its own orientation at its target, using the identity port there. There is only one incoming arc per orientation and target. Thus $`hp\le s_i(0)+s_i(1)+2a_i`$. With a majority use the identity split as in the first proof. This gives (3) for $`D_0=\lceil 2/h\rceil`$. The estimate on short pairs in [the distance proof](distance.md) can keep the coefficient six since there are now only two selected ports in each orientation. Reset $`J,D_1,W`$ using this $`D_0`$. All remaining estimates use only the fixed number of ports, distinct source bits and one target per source. In particular the common record and the two-side certification of the chosen offset still apply. Thus (5) transfers, with changed constants. Lean's grid constants in `Distance.lean` are specific to the grid.

* For $`K=1`$ with one fair independent bit, success above $`3/4`$ by a fixed amount requires $`\Omega(p^2)`$ expected moves. On actual runs up to a small constant times $`p^2`$ the absolute signed mass is at most $`1/2+2^{-\Omega(p)}`$.
* For growing $`K`$ with $`G_0\le 2^{-\epsilon K}`$, any fixed advantage over $`1/2`$ requires $`\Omega(Kp^2)`$ expected moves by the same entropy-volume estimate. The low-movement signed mass is at most $`2^{-\Omega(K)}`$.

The [SYNTH early lower bound](../tape-synth-layout/early.md) uses equality and soundness across lengths. It does not establish a from-blank lower bound for this parity test.

## Amortizing the mask generation

The single-block early implementation takes $`O(p\log(p+2))`$ steps from blank and $`O(p)`$ with masks ready. Retain in each of $`n`$ work cells the flags indicating original endpoints in each layer, for **both** sides. For a map $`(Ax+B)/(Cx+D)`$ the relevant endpoint test has numerator $`n(Ai+Bn)-j(Ci+Dn)`$. Increasing the row changes this by $`An-Cj`$, increasing the column changes it by $`-Ci-Dn`$, and the mixed change is $`-C`$. The ordered interval merge takes at most $`2n`$ advances per map. Two intervals touching only at an endpoint are skipped, and coincident upper endpoints after a positive overlap advance both indices. The [mask sweeps](../tape-synth-layout/layout.md#paid-routes-when-the-bit-is-known-early) use $`O(\log(n+2))`$ steps per advance with a moving binary scratch area aligned to the relevant endpoint. Repeating once for each side costs only a constant factor.

For the chosen side scan each layer first on marked then on unmarked cells. Write the identity bit to this layer's field and the selected source to the next layer's field at that cell. Each field is written exactly once. Repeat the scan for $`y`$ and add the product of the read bit with the XOR of both fields. Use one accumulator throughout and keep the masks in place. This costs $`O(p)`$ per block including all returns.

**Repeated-block consequence.** Take $`K=\lceil\log_2 p\rceil`$ for all sufficiently large permitted $`p`$. Compute the count during setup and read the early list onto marked cells at home. Fetch one bit before each block, using a moving mark and $`O(K)`$ steps. Reuse the array without carrying raw data between blocks. Total time on the prescribed format is $`O(p\log p+Kp)=O(N)`$ at length $`N=\Theta(p\log p)`$. On this family the late lower bound for independent fair selectors, or any law satisfying the stated exponential guessing cap, is

```math
\Omega(Kp^2)=\Omega(N^2/\log N).
```

The same separation holds with a single common bit at the higher accuracy threshold. Guessing and verifying the orientations at the tail also works in the early time on each branch. The construction for repeated blocks can pay setup even on a short malformed input, so its direct bound over all lengths is $`O((N+1)\log(N+2))`$.

**Optional format with linear cost on malformed inputs too.** Use a separate padded language. Fix the deterministic setup just described, doing one additional sweep back home at the end. During the $`1^p0`$ header build the $`n`$ record delimiters in linear time by marking every $`d_0`$ symbols. Let $`f(p)`$ be the number of subsequent local setup steps through that home return, including both masks and the count of blocks. It is independent of the data and selector and is $`O(p\log(p+2))`$. Require exactly $`1^{f(p)}0`$ immediately after the ordinary header, in both orders. Consume one unary symbol on each of those steps, rejecting on any mismatch, and check the delimiter after setup. This needs no separate calculation of $`f`$. Include a sweep of the $`p`$ header length up to a constant factor in setup, so $`f(p)=\Omega(p)`$. With a truncated block the work on its partial scans is at most $`O(p)`$, paid by the header. Each completed block pays for its scans by its data. Extra symbols cause rejection. This gives $`O(N+1)`$ from blank on every early input. For the late lower bound start the measurement after this extra delimiter. Both the independence premise and $`N=\Theta(p\log p)`$ on the test family are unchanged. This variant changes the language and does not give a single-block linear setup.

## Tests and scope

Run `python3 -B slots.py`. It uses $`n=2,3,4`$ completed shift layers, with alternating choice of which increasing part is original. Their completed graph is complete bipartite. The tests cover 39,467 slot sets, 24,576 light raw colorings at the smallest size and 1,509 blocks with both sides successively overwriting one array. The layer count in these examples varies with $`n`$. They test the finite substitution only. I also replayed [SYNTH arrays](../tape-synth-layout/arrays.py) from `df549707aa6185660fb5533e25d6086a2b90ee46`, including 343 overlap lists, 98 sweep orders, 19,188 subset checks and 65,536 raw labelings. These computations do not verify the external theorem or certify a universal tape implementation.
