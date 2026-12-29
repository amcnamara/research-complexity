# All receiving names can share the same work

The [single-row lower bound](universal.md#rank-and-gates) does not justify multiplying by the number of receiving names. In fact the very same instance admits the following positive circuit using **only the full records**. For the product assignment, one receiving version and one receiving list, at the tested boundary it answers the target group at **all** sending versions, on **all** receiving names, with
```math
                        n S\,2^{O(g)+o(\log n)}
```
binary gates in total. The amortized cost per name is $`S\,2^{O(g)+o(\log n)}`$ even across all the sending centers together. The proof works on the full switch family of [the construction](universal.md#variable-directions-with-fixed-physical-columns), including arbitrary settings of $`\Pi,H,D,\Omega,y`$, the low masks and the high masks at the old slot. It needs exact answers only at the true low slot. At the false slot all returned bits are subrecords. No raw switch is read. The [raw aggregate circuit](escapes.md#an-aggregate-circuit-on-the-very-same-family) serves one designated request, with a different input convention.

## Propagating images of a list of directions

Here is a sufficient structural condition. A common linear function $F$ has $t$ inputs and $m'$ output bits over the binary field. Assume the circuit has flags for the images of the units. The columns of the requested corrections are vectors of length $t$. Suppose these columns occur in a fixed list of $N'$ steps, starting with zero and units. A step can copy, add, or use
```math
                a=b+\lambda v                                      \qquad (5)
```
where $b,v$ are earlier, $`\lambda`$ is a **hidden** bit, and the coordinates of $a$ are given in two signs. All observations, including the images of units, can be subrecords of their true bits. Exact observations are required for completeness. The list of dependencies is fixed independently of the flags. The function $F$ and all the hidden bits can vary with the input.

For (5), form $d=a+b$. For each $c=0,1$ use the flag
```math
        L_c=\bigvee_{j=1}^t \left([v_j=1]\wedge[d_j=c]\right).
```
If $`v\ne0`$, these are subrecords of $`\lambda`$, exact with full observations. If $v=0$, both are absent and every bit of $Fv$ is zero. Multiply these two flags by each bit $q'$ of $Fv$ using
```math
       [\lambda q'=1]=L_1\wedge[q'=1],\qquad
       [\lambda q'=0]=L_0\vee[q'=0].
```
The right sides specify the output flags. For a zero direction the zero sign of $q'$ is sufficient on its own. Hence even that case gives the correct product at exact inputs, and every asserted sign is sound under arbitrary omissions. Add $Fb$ by two-sign parity to obtain $Fa$. Induct on the steps. This costs $O(N'(t+m'))$ binary gates for **all** the directions and images. There is no demand for a complemented presence bit or for negative information about the list. Even if a nonzero direction is completely erased the required upper guarantee survives.

## Obtaining the directions from old tables

Use the identity sending centers of [the simultaneous construction](universal.md), with their lower triangular fine maps. Keep all $p$ by $p$ product positions except the receiving center. For any base name use auxiliary zero and extra coefficient $`G_0=0`$ in an identity sender. At rank $r$ its first $r$ entries are prescribed by the base name, and these entries determine the whole old image uniquely when the extra is fixed. To read the label, its $X$ bit is the name's prescribed bit at position $r$. The next $g$ entries vanish. Use each sender's own shear on this bit. All lists, including distinct dense ones, allow auxiliary zero at the true slot. One fixed list and one map per sender suffice here because they are all good.

At the high mask the old state can be clipped. At any of these same labels there is still at most one vector with the stated entries. A bit with that label therefore needs only the original one-sided flag guarantee. Gate by active matching indices and presence, and read the particular bit sign. There is no need to recompute a conjunction over the sender's entire record for every bit. Each selected sign is already bounded by the sign of the unique member. All chosen bits are exact on the low masks. The argument tolerates a strict zero-name hole on a false count, even when a different list has the missing row.

For incoming positions, read the product group directly after $r$ at the old unit names. Omit the receiving center. For each fine code index decode the coarse axis first with that one erasure, then decode the fine axis. This uses the [positive decoder](https://github.com/amcnamara/research-complexity/blob/b2eabb6e61424f6eee2ce8777f3eda50d526f4cb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags) twice at scale $s$. Each coarse line has at most one entirely omitted symbol. On the rest the flags are exact or one-sided as appropriate. The recovered $V$ positions are thus exact or one-sided too. They cost $`O(h_0 p^2 2^{O(b)})`$ gates per name, where $`b,h_0`$ are the [short code parameters](matrix.md#dimensions-and-code).

For each base unit name let $u$ denote the **receiver's** true vector of $U$ positions, with auxiliary and extra zero. The receiver prescribes $V$ in place of $U$. For an internal chain name all these prescribed $V$ entries vanish, and the corresponding sender prescribes $U=0$. The equation $`V=U+\psi`$ has the same offset $`\psi`$ on both sides. Consequently the observed sender $V$ gives exactly the required receiver $u$ for such names. A unit at a $V$ position gives a receiver unit in $U$. A unit at a $U$ position gives zero there, since the receiving projection ignores it. All remaining cases are given by the following list.

## One list of dependencies for all names

Use the notation of [the chain equations](universal.md#variable-directions-with-fixed-physical-columns). At any single internal $`B_i`$ slot of a chain, setting the right hand side there to one toggles the chain coefficients from $i$ through its end. The right hand side at the temporary $`J_i`$ slot can change only its own canceling coefficient. This gives a suffix sum at each $`B_i`$. Use a separate chain for **each input column** of each matrix. The following describes the list in dependency order.

1. For input column $j$ of $`\Pi`$ use the vector $`u^\Pi_{j,i}`$ of the name at its $i$-th slot. Starting at zero after the last slot and working backwards, use $`u^\Pi_{j,i}=u^\Pi_{j,i+1}+\Pi_{ij}e_i`$.
2. For input column $i$ of $H$ use $`u^H_{i,j}=u^H_{i,j+1}+H_{ji}u^\Pi_{j,1}`$, again with its own zero endpoint.
3. For the single chain of $y$ use $`u^y_i=u^y_{i+1}+y_i(e_i+u^H_{i,1})`$. The $X$ unit has direction $`u^y_1`$. Every name in the $`D,\Omega`$ chains, every temporary name and every other unit outside those already specified has direction zero. Such a name can still have a nonzero **target** baseline.

Thus (5) holds with $N'=O(n)$, using the auxiliary sums for the $y$ chain. The circuit sees the unit-name directions through the decoded incoming group. It never has to identify a switch whose entire direction is zero.

## Recovering the target and the translated labels

Let $`\Gamma`$ stack the target characters of the nonreceiving centers, so $`m'\le p^2`$. Use
```math
                         F=\Gamma\Omega D .
```
The target group at the **sender** name $`e_{U_i}`$ supplies the $i$-th column of $F$ with the prescribed zero settings. These are flags from the same old tables. Apply the list calculation to get $Fu$ for all receiver names. A single center could use only its own characters in this step given the common directions.

For a unit name $R$, clear its $U$ positions and query the resulting unit or zero name at the sender, still at auxiliary and extra zero. Let its target signs be $`b_R`$. The receiver has identical internal right sides and the same $X$. The only adjustment to its output at zero extra is the change from zero to $u$ in the physical $U$ entries. Indeed the internal $D$ chains have fixed right sides and vary linearly with those entries, and the $`\Omega`$ chains carry the change to the target. The receiver's true answer in the sending characters is
```math
                              b_R+Fu .
```
This also handles the zero name, with zero direction. The receiving center already has its own target characters at the requested row.

By linearity compute these words and directions also on each dense column of the receiving list $E$ by adding the indicated unit values. At a receiving name $R$ and label, read $z$ from that label and add the selected columns to the result for $R$. For a present extra coefficient add the target characters of the first target unit, since the added direction is $`G_0+O_1`$. This coefficient is the first post-rank bit after undoing the receiving shear with $`X=(R+Ez)_r`$. The remaining $g-1$ nearby entries vanish. For a genuine row the joint sender label is now its own shear applied to this same $X$ and extra bit, with auxiliary **zero**. Thus even different shears at a common request are paid for. Gate outputs by complete receiving presence and the matched slot. Any absent input used in the linear operations can remove signs, without creating a false sign.

If the long translated word itself is wanted, its early entries agree with $R+Ez$ except for replacing $U$ by the computed directions. The $V$ entries are prescribed by $R+Ez$, and up to $r+8S$ the remaining post-rank entries vanish except for the extra bit. The fixed name, list and label determine the constant part at every position. This gives the whole word in both signs on the true slot, with the same one-sided guarantee elsewhere.

All projections, directional decoding and propagation cost $`nS\,2^{o(\log n)}`$ per receiving version before enumerating its labels. Forming $d$ dense column sums costs $`O(dn(t+p^2))`$ once per list. With $`q=g+o(\log n)`$ label bits, forming each selected sum, label translation and the presence guards uses $`O((d+q+1)(t+p^2+s+n/S))`$ per name and label up to subpolynomial replication. The constant parts of long words are fixed wires. This proves the stated amortized bound. The label and map counts, the number of additional lists and a separate request by each receiving version must still be counted in a complete scan.

## Boundary of the positive result

[schedule.py](schedule.py) checks $8192$ local input patterns with arbitrary missing signs, including zero directions. It also checks $36864$ exact and $73728$ partially observed answer pairs with two dense columns, separate chains for the two inputs of the middle map, one coarse erasure and both extra values. It tests the displayed identities on small dimensions. The sign and price arguments above hold as $s,S$ and $g$ grow.

The short list and the common identity-sender chart are real hypotheses. Arbitrary good mixers need not give the same image at a unit name. Good rank bounds alone also give no such list for the long corrections. A sufficient next result is to recover a common set of linear directions with an input-independent list of $`n^{1+o(1)}`$ operations of type (5), with one-sided flags on understated counts, while preserving enough center diversity for amplification. The single-row obstruction still applies if the cost of the whole batch is charged to one isolated answer.
