# Reading one bit in the sender's coordinates

**WINDOW · circuit · use of a supervisor observation.** The supervisor proposed keeping only the sender label and one encoded bit in the sum, then looking up the sender label computed by the receiver. This note tests that proposal in the original active-state scan. The separate improvement here is to issue many such requests together and reuse their answers across ordinary input steps.

## Common setting

Use the [code and projection construction](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md), [scan](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/scan.md) and [physical scheduling](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/price.md) at the pinned revision. Work on an arbitrary fixed binary matrix $A$ with $n$ columns and $O(n)$ rows, target $v$, mask $X$ and one prescribed interval $`[a,a+g)`$ of mask weights, with $`0\le a\le n`$ and $`16\le g\le\log_2 n`$. This is a positive decision with no rank, sign or validity advice and no assumption on enabled nullity. Put $`u=\lceil\log_2(n+2)\rceil`$. We allow the following choice of scale. For a fixed $`1/3\le\theta\le1/2`$ set
```math
 \begin{aligned}
 b&=\lceil\sqrt u\rceil,\qquad h=\lfloor\log_b(n^\theta)\rfloor,\qquad
 s=b^h,\qquad p=(16b)^h,\\[0pt]
 \Lambda&=8s,\qquad N=4s\lceil(n+\Lambda+2s+1)/(4s)\rceil .
 \end{aligned}
```
Here $h$ is the product code depth, independent of grid notation in the receiver. There are $`N/s`$ consecutive groups of $s$ base coordinates and $p$ versions of one common sequence of $N$ forms $C$. A version stores only its own coded bit per group. The larger $N$ leaves room at the right edge. For these scales $`n^\theta/b\lt s\le n^\theta`$, $`p/s=2^{O(u/\log_2 u)}`$, $`N=O(n)`$ and $`g+s\le\Lambda`$ eventually. These inequalities preserve all the projection and distance estimates. They hold also when choosing $\theta$ separately in that closed interval for each $n$.

At prefix $i$ write $W$ for the true enabled span, $\rho$ for its dimension and $x$ for its enabled count. Fix a good common sequence. In particular the first $`\rho+s`$ forms separate $W$ enlarged by the target and next column. Each version uses a fixed invertible two-stage row change $P_j$ with both displacements at most $`8s-2`$. For a live count and rank $`(w,r)`$ in a good version,
```math
 0\le x-w\le g-1,\qquad \rho\le r+x-w,\qquad r\le\rho+d .
```
Here $d$ is the auxiliary dimension. In a given version with a given auxiliary list $E$, name $R$ and map $H$, the mathematical fiber and label are
```math
 \begin{aligned}
 \mathcal F(R)&=\{(Y,z)\in W\times\mathbb F_2^d:
             (P_j(CY+Ez+R))_{[r]}=0\},\\[0pt]
 J&=(r-\Lambda,r+\Lambda],\qquad
 Z=CY,\qquad L(Y,z)=H(Z_J,z).
 \end{aligned}
```
Indices start at one and coordinates outside the tape are zero. The $q$-bit label is linear. At a good individual map it is injective on the zero fiber, hence on every fiber separately by subtraction. At each relevant list a strict majority of the maps are good. At $`(x,\rho)`$ some list is onto, meaning all right sides have a preimage. Use the dimensions, votes and good-map invariant of the [protected routing construction](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md), with $`f=2\lceil\sqrt{48u}\rceil`$, $`d=2f+6`$, $`q_0=g+d+2f+6`$, $`q=q_0+\lceil\log_2(4q_0)\rceil`$ and $`t=16u+1`$ lists and maps. In particular $`q=g+O(\sqrt u)`$ and $`d=O(\sqrt u)`$.

## A projected reply

The record of a good map is bounded flag by flag by the mathematical fiber at the actual input. At the true state it is exact. A complete stored row has presence and an asserted value for each data coordinate. Thus at a good map it comes from one pair, including on a false guess. In the next calculation require the receiving row to be complete. Let its pair be $`(Y,z)`$. The circuit has $`Z_J,z`$, its name $R$ (zero or a base unit) and the corresponding list $E$. Use the earlier [query (3)](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/scan.md#ask-for-one-new-coordinate)
```math
 B=R+Ez,\qquad Q=B+\iota_J(Z_J+B_J).
```
Here $`\iota_J`$ extends the displayed coordinates by zero. Inverse bandwidth gives $Z=B$ through $`\max(0,r-\Lambda)`$. Consequently $Q=Z$ through $`r+\Lambda`$. This implies that **at every sender**, for every list, $`(Y,0)\in\mathcal F'(Q)`$ by forward bandwidth. This is membership in the mathematical fiber. It does not require the sender to have retained the row.

Use the same count and rank, including a check of their positive one-hot indices, and the sender's own maps $H'$. For a particular group let $\sigma$ be the sender's coded linear form on $Z$ for that group. Once per sender, gate each stored row by its complete presence **before** projecting to just the flags for
```math
                 (H'(Z_J,z'),\sigma(Z))\in\mathbb F_2^{q+1}.
```
The auxiliary variable here is the sender's $z'$. For each query sum these projected sets at the names composing $Q$. As in (3), start with $R$, add the chosen auxiliary columns of the receiver, and add the boundary correction one unit at a time. Precompute projected tables for each dense auxiliary column from the sender's units, starting with the zero name. Conditional terms use the zero-name table when their coefficient is zero. Never insert a constant zero **record** for a missing table.

There are two possible additions. Directly OR over pairs with a given sum, or take the affine hull of the sumset by the [two positive transforms](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md#affine-addition-with-short-observations), with empty hull for an empty input. Both preserve containment in the projected true sum fiber. Indeed each sum has a preimage obtained by adding the two pairs, and its enclosing true projected fiber is affine or empty. At the true state and an onto list, exact inputs give the entire projected sum fiber. Given a desired preimage, subtract any preimage of the second name to obtain one for the first name. This also proves exactness for repeated terms and conditional zero terms.

For each sender map look up the two flags at
```math
                            H'(Z_J,0).
```
Compute this key from the receiving row using the **sender's** matrix. The sender need not return any boundary or auxiliary values. In the true sender fiber at $Q$ the pair $`(Y,0)`$ has this label. Injectivity at a good sender map now implies that **any** asserted symbol comes from this very pair. The proof works even if only part of that fiber survived. The answer may be silent. At the true state an onto sender list gives both correct flags in the sense of the exact two-flag representation, one high and one low. Vote over sender maps on each flag within a list, then OR over lists. Silence is safe. Insisting on a particular list being onto, using the receiver's own key or treating missing flags as a zero symbol would each lack this argument.

If the sender never passed admission at this slot, has different indices or is absent, force both outgoing flags to zero. At the true state of good versions these tests pass. There is no reliability assumption on a bad sender or on queries asked for a bad receiving map. Contributing to a good receiver always uses the vote over maps for the same query. All responses are computed from the old tables, before any updates that use those responses.

## Local cost

Direct addition in $`q+1`$ dimensions costs $`O(2^{2q})`$ positive gates. The projected affine addition costs $`O((q+1)2^q)`$. Computing $`H'(Z_J,0)`$ takes $`O(sq)`$ gates from complementary value flags and a fixed matrix, and lookup at that key takes $`O((q+1)2^q)`$ gates. There are $`O(s+d)`$ selected terms after the dense precomputations. The resulting request cost has **one** factor $s$ up to powers of $u$, with no boundary passing through a projected addition. The original obstruction to dropping the boundary applies to an unnamed solution of the sender equations. It does not apply when a known member of the fiber supplies the key. The price of moving the group and the extra factor for all receiving labels still have to be charged.
