# Independent check of one submission with two small covers

The answer to the [assigned existence question](../../results/tape-check-cuts.json) is **yes**. I checked [the pinned construction](https://github.com/amcnamara/research-complexity/blob/8d32528ba6c0dc2120b68ca4b86045969510603e/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-cuts/cuts.md) and give a derivation below. The separate cuts let the side with a middle group and one exterior choose a local witness. A real traversal can enforce identity of the two exteriors, so the same rule can force agreement with every middle bit.

## Checking the imported premise

The source appeals to an earlier circuit calculation. What is needed is a pointwise statement for **every** fixed binary seed $V$. Neither a distributional estimate nor injectivity of the family would suffice in its place. Here is a direct gate count independent of the imported proof.

Let $`N=2^n`$, $`\ell=\lceil\log_2 n\rceil`$, $`256n\ell\le S\le n^2`$ and $`k=\lfloor(S/(256n))^{1/3}\rfloor`$. Let $`a=2^f`$ and $`q=2^j`$ be the least powers of two at least $`nk/\ell`$ and $`k\ell`$, respectively. For large $n$, $`1\le k\le n^{1/3}`$ implies $`1\le f,j\le 2\ell`$ and $`f+j\lt n`$. The seed has length

```math
P=aq^2\lt(2nk/\ell)(2k\ell)^2=8nk^3\ell\le S\ell/32.
```

At table position $i$ decode its zero-based binary address as $`(u,x,y)`$, with the final fields of widths $f$ and $j$. Let $`\pi(i)`$ index $`(x,y,c_u(x,y))`$ in the concatenation order of their binary coordinates. Use the fixed polynomial bases, coefficient order and padding in the question. Reordering wires for a fixed convention costs no gates.

**Evaluation.** In a polynomial basis of degree $d$, multiply with $`d^2`$ pairwise ANDs, at most $`d^2`$ XORs to collect equal degrees and at most $`d(d-1)`$ XORs to add the fixed reductions of the high coefficients into the low ones. The reduction matrix consists of constants, since the residues of the high monomials are fixed. Adding a chunk costs at most $d$ further XORs. Implement XOR by AND of the OR and the negation of the AND, four gates. Even $`13d^2`$ gates per full Horner step therefore suffice. Free constants pad the last chunk on each level. Process chunks from highest degree to lowest, starting at zero, using $x$ and then $y$ as evaluation points. With $`r=n-f-j`$ this costs at most

```math
\begin{aligned}
13\left(\lceil r/f\rceil f^2+\lceil f/j\rceil j^2\right)
&\le 13(nf+f^2+fj+j^2)\\[0pt]
&\le 26n\ell+156\ell^2\le 32n\ell\le S/8
\end{aligned}
```

eventually. The factor saved by chunking is important at the lower threshold.

**Selector.** Let $`h=2^{\lfloor\log_2\ell\rfloor-1}`$. Then $`\ell/4\lt h\le\ell/2`$ and $h$ divides $P$ for all large $n$ since both are powers of two and $`P\ge nk^3\ell`$. Share the negations of the $`f+2j`$ selector bits. A binary multiplexer then costs three gates. Form all $`2^h`$ possible functions of the low $`\log_2 h`$ bits by individual trees on $h$ constant leaves. Including the negations this costs at most $`3h2^h+f+2j=O(\ell\sqrt n)\le S/8`$ eventually. For each high address wire in the library output for that slice of $V$. This is a choice of wiring in a circuit for the fixed seed, with free fan-out. The final tree costs at most

```math
3P/h\lt 12P/\ell\le 3S/8 .
```

Thus $`(V_{\pi(i)})_{0\le i\lt N}`$ is YES, with slack, uniformly even as $S$ changes rounding regimes. This resolves the circuit premise using only the specified binary bases and gate conventions.

## What one cut can certify

Put $`p=\lfloor n/32\rfloor`$, $`g=\lfloor n/(32\ell)\rfloor`$, $`L=pg`$ and $`B=\lceil N/L\rceil`$. Take $B$ consecutive blocks, truncating only the last, each divided into groups of $p$ consecutive positions with a possible short final group. Apart from the layout encoding, the word consists of one triple $`X\,Y\,\mathrm{rev}(Z)`$ per block, with exteriors of length $P$ and $Y$ the length of that block. On arbitrary words these fields are separate variables. For a group compare the two projected exteriors with the middle in increasing order. Fail exactly if both first disagreements occur at the same finite position. Return one iff every group passes.

Within a fixed layout, local tests on each side form one rectangle. A cut meets the interior of at most one triple. Impose success of all intact triples on their respective sides for reply one. A failure among intact triples costs just two rectangles for reply zero, according to which side contains a failure. In the crossing triple a failing group can be named and all three bits at each of its positions exposed. Each bit is checked wherever it physically lies. This takes at most $`g2^{3p}`$ labels. For success there is at most one group split through the middle. Expose those triples of bits and check success using at most $`2^{3p}`$ labels.

For any other group the side with the entire middle also contains a full exterior. Write $E$ for that exterior projected to the group, $F$ for the other projection and $Y$ for the local middle. The bits of $F$ may be on either side. Here are two checks.

* **Source labels.** The local side may certify $`E=Y`$. Otherwise it computes the actual first disagreement $j_0$. For success the other projection must either agree with $Y$ there or have a disagreement somewhere earlier. Both possibilities suffice, and they exhaust success. The label names $j_0$, possibly an earlier position, and the relevant middle bit. Verify the named position and middle bit locally, and check the single required bit of $F$ on the side holding it. At most $`1+2p+2p^2`$ labels suffice.
* **Independent labels.** Allow a clean label, or name just $i$ and $`E_i`$. Verify all $`E_t=Y_t`$ for $`t\lt i`$ and the named bit locally. Require $`F_i\ne E_i`$ on its owner. A simultaneous first disagreement cannot precede $i$ because the local projection matches every earlier bit. It cannot come later because the projections already differ at $i$. Simultaneous disagreement at $i$ is impossible over binary bits, since two bits both different from $`Y_i`$ would be equal. Conversely if $E$ first disagrees at $j_0$ and $F$ agrees with $E$ up through $j_0$, the group fails. Thus success with a dirty $E$ supplies the named bit at some $`i\le j_0`$. This uses at most $`1+2p`$ labels. See [the checked factorization](Covers.lean).

For either scheme, the product of label choices gives a conjunction of local predicates on each side. Conflicts concerning repeated bits give empty products. No independence is needed. Counting with the larger bound, both colors separately cost at most

```math
D=3+g2^{3p}+2^{3p}(1+2p+2p^2)^g\le 2^{n/2}
```

eventually, since $`3p\le 3n/32`$ and $`g\log_2(1+2p+2p^2)\le n(2\ell+3)/(32\ell)`$. This includes a cut between triples or at an end. Only one triple incurs a product of choices.

## One oracle over all lengths

Write $`M=N+2PB`$, $`\lambda=\lceil\log_2(n+1)\rceil`$ and $`H=4\lambda+1`$. The source starts with the code

```math
1^\lambda 0\,\mathrm{bin}_{\lambda}(n)\,\mathrm{bin}_{2\lambda}(S).
```

It fits because $`n\lt 2^\lambda`$ and $`S\le n^2\lt 2^{2\lambda}`$. The initial run determines the entire code length, hence the codes are prefix-free. For a given positive $m$ allow only enabled pairs with $`m=H+M`$. A fixed code can be required by local predicates even for a cut through the code. Reject all words with no qualifying prefix.

To count these rejections let $`u=\lfloor\log_2 m\rfloor`$. There are at most $`(1+u)^3`$ eligible pairs since $`n\le u`$ and $`S\le n^2`$. If any qualify, read a prefix as long as the longest eligible header. This determines whether the word is malformed. Fixing that prefix across the cut defines a rectangle. This uses at most $`2^{4\lceil\log_2(u+1)\rceil+1}`$ extra rectangles. Thus each reply costs at most

```math
(1+u)^3\sqrt m+2^{4\lceil\log_2(u+1)\rceil+1}\le m
```

eventually. For lengths with no qualifying header, the entire domain and the empty set have covers of size one and zero. Choose an absolute lower bound on enabled $n$ so all estimates hold and $`m\ge 2^n`$ clears the last cutoff. This handles every short positive length. Give the empty word reply zero.

**Independent encoding check.** The existence claim can even dispense with a header in the word. Interpret the same code from the low end of a binary integer, with its first bit least significant. Let $m$ be the least integer at least $M$ having these $H$ low bits. Distinct pairs cannot share $m$ by prefix-freeness in that reading order. The extra $`m-M\lt 2^H=O(n^4)`$ ignored bits at the tail have no effect on the tests or their counts. Use just that layout at $m$, returning zero on unassigned lengths. Now $`D\le\sqrt m`$ directly. The common preparation marks the padding and the oracle is a fixed function of the submitted word. The machine needs no length observation.

## Accounting through the verdict

Use a fixed finite number of tracks. A short path in the original layout starts at the header and appends it while moving to the first of $P$ marked seed cells. On its first rightward traversal the machine guesses, stores and appends each seed bit. Subsequent traversals read and append those same bits. The adjacent $L$ ruler cells record boundaries. On each used cell append the current input bit and advance input. Check the end marker after **every** advance, including the last ruler cell. Turn on the last used cell when that marker or the ruler boundary is reached. Hold input, return to the seed and append every stored bit in reverse on the way back. At its first cell either turn for the next block or submit once and halt with the reply. Flags and one remembered end test suffice. Stays can separate any operations. No empty block, extra traversal, coordinate query or reset is needed. In the alternate layout start on the first seed cell and after the last return walk left across a marked padding segment, appending zeros. The first seed flag indicates if this segment is empty.

On every such path, both exteriors of every block arise from one persistent $V$. Failure on a group now means precisely a mismatch anywhere with the projection. Thus every short acceptance is YES by the circuit estimate. Each required table has a witnessing choice of $V$. Incorrect guesses can reject YES inputs. Unequal exteriors are allowed on arbitrary query words, yet they never occur during this procedure.

For completeness on other YES inputs, a second branch can use an arbitrarily long, finite, common prepared list of all YES rows for the parameters. For example, place it beyond the ruler with local boundary flags and an end flag. Scan forward to it while holding the input. At each row start choose to skip the row or compare it with the input in order. A chosen row ends the branch, accepting only at exact agreement through the end marker. Reaching the end flag without a choice rejects. The scan advances monotonically and the list is finite, so even the path skipping every row halts. It makes zero submissions. This is an existential use of unrestricted preparation. No bound on list size or generation cost is assumed. Neither branch obtains an input-specific seed as advice.

For the original branch, start at the first header bit and halt on the first seed cell. On a block of length $t$ the distance to the last used ruler cell is $`P+t-1`$. Counting both ways gives exactly $`H+2(N+(P-1)B)`$ work-head moves with this turning convention. Query length is $`H+M`$. Replacing $H$ by the padding length gives the alternate counts. Since $`L=\Theta(n^2/\ell)`$, $`B\le 1+N/L`$ and $`P\lt S\ell/32`$, both costs are

```math
O(n^4+N+PB)=O\!\left(N\left(1+\frac{S\ell^2}{n^2}\right)\right).
```

This is $`O(N(1+\ell^2))`$ and hence at most $`N^2`$ eventually, uniformly in $S$. The input domain here is length $N$ under its own common preparation. All short paths consume it and halt even if the chosen seed is wrong.

## Adverse split

As a check on which cuts matter, tie both exteriors to the same seed in one block and fix the rest at passing constants. If $d$ different coordinates occur, vary just those bits and take the corresponding middles as columns. By the diagonal rule the outside-versus-middle acceptance matrix is the identity of order $`2^d`$. Each accepting product covers at most one diagonal entry. On the first full block the first $`\min(aq,L)`$ positions have distinct low pairs. Both $`aq/n\ge k^2`$ and $`L/n`$ diverge uniformly. This explains why treating separate certificates at two boundaries as a single product certificate for exchanging the middle would fail. The assignment asks only for individual prefix cuts.
