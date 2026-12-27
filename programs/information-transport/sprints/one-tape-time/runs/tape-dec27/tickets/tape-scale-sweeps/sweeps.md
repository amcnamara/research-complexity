# Reusing one work tape for long positive calls

**Decision on [scale](../../../../../../OBLIGATIONS.md).** Head travel, chronological order, positive queries on the polynomial donors and the local packet prices together leave the varying-exponent gap open. For each fixed degree $`j\ge1`$ there is an actual deterministic one-head computation satisfying all these tests with

```math
T+\sum_{i=1}^v M\max(2,a,s)^j
\le N^{1+\rho}\,\mathrm{poly}(n)=o(N^{2\mu}).
\qquad (3)
```

The computation decides a **different predicate** exactly. It needs no randomness, simultaneous streams or free rewind. At one choice of constants it even has sound acceptance on every input and accepts all the designated donors. It rejects some individually cheap YES inputs on the same fixed-prefix slice. This identifies a missing use of completeness in a lower bound based only on such donors and sound splices. There is no algorithm here for deciding the original language.

[The pin argument](pins.md) shows why retaining even a small common part of these query words across arbitrary continuations forces high movement under exactness. [The monitor comparison](monitors.md) treats restrictions on observed calls alone. See [the audit](audit.md) for proof dependencies and checks.

## Model and constants

Use [the earlier oracle and packets](../tape-scale-queries/queries.md) at `69e938735126c4e58ee2eac0151020e14805ebc2` and the [column lemma and notation](columns.md). Thus $`N=2^n`$, $`A=Y_n(S)`$, $`S=\lfloor N^\mu\rfloor`$, the last quarter has $`L=N/4`$ bits, and $`B_{2^a}=Y_a(\lfloor 2^{a\nu}\rfloor)`$ for each valid arity. All other lengths have a constant reply. Each transition sees the current symbols, writes the old work cell and moves at most one cell. There is a pausable one-way raw input with permanent marker and one initially blank work tape over a fixed finite alphabet. A transition can append one bit to an invisible buffer, submit and erase it for a membership bit, or do neither. There is one final decision bit.

Choose $`j`$ first and $`\sigma=1/(2j+2)`$, $`\mu=1-\sigma/2`$, $`\nu=1/(j+2)`$, $`\alpha=(j+2)\sigma`$, $`\rho=\mu-\sigma`$. In particular $`1/2\lt\mu\lt1`$ and $`0\lt\nu\lt\mu`$. Use $`a=\lfloor\alpha n\rfloor`$, $`M=2^a`$, $`s=\lfloor M^\nu\rfloor`$, $`v=2^{\lceil\rho n\rceil+c}`$. Use any of the following constants. The donor law in [columns.md](columns.md) stays fixed within each comparison.

| Choice of $`c`$ | Allowed fixed $`\delta`$ | Strongest guarantee shown here |
| --- | --- | --- |
| $`c_0=\lceil\log(1/\sigma)\rceil-4`$ | $`0\lt\delta\le1/3`$ | Even the number accepted on the slice is below $`\lvert A\rvert`$. |
| $`c_0+9`$ | Same | Some NO inputs on the very same slice must pass. |
| $`-4`$ | $`0\lt\delta\le\min(1/3,4\sigma)`$ | Every acceptance with the zero prefix belongs to $`A`$. |

The first two choices work for every fixed allowed budget fraction, including ones independent of $`j`$. The last works, for example, at $`\delta=1/4`$ through $`j=7`$. It works for every $`j`$ if the fixed fraction can also be chosen after $`j`$. We make no such adjustment to an already specified law.

## A machine with a pending query at the cut

On any input use the column values of (1) and encoded words $`E_\ell`$ from [columns.md](columns.md). Accept precisely when all $`v`$ replies are YES. For a globally sparse or sound version require also that the first $`3L`$ bits are zero. Use this version with the permitted $`f=0^L`$ donor. Without that prefix test the assertions concerning a fixed slice hold for any permitted $`fff`$, except that the stated soundness guarantee is for the zero slice. No prefix is needed to form a column.

1. Append a zero before scanning. Copy every raw bit into a consecutive work cell, advancing both heads one place per bit. The cut immediately before inspecting $`z`$ has identical state, work head, old contents and one pending zero on every continuation of the prefix. Leave the input on its marker thereafter.
2. Determine the length on the work tape, for instance by marking every second surviving cell per pass, detecting nonpowers and counting the passes. Pay $`O(Nn)`$ for these scans and returns. Mark the suffix and check the optional prefix by a further scan. On invalid lengths submit the orphan bit, ignore its reply and reject. Do the same for the finitely many valid lengths below a fixed size sufficient for the chosen parameters.
3. For $`\ell=0,\ldots,v-1`$ in order, scan the stored last quarter from left to right. At row $`x`$ add $`y(x)x^\ell`$ to a field accumulator for the current group. At the last cell of that group emit its entire encoded portion of $`E_\ell`$ in order. Skip only the very first bit of $`E_0`$, already pending. Use masks in increasing order, including the unused chunks with their prescribed zeros. Every actual append occurs **at that last cell**, returning there from any local calculation first. Clear the accumulator between groups. Submit once after the final group. Keep the conjunction of the replies in finite control and continue every sweep regardless of the result. Return the work head to the stored suffix for the next sweep. Neither the old buffer nor its length is read.

The model needs only a fixed number of tracks. Use a marker for the current cell and a sliding work area of $`\mathrm{poly}(n)`$ adjacent cells for the parameters, counters, field operations and current row. A shift of this area by one cell costs $`\mathrm{poly}(n)`$ steps by copying on a spare track and clearing the old track. A standard binary counter suffices for row, column, group, address and mask. All arithmetic uses polynomially many bit operations per row or emitted bit, including repeated squaring to the fixed-length exponent. Each such operation can scan the polynomial-size area and return. Only a result bit needs to be carried back to the append cell. At a group boundary clear data-dependent temporary bits, keeping only public counters and the conjunction. The schedule can be made independent of the data by fixed-length loops, using the same scans for both values in Boolean operations. There is no additional work head. The copy, length computation and marking preserve the original stored row bits.

For uniformity fix a conventional computable basis in the row law before drawing any donors. One concrete choice for the power-of-two width $`b`$ uses quadratic towers. Start with $`\mathbb F_2`$ and $`c'=1`$ of absolute trace one. At each doubling take a root $`t`$ of $`X^2+X+c'`$ and use the old basis and its multiples by $`t`$. No old field element solves this equation, because the absolute trace of $`x^2+x`$ is zero. The conjugate of $`t`$ is $`t+1`$, so the new $`c't`$ has relative trace $`c'`$ and absolute trace one. A constant number of smaller multiplications suffices at each doubling by $`t^2=t+c'`$. Thus ordinary bit operations in the basis have polynomial cost in $`b`$, also on the sliding work area. The [column identities](columns.md) hold in any fixed binary basis. A different arbitrarily advised, noncomputable sequence of bases would require its own uniform implementation.

## The actual cost

The $`v`$ scans read $`L`$ cells each with paid returns, and the machine actually appends $`vM`$ bits including the initial zero. Consequently on every large input the post-cut work displacement $`D_{\rm work}`$ and total elapsed time $`T`$ satisfy

```math
\Omega(Nv)\le D_{\rm work}\le T
\le O((Nv+vM)\,\mathrm{poly}(n))=O(Nv\,\mathrm{poly}(n)).
```

The motions include the length scans and travel to and from the local work area. This bound allows polynomial factors in $`n`$, with $`M\le N`$. For the proposed conditional bill, $`s=\Theta(N^\sigma)`$ eventually exceeds $`a`$ and $`2`$. Since $`\alpha+j\sigma=1`$, the added term is $`\Theta(vN)`$. Finally $`1+\rho=2\mu-\sigma/2`$ proves (3) with strict slack at every fixed degree. The oracle bit really does cost one transition here. The extra summand is only the proposed price in [the prior degree test](../tape-scale-queries/scale.md#test-of-the-simulator-degree). There is no assertion that a substitute for the oracle can be run at that price, or that independently positioned producer and consumer heads can be combined for free.

## Every shift has large local projections

Take the [piece, visit, packet and label definitions](../tape-scale-queries/queries.md#group-visits-as-in-the-single-output-proof) literally. With $`g`$ the ceiling binary log of the work alphabet size set $`k=\lfloor Jb/4\rfloor`$ and $`W=\lfloor k/(16g)\rfloor`$. Assign steps to the slab of the old head, for **any** shift of the width-$`W`$ tiling. The least-crossing shift required there is included. On the first pass each consumed suffix bit belongs to a different consecutive cell. No slab consumes as many as $`k`$ bits, so there is one piece per visited slab, however many returns to it. The first visits to suffix slabs are in tape order. Grouping pieces until $`k`$ consumptions gives contiguous suffix intervals of length in $`[k,k+W)`$ and possibly one final packet with fewer than $`k`$ consumptions, including zero. Slabs visited for the first time later have no consumption and no appends. There are $`P_*=\Theta(L/k)`$ packets.

All appends for a group across all $`v`$ calls belong to the packet owning its last stored cell. Let $`m_p`$ count the groups so owned by packet $`p`$. Since $`vb=o(k)`$, each full packet owns groups and

```math
m_p\le 2+(k+W)/(vb)\le q,\qquad
\sum_p m_p=L/(vb).
```

Indeed $`k+W\le17Jb/64`$ and $`J/v\to\infty`$. Every call therefore spans multiple visits and is named, the first one being pending at the cut. Its incident packet count is at least $`P_*-1`$ and at most $`P_*`$. The head positions, intervals and shift choice in this statement are common to all donors since the movement schedule is fixed. Visit boundaries need not line up with group boundaries.

The projection of call $`\ell`$ onto its actual positions from $`p`$ is a one-to-one encoding of $`m_p`$ field values. The missing bit at the cut is a constant, and all unit masks are still present. Each choice of those values occurs in a **complete** positive word on this source by (1) and (2). Its label is the literal projection under the earlier positive-catalogue rule. No negative certificate or outside symbol is involved. At each submission the alternative answer would change the running conjunction on these paths. Thus for the earlier projected prices $`h_{\ell p}`$ and their sum $`H`$,

```math
h_{\ell p}\ge b m_p,\qquad
H_\ell\ge L/v,\qquad H\ge L . \qquad (4)
```

The same lower bounds hold for the marginal entropies in bits, with equality, and all the projections **at one packet across all calls** have joint entropy $`v b m_p`$. This follows from the joint uniformity of the $`m_p v`$ original rows under the very same donor draw. Summing these local entropies does not assert independence across packets. The whole transcript of words determines $`z`$ and has entropy $`Jb`$ on donors, since at least $`J`$ rows occur. For any two columns the probability of equal encoded words is at most $`2^{-bq}`$ by restricting to $`q`$ groups. Thus the chance of any repetition is at most $`\binom v2 2^{-bq}`$. Since $`\log|B_M|=\Theta(sn)`$, [charging just distinct positive words](../tape-scale-queries/polarity.md) still costs $`\Theta(Sn)`$ except on that event.

### Even after conditioning on local boundary information

Fix a packet and disclose its entire earlier record **apart from** the projections. Each packet contains $`O_g(1)`$ pieces meeting the suffix. In fact at most two suffix slabs are partial, each other suffix slab consumes $`W`$ bits, and the extra prefix and scratch slabs can be numerous but have no data-bearing suffix cells. There is no snapshot fee since no slab splits. On the initial copy the only exposed data are current input symbols at slab ends. The length, marking and return scans use no suffix data in their control. During a column scan, only the active group can affect any local work or control data, and at the end of the group these data are cleared. The answer bits and the prefix check are fixed on the donors.

Discard groups that meet or come within the polynomial scratch radius of a boundary of any of these suffix slabs, also discarding the two extreme groups of the suffix. At most $`O_g(1)`$ groups are discarded per packet because $`vb`$ dominates the radius. This includes the groups that could affect a visit to a neighboring slab outside the suffix. Visits farther away have no such data. The packet's remaining record fields, including all its crossing states, now depend at most on the discarded groups. Current input symbols after the copy are the marker. Crucially, a cumulative field sum is never carried from one group into another.

The union of the discarded groups and the packet's owned groups still has cardinality at most $`q`$ by the strict slack above. Joint uniformity leaves every retained owned field value uniform and independent even conditional on the other record fields. Therefore the sum over packets of the corresponding conditional joint entropies of all their projections is at least

```math
L-O_g(P_* v b)=L-o(N).
```

This refers to conditioning each packet on **its own** other fields. Conditioning on the combined records of all other packets is a different operation. The conclusion concerns real variable data on a reused layout, even with many visits to the same slab.

## Which correctness requirement failed?

**Always a genuine loss of completeness.** On the fixed slice choose $`p=\lceil 3sn\rceil`$ groups and vary just one bit in the first row of each, with all other suffix bits zero. There are enough groups since $`2^h/(sn)\to\infty`$. Every such suffix has a circuit with $`O(np)=o(U)`$ gates by OR of address tests. Yet the zeroth column includes the group sums and its unit masks reveal those $`p`$ bits. By [tree counting](../tape-scale-stream/cut.md#model),

```math
\log|B_M|\le(s+1)\log(a+s+2)+O(s+1)\lt p .
```

Some such column must be rejected. This happens on a true YES input **with the very same prefix**, even without the optional prefix check. No search for a hard word is involved. Conversely each individual reply can affect the decision as the input varies. Prescribe a rejecting column for just that call and all-zero columns for all the others, using the bijection (1) on unrestricted suffixes. On the donors every reply is pivotal as a Boolean input to the conjunction.

**Size test.** Given the prefix, the acceptance set is a product of allowed column values under the change of variables (1). Each encoded column determines its values. For $`c=c_0`$ the log number of accepted tails is thus at most

```math
v\log|B_M|\le(2C\sigma+o(1))S n\le (1/4+o(1))S n .
```

Here $`1/16\le C\sigma\lt1/8`$. The [packing bound](../tape-scale-stream/cut.md#an-identity-with-freedom-in-the-last-quarter) gives $`\log|A|\ge(\mu-o(1))Sn`$. The accepted count is smaller even than the number of true YES tails with **zero** prefix, by packing circuits on $`n-2`$ bits at threshold $`S-5`$ and adding the selector. The optional prefix check gives the same upper bound on the total accepted set. Small cardinality alone does not prove inclusion.

**Failure of soundness for the large constant.** In each column allow only its first field coordinate to be nonzero, an arbitrary function of the $`h`$ group bits of gate size at most $`s-8`$. Its encoding uses at most eight extra gates by testing the first chunk and masking with its first mask bit. The log number of choices is at least $`s\log s-O_j(s\log n)`$. Indeed the same packing proof works with $`s-8`$ and $`h`$ since $`\log(s-8)/h\to2/3`$. The row and column address lengths there total $`\log(s-8)+O(\log n)\le h`$. Choose independently in all columns. For $`c=c_0+9`$, now $`C\sigma\ge32`$, so the log number accepted on the slice is at least

```math
v(s\log s-O_j(s\log n))\ge (3C\sigma/4-o(1))S n
\gt \log|A| .
```

Thus some NO inputs pass, even with the prefix fixed. This establishes the difference between positive replies on every donor and a sound splice on arbitrary inputs.

## A globally sound version

For $`c=-4`$ and $`\delta\le\min(1/3,4\sigma)`$, require the zero prefix. We show **all accepted inputs** have a circuit of size at most $`S`$. No assumption of polynomially generated rows is made in this implication.

Write the subspace polynomial of [the column lemma](columns.md) as $`D(X)=\sum_{i=0}^r d_i X^{2^i}`$. It has distinct roots so its constant derivative $`d_0`$ is nonzero. At a row argument $`x`$ in group $`u+V`$, the Lagrange cardinal polynomial for that node in its group is

```math
L_x(T)=\frac{D(T)-D(x)}{(T-x)d_0}
=\sum_{\ell=0}^{v-1}\theta_\ell(x)T^\ell,\qquad
\theta_\ell(x)=d_0^{-1}\sum_{2^i\gt\ell}d_i x^{2^i-1-\ell} .
```

In the last sum $`0\le i\le r`$. The quotient takes value one at $`x`$ by the derivative formula and zero at every other node in its group. Expanding the differences of powers gives the coefficient formula. By (1), for **any** received rows,

```math
\sum_{\ell\lt v}\theta_\ell(x)w_\ell(u)
=\sum_{x'\in u+V} y(x') L_x(x')=y(x). \qquad (5)
```

For each fixed $`\ell`$ compute $`\theta_\ell(x)`$ from the address in $`\mathrm{poly}(n)`$ gates using the displayed sparse formula, repeated squaring and fixed field coefficients. Multiplication in a fixed binary basis has a polynomial-size Boolean circuit already by its structure constants. For the requested lane the map sending a field value $`w`$ to that bit of $`\theta_\ell(x)w`$ is binary linear. Its $`b`$ mask coefficients are obtained by substituting the basis vectors, at polynomial cost even for a variable lane.

Take a witnessing $`s`$-gate circuit for each accepted $`E_\ell`$. Evaluate it on the group bits of $`x`$ at **six** chunk indices with the corresponding padded mask pieces. XOR these bits to obtain the desired lane of the $`\ell`$-th summand of (5). This works because the word actually written on every input has the given mask encoding. A circuit with arbitrary answers on the extra mask positions would not suffice. XOR over the columns, then gate the result by the two high address bits to give the prefix zeros. Total size is at most

```math
6vs+v\,\mathrm{poly}(n)+O(1)
\le (3/4)N^\mu+o(S)\le S
```

since $`v\lt N^\rho/8`$ and $`s\le N^\sigma`$. These are existential circuit witnesses. There is no step that extracts a circuit from the single reply bit.

## Consequence for the proof method

For the stated sound version even a lower bound that sees all local transitions and query data, plus sound acceptance everywhere and completeness on **these donors only**, cannot force the bill $`N^{2\mu}`$ up to subpower losses. The very same computation meets those premises on every donor at (3). For arbitrary allowed fixed $`\delta`$ the first comparison already rules out repairing (4) of [the earlier price argument](../tape-scale-queries/scale.md#a-price-on-a-single-path) just by head geometry, actual variable words, ordered calls or a bound on the number accepted. The examples do not exhibit the two-sided equivalence on all inputs required there. Nor do they require any installation of the hypothetical subroutine.

A stronger test would use completeness on other easy continuations of the **same configuration**. A first such family is the sparse suffix family above. It obstructs this precise conjunction. To exclude arbitrary adaptive strategies one would need to force a costly change of queries or accepted combinations across such families despite their different data, including the possibility of negative replies. No such lower bound follows here.
