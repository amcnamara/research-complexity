# Allowing other times and changed equations

**PRIOR · compare · extension.** This strengthens [the obstruction](adaptive.md) in two ways. First, the local data can involve past or future directions and incomplete systems of equations. Second, the common cache can choose each measurement of the hidden switches using earlier answers. The two-direction result below permits **unlimited lookahead** within the payload map. It includes one arbitrary extra direction per request, even changing adaptively with the public data at every request. The physical lower bound then loses only two logarithmic factors.

## A common adaptive transcript

Use [the same hypotheses](adaptive.md#quantifiers-and-price), with the following additional allowances. After seeing $z$ and the trial seed, allow a common decision tree with up to $`l=\lfloor d/(12b)\rfloor`$ successive linear queries about $x$. Give the resulting transcript to everyone. For fixed $z$ and seed this must be **one transcript for the whole prefix trajectory**, independent of the chosen demand and parity question. It may choose the local predictors, their addresses and their groups. We keep the demand basis rule fixed as in the earlier model. For request $`e=(i,j)`$ let

```math
   w_e=a_i(c_{ij}),\qquad
   w_e\in V_e\le\mathbb F_2^{2d},\qquad \dim V_e\le b.
```

Apart from the transcript, its whole record must still be predictable from $`F_x|_{V_e}`$ with the earlier error guarantee. The group $`V_e`$ need no longer be a graph of current images. We give two conditions below which separately suffice. Additional interaction is still at most $`d/4`$ bits per continuation, with arbitrary computation. The address and source rules permit arbitrary reuse of each physical wire.

For fixed public data, each leaf is an affine slice determined by the actual path's linear forms. A second word giving the same answers on those forms reaches the same leaf, by induction on the depth. Condition also on the reached leaf. Uniform $x$ stays uniform on this slice. For both record and decision errors take conditional error averages first at this level. The same Markov and union calculation gives simultaneous accuracy except on measure $`O(n^{-8})`$ of the public data and leaf. There is no multiplicative charge for a union over all leaves.

To see why the [cache argument](adaptive.md#intersections-with-the-cache) applies, fix the forms on that path as $L$. Conditional on their values, the two restricted maps are still independent given the intersection of their augmented spaces of observations. Extend the path forms to an independent list spanning this intersection before extending it to each side. The independent remaining forms are uniformly distributed even after fixing the values on the path. Thus the modal predictor has the same bound conditional on the leaf. For the parity calculation, before fixing cache values use the **fixed maps for this leaf**, extended as linear maps to the whole space. On the whole space, revealing the old intersections and the suppressed directions leaves dimension at least $`d-6bl`$. Restricting to the leaf adds at most $l$ linear conditions. This gives the same $`5d/12`$ lower dimension on every nonempty further slice. The array estimate held for every $L$. No independence between the reached leaf and the hidden word was assumed. Consequently each request with

```math
          w_e\notin\sum_{f\ \mathrm{already\ charged}} V_e\cap V_f
                                                                    \qquad (9)
```

still needs $`d/6-2`$ fresh physical sources. Charges do not depend on the parity query or on the remaining hidden bits after taking the leaf.

## Two directions with no time restriction

Take $`b=2`$ and any demand bases fixed before $z$. There is **no** restriction on the second direction, which may use any of the $`2d`$ coordinates, past or future. With the cache and interaction just specified,

```math
                             s=\Omega(P^3/\ell^2).                 \qquad (10)
```

Take $`r=\lceil\log_2(d+1)\rceil`$ and use times spaced by $`H'=8r^2`$, starting at $`H'`$. There are $`m_0=d\lfloor d/H'\rfloor`$ requests on this grid. With probability tending to one over $z$, **no** nonempty set of at most $`2r`$ of the demanded directions sums to zero. Indeed fix a candidate set. At its latest time the sum $c$ of the names used at that time is nonzero by independence within the basis. Projecting the sum of directions onto the last $`H'`$ time positions through that time gives just the corresponding part of $Zc$. [Property 1](matrix.md#two-arrays-of-fixed-linear-maps) bounds the chance of zero by $`2^{-H'}`$. There are at most $`(1+m_0)^{2r}\le2^{4r^2}`$ sets by coding them with padding. Fix a good $z$ and an accurate leaf and seed. The group choices can be completely dependent on these choices.

Greedily add any request satisfying (9) until none remain. Write $q$ for the number charged. Form a dictionary consisting of zero and the nonzero vectors of the charged groups. It has at most $`1+3q`$ distinct entries. Each demand is a sum of two distinct dictionary entries. For a charged demand add zero. For any other demand use (9) with membership instead of exclusion. The union of the intersections contains a basis of their sum, of size at most two since the whole sum is inside that demand's group. Use one or two of these basis elements and pad with zero if needed.

Make one undirected edge per demand between its two chosen summands. Distinct demands give distinct edges and none is a loop. The graph has no cycle of length through $`2r`$ since the demanded sum around any cycle vanishes by pairwise cancellation. Hence it has at most a constant times its number of vertices in edges. Indeed if there were at least six times as many edges as vertices, delete vertices of current degree less than six until a nonempty subgraph of minimum degree at least six remains. Otherwise fewer than six edges per vertex could have been deleted. From any remaining vertex the nonbacktracking paths of length through $r$ give a tree with distinct endpoints, since a repetition yields a cycle of length through $`2r`$. It has at least $`5^r`$ vertices. But the original graph has at most $`1+3m_0\le1+3d^2\lt5^r`$ for large $d$. This is the elementary tree argument for the Moore bound. See also [Alon, Hoory and Linial, Theorem 1](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf#page=2) for the average degree version.

It follows that $`q=\Omega(m_0)`$. Multiplying by the fresh charge proves (10) since $`d=\Theta(P)`$. This argument uses two summands in an essential way. A representation with three summands no longer directly yields an edge whose two endpoints cancel on every cycle.

## Growing groups, including earlier images and limited lookahead

Use $b,H$ of [the strip argument](adaptive.md#quantifiers-and-price). Take any integer lookahead $`0\le w\le d`$. It suffices that each time $i$ uses directions with second half supported through time $`i+w`$. Allow instead the following weaker condition. Use times starting at $H$ in steps of $`H+w`$. At each such time, the projection onto the last $H$ time coordinates up to that time of the sum of **all** earlier tested groups has dimension at most $`R=\lfloor H/16\rfloor`$. It need not vanish. This permits arbitrary additional directions drawn from a common space of dimension $R$ even across distant times. The group dimension restriction still applies at each request.

We can choose the matrix before knowing the lookahead, retaining both earlier array properties. Modify the [strip experiment](adaptive.md#enforcing-a-strip-property-against-matrix-dependent-bases) by allowing each represented column an additional summand from a common $R$-space. Its basis and the extra coefficients together cost at most $`HR+Rd\le Hd/8`$ bits for $`H\le d`$. The logarithm of the number of representable strips is at most $`13Hd/32`$. In the stacked estimate use $`19/32`$ in place of $`23/32`$, giving $`2^{-3d}+2^{-3d^2/16}`$ before the factor $`2^{rH/2}`$ in that argument. Enforce the estimate on **all** consecutive strips of length $H$, at most $d$ choices. This still works with the previously stated basis menus. The time regime in (10) needs only property 1, so it is compatible with these stronger choices too.

The earlier [greedy selection](adaptive.md#force-the-physical-charges) now subtracts the sum of all older-time contributions in the projected space as the extra summand. The contributions from the same time still use at most $b$ pieces from the chosen groups there. If there were fewer than $`d/(4b)`$ charges at that time the strip would therefore have the forbidden representation. There are $`1+\lfloor(d-H)/(H+w)\rfloor`$ such times, yielding

```math
              s+n+2=\Omega\left(\frac{d^3}{b(H+w)}\right).          \qquad (11)
```

Thus $`b=P^{o(1)}`$ and $`w=P^{o(1)}`$ still require $`P^{3-o(1)}`$ physical gates. At $`b=\Theta(\ell)`$ and $`w=O(\ell^2)`$ this is $`\Omega(P^3/\ell^6)`$. Having only a few extra projected directions at each request, without control of their **joint** contribution across the earlier groups, would not prove the dimension condition.

## Which changes of projection this includes

The [triangular prefix](matrix.md#prefix-and-suffix-columns) has a convenient parametrization. Use $`\xi=(\kappa,\chi,\beta,c,s)`$ for the top coordinates and the four projected blocks $`X,B,A,S_{[i]}`$, extending $s$ by zero to length $d$. The frontier word $Y$ and the remaining $S$ coordinates of its unique enabled image are

```math
 \begin{aligned}
        v&=D\,\mathrm{diag}(z)(\beta+Ec),\\[0pt]
        Y&=U\,\mathrm{diag}(x)\big(\chi+G(c,s+\Pi_i v)\big),\\[0pt]
        S_{\gt i}&=v_{\gt i}.
 \end{aligned}
```

Indeed the name coefficient is $c$, the second switch coefficients are $`\beta+Ec`$ and the time coefficients are $`s+\Pi_i v`$. This fixes the first switch coefficients by the $X$ equations. The leading units adjust the prescribed $`\kappa`$. The unlisted components of the image are zero. The demand $`\xi_e`$ has only the appropriate name component nonzero.

For a specific application consider any collection of changed equations per request on these full prefix images. One such system takes the form

```math
                A\xi+\mathrm{feedback}=A\xi_e+\mathrm{offset}.
```

The map $A$ is linear and fixed given the public data and leaf. Allow the feedback to depend on image coordinates, including $Y$, and on fixed or ranged auxiliary bits. Require both feedback and offset to lie in some known subspace $T$ of the codomain. They need only be evaluable from a candidate image and the allowed data. Every feasible name has

```math
       \xi-\xi_e \in A^{-1}T,\qquad
       \dim A^{-1}T\le\dim\ker A+\dim T .
```

This follows by subtraction and rank-nullity on the preimage. Permit multiple systems, candidates, equations, auxiliary lists and label maps as long as all the preimages of the perturbation spaces together span a space $J_e$ of dimension at most $`b-1`$. For each $`\chi`$ arising from $J_e$ require $`\chi=G\nu`$ for some $`\nu`$. This includes arbitrary changes just in the other blocks. The chosen $G$ is injective. For $`b=2`$ place no further restriction on $`\nu`$. For (11) it suffices that these lifts be supported on the first half and the time coordinates through $`i+w`$. The collective low-dimensional exception just proved is also allowed.

On $`\mathrm{span}(\xi_e)+J_e`$ the map $`\xi\mapsto\nu+(c,s+\Pi_i v)`$ is linear given $z$, using $`\nu=0`$ at the demand. Its image $`V_e`$ has dimension at most $b$, contains $`w_e`$, and meets the indicated support condition in the second setting. In the first setting one can use (10). The whole collection of range tests, empty or nonempty fibers, two-sign tables of measurements and labels is a function of $`F_x|_{V_e}`$ and public data including the leaf. For every candidate its image can be read from those data by the displayed equations. This proves locality even for joint functions of **all** these tables. It is an information argument. No circuit is given tables of unknown images. Any sources actually used still count.

In particular a single erased name equation or a rank-one feedback on otherwise invertible name coordinates fits the two-direction bound when its possible shift has this lift. Both can vary across times. For a scan tracking many ranks and names, a demand that additionally needs large collections of unrelated offset directions, original preimage coefficients, or extensive interaction with earlier gates falls outside this argument. A partial output whose omissions themselves encode extra hidden data is also outside unless its entire used record satisfies the specified prediction bound. We impose no assumption of uniqueness of the perturbed fiber, but the low-dimensional containment is essential to this application.

## Controls

[Views.lean](Views.lean) checks transcript leaves, localization and the dimension estimate. [Cycles.lean](Cycles.lean) checks the last-time isolation and the zero sum of a permuted sequence of endpoints. [views.py](views.py) checks 65,536 transcript pairs, 96 size settings and 36,864 changes of projection. There were 6,912 empty, 9,216 singleton and 20,736 multiple-answer results. All 32,544 repeated local inputs reproduced the entire set. [edges.py](edges.py) uses a six-edge cycle without shorter relations and a four-edge cycle from two identical time increments on the relevant names. Across 4,464 order and direction tests there were 21,950 charges and 4,546 shared demands, including 976 without the direction already in the dictionary. It verifies the two-summand representation and parity of the odd endpoint set on every shorter edge subset. The general estimates and their circuit applications are hand proofs.
