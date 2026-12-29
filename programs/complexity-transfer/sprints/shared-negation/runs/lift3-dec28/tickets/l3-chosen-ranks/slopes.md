# Testing many hidden rows without exposing their choices

Fix the [ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), its vertex labels, split trees, request order, matching and constants. Keep the singleton charge at the first core vertex. Write $v$ for the order, $P=16v$, $`\ell=\log_2 P`$. On every superset of a coherent binary edge assignment require acceptance. On every subset of a column of common edge tables obeying the vertex parity requirements require rejection. Both closures are full. A port $`x_{ia}`$ enables tuple $a$ at vertex $i$.

Here is a positive test once some rows are supplied in both signs. The [one selector](selector.md) obtains those signs and all needed counters internally. Its purpose is to make the signed work insensitive to changes at **every** new test copy, even with arbitrary old demands in the other copies.

## What the visible rows say

Reject an empty row by a positive nonempty guard on the final answer. Put

```math
 B_{ia}=x_{i0}\land x_{ia}.
```

Call a vertex known if its zero tuple is enabled and omitted otherwise. The known lists and both sets of names are specified by $B$. In this note allow both signs of $B$, and only positive uses of omitted ports unless explicitly recovered. Let $`K=\lfloor 3\ell\rfloor`$.

Give the physical edges binary slopes $`s_e`$. At a known vertex require that every enabled tuple has zero scalar product with the incident slopes. These homogeneous equations define a binary space $U$. At an omitted row the two local parity values are offered according to its enabled tuples. For a supplied $`s\in U`$, require that **some** choice of these values has even total. Each value flag is an OR over the appropriate tuple ports. Two running parity flags implementing XOR of sets of possibilities suffice. This is positive in all omitted lists, including when the coefficients are given with both signs. Any coherent assignment passes, since every edge contribution occurs twice.

On a negative, write its two-entry edge tables as $`p_e+s_e a`$ in the binary field. The vertex equations are constant on the enabled tuples. At each known vertex this constant is zero by the all-zero tuple, so the slopes belong to $U$. The constants sum to one since the offsets cancel and the charge is odd. This particular slope therefore fails.

## Few varying bits

One version uses all edges together. At each omitted row pick one anchor tuple and consider the span of differences to that anchor. Suppose the sum of the dimensions is at most $K$. A slope in $U$ fails the parity test if it annihilates those differences and gives total one on the anchors. On a negative these at most $K+1$ binary linear conditions have a simultaneous solution. Consequently at least $`2^{-(K+1)}`$ of $U$ fails. This count allows dependent constraints and a zero-dimensional visible space.

Choose a fixed linear surjection from a binary seed space of dimension $2v$ onto $U$ for each $B$, by a fixed order of elimination. Use the same list of

```math
 m=\left\lceil 8(P+1)2^{K+1}\right\rceil
```

seeds for all inputs. Uniform independent seeds miss the failing set with probability at most $`\exp(-8(P+1))`$ for any one required word. The union over all $`2^P`$ possible words still leaves a list with no misses. Hardwire that list and AND the parity tests. It is exact on the stated part of the promise with **zero error**. No random coins are given to a circuit. Even when the dimension premise fails the test never rejects a positive.

## Arbitrarily many small components

There is a separate version with no bound on the sum over components. At each omitted row and incidence test whether both bit values occur. Call such an incidence varying. Use the component version only if no omitted row has two varying incidences. Each nonempty omitted list is then the product of its incident bit lists. This premise is automatic for the tests below and is checked on general inputs.

Partition the physical **edges** as follows. Join two edges when some enabled tuple at a known row has one on both. Take connected components, allowing isolated edges. A homogeneous equation at a known row is contained in one component, so $U$ is the direct sum of the resulting spaces. This partition uses $B$ alone. At component $C$ let $`h_C`$ count its varying omitted incidences.

For a coherent word every test using a slope supported on one component passes. On a covered negative, restrict the failing slope to each component. Each piece still belongs to $U$. At a varying omitted incidence the original slope is zero, as witnessed by the two tuples differing there alone. Thus each restricted slope is still constant on every omitted list. Some piece has odd sum.

* If $`h_C\le K`$, use the same seeds projected onto $C$. The map onto its slope space is still surjective. At most $`h_C`$ zero conditions on varying positions and one odd equation suffice. The preceding union bound covers both versions and all components because $`(1+2v)2^P\exp(-8(P+1))\lt1`$ eventually.
* If $`h_C\gt K`$, the [selector](selector.md#recovering-the-omitted-data) supplies both signs of every incident bit list used in that component. Test directly whether its slope space contains a slope zero on these varying positions with odd sum on the fixed one positions of the omitted rows. Require that no such slope exists. This is binary linear consistency. It uses the recovered signs only for the component in question.

AND all the required tests. The argument proves both signs even when one component uses the short list and another uses the direct test. The full circuit need never identify the original test copies or the placement.

## Physical price

All row tables have constant size. Given both signs of $B$, connectivity and a canonical least edge per component can be computed with $`O(P^3)`$ gates by successively allowing intermediate vertices. Use one representative slot per edge and ignore unused slots. A binary matrix with $O(P)$ rows and columns suffices for the homogeneous equations, the individual consistency tests and all fixed-order basis computations. Echelon insertion, followed by solving for all free columns, uses $`O(P^3)`$ gates per matrix using both polarities. For instance, [the reviewed row update](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#direct-gate-check-for-the-projection) uses one stored row per pivot, with a conditional XOR per position. Back substitution computes each pivot as the XOR of later entries with their supplied coefficients. Both output polarities use AND and OR by De Morgan's laws. A complement is obtained by swapping two existing signs only where both have been paid for.

Use one global basis, multiply each seed by it with $`O(P^2)`$ gates and zero its entries outside each selected component. The parity flags cost $O(P)$ gates per component per seed. With $O(P)$ components the total is $`O(P^4+mP^2)=O(P^6)`$ in addition to sign recovery. The same size bound works with any $`K\le3\ell`$. More generally this charge is $`O(P^4+P^3 2^K)`$, so the choice of a positive constant times $`\ell`$ gives a fixed polynomial degree. All these tests are on the same input. Separate membership computations for the two signs are unnecessary.
