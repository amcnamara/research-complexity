# How a second compatible pair can appear

This is the independent uniqueness test for `l2-check-unique`, on the projection in the [supervisor calculation](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md#use-the-encoding-network-on-slopes). I froze the even-mask test before seeing this calculation. I knew earlier affine, projection and transcript arguments. The model below is over the binary field throughout.

## Count even pairs first

Take a connected simple four-regular host with fixed odd charge $c$. For nonempty lists, the global set $G$ of pairs $`(s,r)`$ obeying the local equations before imposing oddness is linear. Given a slope vector $s$, each $`r_u`$ is forced by evaluating on one tuple at $u$. Put $`\pi(s,r)=\sum_u r_u`$. When an odd pair exists, its translates by the even kernel of $\pi$ are exactly the odd pairs. Consequently a single odd pair requires $`\dim G=1`$. If $`\dim G=b`$ and $\pi$ is nonzero there are $`2^{b-1}`$ odd pairs.

Every such odd pair covers **all** enabled tuples using common tables. Give edge $e$ the entries $`p_e,p_e+s_e`$, choosing $`\partial p=c+r`$. For each vertex in the even support of $`c+r`$ add a path to one fixed root. The root receives precisely its prescribed bit too. Conversely any covering tables give $s$ by differences and $`r=c+\partial p`$ by their first entries. Toggling offsets on a cycle changes the tables without changing the pair. No coherent row can occur at an odd pair, since its sum of local equations would have left side zero. These arguments allow every placement of the public odd charge, including outside all copies.

## Test the primal and the dual separately

Write $M$ for a binary full row rank matrix with $R$ rows, and $x$ for a set of labelled columns. Fix coordinate $i$ only after choosing a row basis. Use a deterministic acyclic linear network for $`M^{\mathsf T}z`$. Give every input its own outgoing signal and every output its own test site. Use degree-three forks for repetitions and eliminate dead computations. A zero column can use a zero source. A relay may occupy any internal vertex of an edge subdivision. At any site ignore every unused incidence in the **address** rule, including edges crossing between copies. The following table applies just to the used legs. All address bits on other legs vary independently.

| Site | Address constraint | Slopes giving a constant dot product |
|---|---|---|
| Source $j$ | Bit equal to $`[j=i]`$ | Arbitrary bit |
| Zero source | Free | Zero |
| Relay | Two bits equal | Two slopes equal |
| Fork | Three bits sum to zero | Three slopes equal |
| Binary addition | All three bits equal | Three slopes sum to zero |
| Terminal $j$ | Free for $`j\in x`$, zero otherwise | Zero for $`j\in x`$, arbitrary otherwise |
| Idle | None | All zero |

The last column follows by changing a basis of directions of the displayed affine list. In particular a free spare address kills its slope. Every local codimension is at most two on four bits, so the list size is at least four. At terminals the eight tuples with used address one have indicator $`x_j`$ and the other eight are constant one. All other ports are constants. No test or negation is needed to implement the substitution.

**Primal check by running the wires backward.** Choose terminal addresses $\lambda$ supported in $x$. At a fork send back the sum of the two returned bits, at an addition return the outgoing bit on both inputs, and at a relay return it unchanged. These are exactly the address constraints, with uniquely determined earlier bits. Zero sources accept every returned bit. The signal returned to the $R$ genuine sources is $`M\lambda`$. Indeed the dot product of the signals with the returned bits is preserved when passing each site, and $`\lambda^{\mathsf T}M^{\mathsf T}z=(M\lambda)^{\mathsf T}z`$ for every $z$. Thus coherence is equivalent to $`e_i\in\mathop{\mathrm{span}}\nolimits M_x`$. At full rank it holds for every $i$. Set spare addresses to zero simultaneously. The resulting host input contains an entire coherent row, enough for acceptance under the original upward promise.

**Dual check by running forward.** The slope at each source is a component of $z$. The last column forces every successive signal and imposes $`(M^{\mathsf T}z)_j=0`$ for $`j\in x`$. Every such $z$ extends, and distinct choices differ on an actual edge. The only possibly nonzero right side is $`z_i`$ at the shifted source. Hence the contribution to $G$ is isomorphic to $`\ker M_x^{\mathsf T}`$, of dimension $`R-\mathrm{rank}(M_x)`$. A zero coefficient or a repeated column adds no freedom. A closed, independently circulating relay loop would violate acyclicity. Every inserted relay lies on one specified open path. Wires of the unused graph, including cycles, have slope zero.

For disjoint copies the product has dimension equal to the sum of the deficiencies and sign equal to the sum of their selected bits. A hyperplane missing $`e_i`$ has a one-dimensional annihilator whose nonzero element has bit $i$ equal to one. It gives exactly one odd pair when all other copies have full rank. That promise applies to the **input itself**, even if its containing Bob word admits other choices. A coherent block missing rank by one while spanning $`e_i`$ has a nonzero even pair and doubles the count. Two simultaneously failing hyperplanes also give two odd pairs. Full rank of every saved block and of the unused all-enabled blocks is essential here. Requiring arbitrary coherent replacements would break this proof.

## Recover total rank from the partial tests

Here is a zero-set proof of the step from partial tests to a total monotone computation. For a nonzero $z$, let $`Z(z)`$ be the zero columns of $`M^{\mathsf T}z`$, meaning the labels of its zero entries. For any deficient $x$ choose a nonzero $z$ with $`x\subseteq Z(z)`$ maximizing $`|Z(z)|`$. If another nonzero $w$ annihilates all of $`Z(z)`$, maximality gives equality of zero sets. Binary words are determined by their zero sets, and full row rank gives injectivity. Thus $`w=z`$. The enabled set $`Z(z)`$ has rank $`R-1`$. For any $i$ with $`z_i=1`$ its span misses $`e_i`$. This remains true for labelled duplicates and zero columns.

Now take one monotone test per coordinate accepting full rank and rejecting the required hyperplanes, allowing arbitrary answers elsewhere. The corresponding test rejects $`Z(z)`$ and therefore rejects $x$. Their conjunction recognizes full rank. This reasoning applies only **after** extraction. If every test has size at most $s$, a binary conjunction costs at most $`Rs+R-1`$ including all tests. The argument needs no gate sharing across different tests.

## Verification

[Unique.lean](Unique.lean) passed Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The printed axioms of `evenTest` are `propext` and `Quot.sound`. Those of `extend`, `coordinateAll` and `oneOdd` also include `Classical.choice`. The first lemma checks the translation by an even pair in an additive group. The next two check the maximal zero-set extension and the conjunction under injectivity, detection and monotonicity. The last checks uniqueness in a finite product with one active nonzero word of sign one and all other factors zero-only. The graph interpretation, linear algebra supplying the hypotheses, cost and subsequent asymptotics are hand arguments.

Run `python3 -B pairs.py` from this directory. The [independent finite test](pairs.py) constructs a connected simple four-regular graph with 33 vertices, 66 edges, two subdivided networks and five exterior vertices. Its matrix has columns $`e_1,e_2,e_1+e_2,e_2,0`$. It obtains every local equation by testing all 16 masks against the actual allowed addresses, checks the spare coordinates, enumerates all $`2^{12}`$ used wire strings in each copy and takes products of the complete resulting pairs, keeping their actual right sides. The same enumeration checks coherence because every spare address can be zero. It tests both target choices and all ordered pairs of column sets.

| Number of odd pairs | 0 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|
| Inputs | 1,160 | 480 | 320 | 80 | 8 |

All 480 unique cases pass the common-table test for all 33 singleton charges and one charge of weight three, giving 16,320 checks. These are examples. The path argument covers all odd charges. A separate mutation requires equality on the two cycle incidences at each of five otherwise idle vertices. Each such list still has eight tuples. The previously free exterior cycle now contributes two even choices, so it destroys uniqueness on every previously unique input. This also shows why simply fixing spare addresses, as in the [older closure projection](https://github.com/amcnamara/research-complexity/blob/6deaff91df3926bfde60f5a72becebff2ea52d1a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md#a-fixed-projection), is unsafe here.
