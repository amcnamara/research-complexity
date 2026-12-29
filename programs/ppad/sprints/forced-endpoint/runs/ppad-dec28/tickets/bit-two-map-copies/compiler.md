# Two global arrays of variable reads in a two-input subdivision

This is a compiler lemma for a diagram with **two** banks. The old input consists of binary names and truth tables. In a bank give each old map its own operand word. The reply array $`R(A)`$ contains, for every old name, the bit of its corresponding operand selected by that name. There is no table application inside $R$. In particular

```math
 R(0)=0,\qquad R(h(A,B))=h(R(A),R(B))
```

for any common pointwise Boolean operation $h$. All statements also work with a constant number of operand words indexing disjoint sets of names.

We give the details because evaluating a fixed number of lookup gates independently in every register would break the physical copy limit. The key is to keep just one global pair of reply arrays and to insert the variable name in **one place per direction**.

## 1. Diagram interface

Use the [two-input compiler with occupancy](../bit-no-detours/occupancy.md) at `7c369a26f6c1c6dd1ddfa7000a63e0a20b7c1e8a`, including its [base rules](../bit-blind-padding/two.md#locations-and-updates) at `098bfedf2764c27977cc3dcb255f67dc614680d4`. As there, a diagram word $X$ has bounded-input individual failure tests, two moves with enable bits inverse on legal words, a colour and the initial word $`O=0`$. No simultaneous test of the whole list is needed in a move. Keep the same origin conditions. A launch to a blank next word here means a **different phase**, with blank operands. Both first colours are blue. The ordinary constant parameters are the old table bits and any fixed-size per-record metadata. Read them via the same origin mask.

Include the two operand arrays $`A,B`$ in the diagram primaries. In addition to bounded-input gates allow a read of a particular bit of $`a=R(A)`$ or $`b=R(B)`$ as external data. Every such use in the local circuit goes first through a primary request bit AND the reply bit. Requests and operands vanish at $O$ and at its immediate successor. Designate as **transported primaries** the operands, requests and any operation fields needed below, all zero also on the disabled default output at $O$. They have zero offsets in either move at $O$.

Mark an adjacency of diagram words by one of the following operations. The mark, including the needed declarations, is present on both words in the outgoing and incoming fields respectively. Ordinary adjacencies can use zero fields for the identity. Operation data are primary bits. A mark can refer to shared fields of a fixed primary layout.

- Ordinary means that **both** operands are unchanged.
- For a forward operation $B$ stays fixed. Write $`A_0,A_1`$ for the operands before and after the operation. The allowed relations are **load** $`A_0=0`$, **refine** $`A_0=A_1\land\neg B`$ and **XOR** $`A_0=A_1\oplus B`$. For the last two operations declare the stationary reply $b$. For XOR declare the old reply $`a_0`$ as well. A load permits any new operand.
- A backward operation is the time reversal with the two banks exchanged.

Require correct marks and declarations on actual diagram arrows. At **both ends** of a nonidentity operation disable both banks' requests. Local rules there use declared data where needed. One can additionally require a declared bit equal to a raw reply on a full word, or require this equality on selected positions. Supply the requirements as two primary indicators per reply for requiring zero and requiring one. These direct comparisons are **validity tests only**, never inputs to the local computation. They also start blank. They are implemented below even when requests are disabled. Include the request and requirement formatting in the local tests.

The output will be exactly the diagram with each arrow subdivided a constant number of times, one new initial edge into its origin, and otherwise isolates. There is one private crossing for each change of colour. If the primary words, all tests and constant-depth logic have total size $`O(m)`$, so does the new vertex. The bound is on the number of physical coordinates. Vertex bits can feed an unrestricted number of records.

## 2. Timed primary copies

Here is the change to the base compiler. Keep its guards, clocks, shifts and source convention. For fixed circuit depth padded to a sufficiently large constant $D$, the ordinary cycle of locations is

```math
 C,\ L_{-1},L_0,\ldots,L_D,\ M_D,\ldots,M_0,M_{-1}.
```

Write $`f=D+2`$ and $`T=2f+1`$. The extra location $U$ leads into $`C(O)`$. Work before the fixed final mask. A guard is the private three-bit rule of the base construction for a forbidden event on at most two bits. On a mutual edge the middle bit satisfies $`u=e\land\neg u`$ at each end, so the forbidden event $e$ is false and all three bits are zero. Keep the inactive-data and at-most-one guards and the interval occupancy test. In particular every incidence has an actual location at both ends. Activity permits only adjacent locations, including the one exceptional arrival from $U$. This conclusion uses the activity equations and occupancy alone, before assuming any gate values.

At $`C(X)`$ we carry a full trace of the local circuit. The $L$ locations carry full $X$ on the left and the growing trace of the next $Y$ on the right. At $M$ the right side is full and the left shrinks. A trace at cutoff $`-1`$ is empty, at cutoff zero has just primaries. The **designated** primary is the one in the full register for that location, with the left designated at $`L_D`$ and right at $`M_D`$.

Relative to a centre $C$ its primary has copies at ages $`-(T-2)`$ through $`T-2`$, counting positive ages forwards. Age zero is $C$, ages $1$ through $f$ are the full left side, and ages $`-f`$ through $`-1`$ the full right side. Further out one uses the neighbouring partial registers as long as primaries are present. An age names a particular physical register, inactive except at its residue modulo $T$. For each transported primary make the following modification.

1. Across an ordinary adjacency **copy** between consecutive ages whenever the same primary exists in both registers. Use the base generation from the full move only at the first creation against a missing register. This includes copying across the middle in both registers.
2. Wherever a secondary primary exists, add an equality guard comparing the transported bit with the appropriate move output of the designated full register. Use the forward move at $L$, the backward move at $M$. The move output has offset zero at the origin for these bits. Thus both sides vanish at inactive locations.

In a mutual pair consecutive copies now agree unconditionally wherever both ages exist. This includes all inactive zeros. At $U$ take the copies to be zero. On $`U\to C(O)`$ the designation at $C$ is forced zero by the base arrival from an inactive register. For ages using other registers the shifted equalities against $U$ likewise give zero. These facts need no correctness of an external reply. Step 2 later ensures that no independently copied secondary primary can be false.

## 3. Fixed logic on the copies

We detail how to compute auxiliary signals on a word **before** trusting its local circuit. For a binary gate on copies at particular ages, write it at the head by its gate on the preceding ages at the tail. In the backward proposal write it at the tail using the following ages at the head. For a tree of gates add the subtrees for both shifts recursively until reaching primary copies. Each new coordinate has two-input updates in both maps. Induction on depth forces the intended value at **both** ends, since every leaf in use can be shifted across the incidence. At $U$ use zero-preserving expressions on the zero copies. The exceptional backward proposal there evaluates all such expressions to zero as well. A Boolean expression with value zero at all-zero input can have all its intermediate gates shifted by their constant zero-input values.

In particular the gather inputs for the successor at a word are the OR over ages $`[-f-1,f-1]`$ of the $A$ copies. The predecessor uses $`[-f+1,f+1]`$ for $B$. A range of $T$ ages has exactly one possible active copy per bit. Thus these operands are precisely the designated $A$ of the **next** word and $B$ of the **preceding** word respectively on every mutual incidence. The zero exception at $U$ agrees. Use balanced trees. The available margin is enough since $`f+1+\lceil\log_2 T\rceil\le T-2`$ for large $D$.

For operations use this same rule near the middle with both adjacent primaries. At step zero, meaning $`L_D`$, they are at ages $`f,-f-1`$. At step one, meaning $`M_D`$, they are at ages $`f+1,-f`$. Shift both ages in tandem for the neighbouring steps. Put guards at steps zero and one on each local violation of the mark format, equality of corresponding marks and declarations, the two operand relations and the request restriction. Compare operands **one coordinate at a time**. These fixed tests have bounded depth, need no reply and vanish on inactive copies. The same overlay supplies the few marker signals of Section 4 at offsets up to one further step. It also supplies each direct comparison indicator of Section 1 by an OR over the designated ages $`[-f,f]`$, followed by a guard against the wrong global reply. All these ranges and their recursive shifts fit by increasing $D$ once. The additional gates for a single coordinate cost a constant depending on $D$ only. There is no recursion of this overlay into the depth defining $D$.

These calculations enforce the operand relations in any mutual pair at the middle. Away from the middle the two designations already agree by copying. A near-middle mark signal computed from a neighbouring offset agrees with its value on the actual neighbouring word by the same shift argument.

## 4. One physical read in each direction

There are two global reply arrays. Write the whole $a$ array by the successor using the first OR operand above and **one variable read per name**. Write the whole $b$ array by the predecessor with the second OR operand and **one variable read per name**. All other writes, including the opposite writes to these same arrays, have fixed names. Thus on an incidence the head's $a$ and tail's $b$ are already correct.

Here are the other writes for a bit of $a$. For $b$ use the exact temporal reverse with the roles interchanged. At both step zero and step one of a forward operation define a mask bit $e$ and a return bit $c$ by this table. They vanish everywhere else, including at a backward operation for this bank.

| Forward operation | $e$ | $c$ |
|---|---|---|
| Load | $1$ | $0$ |
| Refine | Declared stationary bit | $0$ |
| XOR | $1$ | Declared old bit |

Use the fixed overlay to supply $e$ for the destination from either neighbour, and $`e\land c`$ locally. A private pair of indicators $`j^0,j^1`$ at a location is written from either neighbour's reply bit $v$ by

```math
      (j^0,j^1)=(\neg e\land\neg v,\ \neg e\land v).
```

The mask in this rule is the **destination** mask. At the location forbid $`j^0\land a`$ and $`j^1\land\neg a`$. Write the predecessor's output bit of $a$ by

```math
                         j^1\lor(e\land c)
```

from the head, which is a binary OR on two stored bits.

At both marked steps verify the stationary declaration against $b$ for refine or XOR. At step zero require $`a=c`$ if masked. At step one for XOR require $a$ to equal the XOR of the two declarations. For each such test the fixed overlay makes two indicators for requiring zero and requiring one, each used with the observed bit in a binary guard. This is separate from any diagram-specific direct comparisons.

**Why the two missing replies are forced.** For an incidence, if at least one end is unmasked for this bit, its two indicators force equality with the neighbouring reply. Off the middle this is the true relation. At the middle, first apply this argument to the stationary bank, which is always unmasked on the two steps. Thus the stationary bits are correct at both ends, and all their required declarations are correct. If a refine bit is unmasked its stationary bit is zero, so the operand relation gives equality of the true replies there too.

If both ends are masked we are exactly at the change. The predecessor writes $c$. For a load or a masked refinement the old selected operand bit is indeed zero. For XOR the new reply is fresh and equals the predicted XOR. Applying the same XOR again gives the correct old reply by the pointwise operand identity. The backward case has the same proof. Two masked ends cannot come from different changes because of the intervening ordinary locations.

Conversely, with true replies the indicator pairs have the same intended values in either update. At any unmasked destination both neighbours that exist have that same bit. At a masked step both indicators are zero. When the predecessor reads a masked **step zero** it writes the old value into the preceding location, which already has the old operand. From a masked **step one** it writes that same old value into step zero. This is why the mask and the comparison with $c$ also matter one step before the change. In the reverse orientation the argument reverses. Internal vertices have the same indicators on their two incidences.

At $U$ all operands, replies and masks are zero, $`j^0=1`$ and $`j^1=0`$ in both banks. The predecessor fixes these values. Include all the initial $`j^0`$ bits in the final fixed XOR mask. No addressable operand coordinate needs to be flipped.

## 5. From local agreement to the graph

We can now apply the base trace induction. The only extra external inputs of the shifted circuit go through request bits. Where the designated primaries agree, the true replies agree. At the middle, if a bank can change then neither adjacent label requests a read, so both gates on each aligned register still evaluate correctly using either word's replies. At the exceptional origin the two arrays vanish. The global table parameters have the same forcing by the dummy rows and the origin marker as in the base proof.

For clarity, first force the full register on each ordinary adjacency by induction on the gate level using its copied primaries on both sides. At the middle the two alignments are full, and the operand and request guards just proved apply before this induction. On the partial side the primaries are regenerated by the full move or checked against it by Section 2. Thus they agree with the specified other label wherever present. Subsequent gates on a partial side use the same replies on both words away from the switch. At the switch the zero requests apply to both alignments. This proves the induction also for the first layer after an empty register. All full failure tests, direct comparisons and required ports therefore hold. The enable checks reject a half-path at a missing port. The converse uses the same alignment, including the comparison guards wherever a copied primary replaces regeneration.

The remaining base rules preserve the initial edge, exclude empty locations, and place the colour change, if any, only at the private middle. At a hub with no incidence the intended $C$ encoding still exists and is distinct. Thus even a malformed word with a noncanonical reply or an unused nonzero field cannot contribute an extra edge. This claim concerns mutual pairs. The other single-sided proposals need not follow the diagram.

## 6. Printed layout and checks

There are $`O(m)`$ operand copies, masks, indicator pairs, fixed logic and guards when the input to the lemma has linear size. The number of locations is constant. For old name length $w$ reserve a separate aligned interval of $`2^w`$ physical bits for the OR tree outputs of each **map and direction**. Put all source flips and the first bit outside the intervals. Pad unused positions with resets. For each old name in each direction the read record has a fixed smaller dummy, its address with constant high part and the $w$ old bits as low part, and the table copying the second argument. For an interval whose output would be a direct single wire use an identity gate to give it a private address. Use zero-based indices with $`w=\lceil\log_2 m\rceil`$, or a fixed extra high bit with the same coding and the corresponding larger interval. Non-name bits use one table row apiece in the base parameter load. All remaining records use constant print positions. The origin flip leaves these variable rows and name literals positive. For repeated fixed arguments fold the two inputs in the table and use a spare dummy. There is no bound on the number of readers of a **vertex** bit. For $n$ target vertex bits the two arrays cost $`2n(2\lceil\log_2 n\rceil+4)`$ printed bits plus a width header.

[Switch.lean](Switch.lean) verifies the ordinary and masked forcing implication with its indicated premises, the XOR recovery, refinement split and three-operation swap. Lean 4.19.0 gives `propext` on `ordinary`, `force` and `refinement`, no axioms on `xor_certificate` and `swap`. [switch.py](switch.py) tests 5,120 assignments including incorrect declarations, before, at and after the operations, with 260 surviving assignments. It checks the displaced OR trees for four depths and the name positions for widths 2 through 130. The name test prints the two-input read records under a sample allocation. It does not compile a whole instance. The assembly, mark and gate alignment, antecedent rules and cost proof are by hand.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-map-copies
python3 -B "$d/switch.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Switch.lean")
```
