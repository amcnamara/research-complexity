# One bit of the same joint sum from every compatible sender

**Constructive result for the circuit comparison.** Use the [shared image scan](../l3-shared-amplification/scan.md) and [common sequence and code](../l3-shared-amplification/codes.md) at `b2eabb6e61424f6eee2ce8777f3eda50d526f4cb` as candidate inputs. Keep all measurement coordinates, names, row changes, label functions and code characters of that construction at the chosen scale. We can answer its joint request with **one scalar table per summand**, without carrying the boundary through those additions. The same decoder then supplies a group of coordinates to be retained for an entire block of steps.

## Conditional scalar sum

Let $`F:V\to U`$ be a linear map of binary spaces, let $`H:V\to\mathbb F_2^q`$ be a linear label and $`e:V\to\mathbb F_2`$ a linear bit. For each summand $`R_i`$ suppose the flags at label $`\alpha`$ and bit $b$ are bounded above by
```math
    [\exists x\in V:\ Fx=R_i,\ Hx=\alpha,\ e(x)=b].
```
Take an actual $`v\in V`$ with $`Fv=\sum_i R_i`$ and let $`\beta=Hv`$. The circuit gets the label of this **joint** request in two signs. It need not know $v$. For each $`u\in\mathbb F_2^q`$ do the following.

1. For every summand, OR the flags having $`b+u\cdot\alpha=a`$ for each $`a=0,1`$. This gives the possible values of $`\phi_u=e+u\cdot H`$ separately for that summand.
2. Add these bit sets by parity, using the two signs and AND and OR of the matching pairs. Start at the singleton zero. Call the two resulting flags $`D_u`$.
3. For answer $b$ use
```math
               \bigwedge_{u\in\mathbb F_2^q} D_u(b+u\cdot\beta).          \qquad (14)
```
The variable index in each term is a two-way positive selection using the two signs. The two output flags may both be absent.

**Soundness.** Suppose $H$ is injective on $`\ker F`$. There is some $u$ such that $`\phi_u`$ vanishes on $`\ker F`$. Define a linear functional on $`H(\ker F)`$ by $`Hx\mapsto e(x)`$ there, then extend it to the label space by a basis extension. For this $u$ every contributing choice of witnesses gives exactly $`\phi_u(v)`$ after summation, since its sum differs from $v$ by a member of the kernel. Consequently (14) implies $`b=e(v)`$. The circuit does not know which $u$ achieves this. Different tests may use unrelated witnesses. Even partial inputs cannot manufacture a wrong bit.

**Completeness.** Suppose the input flags are exact and the $`R_i`$ have preimages. On a nonempty list take any preimages except one, then subtract their sum from $v$ for that last one. This is a decomposition with the required joint label and bit, giving every test in (14). No injectivity is needed for this direction. Use a leading zero name to handle an empty request. In particular onto lists suffice.

Thus only **one label for the joint object** has to agree. There is no requirement that an individually chosen preimage match across different senders or that the different values of $u$ use the same summands. Compare the [affine sum transform](../l3-dual-images/fast.md#a-sum-operation-with-smaller-intermediate-tables) at `7a15697a0edb11ab287dd0b7770cfdbade5a993f`. Here we condition on a particular known attainable label and keep only one requested bit. We need neither an output table of all coordinates nor a test that all the label-only constraints are satisfied. In fact on a good map even label feasibility follows from the scalar tests. After fixing any decomposition, all forms killing the kernel impose their exact equations. The differences between these forms run over the annihilator of $`H(\ker F)`$, so the requested label differs from the decomposed label by an element of $`H(\ker F)`$. For the circuit the prior existence of the **specified** pair is important because we want the very same image at every sender.

## Apply it to one receiving row

In this construction $n$ denotes the number of ordinary columns and $s$ the group length, independent of the smaller data matrix used for the adverse tests. For the fixed matrix $A$, mask $X$ and prefix $i$, put $`W_i=\mathrm{span}\{A_j:j\in X,\ j\le i\}`$. Use the common base map $C$ and $`Z=CY`$. At rank index $r$ put $`J_r=(r-\Lambda,r+\Lambda]`$ with zero padding. Version $j$ uses the invertible row map $`P_j`$, list $`E_{jk}`$ of $d$ auxiliary columns, and maps of the form $`H_{jl}(Z_{J_r},z)`$ on image and auxiliary pairs $`(Y,z)`$. Its name $R$, zero or a base unit, asks for
```math
      Y\in W_i,\quad z\in\mathbb F_2^d,\quad
      (P_j(CY+E_{jk}z+R))_{[r]}=0 .                                   \qquad (15)
```
Both $`P_j`$ and its inverse have bandwidth at most $`\Lambda`$. The old activation and index checks are as in [the shared scan](../l3-shared-amplification/scan.md#physical-slots-and-order-of-the-tests).

Take a complete receiving row at a good label map of a good active receiver. Its flags identify a single pair $`(Y,z)`$ in (15), even on a mask where the current count is understated. For a sender indexed by $`j'`$ at the **same** count and rank use the [original joint query](../l3-shared-amplification/scan.md#ask-for-one-new-coordinate)
```math
        B=R+E_{jk}z,\qquad
        Q=B+\iota_{J_r}(Z_{J_r}+B_{J_r}) .                             \qquad (16)
```
The extension $`\iota`$ ignores padded positions. By inverse bandwidth, $Z$ agrees with $B$ through $`\max(0,r-\Lambda)`$. Therefore $`Q=Z`$ through $`r+\Lambda`$ on actual coordinates.

For each sender list $`k'`$ and map $`l'`$ take
```math
 \begin{aligned}
 V&=W_i\times\mathbb F_2^d,\qquad
 F(Y',z')=(P_{j'}(CY'+E_{j'k'}z'))_{[r]},\\[0pt]
 H(Y',z')&=H_{j'l'}((CY')_{J_r},z'),\qquad
 v=(Y,0),\quad \beta=H_{j'l'}(Z_{J_r},0).
 \end{aligned}
```
Take $e$ to be this sender's encoded bit of any specified group of $`CY'`$ as in [the product code](../l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags). The summands are the first $r$ transformed rows of the named terms in (16), using a leading zero name. **The same pair $`(Y,0)`$ is feasible at every sender and every list**, since forward bandwidth gives $`Fv=(P_{j'}Q)_{[r]}`$. This identity supplies the essential existence hypothesis of (14) before reading even one reply. The needed sender label is a fixed linear function of the receiver's own known boundary with **zero** auxiliary input. The receiver's old map or auxiliary value cannot simply be reused for that label.

Compute (14) for each sender map and take the strict majority for each answer bit separately at a fixed sender list, then OR across lists. Gate by complete receiver presence, matching indices and sender activation. All strong guarantees below concern good receiving maps in good versions.

* At a good sender the good maps give only subrecords of its encoded bit on the **specified $Y$**. This follows from (14) with the original one-sided bounds on its input tables. A missing sender state can supply silence. At the true indices the good sender's onto list and exact name tables give the exact answer.
* All but fewer than $s$ senders obey those bounds on a successful outer trial. The positive product decoder recovers a subrecord of each actual bit of the specified group of $Z$, and the exact group at the true indices. Apply it separately for each requested group. A faulty sender may differ from the correct word in every group.
* A colliding receiving map may ask meaningless questions. We will vote over the receiving maps before reusing the extended flags. No reply at this stage reads another reply.

## Implementation of a variable sum

Precompute the scalar flags of Step 1 for every unit name at a sender, map, list and selected group. It suffices to take the two flags for $e$ at each label after gating by original complete presence. Any flagged bit has an actual witness by the table upper bound. At an exact table every occupied label is complete. Precompute each receiver auxiliary column's scalar flags as a parity sum of the corresponding unit flags. The same scalar projection can be used for every occurrence in the queries to that sender.

If a term is selected by a bit of $z$ or $`Z_{J_r}+B_{J_r}`$, use the zero name for its zero flag and the desired term for its one flag. The OR of the gated values is correct on the complete genuine receiving row. A zero name may always be included as the leading summand. The parity sum of dense names here is simply the longer expansion into projected unit terms. At an onto list every term has a preimage, including repeats. At other lists the one-sided proof still applies.

After precomputation the price per request and sender list and map is $`O((s+q+d)2^q)`$ binary gates when $`\Lambda=8s`$. This includes forming $`\beta`$ in $`O(qs+qd)`$ gates, the tests $`u\cdot\beta`$, the two input and output signs, and every scalar addition and choice. In particular no factor $s$ for the length of an intermediate **vector** is needed on top of the number of terms. The remaining price of acquiring the unit flags and selecting the coordinates is charged separately.
