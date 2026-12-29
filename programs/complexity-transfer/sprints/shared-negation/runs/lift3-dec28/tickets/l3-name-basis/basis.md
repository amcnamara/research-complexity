# Renaming all units at a single leaf

**WINDOW · circuit · deterministic local lemma.** The two basis changes fit. The operation that needs an onto list is the **source sum before filtering**. A target list can miss most units. Use a separate translated table for each of its auxiliary strings, keeping the old auxiliary part free until the last addition.

## Interface at a fixed leaf

Use the [stored table invariant](https://github.com/amcnamara/research-complexity/blob/50b87fe38240284e80eb5ac53c9094f41b9080bc/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-local-renewal/record.md#what-survives-a-merge) at an active count and rank slot. Put $`u=\lceil\log_2(n+2)\rceil`$, $`d=O(\sqrt u)`$, $`q=g+O(\sqrt u)`$, with polynomially many slots, lists and maps in $u$. Fix $`H\ge2`$, $`s=\lceil n^{1/(H+1)}\rceil`$, $`N=\Theta(n)`$. For $`2\le i\le H`$ let $`X_{i-1}=U_iX_i`$ with fixed invertible changes of forward and inverse displacement at most $`8s^i`$. In finest coordinates write $`X=X_1`$. At a given rank $r$, hold the equation operator $`A_r`$ and leaf address maps fixed throughout. Write
```math
 \mathcal F_E(R)=\{(Y,z)\in W\times\mathbb F_2^d:
                    A_r(X(Y)+Ez)=A_r R\}.
```
Here $W$ is the actual enabled image space, $X$ is linear, $E$ denotes a list in finest coordinates and $R$ is the embedded right side. Coarser coordinates simply give another basis for $R$. Lists may retain their mathematical columns throughout, or be replaced by other specified lists. In particular a destination column array $`F_{\rm native}`$ specified in the new coordinates means $`F=CF_{\rm native}`$ in the display below. Transform the auxiliary columns as well as the units. The same mathematical sets of lists on entry and return suffice.

A record has $`O_H(s)`$ common data bits including $z$ and the short argument of every label $`h(Y,z)=h_0(Y)+h_1(z)`$. The argument for $`h_0`$ is shared, as in the fine window. Each bit is a fixed linear observation on that slot. Keep the same underlying $Y$ observations in both directions. The basis changes describe the right sides only. One can also carry $`O_H(s)`$ separate linear payload bits of $Y$. For every list at least a strict majority of source maps are injective on its zero fiber. Call a map good for that list if injective there. At a good map common flags are bounded by the mathematical image and exact at the true state, even on non-onto lists. Require full common presence before reading data. At least one list is onto at the true state, meaning its left side ranges over all needed right sides. No list is required to be onto at an incorrect state. Retain the [separate channel convention](https://github.com/amcnamara/research-complexity/blob/01074531ff909ccfad8bd0d44a22692da372d39e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-queries/bundles.md) if appropriate. Each relied-upon payload is safe on complete common rows and exact at true indices. Unreliable channels never control common presence, an address or another channel.

For the round trip assume the relay starts and returns this interface at the requested names, with a source majority for each list and an onto list at true indices in each direction. Its replies must represent the corresponding pair. Correctness for every **good map** of a list suffices. Good maps need not be the same for different lists. No individual address is assumed good by the circuit.

## The failed shortcut

Take $`A_r=X=I_2`$ and $`W=\langle(1,1)\rangle`$. A target list with one zero auxiliary column has empty fibers at both units, but contains $`((1,1),0)`$ at their sum. This is a possible new unit under an invertible shear. An old list with column $`(1,0)`$ is onto. The source witnesses on the two units then both have auxiliary bit one. Their sum has bit zero. Summing inside the target list or filtering out nonzero auxiliary values on the individual old summands loses a required row. This example tests the identity at a general slot. To have true rank two as well, take $`W=\langle(1,1,0),(0,0,1)\rangle`$ and project to the first two coordinates, with the same example on those coordinates. The latter has rank loss one at the projection and an onto auxiliary list.

## One direction, all names and lists

Let $B$ and $C$ denote the old and new basis matrices in finest coordinates. Prepare the constants
```math
        L=B^{-1}C,\qquad D_F=B^{-1}F
```
for destination list $F$. For each **source** list $E$ and its map $h$ operate separately.

1. For every new unit $a$ form $`U_a`$ by summing old tables at all units in the support of $`Le_a`$. Start with the old zero-name table, also used for the new zero name. This gives the source table at $`Ce_a`$. Share this bank across destination lists, maps and strings.
2. For each destination list and auxiliary value $`c\in\mathbb F_2^d`$ build a single correction $`V_{F,c}`$ by summing the source unit tables for $`D_F c`$, again starting at zero. Fan it out to all new names. An equivalent implementation builds column sums once and combines selected columns. A zero right side still uses a fiber table. Never manufacture an active row from a missing source.
3. At each new name $R$ in finest coordinates add its first bank to $`V_{F,c}`$. On a complete result require the **old** auxiliary part zero. Keep the $Y$ observations, put the auxiliary string $c$ into the destination row, and use the fixed destination address map on this common data. The exact identity is
```math
        (Y,c)\in\mathcal F_F(R)
           \quad\Longleftrightarrow\quad
        (Y,0)\in\mathcal F_E(R+Fc).
```
4. Vote flag by flag over old maps within each old list, then OR old lists and guesses. For a destination map that is good, all contributions at a given label describe one pair. Apply the common completeness gate again, keeping optional payloads separate. Use only the original live indices. On return, gate the delivered flags also by the corresponding original complete local row for reattachment. If the return is used just as a new bank, the table invariant already suffices without this last intersection.

**Proof of the addition step.** A sum of records at two right sides belongs to the sum fiber for that same list. Conversely, when the second fiber is nonempty, subtract one of its members from any desired member of the sum fiber. The difference is in the first fiber. Thus exact inputs on an onto source give exact sums through the entire chain. At a good map the label fixes the full pair by subtraction within a fiber. With two flags per bit, a fixed pair of complete input labels therefore suffices for adding all common bits, as well as each available reliable payload. OR collisions at their sum label can only give the same true data. At false states these operations give subsets, including when some rows or flags have disappeared. The projection identity and majority then give safety at every good output map. At the true state the onto source list alone supplies all desired rows through its good majority, including every genuine member at any non-onto destination. The argument does not test whether a list is onto. A bad source map may set both flags.

**Return.** At level $j$ take $`B=I`$ and $`C=U_2\cdots U_j`$ on entry. On exit swap $B,C$ and repeat the construction from the returned banks. In particular the dense columns on exit have coordinates $`C^{-1}F`$ with $C$ the entry product. Every old unit is available as a name by the relay premise. A bad shortcut here would use the original fine unit tables for newly returned payloads. They only certify the old common rows. The result also holds for intermediate pairs of levels by using the intervening product or its inverse. Each individual invocation preserves safety, so a later sum does not require an erased false row to be regenerated.

## Physical size and selection

Let $`b_j=8\sum_{i=2}^j s^i=O_H(s^j)`$. The displacement of a product is at most the sum of displacements, since each nonzero entry uses a path of that total length or less. The inverse has the same bound in reverse order. Thus the whole first bank uses at most $`N(2b_j+1)`$ additions in either direction. Padded ends only decrease the count. The correction banks use $`O(N)`$ additions **per list and guess**, followed by $`O(N)`$ additions to apply each bank to every name. The number of guesses is $`2^d`$. No dense expansion is repeated for every unit.

For each addition loop over two input labels. The output label is their known XOR, a wiring address. Compute presence and the two possible values of each data bit by binary positive gates using the complete input rows. This costs $`O_H((s+q)2^{2q})`$ including OR trees. Materialize the result at its $`2^q`$ addresses **before** applying the auxiliary test or routing. Then test one resulting label against each destination label using both rails of the new address. Direct routing costs $`O_H((s+q)2^{2q})`$ up to polynomials in $u$, even when the old and new maps differ. Fusing these loops would spuriously produce a third label factor. Voting and all completeness tests fit the same estimate.

* Neither the fixed units nor the fixed dense lists need rank selection. The rank is the positive one-hot rank on this slot. All additions act directly on its resident tables. No row of $`A_r`$ is applied again. The short label argument travels with the row. Auxiliary-dependent common data can likewise be adjusted by the known linear contribution of $c$.
* Even if a dense destination column is specified separately for each rank, select both rails of every coefficient of $`D_F c`$ by ORs of the corresponding rank flags, once for all names. This costs $`O(nN)`$ per guess. On each coefficient choose the appropriate unit table or the zero table, gated by those rails. At the **largest** renewal $`nN=O(ns\,s^H)`$. Arbitrary dense rank dependence is unnecessary and this extra estimate is not used at lower levels. Fixed dense columns, or columns varying on $`O_H(s^j)`$ positions per rank around their fixed part, work also at lower levels. This sparsity condition is on the coefficients in the source basis after conversion. For the latter, share OR trees of rank intervals outside the varying positions. For any one coordinate split the ordered rank set at its exceptional ranks and OR their complementary intervals from a segment tree. This costs $`O((n+nb_j)\log(2n))`$ over all coordinates. A rank-dependent choice of an arbitrary entire basis is outside the hypotheses.
* Selection of short map coefficients when needed costs $`O_H(ns q)`$ per map once using the same one-hot flags. Fixed lists and address maps require no rank-dependent multiplication on a long vector. Inactive slots are suppressed. If matching two banks requires count and rank equality, the two one-hot comparisons cost $`O(n)`$ per slot pair. No permission complement is used.

The total for **both** directions together, including all $`N+1`$ names, slots, labels, lists, strings and maps of this one leaf, is bounded by
```math
           O_H(ns\,s^j)\,2^{2g+O_H(\sqrt u)} .
```
For $`H=j=3`$ the radius is $`8(s^2+s^3)`$, giving $`O(ns^4)`$ before width factors. At every fixed height a direct jump has the same order as the sum of the adjacent costs. This statement charges for a record of size $`O_H(s)`$ per label at the leaf. A relay returning many more independent payloads must charge their additional bit operations separately.
