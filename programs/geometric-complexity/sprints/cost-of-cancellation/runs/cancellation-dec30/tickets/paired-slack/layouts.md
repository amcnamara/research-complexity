# All relabeled parity layouts at once

**Main extension.** The [fixed layout](conflict.md) need not be fixed. For each fixed degree bound $\Delta$, there is one $Q$ with $O_\Delta(D)$ lift inequalities such that the exact paired numerical slacks for **all** the following ambient prices together have one nonnegative factorization of width $O_\Delta(D)$. Count $D=n(n+1)/2$. Include all columns $p(x)+q$ with $q\in Q$, so a single preimage can be kept for each choice throughout. Even after taking the best possible $Q$, the width is $\Omega(D)$ for this all-column convention if $\Delta\ge2$.

* Choose disjoint selector and payload labels arbitrarily among $n$ labels. Leave any others unused. Use at least one selector and at least one payload block. In each block take the assignment conflict graph of any connected loopless multigraph on $k\ge2$ vertices of maximum degree at most $\Delta$. The size $k$ can vary by block. Use arbitrary label permutations, even within each local assignment table.
* Penalize each conflict pair by $-\rho$. These include pairs of selectors, pairs across payload blocks and the internal assignment conflicts. All selector-payload pairs have weights zero or $\lambda$ given by an independent menu (4) per selector and block. Use $\lambda\ge0$, $\rho\ge(n^2+1)\lambda$. All other coordinates have weight zero. The support is $\lambda$ times the maximum of $k-1$ over blocks by the [parity argument](conflict.md#which-masks-are-used).

Combining with [every ordered-prefix center](prefix.md) costs $\Theta_\Delta(D\log D)$ on all columns, with $O_\Delta(D)$ negative inequalities. This allows a layout to depend on the factors. There is no per-layout charge. Keeping all ambient **winning faces** would be a stronger test.

## What needs certification

We need conditions on the price sufficient for the bound and including all the tests. They need not characterize the family. We use the [exact gate criterion](mixtures.md#a-linear-test-at-exact-evaluations-of-maxima), so a linear constraint on values computed by homogeneous signed linear operations and binary maxima can be used in the price cone. Each physical maximum costs two inequalities on each side. All nonlinear operations below read the price. A fractional choice of an unobserved permutation might incorrectly certify a row, so we give explicit recovery rules.

Set $\lambda$ to the maximum of zero and the pair prices, and $\rho$ to the maximum of zero and their negatives. Impose zero singles, the relation above, and that each pair price $v$ is in $`\{-\rho,0,\lambda\}`$, by requiring the minimum of its three absolute differences to be zero. All actual tests satisfy these conditions. There is a conflict and a positive menu entry before scaling. A bound $\beta\ge0$ always suffices at $\lambda=0$. In the rest of the argument divide prices by positive $\lambda$. The conflict bit on each pair is $\min(1,\max(0,-v))$ and the reward bit is $\max(0,v)$ in normalized units. Return to homogeneous gates by replacing each constant by its product with $\lambda$. All subsequent signals then vanish at $\lambda=0$.

### Counting operations

Use labels $1,\ldots,n$ and zero as a null address. A bit, an integer address or a packed string of $n$ bits is one real number in normalized units.

* On integers the positive test is $\min(1,\max(0,v))$. Equality, comparison, Boolean operations and conditional selection of a bounded integer cost constantly many gates each. For instance, to keep $v\in[0,B]$ only when a bit $b$ is set, take $\min(v,Bb)$.
* Packing bits as $`\sum_{j=1}^n 2^{j-1}b_j`$ is linear. Unpack from the highest bit down by comparing to the corresponding power of two and subtracting its contribution. This takes $O(n)$ gates. All packed values here come from actual bits at exact height.
* Selecting one of $n$ records by address and reading a constant number of packed fields costs $O(n)$ gates. Compare the address to every index, mask each field, sum and unpack if needed. This still costs $O(n)$ for a whole row of $n$ bits. A scan for a bounded number of neighbors or a predecessor also costs $O(n)$ using integer prefix counts and equality tests.
* Given a bounded-degree graph on the labels and a bounded number of bit strings per label, every label may therefore inspect its entire neighborhood to any fixed radius at total cost $O_\Delta(n^2)$. Scan once for the lists, then use the address operations along bounded paths with repetitions allowed. Pad shorter lists and reject overflow. Evaluate local conditions for every selector at $O_\Delta(n)$ cost per label, since all the necessary strings are present.

Packing uses coefficients with $O(n)$ bits. This accounting charges actual operations, including lookup by an input address. There is no bounded-coefficient hypothesis.

## Recover the groups from a genuine price

Discard labels with no nonzero incident pair. On the remaining labels let $J$ be the conflict graph read from the price. Identify selectors as all labels whose closed $J$-neighborhood equals the closed neighborhood of each of its members. These are exactly the vertices in clique components. Equality is tested with packed rows for every pair. Genuine selectors form such a component, even for one selector. The payload graph is connected and not complete. Each assignment clique is joined to the ones at neighboring vertices by conflicts, and compatible assignments at distinct vertices exist. Distinct blocks are completely joined. Check that the identified selectors form a nonempty clique, that there is payload, that no penalty joins selector to payload, and that rewards occur only between the two roles.

Let $C=(1+\Delta)8^\Delta$, a bound on the closed degree **inside** each genuine block. For payload label $x$ write $L(x)$ for itself and the other payload labels not in conflict with it. These are the closed neighborhoods in the compatibility graph. To recover a block, start with the sets $L(x)$ and make two simultaneous updates. Each update replaces the set at $x$ by the union of the old sets at the first $C+1$ members of $L(x)$, or at all of them if fewer. Include $x$ in the selection first. This costs $O_\Delta(n^2)$ by the packed row operation.

For a source with $k\ge3$, compatibility has diameter at most three. Assignments at different vertices have a common compatible assignment at a third vertex, because its two bundles of edge values can be chosen independently. For two assignments at one vertex first move to any compatible assignment at another. If the list is truncated, the first update covers the whole block, since any other label conflicts with at most $C$ of its members. Otherwise it contains the entire distance-two neighborhood. After the second update the distance-three neighborhood is covered in either case. A two-vertex source instead separates into compatible **pairs** of identical assignments on opposite sides. Retain each pair as its own block. Each receives exactly one reward per selector by the opposite charges.

Require that the resulting rows give an equivalence relation, that different classes are completely joined by conflicts, and that the conflict degree within each class is at most $C$. Equivalence costs $O(n^2)$ by requiring self-membership and equality of packed rows on membership. Call the classes blocks henceforth. Inside them the remaining graph is sparse.

### Recover the assignment cliques

Within a block let $N[x]$ denote the closed conflict neighborhood. Relate two **adjacent** labels $x,y$ if both sets

```math
 N[x]\setminus N[y],\qquad N[y]\setminus N[x]
```

are cliques. Take reachability in at most $\Delta$ such steps, including distance zero. This relation identifies exactly the assignment cliques on every genuine block from a source with $k\ge3$.

Indeed bundle all parallel edges into one alphabet at each neighbor. Two assignments at the same vertex differing in only one bundle pass the test. Their two differences lie in the single neighboring assignment clique at that bundle. Changing one bundle at a time connects any two such labels within $\Delta$ steps.

Conversely take conflicting assignments $x,y$ at distinct source vertices $v,w$. At least one, say $v$, has another neighbor $z$. Choose an assignment $a$ at $z$ disagreeing with $x$ toward $v$ and agreeing with $y$ toward $w$ if that bundle exists. Choose an assignment $b$ at $v$ agreeing with $y$ toward $w$ and with $a$ toward $z$. Thus $b\ne x$. Both $a,b$ belong to $N[x]\setminus N[y]$, yet they are compatible. So there is no cross-clique step. In a retained two-label pair the resulting classes are singletons.

Check equivalence and that every class is a clique. Call these classes groups. A group has at most $C+1$ members and is adjacent to only boundedly many other groups **in its block**, adjacency meaning at least one conflict between them. All these tests are within bounded distance in the sparse graph. Use the smallest label to represent each group. Let $k_B$ be the number of groups of block $B$, computed by counting representatives in its membership row. Require $\beta\ge(k_B-1)\lambda$ for every block, using the scaled count in the homogeneous system. This also works for the two singleton groups in a retained pair.

## Checking the parity condition

At each selector let $f_v(x)$ be one minus the reward bit of member $x$ of group $v$. We require bits $b_v$ and $`Y_{vu}(x)`$ for every adjacent group $u$ with the following properties, writing $u\sim v$ for adjacency.

```math
 \begin{aligned}
 f_v(x)&=b_v\ \oplus\ \bigoplus_{u\sim v}Y_{vu}(x),\\[0pt]
 Y_{vu}(x)&=Y_{uv}(y)\quad\text{whenever }u\sim v\text{ and }x,y\text{ are compatible},\\[0pt]
 \bigoplus_{v\text{ in }B} b_v&=1 .
 \end{aligned}                                                     \qquad (14)
```

These suffice even on masks outside the intended family. A conflict-free selection uses at most one member of each group in one block and at most one selector. To earn $k_B$ it would have to use one member per group, with every $f_v$ zero. Their sum modulo two is one by (14). A selection containing a conflict loses to zero at positive scale. Thus the tested bound is sound.

The bits are computed, with no guessed auxiliary bits. For a member of $v$, its color toward $u$ is the set of members of $u$ compatible with it. On genuine blocks this identifies exactly its edge bundle toward $u$. For each adjacent pair of groups take as reference the first compatible pair in label order, ordering groups by representative. At $v$ choose the first member $x_0$ with all the corresponding reference colors. For $x$ in $v$ and neighbor $u$ take the first member $x_u$ with the colors of $x_0$ except toward $u$, where it has the color of $x$. Reject missing choices. Set

```math
 b_v=f_v(x_0),\qquad Y_{vu}(x)=f_v(x_u)\oplus f_v(x_0).
```

Check the first two lines of (14). Each genuine assignment table is a full product of its alphabets, and (4) makes $f_v$ the sum modulo two of one function per bundle and a charge. Subtracting the reference gives precisely the change in that bundle function, the same on both ends at compatible values. The reference values agree across edges, so the sum of the resulting charges is odd. In a retained pair there are no adjacent groups and the two reward bits are opposite. All choices and local checks use bounded neighborhoods, with the $n$ possible selector bits supplied as a single string at each payload label.

For the last line of (14) keep the $n$ selector parities as a packed prefix at every payload label, using zero bits at nonselectors. In increasing label order read the preceding label of the same block from the membership row, or use the all-zero prefix if absent. Unpack that prefix and add the charge string by bitwise XOR only at group representatives. Pack the result again. At the last label of each block require precisely the selector indicator string. There are $n$ steps with $O(n)$ operations each, even for interleaved blocks. This completes the checks.

The cone has $O_\Delta(D)$ inequalities. All discrete statements were required only at exact gate values. The [common scale](cone.md) gives the table bound for all columns, with polynomial-bit parameters sufficient. There is no assumption of a small circuit for the unrestricted support.

For each layout, taking $\rho$ sufficiently large at unit menu scale makes the maximizing face of $Q$ exactly the secondary face within its primary face, by finiteness of the vertices. On primary winners of both terms the ambient entries are then the projected secondary entries. Thus each such table is a restriction of the common factors, allowing a fixed completion for each projected column. Different layouts may have different primary faces. No simultaneous primary optimizer for all layouts is assumed.

## Matching lower comparison

Take one cycle of length $k=\lfloor n/128\rfloor\ge3$ with $64k$ assignment labels and $t=n-64k$ selectors. Fix zero coefficients on the last two bits and vary all odd charge strings independently in each slot. For every accepted local assignment at a specified vertex one can meet all tests except at one **other** chosen vertex while keeping that assignment. Indeed flip the charge there. The remaining graph after removing the specified vertex is connected, and after the prescribed incident contributions are subtracted its residual charges have even parity. Pair them by paths.

Keep the selector and the $k-1$ accepted assignments, omitting the failed one. This word attains the bound. Changing the charge at the specified vertex removes it from the winning set. Thus the $`2^{t(k-1)}`$ menus have distinct winning sets of words. On all columns the projected zero sets recover these for every $Q$. A width $r$ permits at most $2^r$ zero sets, proving the lower comparison. The lower argument need not work for an arbitrarily specified single $q_x$ per word.

The external input for the family is the [Göös–Jain–Watson gadget](conflict.md#which-masks-are-used). The lower comparison for cycles counts winning sets directly. The grouping rule, arithmetic checks and deduction for all layouts are author arguments. They certify the structured menus only. Arbitrary unsatisfiable tables, nonzero pivot adjustments, and full tie preservation by an outer lift are separate questions.
