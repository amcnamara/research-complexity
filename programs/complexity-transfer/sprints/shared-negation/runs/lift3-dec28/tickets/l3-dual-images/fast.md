# Linear cost in the number of labels

**PRIOR · compare · candidate, unreviewed.** In [the image argument](images.md) replace the trial and deterministic bounds respectively by

```math
 n^3\,2^{g+O(\sqrt{\log_2 n})}
 \qquad\text{and}\qquad
 n^4\,2^{g+O(\sqrt{\log_2 n})}.                              \qquad (1)
```

The conclusion is still exact membership on the entire weight interval, at **arbitrary** nullity. The first bound has error at most $`2^{-16u}`$ for each fixed required input. The second bound fixes one binary positive circuit simultaneously. Here $`u=\lceil\log_2(n+2)\rceil`$. This gives the smaller exponent at widths as large as $`\lfloor\log_2 P\rfloor`$ in the application.

The affine sum operation and changing keys one bit at a time also occur in [MERGE's independent-mask trial](https://github.com/amcnamara/research-complexity/blob/e2488cde874f5f95b55186d63201a9a51e646cd2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nullity-guards/labels.md) at `e2488cde8`. Count those ideas once. The version here uses two random **changes of basis** on the existing labels. It routes only between good endpoints in the proof, with no temporary label on a larger space. This changes exactly which tables the rank guard can use. The rank argument and direct use on the full port matrix do not require either speedup.

## A sum operation with smaller intermediate tables

For a fixed old list and label map write $H$ for the linear label on pairs $v=(Y,z)$. At each coordinate $i$ regard the flags of complete rows as a subset of the $`k=q+1`$ bit words $`(Hv,v_i)`$. This is a projection of the true fiber, or a subset thereof, when the input satisfies the upper guarantee. One may do the same for presence alone with $`k=q`$.

On any two input sets $S,T$ in this small word space use

```math
 \begin{aligned}
 A(u,b)&=\bigvee_{x:\ u\cdot x=b} S(x),\qquad
 B(u,b)=\bigvee_{y:\ u\cdot y=b} T(y),\\[0pt]
 D(u,b)&=\bigvee_{c\in\{0,1\}}\big(A(u,c)\land B(u,c+b)\big),\\[0pt]
 F(x)&=\bigwedge_u D(u,u\cdot x).
 \end{aligned}
```

These local symbols $u,b$ range over linear forms and bits. All indexing is by constants. The accepted set is the affine hull of $`S+T`$, with the empty set kept empty by the zero form. Indeed the forms constant on the nonempty sum cut out its affine hull, by separation of a point from a linear subspace after a translation. A nonconstant form takes both binary values and imposes no constraint. In particular, if both sets are below the projections for two true right sides, the output is below the true projection for their sum, since the latter is affine or empty. The forms need not have the same witnesses. On exact inputs from an onto list the projected sum equals the entire projected sum fiber by subtraction, so the operation is exact.

To compute $A$ split the last input bit, call the two transforms in dimension $`k-1`$ on the two slices, and use

```math
 A((u',a),b)=A_0(u',b)\lor A_1(u',b+a).
```

The zero-dimensional result has entries $`(S(0),0)`$. To compute $F$ for all $(x',a)$, for each bit $a$ form the child array

```math
 D_a(u',b)=D((u',0),b)\land D((u',1),b+a).
```

Recurse on each child and take its sign-zero entry in dimension zero. Both recursions cost $`O((k+1)2^k)`$. Hence all coordinate flags of a table sum cost $`O(n(q+1)2^q)`$ with binary gates. Incomplete rows may be discarded before any addition. At an injective label the remaining flags can only describe the unique pair in the true fiber at that label. Even an enlarged output of an intermediate addition thus meets the upper guarantee.

## Guarantees for the faster circuit

Use $`f,d,b`$ as in [the simultaneous events](images.md#simultaneous-events) and put

```math
 q_0=g+d+f+6,\qquad q=q_0+\lceil\log_2(4q_0)\rceil .
```

Keep the two guarantees of [the original induction](images.md#data-and-two-guarantees) **only at good maps** for the corresponding prefix, rank index and list. Keep the activation and rank bounds for all active slots. At a skip or unchanged-rank inclusion a good destination map was good at the predecessor for that list. Indeed the old zero fiber is contained in the new one for the same row count. On the true path such a copy is used only when the real span has not changed.

The membership test already votes across maps before taking OR over lists. For the **post-update rank guard**, take a majority over maps for each name of the bit saying some label is present. Require all these majorities at one list, then OR across lists. For every incoming candidate we already know $`\rho_i\le r_{\rm new}+g-1`$ before testing the upper bound on $`r_{\rm new}`$. Thus event 3 gives enough good maps there. A passing list supplies every unit in the actual image. On the true path an onto list passes. No fixed single map alone is trusted. It remains to justify the faster increment at every good destination map.

## Route each filtered branch separately

Fix the previous rank index $r$, the two lists $k,j$, one name $R$, $`\lambda,c`$, and two label maps $H,H'$ good at the old and new ends. Use the shared correction, zero auxiliary check and new equation of the [increment step](images.md#the-common-correction-for-a-rank-increment). Each surviving old pair has the form $`v=(Y,0)`$ and is assigned to $`v'=v+\delta`$ for the fixed $`\delta=(\lambda A_i,c)`$. Differences between survivors lie in

```math
 D=\{(Y,0):Y\in W_{i-1},\ (CY)_{[r+1]}=0\}.
```

This holds even for partial data. Every complete row passed all equations and came from a good old label. The space $D$ lies in **both** homogeneous fibers, since the auxiliary difference vanishes, the old prefix span is contained in the new one, and the equations now include row $`r+1`$. So $H,H'$ are each injective on $D$. It has dimension at most $`g-1+d+f`$ by the old bound. This reasoning is per branch before any OR over guesses.

Use independently uniform invertible $`q\times q`$ binary matrices $U,V$. They are chosen independently even for identical old and new maps. Reindex the old cells by $`UHv`$ using a wiring permutation. Compute and carry the bits of $`VH'v'`$ and the record for $v'$ on both value flags. Empty cells send no bits. For $`h=1,\ldots,q`$ replace the bit at position $h$ in the current address by bit $h$ of the carried key. Gate the whole record by the corresponding sign and its presence, and take OR at each receiving address. Each predecessor has only two possible destinations. Undo $V$ by wiring at the end. At intermediate step $h$ the intended address consists of the first $h$ bits of $`VH'v'`$ and the last $`q-h`$ of $`UHv`$.

If every mixed map on differences is injective on $D$, induction on $h$ shows that no distinct surviving pairs mix. The final record is exactly the one given by direct routing of those survivors. For every nonzero difference in $D$, its two transformed keys are independent uniform **nonzero** words, conditional on both fixed good maps. The chance that their mixed key vanishes is at most

```math
 \frac{2^{q-h}-1}{2^q-1}\cdot\frac{2^h-1}{2^q-1}\le 2^{-q}.
```

Thus failure at any intermediate step is at most $`q2^{g-1+d+f-q}\lt 1/64`$, using $`q\le 2q_0`$. An unprotected change of address can genuinely merge rows and propagate spurious bits.

Take $b$ independent basis pairs, shared over all branches, and vote **per output bit for this branch** before taking the OR over $`\lambda,c`$. Only then vote over old maps and OR over old lists as in the original proof. An individual routing costs $`O((q+1)n2^q)`$, including computing and moving the key, since $`q=O(\log n)`$. For a fixed mask the extra failure probability, conditional on the earlier events, is at most

```math
                 2^{2u} b^2 2^{-2b}.
```

Indeed $D$ depends only on prefix, rank and the fixed earlier choices. Union over those indices and both endpoint maps suffices. This includes all earlier and later good lists and all names at once. No good maps have to be identified by a gate. Adding this term to the previous bound still gives at most $`2^{-16u}`$ for large $n$.

For good endpoints, the first vote therefore routes the genuine contributions exactly, whatever subset of possible surviving rows was supplied. The second vote recovers the upper guarantee at a good destination and the complete table there from an onto old list on the true path. Bad destination maps may carry arbitrary bits, which is why both the modified guard and the containment for the two copying branches matter.

## Cost and checks

Replace $`2^{2q}`$ by $`2^q`$ times polynomial factors in $u$ in the [physical count](images.md#physical-cost). This works for addition and routing, with all extra votes also paid. One trial costs $`O(n^3 u^{O(1)} 2^{q+d})`$. Since $`q+d=g+O(\sqrt u)`$, the same $`2n+1`$ trial majority proves (1).

[Affine.lean](Affine.lean) formalizes separation with different witnesses per form, witnesses at an onto list, and the hybrid key implication for an affine translation. [transform.py](transform.py) checks all 65,536 pairs of sets on three bits. There are 16,928 strict enlargements and 2,704 pairs of affine or empty sets, exact in every such pair. In all 28,224 pairs of invertible changes on three bits, the digit routing with a bit reversal at ranks one, two and three gave respectively 2,880, 8,256 and 17,472 colliding paths. The test transports the set of possible record identities. Every collision-free path was exact. These small tests diagnose the need for the affine upper bound and a protected route. The probability and gate counts are hand proofs.
