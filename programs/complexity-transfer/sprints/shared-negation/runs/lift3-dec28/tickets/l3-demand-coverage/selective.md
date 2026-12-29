# Physical separation with selective admissions and labels

**STRESS · gadget · candidate.** The [first wire argument](physical.md) used fidelity at equal projected images. Here a reader may decline to supply records on **any** other input. It may use the entire suffix to make that choice. It may also change the label of every reported record. We use a whole-reader guard and a live-count guard. Under these different hypotheses a quartic obstruction up to logarithms still holds, with arbitrary gate sharing. Every counted record occurs in a successful presentation on a **positive** mask of one fixed mark.

## The price and the guard

Use exactly [the same middle specification](terminal.md), with $`P=16v`$, $`M=16P`$, $`m=M+2g`$, $`16\le g\le\ell=\log_2P`$ growing and $`h=g`$. Fix a positive integer $H$ at most a fixed power of $`\ell`$. Define

```math
      r=\lceil\ell^2\rceil+H,\qquad
      a=\lfloor P/(256r)\rfloor,\qquad n=ra .
```

Here $r$ counts blocks. There is a legal matrix, mark and order with $n$ designated cuts forcing

```math
            \Omega\big(n\,(a/r)\,a\,n\big)
                      =\Omega(P^4/r^3)                            \qquad (9)
```

physical gates for the following class of certificates. All size estimates hold for every sufficiently large order. Menus and numbers of addressable rows per request have arbitrary fixed polynomial bounds. They are fixed given the matrix and mark. No uniformity of these choices is needed.

At each cut a reader has an arbitrary linear map $Q$ on the ambient space. Write $S$ for the real enabled prefix span. A lift of an operand $v$ is a vector in $S$ mapped to $`Qv`$. A common space of auxiliary outputs may be factored out in $Q$, including a sum of available lists. Readers can use different projections even in the same scan. The following three rules concern only the displayed test masks.

1. **Coverage on use.** At each designated cut at least one reader supplies individual lifts of the compulsory terms below. At this use $`\dim(S\cap\ker Q)\le H`$. For each requested future choice counted below, somewhere in its polynomial menu of rows there is an actual lift with its $`8n`$ observed coordinate bits exposed simultaneously on wires. The positions of the rows are free to vary with the input. It suffices to have those one-sign wires even if other rows are arbitrary. In particular genuine complete singleton rows in two-sign tables suffice. No one circuit for identifying useful rows is assumed.
2. **Guard on the reader.** On a mask where the reader cannot supply a particular compulsory term because its projected image is missing, its counted one-sign outputs are zero. In fact we use this only for the specified block terms and only when the projected image strictly drops from its value on a previous use. A passing common onto check implies this rule if it gates all outputs. A common admission requiring all the compulsory operands does too. Nothing requires the reader to activate whenever this obstruction is absent.
3. **Guard on the count.** The report slot at a designated cut is off when the true count there on the exact layer is one less than the designated count. The two live thresholds at anchor $M$ imply this on weight $M$, also for slots packed with modulus at least two. No separate count input is supplied.

Allow arbitrary choices of covering reader at each cut and collaboration in computing every bit, including the guards. In particular the total number of comparisons or voters is never multiplied by a putative independent gate cost. A final vote rule ensuring even one such successful reader at each designated cut suffices. There is no assumption of independent random tables, full fidelity on a local domain, or fixed labels across two masks. The output being priced is the device carrying the guarded certificates in addition to whatever decision it makes. Whether decision alone requires them is open.

## One matrix and two families of signs

Take $`K=15P`$ top units. In the bottom space take a direct summand $`U=\bigoplus_{i=1}^r U_i`$ with $`\dim U_i=a`$ and units $`u_{ij}`$ in each block. Use additional independent directions

* $`c_1,\ldots,c_n`$ for advancing the cuts,
* $`z_j,z'_j`$ for $`1\le j\le a`$,
* $`f_i`$ for $`1\le i\le r`$ and one alternate direction $`f'`$,
* $`P-2n-2a-r-g`$ spare units.

The resulting dimension is $`P+1-g`$. Embed $U$ by the linear map described next into $`8n`$ ambient coordinates, with the $c,z,z',f,f'$ directions on coordinates outside them. Use the spares, which occur after every designated cut, to complete the independent system. This is possible since $`9n+2a+r+1\le P+2g`$. All coordinates below refer to this fixed embedding, before drawing any tops.

**Coordinate spreading.** Fix an injective linear map from $U$ into $`8n`$ bits such that on **every** linear subspace of dimension $`s=\lceil r/64\rceil`$ the restricted coordinate functionals include at least $n$ distinct nonzero forms. For a fixed subspace the $`8n`$ independent random forms restrict to independent uniform draws. If fewer than $n$ nonzero types occur, at most $n$ positions together with zero describe all of them. Union over the describing positions, then over subspaces, gives the sufficient upper bound

```math
          2^{ns+8n}\big((n+1)2^{-s}\big)^{7n}=o(1).
```

Indeed $`s/\log_2 n`$ diverges. Failure of injectivity has probability at most $`2^{-7n}`$. This fixed choice is essential for counting **different coordinates** of the same exposed response.

**Columns in order.** After the top units put $`16a`$ positions in each $`U_i`$ containing a basis for every hyperplane in it. Independent fair choices work by the two-functional count $`2^{2a}(3/4)^{16a}`$ per block. Next put one position per $`c_l`$, with a cut immediately after each. In the suffix offer another copy of every $`c_l`$ and the following choices.

* At each $j$ supply both alternatives $`z_j+\beta_j\sum_i u_{ij}`$ and both $`z'_j+\beta_j\sum_i u_{ij}`$ for $`\beta_j\in\{0,1\}`$.
* For every $`i,j`$ supply $`u_{ij}`$, $`u_{ij}+f_i`$ and $`u_{ij}+f'`$.
* Supply the spares and $`2g-1`$ zero bottoms.

Give the mark bottom $`\sum_l c_l+\sum_j(z_j+z'_j)+\sum_i f_i`$. The count of specified ordinary positions is at most $`16P+19n+2a+g`$. Give all nonunits and the mark independent uniform tops and fill to $`2M`$ with at least $`14P`$ independent uniform full columns, always disabled here. The [same estimates](vote.md#paired-choices) give all three augmented conditions simultaneously. The fixed embedding does not affect any of those estimates.

**Positive masks for cut $l$.** In each block choose a nonzero functional $`x_i`$ freely, and enable an early basis of its kernel. Enable all top units. Enable the first copy of each $c$ except that for $`l\lt n`$ take the second copy at $`l+1`$ instead. Enable the pair indicated by each $`\beta_j`$. In each block choose $`j_i`$ with $`x_i(u_{ij_i})=1`$ and enable just $`u_{ij_i},u_{ij_i}+f_i`$ among the block's last three-way choices. Enable all spares and $g$ zero bottoms. Fix basis and index ties once. The total is

```math
          K+(n-r)+n+2a+2r+(P-2n-2a-r-g)+g=M .
```

Rank is $`M-g`$. The private $c,z,z'$ coordinates force every indicated column of those types in every expression for the mark. The shifts in the paired choices cancel. Each $`f_i`$ then forces the second term of its block and applying $`x_i`$ forces the first. These terms sum to the marked bottom. Top units correct the remaining coordinates. Changing any one of the second terms to the choice with $`f'`$ gives a true negative of the same rank and count, by the lost $`f_i`$. Both signs extend through all higher weights by adding the remaining zero bottoms. Only positives of weight $M$ are needed for (9).

Write $`V_l`$ for the sum of the top, $U$ and the first $l$ clock directions $`c_j`$. Extend each $`x_i`$ by zero off its own block in this space and write $`\pi=(x_1,\ldots,x_r)`$. At the specified cut the real prefix is $`S=\ker(\pi|_{V_l})`$ of count and rank $`K+n-r+l`$. At any later designated cut in the same mask, the count is one short of its designated value. This proves the claimed separation by the third rule.

## Fix compulsory future choices before varying the normals

For a used reader write $`D=\ker Q`$, $`A^*=V_l\cap D`$, $`A=\mathrm{pr}_U A^*`$, $`A_i=\mathrm{pr}_{U_i} A`$. Individual lifts of the $r$ special unshifted terms give

```math
       \pi(A)=\mathbb F_2^r,\qquad QS=QV_l,\qquad
                  \dim A\le\dim A^*\le r+H\le 2r .                \qquad (10)
```

In fact subtract each lift from its request to obtain a vector of $`A^*`$ with the required unit value. The kernel of $`\pi`$ on $`A^*`$ is $`S\cap D`$. A used reader also has $`Qz_j\in QV_l`$ for every $j$. These consequences let us ignore incapable choices when fixing the future word.

For every remaining reader let $`p_j`$ be the $U$ component of a representative of $`Qz_j`$ in $`V_l`$. The unprimed requests have representatives with $U$ parts

```math
                   v_j=p_j+\beta_j\sum_i u_{ij}.
```

Top coordinates are adjusted separately in the representative because all top units are in $`V_l`$. For a fair word, in each block the projected $`v_j`$ modulo $`A_i`$ have rank at least $`a/8`$ except with exponentially small probability in $a$. Expose $`\lfloor a/3\rfloor`$ fresh indices, choosing the next unit outside the span of previously used units, previous answers in that block and $`A_i`$. There is room since $`2a/3+2r\lt a`$ eventually. Each step raises rank with conditional probability at least one half. The fair-binomial lower tail proves the estimate. Union over the actual polynomial bank and all cuts and blocks fixes a **single** word. Shared choice bits between blocks cause no problem in this union.

## A sequence of successful domains in one cut

Vary the nonzero normals freely except that $`x_1`$ must vanish on a subspace $`B\subset U_1`$, initially zero. For

```math
                    R=\lfloor a/(8r)\rfloor
```

successive steps, choose a reader used on at least a $`1/J`$ fraction of the current choices, where $J$ bounds the number of readers at the cut. Such a reader exists by coverage. Keep that successful domain for the step. Then enlarge $B$ by its $`A_1`$, using at most $`2r`$ more dimensions. Thus $`\dim B\le a/4`$ and the next domain remains large. All choices in **every later step** annihilate that earlier $`A_1`$. The earlier reader now misses the first block's prescribed unshifted term, since its normal takes one there. Its projected image is strictly smaller than $`QV_l`$. The guard silences all its counted wires. This charges physical separation between steps without assuming separate implementations, a uniform success fraction over the original family or success of any fixed reader through time.

## Counting even when labels and lifts depend on the suffix

Consider a single step and its reader. Fix the restriction of $`\pi`$ to $A$ and one row location for each of the $a$ unprimed compulsory names by pigeonhole on the successful domain. With at most $F$ available locations for each name, the loss factor is at most $`2^{2r^2}F^a`$. A location includes every selector needed to specify the entire observed word in the wiring. We use just one actual row per name per input before this thinning. We need no gate locating that row.

Under uniform normals, allowing zero and keeping the linear constraint on the first block, the tuple of $`\pi(v_j)`$ for all names is uniform on a linear space of dimension at least $`(r-1)a/8`$. Indeed each block after the first supplies the rank just proved, and those normals vary independently. Conditioning on nonzero normals initially retains at least half the choices since $`\dim B\le a/4`$. A subset of fraction $`\delta`$ of the larger domain must realize at least that fraction of the image values, by equal fiber sizes. On the thinned successful domain there are at least

```math
      2^{(r-1)a/8-1-\log_2 J-2r^2-a\log_2 F}\ \ge\ 2^{ra/16}      \qquad (11)
```

different tuples eventually. Here the projections and labels can be tailored to this matrix, with arbitrary fixed polynomial exponents. We have $`r/\ell\to\infty`$ and $`a/r\to\infty`$.

For a supplied lift let $`y_j`$ be its $U$ part. Then $`y_j+v_j\in A`$ and $`\pi(y_j)=0`$. Knowing the tuple of $`y_j`$ and the fixed restriction of $`\pi`$ to $A$ recovers every $`\pi(v_j)`$. Hence (11) lower bounds the number of actual word tuples. Each individual word takes at most $`2^{2r}`$ values because it lies in $`v_j+A`$. The $`8n`$ observed coordinates are precisely its fixed embedding since all spares are still in the suffix.

Order the names by index. Call a name large if for **some** fixed values of the preceding words there are at least $`2^s`$ choices of its word in the thinned domain. If there are $p$ large names the number of tuples is at most $`2^{2rp+s(a-p)}`$ by multiplying the maximum numbers of children at successive positions. With $`s=\lceil r/64\rceil`$, (11) implies $`p=\Omega(a)`$. For each such name fix one witnessing prefix of the tuple. The span of differences of its possible words has dimension at least $s$. By coordinate spreading there are $n$ coordinates giving distinct nonconstant functions on these choices. Indeed distinct nonzero restrictions on the difference span imply distinct varying values on the set itself. The corresponding wires are distinct from those of **all earlier names** because the earlier words and their locations are fixed on this comparison. This argument allows an arbitrary choice of lifts within the kernel and an arbitrary starting location at every mask.

This gives $`\Omega(an)`$ distinct wires taking one somewhere in the successful domain of each step. They are all new relative to previous steps by the reader guard. They are distinct across cuts by the one-short count test, taking the earlier cut's positive masks for that comparison. Subtract the $`2M`$ input wires and two constants from the resulting $`\Omega(nRan)`$ wires to obtain (9). No matter how the implementation shares other work or counts unhelpful votes, it must pay at least this much for its whole circuit.

## Escape tests

The second rule is consequential. If each request is retained even after the **common** projected image fails, some other request may still be answerable. Killing $`A_1`$ alone no longer forces silence of its wire. The first rule is also substantive. A table of independent marginals with two possible signs everywhere need not expose any simultaneous word, even when every coordinate has a witness. Most directly, the two future choices in each pair sum to a fixed term, so a procedure carrying their joint contribution can avoid these individual answers altogether. On the restricted two sign families a positive AND over the blocks of the OR of all permissions with that block's $`f_i`$ already decides, in $`O(n)`$ gates. It need never expose the lifts. Finally, a bank that changes the order can put an operand before these cuts. The proof permits arbitrary processing order of the physical gates but fixes the sequence of requested observations.
