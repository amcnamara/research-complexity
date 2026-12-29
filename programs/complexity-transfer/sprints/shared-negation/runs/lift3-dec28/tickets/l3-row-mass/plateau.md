# A reachable obstruction for every prior choice of row law

**Candidate · circuit.** Fix a small linear piece before the separator. A single correct separator at the eighth-power cap has the following property. For **each** distribution on the piece, chosen with full knowledge of the separator, there is a positive reachable in one strict step from the all-enabled input. It can retain all but an arbitrarily small fixed linear budget of bits of row mass. **Every** further strict drop from there loses $`\Omega(\log P)`$ bits of its conditional mass. For a one-sided hard law the comparison there is still exponentially hard. This refutes the version requiring cheap continuation at every heavy reached top. It allows the first restriction to depend on the law.

Use the [model, hardness and notation](law.md) at `63eadfcd65438ac4690d4f293cdf156bb8ea35db`. Take $`T=\lfloor c_0P\rfloor`$ with $`c_0\gt0`$ small enough for the packing premise and $`n=16|U|\le P/32`$. Write $m(x)$ for the mass of internal rows contained in an internal mask $x$. Use crossing addresses zero and admit all coherent orientations on the remaining exterior edges. There are $P/8$ edges in the four-regular host, and at most $`4|U|=n/4`$ meet $U$. Choose $n$ distinct edges wholly outside it, in a fixed order. They will specify an internal mask by their address bits when all exterior lists are singletons. The address on each of these edges can be chosen independently and used consistently at both ends. No external advice bits are supplied to the circuit.

## The mask selected after the law

Choose an integer $`q\ge1`$ large enough that $`n/q\le a/4`$. Take it constant over the family, increasing it further to reduce the initial budget if desired. Among all masks choose a maximizer $w$ of

```math
 m(w)^q 2^{n-|w|}.
```

The full mask scores one. For every $`x\subseteq w`$ comparison with $w$ gives

```math
 m(w)\ge 2^{-n/q},\qquad
 m(x)\le 2^{-(|w|-|x|)/q}m(w).                               \qquad (5)
```

In particular there is no unused enabled tuple in $w$ relative to the surviving support. Every further removal is paid even for a correlated or highly biased law. No independence or lower bound on marginal tuple probabilities is assumed. An endpoint with zero mass pays infinite loss.

Encode $w$ on the chosen exterior edges. Fix the full coherent exterior row with these bits and all other exterior and crossing bits zero. Denote by $z$ this exterior with interior $w$. It is positive and every positive subset retains **exactly** this exterior, since each exterior list has just one tuple. The law is only on the internal rows. The compatible exterior is selected afterwards. From the initial all-enabled input the exterior and interior are restricted by deletions alone.

## A single physical test for all masks

Put $`d=\lfloor 2\ell\rfloor`$. We construct a positive binary circuit $F$ on the raw ports. When the exterior lists are singletons they determine a reference word $Z$ consisting of that exterior and the decoded mask. Require the following.

* $F$ never accepts a negative on such an exterior, even when the supplied mask does not match the internal input.
* For every positive input $`y\subseteq Z`$ with $`|Z|-|y|\le d`$ on that exterior, $F(y)=1$.

No guarantee is needed when an exterior vertex has more than one tuple. If any exterior list is empty make $F=0$. Decode an exterior address by reading one fixed end and ORing the ports for each possible bit separately. Each singleton port and its opposite are available too, by ORing the other fifteen. Thus on the promised singleton settings all bits of $Z$ have both signs by positive gates. Even inconsistent singleton choices define a word.

For a word $x$, form $`\mathcal S(x)`$ of common binary edge assignments belonging at each vertex to the affine hull of its enabled stars. Empty lists give no solutions. Every positive has a solution. On a negative the two-entry tables are affine in the address bits. They impose one affine equation on every local hull, whose sum contradicts odd charge by cancellation. This is the [singleton version of the affine hitting test](../l3-spread/grid.md#why-the-words-spread-even-if-the-source-did-not) at `f7c8aa470d11cd1dd699d990f23a11284ce563eb`.

If $y$ is positive below $Z$, each deleted port lowers the dimension of the local hull by at most one. This follows by adding one point back, and no list can be empty on this interval. Passing from $`\mathcal S(Z)`$ to $`\mathcal S(y)`$ therefore imposes at most $`|Z|-|y|`$ extra affine equations. The remaining fraction is at least $`2^{-d}`$ in the stated range.

Use one fixed list of $`(2P+1)2^d`$ seeds, each a vector of $P/8$ bits. For each $Z$ with nonempty solution space, choose a fixed elimination order, fill its free coordinates from the corresponding seed positions and determine the remaining bits. For uniform seed the result is uniform on that space. Independent seeds miss a qualifying pair $(Z,y)$ with probability at most $`e^{-(2P+1)}`$. There are at most $`2^{2P}`$ pairs. A **single list** works for every mask and exterior. This union bound precedes the choice of law. There is no randomness at evaluation time.

On $Z$ solve the affine equations with each fixed seed, keeping both signs of each output and a success flag. For each computed assignment, require success and membership in the actual input hulls at all vertices. OR the resulting bits. Local membership for each specified star is increasing in the actual ports, by enumeration of the constantly many spanning subsets. Use the sign pair for each bit of the computed assignment to select the appropriate star test by ANDs and ORs. A passing test gives a genuine common assignment in the input hulls whenever the exterior is singleton. This proves both specifications.

For explicit size, form every possible local equation, activating it precisely if all reference stars satisfy it and using a zero row otherwise. Include the contradictory equation for an empty list. This gives $O(P)$ equations of length $O(P)$. A fixed column sweep selects the first remaining pivot by prefix flags, copies it, clears the column in the other rows and records the pivot location. It costs $`O(P^2)`$ Boolean gates per column, including the multiplexers. Check remaining equations and recover each pivot variable from the free values. Dualizing each operation on the two sign wires costs a constant factor using De Morgan. Even a separate $`O(P^3)`$ computation per seed costs $`O(P^6)`$ binary gates altogether. **No** unary gate occurs in this test. The signed coordinates are those of the **reference** word only.

## One extra NOT, including on unrestricted inputs

Take any source separator $C$ of size $s$, with $k$ NOTs and $`N=2^k`$ words. Let $E$ detect two enabled tuples anywhere at a common exterior vertex, using pair tests and an OR. Make $E$ the first NOT input. Set

```math
 b=(\neg E)\land F,\qquad C'(x)=C(x\lor b\mathbf{1}).
```

The fixed all-ones word is positive. If $b=1$ no negative is possible by the two exterior checks and the soundness of $F$. Otherwise the input is unchanged. This proves both full closures. The additional physical price is $1$ NOT and $`O(P^6)`$ binary gates including the $P$ input ORs. The actual transcript in the displayed order is

```math
 p'(x)=N E(x)+p_C(x\lor b\mathbf{1}).
```

At the all-enabled start some negative has $E=1$. For instance put an empty list at one internal vertex and enable everything else, using constant tables with offsets on a path to that vertex. One can also use any internal original column at full exterior. Thus the move to $z$ is strict even against the initial negative maximum. The special code at $z$ is $`p_C(\mathbf{1})\lt N`$. Every positive $`y\subseteq z`$ with at most $d$ deletions has this same code. Hence **every strict drop**, with or without a negative witness, satisfies

```math
 \frac{M(y)}{M(z)}\le 2^{-(d+1)/q}.                            \qquad (6)
```

This holds for all choices of the remaining clipping, witnesses, classes and tie rules. If the original law has the one-sided guarantee in (2), $`M(z)\ge 2^{-a/4}`$, so $`h(z)\gt B`$. The guard gives an inverted pair below $z$. A further drop exists, but none can meet a uniform $`o(\ell)`$ loss bound. The initial step may itself cost $n/q$ bits. In particular this is a test of **all heavy tops**, not a proof against existence of a good path.

Use the [reviewed width-seven source](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197` to get $`O(P^6)\le P^8`$ and at most $`\lceil\ell\rceil-16`$ NOTs on every sufficiently large order. More generally a source with $N=o(P)$ keeps this asymptotic property at twice the word budget. For the same eighth-power cap the additive overhead must fit. In particular any source of size at most $`P^8/2`$ fits eventually. A source merely at the cap gives $`P^8+O(P^6)`$, which can exceed it. Existence of a growing saving is not assumed in the unconditional example.
