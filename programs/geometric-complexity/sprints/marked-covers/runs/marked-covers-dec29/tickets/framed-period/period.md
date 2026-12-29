# A half-twist period for paths and filled actions

**Claim for review.** In a based oriented knot plat, replace any two-strand slots of signed half-twist counts $e$ by counts $e'$ with

```math
e'\equiv e\pmod{2E},\qquad E\ge 1.
```

Use any group $G$ satisfying $g^E=1$ for every $g\in G$. For the two exteriors the very same top tuples parameterize all based homomorphisms into $G$. These identifications preserve the strand permutation, both downward transport products in each slot, and the based oriented meridian and preferred longitude. Consequently they work for each common Dehn filling, in particular $1/15$. They commute with target homomorphisms and preserve the image subgroup. There are polynomial literal word substitutions both ways, uniform in the representation and target.

**Interface for the geometric construction.** Keep the cap pairings, the cut before and after each source letter, and a common exterior basepoint. Empty slots, either sign of replacement and disjoint slots in one row are allowed. A change by $2E$ is one period. Take $E=60$ for all $S_5$ exterior actions. For actions on the $1/15$ fillings alone, $E=30$ suffices for all $S_5$ actions. Indeed the first homology of either filling vanishes, since the preferred longitude dies in exterior homology and the surgery relation kills its meridian generator. The sign character is trivial, so apply the exterior theorem to $A_5$, of exponent $30$, and then restrict. This works in both directions. No geometric promise on the filled manifold enters this argument.

## Which path is being preserved?

Use Wirtinger meridians with a common basing on the viewing side. Orient every vertical piece temporarily down to define its geometric label. The ordinary positive meridian on a piece of sign $\epsilon$ (down $+1$, up $-1$) is the geometric label to the power $\epsilon$. At a positive crossing the first incoming strand goes under the second. The downward maps are

```math
R(a,b)=(b,b^{-1}ab),\qquad R^{-1}(a,b)=(aba^{-1},a).
```

This is [Eisermann, Theorem 3.1 and Figure 4, p. 319](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=16) with signs measured first on two downward strands. If numbering the opposite crossing as positive, negate all geometric crossing counts for this calculation. Write products in traversal order, with a transport $D$ taking $x$ to $D^{-1}xD$. At a crossing of geometric sign $s$ and geometric overlabel $y$, append $y^s$ to the downward under-strand's product and nothing to the over-strand's. This specifies an actual word even when the resulting conjugation does not determine it.

To see why this gives the correct **oriented** word, let the under- and over-signs be $\epsilon,\delta$. The ordinary over-meridian is $v=y^\delta$ and the oriented crossing sign is $r=s\epsilon\delta$. The underpass in knot travel contributes

```math
v^r=y^{s\epsilon}.
```

An upward passage reverses the order of the factors and inverts each one. The strand signs move with the physical strands. At either kind of crossing-free cap ordinary meridians agree and geometric labels are inverse. No underpass occurs there. Use both cap sets in tracing the single oriented cycle.

Choose a marked cut on the knot with ordinary meridian $m$. Write $U$ for the ordered product along that cycle and $w=\sum r$ for its writhe. With these basings the preferred longitude is

```math
\lambda=m^{-w} U.
```

Indeed the cited Wirtinger formula multiplies $x_{\rm in}^{-r}v^r$ at successive underpasses. For prefix product $D$ of the raw factors, $x_{\rm in}=D^{-1}mD$, so each self factor moves to the front as $m^{-r}$. At closure $U$ commutes with $m$. This fixes the signs of both peripheral elements and hence of $m\lambda^{15}=1$.

## The two physical strands

Set $h=ab$. A full twist $R^2$ has downward products $b=a^{-1}h$ and $b^{-1}ab=b^{-1}h$ on the original strands in that order. Both labels are conjugated by $h$ and their product is still $h$. For $2n$ signed half-twists, the strand initially labeled $x$ (either $a$ or $b$) therefore has

```math
x_n=h^{-n}xh^n,\qquad D_x(n)=x^{-n}h^n . \qquad (1)
```

In fact $D_x(0)=1$ and appending two crossings gives

```math
D_x(n)x_n^{-1}h=x^{-n}h^n h^{-n}x^{-1}h^n h=x^{-(n+1)}h^{n+1}.
```

A crossing followed by its inverse restores the labels and cancels the two factors on the same physical strand. Thus the recurrence runs backward too. At $n=E$ both products are literally the group identity and the permutation is trivial. Appending or deleting any number of such periods respects the products, including when the old and new words have opposite signs. No commutation between $a$ and $b$ was used.

For comparison, the [archived signed rule](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/longitude-phase-gates.md#L9-L25) uses $u=gcg^{-1}$ as ordinary color and sends the downward under-frame to $y^{-s}g c^{s\delta}$. The raw left multiplier is $D^{-1}$ in our convention. A full twist sends each frame to $h^{-1}g c^{\epsilon+\delta}$, since $x=g c^\epsilon g^{-1}$ on the strand under consideration and the other sign is $\delta$. This recovers the two-positive formula and handles opposite signs as well. We keep the ordered products before taking any torsor or [abelianized centralizer](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/abelian-longitude-programming.md#L5-L11). Even commuting distinct involutions can give $R^2(a,b)=(a,b)$ with nonidentity paths $b,a$.

## Closing, filling and translating marks

Give the upper cuts any tuple satisfying the top caps. Propagate it through both braids by the displayed rules. This uniquely specifies all Wirtinger labels, and the lower cap tests are exactly the remaining equations. Induction over slots gives the same labels at corresponding cuts. Parity preserves the wiring, so the new plat is still one component with the same travel order through the slots. The knot type can change. Every oriented passage, forward or backward, has the same raw product by (1). The writhe change in one slot is $(e'-e)\epsilon\delta$, a multiple of $2E$, since the pair of signs just swaps at each crossing. Thus $U$, $m$ and the evaluation of $\lambda$ agree at the common cut. The filling test is identical for every tuple.

Copy the top tuple and propagate on the desired side. This is an inverse pair on all actions since the top tuple determines every arc. The top labels also generate the image. All operations are words, so simultaneous conjugation and every homomorphism between allowed targets commute with the map. For two permutation actions a map of fibers intertwines them precisely when it intertwines the top labels. Hence transitivity, all relabelings, automorphisms and maps of fibers survive, including for different degrees. No choice of orbit representative is required.

Use the explicit diagram presentation with the filling word if applicable. Every old Wirtinger arc has an occurrence at a retained cut when each old letter has its own slot. Print that same ordinary arc generator in the new diagram, inverting if the requested letter is geometric and travels up. Repeated occurrences may use one fixed choice. All simultaneous words then have their original letter counts. Keep the basing conjugators inside products. No output slot depends on which words will be requested.

For an internal cut on either side, let $t$ be the signed exponent from slot entry to that cut. In the other diagram use the two entry letters, in geometric convention. For $t=2j$ print $h^{-j}(a,b)h^j$ componentwise. For $t=2j+1$ print $h^{-j}(b,b^{-1}ab)h^j$. This follows from (1) also for negative $t$. Each letter costs at most $`4|j|+3`$ letters. This supplies the reverse dictionary too, even if the other slot is empty.

To place the peripheral mark inside a changed slot, start from a retained anchor and take the raw prefix $D$ along the knot to that occurrence. Cyclically starting there gives the pair conjugated by $D$, since $U$ becomes $D^{-1}UD$ and $m$ becomes $D^{-1}mD$. Translate $D$ by the same substitution and use it to base the new pair. An additional specified whisker expressed relative to these Wirtinger paths is translated as a word as well. All decorations use one common ambient basepoint. This convention assumes literal based words in the diagram generators, including any supplied changes of basing.

With $M$ the total strands, slots and literal crossings on both sides and $L$ input word letters, a scan takes $O(M)$ group operations on a supplied tuple. Word output costs $O((L+1)(M+1))$ letters including a peripheral pair, using the source anchor and prefix if needed. Indexing arcs costs $O(\log(M+2))$ bits per name. For permutations of degree $k$ a group operation takes $O(k)$ array operations on $O(\log(k+1))$-bit entries. Signed representatives with a fixed lower bound on absolute value need $O(E+1)$ crossings per slot by adding or subtracting periods. Any further constraints on representatives are separate. This is deterministic and exact, with no list of the homomorphisms as input.

Equivalently the two exteriors, and likewise the two fillings, have isomorphic quotients by the normal closure of all powers $g^E$, identifying the marked words. Apply the tuple argument to the canonical projection on each side, taking the other side's homomorphism into that quotient. Factor through its exponent quotient. Both composites fix the generating top tuple. This neither requires the quotients to be finite nor gives an isomorphism of the unrestricted groups.

## Simultaneous degrees

For $1\le j\le k$ every element of $S_j$ has order dividing $E_k=\mathrm{lcm}(1,\ldots,k)$ by its cycle decomposition. Use a single $2E_k$ for all, also valid for their products. For $d\ge1$ the ratio $E_{2d}/E_d$ divides $\binom{2d}{d}$. Every contributing prime has just one new power in $(d,2d]$, supplying at least one carry in the factorial valuation formula. Iterating over powers of two gives $\log_2 E_k\le 4k$. Repeated gcds compute it with $O(k)$-bit integers. Thus for fixed $c$ and $k\le c\log(N+2)$ in source size $N$, the period and literal expansion of polynomially many slots are polynomial in $N$. The degree bound is chosen independently of the marks.

## Scope and attribution

The [opening probe](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/programs/geometric-complexity/PROBES.md#L46-L50) suggested iterating the color period $E$ times. Equation (1) saves that factor. The [archived plat transfer](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/high-distance-cover-transfer.md#L5-L25) already has the same color period and common top tuples. [The positive full twist](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/odd-permutation-cover-cutoffs.md#L35-L43) also appears in the archive. The use here is ordered transport with both signs, preferred basing and explicit substitutions for the actual surgery.

The exponent quotient mechanism is known. See [Dąbkowski and Przytycki, v1, proof of Theorem 1.6](https://arxiv.org/pdf/math/0309140v1#page=5) on surgery in a double branched cover and [Gilmer, v6, Proposition 2.8](https://arxiv.org/pdf/math/0612282v6#page=6) on weak congruence of closed manifolds. The local argument above works directly in the exterior and gives the actual dictionary. Priority of the combined statement remains open. This proof is independent of a bridge bound, hyperbolicity, particular input constructions and any count of their actions.
