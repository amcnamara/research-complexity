# One bank with small rectangles and high actual rank

**A single fixed observation list on a family with linear-size ordinary separators.** We can simultaneously achieve the following on the [selectable-path prints](../bit-shared-transcripts/routing.md#masks-that-select-comparisons-after-any-cut) at `7a930354fed7352b06bd7f8dafb15929da95c900`.

* There are $r$ data positions and $`n=\Theta(r)`$ total parameter positions, one literal each. The probes use $`O(r)`$ linear preprocessing wires, $`O(r)`$ products and free linear combinations, with $`t=O(r/\log\log r)`$ complete ternary answers. They are nonadaptive.
* The doubled bank graph meets the full capacity test. On the post-cut data blocks the numerical prices (2) and (3) of [the rank argument](price.md) can allow bond one even with arbitrary centres and directional decompositions.
* Across **every** cut of the entire parameter cube, every constant-transcript rectangle has a side of size $`r^{o(1)}`$. This includes all responses and all raw positions of the print.
* Nevertheless if the leaves may choose any binary tree per history and any completion on its unreached entries, the actual bond must satisfy

```math
\log_2 D=\Omega\bigl((\log_2 r)^{5/4}\bigr).
```

The full print length is $`N=\Theta(r\log r)`$, so this is superpolynomial in $N$. The global rectangle ceiling is stronger than a ceiling on just the product used for a rank witness. The rank conclusion survives arbitrary use of these responses and up to $`\lfloor a/64\rfloor`$ extra adaptive trits whose joint dependence on the special data factors through at most $`\lfloor a/64\rfloor`$ additional ternary linear forms along a fixed history. This extra allowance includes some new products, as specified below. Replacing all observations with arbitrary new ones is a separate quantifier. In particular this construction deliberately leaves some sublinear information unread that another design could obtain.

## A member of the earlier wiring family

Let $r$ be a sufficiently large power of two. Use

```math
l=\log_2 r,\qquad a=\lfloor l^{3/4}\rfloor,\qquad
M=2^a,\qquad b=3\lfloor\sqrt l/3\rfloor,\qquad d=8a .
```

Designate $M$ data sites as special. In the superconcentrator we can arrange that **any prescribed matching** of these inputs to these outputs can be routed by a fixed set of fewer than $`5M^2`$ reserved edges. This only concerns the special terminals. The rest still have the general linkage property without prescribed partners.

Here are the choices within the [previous recursive construction](../bit-shared-transcripts/routing.md#masks-that-select-comparisons-after-any-cut), including the same degrees. For the first $a$ levels, use two of the ten outgoing choices into the recursive half to build $M$ disjoint binary trees from the special inputs. At level $j$ they need $`M2^j`$ terminals out of $`r/2^j`$, possible since $`M^3\le r`$. Use the reversed choices on the output side. On undesignated vertices the two choices are arbitrary. The remaining eight random choices per vertex suffice for the required matching into each recursive half. At a level of size $q$, the union bound for $`j\le q/4`$ sources mapping into $j$ destinations is at most

```math
\bigl(2e^2(2j/q)^6\bigr)^j .
```

The sum is below one since $`2e^2/64\lt1/4`$. At the bottom of the reserved trees label each input leaf by the input and intended output, and each output leaf by the output and intended input. In one direct permutation link $`(i,j)`$ to $`(j,i)`$, extending this bijection arbitrarily to the rest. The other 31 permutations suffice for the two-quarter property since $`4^q(3/4)^{31q/4}\lt1`$. Choose all other levels as before. The reserved trees on the two sides use $`4M(M-1)`$ edges together. The specified permutation portion uses $`M^2`$. Activating just the routes of a prescribed matching gives disjoint paths. All other enables may be zero.

Use exactly the same printed clock and the same required bit as in [the previous compilation](../bit-shared-transcripts/routing.md#compiling-this-circuit-into-the-print). Every parameter assignment is promised. An ordinary Boolean separator simply propagates the gated signals, compares tested outputs with their data and takes the conjunction. Every wire to a receiving gate counts once and the total is linear, including the reserved part. No reconstruction of a matching is required of the circuit.

## Orthogonality on the special sites

There exist binary labels $`u_i\in\mathbb F_2^d`$ on the $M$ special sites with both properties below.

1. If every label of one set is orthogonal to every label of another, some set has fewer than $`32a`$ sites.
2. The real symmetric matrix $`H_{ij}=(-1)^{u_i\cdot u_j}`$ has operator norm at most $`2M^{3/4}`$.

Choose independent uniform labels, allowing repetition. In the first property the dimensions of the two spans sum to at most $d$. There are at most $`2^{d^2}`$ subspaces by listing padded generators. The probability that any subspace of dimension at most $`d/2`$ contains labels of at least $`32a`$ distinct sites is at most

```math
2^{d^2} M^{32a} 2^{-16ad}=2^{-32a^2}.
```

For the second property, expand $`\mathbb E\,\mathrm{tr}(H^4)`$. For four distinct indices $`i,j,k,v`$ the summand has expectation $`2^{-d}`$ because its sign is determined by $`(u_i+u_k)\cdot(u_j+u_v)`$ on independent uniform binary vectors. At most $`6M^3`$ terms have repeated indices and each is bounded by one. Thus the expectation is at most $`7M^3`$. The fourth power of the norm is bounded by the trace, so the two properties hold jointly with positive probability. Fix the labels once, independently of every tree.

### Keeping several routings at one leaf

Choose $`J=2^{\lfloor a/8\rfloor}`$ independent uniform perfect matchings of the $M$ sites, independently of the labels. We need two further properties of the joint choice.

* For every partition with at least $`M/3`$ sites per side, all but at most 4095 of the matchings have at least $`M/1024`$ crossing pairs with orthogonal endpoint labels.
* In each matching the compatibility matrix $K$ on pairs, defined below, differs from the constant $`1/16`$ matrix by an operator of norm at most $`M^{4/5}`$.

For the first property, condition on labels satisfying the norm bound on $H$. Between any two disjoint sets of size at least $`M/5`$ the fraction of orthogonal pairs is at least $`1/3`$ for large $M$. Indeed the average sign has absolute value at most $`2M^{3/4}/(M/5)`$. For a fixed partition and any 4096 specified matchings, expose $`M/16`$ pairs of each of those matchings in turn by taking a uniform unmatched vertex on the first side and its uniform unmatched partner. This is deferred sampling of a uniform perfect matching. Throughout, each side still has more than $`M/5`$ unmatched sites. The conditional probability of an orthogonal crossing is at least $`(1/5)(1/3)\ge1/32`$. The total successes dominate a binomial random variable of mean $`4096M/512=8M`$. If all those matchings failed the threshold, fewer than $`4M`$ successes would occur. The lower-tail probability for half the mean is at most $`\exp(-M)`$, summable over the at most $`2^M J^{4096}`$ choices at large $M$. This gives the first property.

For the second property fix the matchings first and use the unconditioned independent labels. Within one matching, write $`w_e=(u_{e,1},u_{e,2})`$ for the ordered pair of endpoint labels, ordering by site index. These vectors are independent uniform on $`\mathbb F_2^{2d}`$. Put $`K_{ef}=1`$ if all four inner products between the labels of $e$ and $f$ vanish, and zero otherwise. In real arithmetic,

```math
K_{ef}=2^{-4}\sum_{T\in\mathbb F_2^{2\times 2}}
             (-1)^{w_e^\top (T\otimes I_d) w_f}.
```

For each nonzero $T$ let $G$ be its sign matrix. Expand $`\mathbb E\,\mathrm{tr}((GG^\top)^2)`$. With four distinct pairs the expected summand is at most $`2^{-d}`$ since the exponent is the bilinear form with matrix $`T\otimes I_d`$ on two independent uniform differences and has rank at least $d$. The repeated-index terms are again bounded by $`6M^3`$. By the fourth-moment bound, the probability any of the $`15J`$ matrices exceeds norm $`M^{4/5}`$ is at most $`15J\cdot7M^{-1/5}=o(1)`$. The zero matrix $T$ supplies the constant term. The sum of all failure bounds, including the earlier $`7/16`$ and the matching failure conditional on good labels, is below one. Fix jointly successful labels and matchings. No independence across different matchings' compatibility matrices is required.

Orient each matching once from the smaller index to the larger in each pair. Its activation pattern on the reserved enables and special test switches activates exactly the corresponding disjoint routes and tests their outputs. Also designate $J$ distinct test switches outside the special sites as markers, one per matching. Include in each pattern the single corresponding marker. It tests a zero data bit against a zero output on the product used below, so the bit there is unchanged. Let $L$ be the ternary linear span of the $J$ patterns including their marker coordinates. It has dimension $J$ since their projections onto the markers form the identity.

## What the bank reads

Partition the parameter positions into three parts. Let $x$ denote special data, $v$ the reserved edge enables, special output test switches and marker switches, and $z$ every other parameter. Regard words on each part as extended by zero on the others. In particular $`x+z`$ is only wiring with zeros on $v$. Use all of the following trits.

1. Reveal a basis of linear tests on $v$ with common kernel $L$, using $`O(M^2)`$ trits. These are free linear combinations. Even direct evaluation costs only $`O(M^4)=o(r)`$ wires. Also reveal all unordered products of distinct marker bits. For each unordered pair of different special sites with $`u_i\cdot u_j=1`$, reveal the product $`x_i x_j`$.
2. Take the simultaneous [quadratics](rectangles.md#reduce-the-question-to-bilinear-maps) $Q$ on $n$ positions, with $`h=b`$. Reveal both $`Q(z)`$ and

```math
Q(x+z)-Q(x).
```

This expression vanishes at $`z=0`$ even though it tests mixed differences between $x$ and $z$. The products used to form the two terms are private.

3. Reveal the [square combinations](control.md#two-frequencies-for-each-large-block) on $z$ only, using the same encoder as for $`Q(z)`$. Include the sum of squares of that encoder's outputs as before. Thus these extra trits vanish at $`z=0`$.

Here $`b\le(\log_3 n)/4`$ eventually. Three encoder evaluations and the sparse product banks plus the additional squares all have linear total wires and products. The additional $`M^2=r^{o(1)}`$ terms fit in the budget. We can take exactly the stipulated number of dense mixing rows in that construction, so $`t=\Theta(r/\log\log r)`$. Listing the free final mixing costs $`O(rt)`$ ternary coefficients and direct evaluation takes $`O(rt)`$ arithmetic operations. Only the complete trits are visible. The fixed list determines the same observations for every tree.

### The two numerical tests

The encoder on $`x+z`$ sees all data, so the [capacity argument](control.md#a-circuit-whose-shared-linear-signals-suffice-for-capacity) gives full capacity between any two disjoint sets of data sites. Every symbol feeds products on the sparse matchings. The test concerns the particular charged graph, without a claim that every equivalent implementation has this property independently of the required answer.

On any two disjoint data sets of size $k$, if $`k\le4t`$ the support loss in (2) and (3) alone permits $`D=1`$. Otherwise remove the special sites and retain $`k'\ge k-M`$ on each side by trimming to equal sizes. We have $`k'/k=1-o(1)`$ uniformly since $`M=o(t)`$. The good plane on $z$ gives [inequality (4)](control.md#every-decomposition-in-the-price-passes) on this smaller block. Any centre and directional decomposition restrict, and ranks do not increase. Hence with $p$ directional terms the log of the cost in (3), even using one frequency, is at least

```math
p H_2(1/3) + (\log_2 3)(0.66 k'-p/2) \gt k
```

eventually, and similarly for (2) with $`p=0`$. These estimates concern the numerical prices on the original $k$-site blocks. We next bound actual rank by a different restriction at much smaller scale.

## No large rectangle even on the full family

Take a nonempty constant-response rectangle on any cut. There are at most $`J+1`$ possibilities for $v$. They lie in one coset of $L$, within which the markers determine all of $v$. If any marker product is one, the set of endpoints of nonzero products is exactly the set of active markers. Otherwise at most one marker is active. Pin a most frequent row projection and a most frequent column projection of $v$. This reduces each side by a factor of at most $`J+1=r^{o(1)}`$ and retains a rectangle. Let the two linear difference spans of its parameter vectors over $`\mathbb F_3`$ be $U,V$. Let $P$ project to the $z$ coordinates. By the four-corner difference of $`Q(z)`$, the polar bilinear map $B$ of $Q$ vanishes on $`P U\times P V`$. Thus one of these projected spaces has dimension below $h$, say $`P U`$.

If $`\dim U\ge2h`$, then $U$ contains at least $h$ independent pure $x$ directions by rank-nullity. The four-corner difference of $`Q(x+z)-Q(x)`$ on any such direction $u$ and any $`w\in V`$ equals $`B(u,Pw)`$, so $`\dim P V\lt h`$ as well. Otherwise one side of the rectangle already has size at most $`2^{2h}`$.

A special position varying among the rows must be orthogonal in label to every special position varying among the columns. Indeed their product would vary on the rectangle if probed. By the first label property one side has fewer than $`32a`$ varying special positions. When both projected dimensions are below $h$ that side has size at most $`2^{32a+h}`$. Together these bounds are $`r^{o(1)}`$ on the smaller side. Their scope includes rectangles with either answer on their reached entries.

## A high-rank product after the tree is chosen

Grant all the listed answers from the start. The controller can process them arbitrarily, in any order, so an adaptive scheme using only functions of these answers is covered. We can also allow up to $`q=\lfloor a/64\rfloor`$ new adaptive trits with the following budget. For fixed baseline answers, fixed $v$, $`z=0`$ and a fixed path of earlier replies, the list of new queries along that path, specialized at those replies, factors jointly through at most $q$ linear forms in $x$. The forms and decoding functions can depend on those settings. Only the actual replies, including the granted answers, select the tree. For example, allow $u$ new trits and $p$ new products of arbitrary affine forms with free final linear mixing, $`u+2p\le q`$. Freeze the path. Two operand forms per product and one directly mixed linear part per answer suffice. This remains true if an arbitrary function of the granted answers is added at each step. Intermediate values must stay private.

Take the $J$ settings with $`x=z=0`$ and $v$ one of the patterns. All listed answers are zero, including the marker products. The new replies have at most $`3^q`$ possible leaves, padding early stops. Some history retains $`J/3^q\gt4096`$ patterns for large lengths. The tree at this history is fixed before the proof selects the matching. A cut of the tree has at least $`M/3`$ special data sites on either side, by descending toward a heaviest child. By the first matching property one retained pattern has at least $`M/1024`$ orthogonal crossing pairs. Pin $v$ to that pattern and $z$ to zero throughout.

For each such pair record the coefficient vectors of its left and right sites in all specialized extra forms, in cut order. Keep a most frequent class $S$. Its size is at least $`M/(1024\cdot 3^{2q})\ge M^{0.94}`$ eventually. On any input activating exactly $b$ left sites and $b$ right sites among these pairs, all these forms have their values at zero since three divides $b$. Thus whenever the listed answers are zero on such inputs, the extra replies stay on the same path by induction. This includes the original case of no extra observations.

There are at least $`M^{0.7 b}`$ subsets of $b$ pairs in $S$ whose $`2b`$ endpoint labels are pairwise orthogonal at distinct sites. To see this, from any remaining set $T$ of size at least $`M^{0.9}`$, all but at most

```math
32^2 M^{8/5}/|T|
```

vertices have at least $`|T|/32`$ compatible partners in $T$. Indeed the squared Euclidean norm of the deviation of the count vector from the constant $`|T|/16`$ is at most $`M^{8/5}|T|`$. This uses the compatibility norm bound even for a set chosen after the matching. Pick a good vertex in $T$, keep its compatible partners in $T$ other than itself, and repeat. The remaining size drops by at most a factor 64 each time. Since $`b=o(a)`$, all $b$ steps start with at least $`M^{0.9}`$ choices before excluding the bad vertices, and at least $`M^{0.8}`$ choices afterwards. Dividing by $`b!`$ proves the claim. Orthogonality within pairs uses the definition of $S$ and between pairs uses compatibility.

Index both sides of a product by this collection $`\mathcal X`$ of subsets. The row indexed by $A$ has exactly the left endpoints of $A$ set to one. The column indexed by $B$ has exactly the right endpoints of $B$ set to one. All other data are zero. Every route compares its two endpoint bits, regardless of its orientation. Thus the answer on this product is $`[A=B]`$. The switch tests stay zero, and every quadratic in steps 2 and 3 vanishes. Step 1 gives no nonzero within-side products by construction. Its remaining tests are all zero exactly when every left label in $A$ is orthogonal to every right label in $B$. All diagonals therefore reach this leaf, and the extra replies remain fixed on the entire part passing the baseline tests.

Write $`u_{e,L},u_{e,R}`$ for the labels of the left and right endpoints of a crossing pair in this cut. The binary filter

```math
F(A,B)=\prod_{e\in A,\,f\in B}(1+u_{e,L}\cdot u_{f,R})
```

selects exactly the reached entries. Order each subset locally by pair index to write this as a product of $`b^2`$ factors of rank at most $`d+1`$. Its entrywise product with **any** completion is the identity, so

```math
D(d+1)^{b^2}\ge|\mathcal X|\ge M^{0.7b},\qquad
\log_2 D\ge 0.7ab-b^2\log_2(d+1).
```

The first term has order $`l^{5/4}`$ and the subtracted term has order $`l\log l`$. This proves the claim. [Joint.lean](Joint.lean) verifies the all-pairs filter application as `allPairs` using [the earlier binary filter lemma](../bit-shared-transcripts/Dense.lean). The lemma `freeze` also checks the vanishing of the two contributions to the extra forms within one coefficient class. The three axiom reports, including the imported result, use only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic and wiring arguments, mask and tree choices, global ceiling and asymptotic estimates are hand derivations.

The order of choices is essential. Revealing the entire switch setting could let the tree group the partners of a particular matching. Leaving the span $L$ unrevealed and testing the marker pairs keeps all the routing alternatives at one baseline history while costing at most a subpolynomial factor in the rectangle ceiling. Conversely, a fresh design can reveal **all** special bits and switches in $`O(M^2)=o(r)`$ additional trits. That removes this particular rank witness by fixing its row and column labels. It need not make the rest of the family easy for a tensor representation.

Replay with [the pinned toolchain](rectangles.md#formal-scope).

```sh
ticket="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-bank"
parent="$ticket/../bit-shared-transcripts"
out=$(mktemp -d "$ticket/lean-build.XXXXXX")
export LEAN_PATH="$out:$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true --root="$parent" -o "$out/Dense.olean" "$parent/Dense.lean" &&
 ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$ticket/Joint.lean")
ret=$?
if [ -f "$out/Dense.olean" ]; then rm "$out/Dense.olean"; fi
rmdir "$out"
exit "$ret"
```
