# What must cross the coarse boundary

**WINDOW · circuit · interface lemma.** Let $`K_0\le S`$ be the length of the next coarse block. Use [the two local families](record.md#record-on-one-row). At the end of the old block $`K=k=0`$, and count and rank are unchanged by the reset. This note gives a sufficient distributed output, the local work on the two sides of it, and the remaining long request. It does not assume a free change of coordinates on an input-dependent vector.

## Exact output requested per receiving row

Fix a complete row of a good map at a reliable version $`(c,j)`$, with name $R$, auxiliary list $E$ and actual pair $`(Y,z)`$. Write $`G_b=(bs,(b+1)s]`$. Keep its short raw data, auxiliary part and all long symbols unchanged. To replace the two local families the **only new information** needed is the following separate coded flags for that pair,
```math
 \begin{array}{ll}
   \phi_j((U_cZ)_{G_b}) &
       G_b\cap J_\lambda(r,K_0)\ne\varnothing,\quad G_b\cap J_\lambda(r,0)=\varnothing,\\[0pt]
   \phi_j(Z_{G_b}) &
       G_b\cap J_\Delta(r,K_0)\ne\varnothing,\quad G_b\cap J_\Delta(r,0)=\varnothing .
 \end{array}
```
Only actual tape groups are taken. An equivalent interface replaces all touched groups including those retained. At an active false guess the flags returned for a relied-upon row must be subsets of the indicated values. At the true count and rank every requested value at every good complete row must be exact. As elsewhere the meaning of exactness uses a single high value flag. Gate the reattachment by that very old row and its activation. Retain only complete rows after adding required values. Do not require anything of missing old rows or from a receiver that is not reliable. Suppress all data if the old slot was inactive. No fresh count or rank, oracle for eligibility, or selection of a good center may be supplied.

There are $`O(1+S/s)`$ requested symbols per receiving row. They cover the whole lookahead **in distributed form**. The center and global tapes need not agree. A symbol supplied at another version on the same nominal name may refer to another solution. It is useful here only after identifying the receiving vector or proving a change of equations that has the same effect.

The newly touched groups extend to the right. A center group in the first line has coordinates strictly above $`r+\lambda`$ and at most $`r+\lambda+K_0+s-1`$, so its symbol as a function of $Z$ has support in
```math
          (r+\lambda-D_0,\ r+\lambda+D_0+K_0+s-1] .
```
This uses one application of the displacement of $U_c$ and $`\Delta=D_0+\lambda`$. A new global group lies strictly above $`r+\Delta`$ and ends by $`r+\Delta+K_0+s-1`$. Thus **all** new observations are fixed linear forms on the global interval
```math
       J_\Delta(r,0)\quad\cup\quad(r+\Delta,r+\Delta+K_0+s-1] .
```
The final $`s-1`$ slack covers the last aligned group even if only its first coordinate is needed. The old part already has a distributed representation. The external service can return the symbols directly. In particular there is no obligation to present a word of length $S$ as an extra input to each fine scan.

## Recovering an old global coordinate locally

At $`K=0`$, all the groups of $s$ coordinates touching $`J_\Delta(r,0)`$ have global symbols on every live version of the center. For this particular receiving row use [the fine correction](local.md#a-correction-between-two-fine-versions) for these groups on the **old** center tables. It only requires the ordinary raw $`J_\lambda(r,0)`$ in center coordinates. Every good response now refers to the requested $Y$, so each group is safe, and exact at the true pair. This gives access to $`Z_{J_\Delta(r,0)}`$ at cost
```math
                 O\big((1+S/s)s^2\big)=O(Ss)
```
per receiving name up to the stated label factors. One can query the groups individually, discarding temporary decoded values after use. No such materialized word survives into the next stored row. In particular the local read does not first reconstruct $`X_c`$ over a long interval and then multiply it by the full inverse $`U_c^{-1}`$.

For physical group selection, at each rank the first and last relevant group numbers are fixed. For each of $`O(1+S/s)`$ relative groups, form selection flags for a residue slot by ORing the old rank flags in its preimage. This costs $`O(n)`$ per group and version up to slot factors. Reading the chosen slot even by a linear scan of all $B$ positions per name fits the repeated local price. The first partial group, last partial group and zero padding use the same rules. The output bits can be realigned by binary shifts. If any bit needed to ask the next question is missing, suppress that question or the affected row. Its silence is allowed. All required values are available on the true path.

## Translating a request across centers

The following gives the algebraic input to a long scalar service, independently of the price of that service. The row still has a **center** name. For the receiving center put
```math
       B_0=U_c^{-1}(R+Ez),\qquad J_0=J_\Delta(r,0),\qquad
       Q_0=B_0+\iota_{J_0}((Z+B_0)_{J_0}).
```
Inverse displacement for $`P_{cj}U_c`$ gives $`Z=B_0`$ through $`\max(0,r-\Delta)`$. The locally available correction forces $`Q_0=Z`$ through $`r+\Delta`$. Thus for any sender in center $b$ and any of its fine projections $P'$,
```math
              (P' U_b(Z+Q_0))_{[r]}=0 .
```
The name in that sender's coordinates is $`U_bQ_0`$. The desired sender label is $`H'((U_b Z)_{J_\lambda(r,0)},0)`$. All coordinates required for this label are supported on $J_0$. Only the sender's short window is needed. The pair $`(Y,0)`$ belongs to that fiber, so lookup at the indicated label is sound by the same projected-member proof as for a fine read. It is exact at a true matching slot with complete projected sums on an onto list and enough good maps. Absent or mismatched slots supply no flags. One cannot simply keep the same physical unit name in another center, even when the rank is the same.

A sender could offer scalar tables at global unit names $`e_t`$ by synthesizing its own name $`U_b e_t`$ from center units. Each needs only $`O(S)`$ fixed terms by displacement, including a leading zero. Each scalar is first gated by full presence. A bounded number of aligned global groups covers the displayed lookahead. If desired, do this for all names and a bounded number of selected global symbols at $`O(nS)`$ per sender version before width factors. It is important that an onto list stays fixed during a sum. When working in the reverse direction, $`U_c^{-1}R`$ for a center unit likewise has $`O(S)`$ terms. The dense columns of $`U_c^{-1}E`$ are public constants. Their projected tables can be made once per required version pair with $`O(n)`$ additions per column. A correct protocol can also avoid conversion of the stored names and instead use the formula for $`U_b Q_0`$ directly. These are availability statements. They do not make all ordered pairs of long requests free.

## Costs on either side of the unknown service

Suppress $`2^{O(g+\sqrt u)}`$. All bounds per row here are total work per receiver version divided by the $`\Theta(n)`$ names. As before the slots and the number of maps and lists are included in that convention.

* Computing the part of $`B_0`$ on $J_0$ need not pay a rank-dependent dense matrix product for each name. For each rank $r$ and each offset in $J_0$, select each required fixed dense auxiliary coordinate by the one-hot rank, costing $`O(nS)`$ over coordinates per column. Then combine with the $d$ auxiliary bits of the receiving row. For the unit contribution use this separate rule. For name $`e_a`$ its vector $`U_c^{-1}e_a`$ is a fixed word within distance $`D_0`$ of $a$. Only $`|r-a|\le D_0+\Delta`$ can give a nonzero contribution. OR the rank flags inside this range into the signs of each bit of the bounded offset, using shared prefix and suffix ORs outside the range to select all zeros. Pad the fixed word on both sides and align it by conditional binary shifts of an $`O(S)`$ array, then take the required slice. The signs of the offset and all shifting gates cost $`O(S\log(2S))`$ per name. Zero names use the zero word. Rank flags are needed only in the receiver's own slot.
* For a **particular** sender center, the $`O(s)`$ rows of $U_b$ needed for its label cost $`O(Ss)`$ to apply to the old global interval on one receiving row. Selecting all the coefficients once by rank costs $`O(nSs)`$ per center choice before using them at names. These costs cannot be multiplied by an uncharged number of different centers. Any protocol asking many centers must account for that sharing as part of the external service.
* If the external service internally produces the raw global suffix on the **same receiving pair**, compression to the distributed output costs $`O(Ss)`$ per receiving name. Indeed precompose each centered group symbol with $U_c$ at design time. There are $`O(1+S/s)`$ required forms with $`O(S)`$ possible coefficients apiece. Select the coefficient signs from the $`O(n)`$ rank flags once for all names using $`O(nS(1+S/s))`$ gates per version. Apply these forms to complete value flags, gating by availability, at cost $`O(S(1+S/s))`$ per row. Both fit since $`S=s^2`$. Global group forms fit as well. The two ring masks and output positions are functions of rank and phase. There is no need to multiply a dense matrix by a vector of length $S$ at all $S$ output coordinates. Returning only the listed symbols with the required guarantees suffices directly.

The global implication still needed here is a simultaneous implementation of that service on all receiver names and versions, including correct translation to the represented vectors, failed senders, label selection and all long work within the claimed price. Its cost is distinct from the old-group reads and local storage proved here. Similarly the center and version success populations cannot be inferred from this deterministic calculation.
