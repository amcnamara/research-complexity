# Named marginals of every sublogarithmic order can miss both optima

**Candidate for the barrier obligation.** Let $`m=2^a`$. For every prescribed integer sequence $`2\le k=k(a)=o(a)`$, for all sufficiently large $a$ we may take
```math
w=\min\{a^2,\ k\,2^{\lfloor a/k\rfloor-5}\},\qquad
c=a+1+w,\qquad n=5m+4c. \qquad (1)
```
Then $`w/a\to\infty`$. There are two total Boolean decisions of length $n$ with identical observations below, including **every named pattern on at most** $k$ **columns**. Their optimal worst-case costs satisfy

| Exact resource | Repeated table | Hard table |
|---|---|---|
| Paid binary De Morgan gates | $`\Theta(m)`$ | $`\Theta(mw/a)`$ |
| Work-head moves after common preparation | $`\Theta(m)`$ | $`\Theta(mw)`$ |

The same hard sequence works for both bounds and against every fixed machine. Both ratios diverge. The table entries are indexed by the input addresses. Neither decision must produce a witness. The hard choice is by counting. The cheap table may also be chosen nonuniformly.

There is a separate sharp answer for **reconstruction** in this family. Order $`a+1`$ reads entries directly. With the required distinctness and $`w\ge2`$, order $a$ already determines every entry. Order $`a-1`$ can fail. The distinction matters because reconstructing an object with free computation does not price an implementation.

## Exact comparison

Keep the [preceding model and observations](https://github.com/amcnamara/research-complexity/blob/7bc7b7b47a8dc045ec0bbbc401a016506cd3ac33/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distances/distances.md#fixed-test-and-implementation-rules), with the following column change. The $m$ base rows of $B$ are the $a$-bit strings $x$ in lexicographic order. The $c$ named columns are the $a$ digits of $x$, the constant zero and $w$ further bits $`A_j(x)`$. Require all columns distinct up to complementation. Each pair of different columns then both agrees and disagrees somewhere. Each pair of different rows agrees on the zero column and disagrees on a digit.

The word $I,J,y,K,L$ has field lengths $`2m,2c,m,2c,2m`$. Require $I,J$ one-hot, at a signed row $`(x,\alpha)`$ and signed column $`(z,\beta)`$ respectively. The two signs of each choice occupy adjacent slots, sign zero first. Require $K,L$ to be the reversals of $J,I$ respectively. Reject on any failure. Otherwise accept just when
```math
\bigoplus_i y_i=B_{x,z}\oplus\alpha\oplus\beta .
```

Here are the observations. No individual orientation probes are supplied.

1. Give every prefix versus suffix answer matrix in this order, up to coherent tree bijections from each end. They may toggle only the first payload bit, the pivot, by that end's addresses. Give the layered graph of residuals with both terminals distinguished and all edge labels except on the pivot level, and the full per-address payload tables up to the left toggle. The maps themselves remain hidden.
2. Give the labelled verdict counts conditional on fixing any coordinates leaving a free payload bit or leaving both copies of an entire address field free. For every subset of physical input positions give the bit saying whether restriction to those positions identifies the accepted word uniquely among positives.
3. Give all named pattern counts on at most $k$ base columns over the $m$ rows, including digit and zero columns. Also allow column complements and the version with each row doubled by its bitwise complement. These are exact counts. No column permutation is needed.

Items 1 and 2 agree for all allowed $B$. Toggle the pivot from each end by the difference of the two entries there, using zero on invalid local addresses. At each cut the side with the pivot has its local addresses. Valid copies make the two values agree, and invalid words with faulty addresses still reject. The maps commute with shortening, identify equal residuals by the cut bijections, and preserve transition labels outside that one level. For conditional counts either toggle a free payload bit or sum over the two signs of a free address.

For the recovery bit, a signed choice is seen if either copy of its slot is tapped. Seen choices are isolated, and unseen choices in a field form one class. Two missing payload bits allow a parity-preserving collision. With one missing, both address partitions must be discrete and this suffices. With none missing, each product class must be separated by parity. A class above size two fails. A doubleton from one field separates for every value of the other precisely for opposite signs of one base choice, by the agreement and disagreement properties above. Thus this test uses the full raw recovery profile. Finally in item 3, complements permute patterns and row doubling adds the complemented counts. It suffices to match the ordinary counts.

Charge every AND and OR of fan-in two, unary NOT and constant once in a nonuniform circuit, with free wiring, input access, output selection and fan-out. A machine has a deterministic finite control, a separate pausable one-way input with permanent end marker and a two-way work tape of fixed finite alphabet. It reads current symbols, writes at its one work head and moves that head by at most one cell per step. There is no clock, coordinate readout, jump or reset. Allow any fixed permutation of the input slots depending on the decision. Its initial state, tape and position may depend arbitrarily on the decision and size, common to all inputs. Count all work moves through halt. Require halting and exactness, including rejection of all wrong lengths under the same preparation. Fix sufficiently large constant state and alphabet bounds before pointwise minimization. Our upper bounds each use one fixed control for all lengths and parameters. Lower constants may depend on these bounds.

## Many choices in one profile

All logs are binary. Set
```math
t=\lceil\log a\rceil,\quad G=2^t,\quad H=G^2,\quad
\ell=a-3t,\quad h=2^\ell,\quad m=GHh .
```
Split the row into a high block name of $`3t`$ bits and a local address of $`\ell`$ bits. There are $`GH`$ consecutive blocks of $h$ rows. The first $t$ bits group these into $G$ regions of $H$ blocks each.

On one block allow an arbitrary $`h\times w`$ table of further bits. Keep only tables whose columns are nonconstant, distinct up to complementation from each other and distinct up to complementation from each local digit. Of the $`2^{hw}`$ choices, the excluded fraction is at most
```math
2^{1-h}\left(w(\ell+1)+\binom w2\right)=o(1).
```
Indeed a forbidden match of one column to a fixed string or another independent column, in either polarity, has probability $`2^{1-h}`$. This restriction in every block suffices globally. High digits are constant inside each block.

Group the surviving tables by every pattern count through order $k$ on their $`p=\ell+w`$ local digit and data columns. The number of count coordinates and the number of profiles are bounded respectively by
```math
D=\sum_{i=0}^k 2^i\binom pi\le (2ep/k)^k,\qquad (h+1)^D . \qquad (2)
```
For the first bound, evaluate $`(1+2z)^p`$ at $`z=k/(2p)\le1`$, bound it by $`e^k`$ and divide by $`z^k`$. Here $e$ is the base of natural logarithms.

To check the growth even for very slowly diverging $`a/k`$, put $`u=a/k`$. The ratio in (1) is $`\min\{a,2^{\lfloor u\rfloor-5}/u\}`$, which tends to infinity. Eventually $`p\le2w`$. Equation (1) and $`4e/32\lt1/2`$ give $`D\le2^{a-k}`$. If $`k\ge6t`$, this is at most $`m/a^6`$. For $`k\lt6t`$, the cap $`w\le a^2`$ gives $`\log D=O(\log^2 a)`$, so again $`D\le m/a^6`$ eventually. As $`h=m/G^3\ge m/(8a^3)`$,
```math
D\log(h+1)=o(hw).
```
Using ordered lists of column names in place of subsets in (2) would lose the factorial saving needed for the growing orders.

Take a largest group $`\mathcal F`$. Then $`\log|\mathcal F|\ge hw-o(hw)`$. The easy table repeats a single member in every block. For the other choices use arbitrary members independently in different blocks. For any pattern query, the high digits decide which blocks contribute, the zero column is fixed, and each contributing block gives the same local count. In fact this holds even when **all** high digits are separately conditioned on before specifying at most $k$ local columns. Distinct block assignments give distinct tables and distinct decisions, since zero signs, correct copies and zero payload test any chosen entry. Thus a single common profile contains at least
```math
|\mathcal F|^{GH}=2^{(1-o(1))mw} \qquad (3)
```
decisions. No independence of entries within a group is assumed.

## Implementing the easy decision

**Gates.** Check one-hot validity, signs, reverse copies and parity with linear scans using $O(m)$ gates. XOR costs constantly many gates. To extract the row digits, use a balanced binary OR tree on the $m$ base row indicators. At each level OR the right-child activities to get the corresponding digit. The sum of the level sizes is linear. Gate each digit by its column indicator. Separately pool rows by their local address with $O(m)$ gates. For the data columns, OR the conjunctions of a local address indicator and a column indicator over the ones of the repeated table. This costs $`O(hw)=O(m)`$ gates. The zero column needs no contribution. All outputs other than the final decision may be discarded.

**One work head.** The construction must avoid chasing a distant copy of the table once per address bit. In the original input order, prepare $G$ consecutive regions. Each has the following contents.

* For each of its $H$ blocks, use a header of $`3t`$ cells holding its high digits and then a strip of $h$ cells for the row address pairs, one per local address.
* After these blocks put **one** lookup table for the region with $h$ records in local order. A record stores the $`\ell`$ local digits, zero and the $w$ data bits at that address in the repeated member. Give each record a live flag, initially set.

Use boundary marks at all levels and a constant number of scratch tracks on this same head. Since $`w+\ell+1=O(H)`$ and $`t=O(h)`$, a region occupies $`O(H(h+t)+h(\ell+1+w))=O(Hh)`$ cells. Total preparation length is $O(m)$ including copies. Fields and marks fit a fixed product alphabet.

1. Sweep the strips consuming and saving the $I$ pairs in order. Check uniqueness and retain the sign. Return to the chosen block by the active pair. Mark the block and mark, on a scratch track, exactly the strip cells strictly before the chosen local address. If that address is $v$ there are $v$ such marks.
2. With input paused, repeatedly scan **only this region**. Keep every second scratch mark, counting from one. Remember the parity of the old number of marks. In the lookup table visit the live records in order, retaining just those whose current zero-based live rank has the remembered parity. Count survivors only up to two. Stop after a single survivor remains, leaving it marked.
3. Consume and save the first $`3t`$ pairs of $J$ in the selected block header. Consume and save the remaining pairs in the selected lookup record. Check one-hot validity across both pieces. The prepared bit under the active pair is the required base entry. Retain it and the sign.
4. Rewind and consume one payload bit per strip cell, accumulating parity. Find the selected region and check $K$ against the lookup pairs and then the header pairs in reverse order, reversing the bits of each pair too. From the end, check $L$ against all strip pairs in reverse. Test the marker and the final parity condition. Reject any premature marker, surplus input, invalid field or mismatch.

If there are $q$ marks, the desired record has current live rank $q$. Step 2 changes both to $`\lfloor q/2\rfloor`$. Starting with $`2^\ell`$ live records, exactly half survive each time until one remains. This takes $`\ell`$ rounds, including when $v=0$. The stopping test uses flags, with no numerical length input. All other work uses a constant number of global or partial sweeps. Thus total movement is
```math
O(m+\ell Hh)=O(m)
```
because $`G\ge a\ge\ell`$. This is one finite control, including for arbitrarily chosen $k(a)$ and arbitrarily prepared block contents.

**Linear baselines.** Every payload bit is essential, so a fan-in-two output cone has at least $`m-1`$ gates by backwards expansion. Wrong-length rejection forces an accepting run to reach the marker. With $Q$ states, alphabet size $g$ and $M$ moves there are at most $`(M+1)Qg+M`$ advances on such a run before reaching it. Otherwise within one stationary stretch two arrivals immediately after advances share a state and work symbol. The whole work tape then agrees, so the segment between arrivals, including any pauses, can be repeated to accept a longer word. The argument applies in every fixed order.

## One sequence forcing both high costs

Put $`T=mw`$. We count bad descriptions as in the [distance comparison](https://github.com/amcnamara/research-complexity/blob/7bc7b7b47a8dc045ec0bbbc401a016506cd3ac33/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distances/distances.md#one-hard-table-in-the-same-profile), this time with $`\log(n!)=O(ma)=o(T)`$ by (1).

**Circuit descriptions.** At most
```math
(d+1)(n+d+2)\big(5(n+d+2)^2\big)^d
```
descriptions suffice for circuits with at most $d$ gates, listing types, predecessors and output in topological order. There is arbitrary access to every raw coordinate. At $`d=\lfloor\epsilon T/a\rfloor`$ for a small absolute $`\epsilon\gt0`$ the log count is below $`T/2`$ eventually, since $`\log(n+T+2)=a+O(\log a)`$. Each correct description specifies the full table.

**Tape descriptions.** Fix two signs and values for every payload bit except the pivot. For each of the $T$ data entries take the two valid words varying this pivot. Exactly one must be accepted. For a fixed machine with $Q$ states and $`g\ge2`$ work symbols, let
```math
R=\left\lfloor T/(32\log g)\right\rfloor .
```
List all these test words that accept through halt without leaving radius $R$ around the starting head. These lists are determined by the layout, initial state and initial contents of $`2R+1`$ cells. Truncate simulation on first exit or a repeated complete local configuration including input position. No clock, exterior encoding or absolute displacement can change a listed verdict.

Counting also all choices of signs, nonpivot bits and layouts gives at most
```math
4\cdot 2^{m-1} n!\,Q\,g^{2R+1}
```
lists per control. Their log count is at most $`T/16+o(T)`$, even choosing a permutation after seeing the table. We can simultaneously include every control with $`Q,g\le a`$. Their transition tables need only $`O(a^2\log a)=o(T)`$ bits, and the preceding estimate is uniform in this range.

Discard lists accepting both words of any pair. Each remaining list of at least $`T/2`$ acceptances fixes at least $`T/2`$ specific entries. The list itself names them. Each such list thus fits at most $`2^{T/2}`$ tables in the **unrestricted** cube, an upper bound also for the dependent family (3). Both bad sets together cover at most $`2^{(9/16+o(1))T}`$ tables. Choose one surviving member of (3) at each sufficiently large length. For every fixed machine eventually more than half of the positives in every tested block of $T$ pairs leave the radius for every exact preparation and layout. This gives $`\Omega_g(mw)`$ physical displacement on each of those runs. The blocks partition the positives addressed to data columns, a fraction $`w/c\to1`$ of all positives.

**Matching upper bounds.** For an arbitrary table, partition the $w$ base data selectors into groups of at most $a$ selectors. Build all subset ORs within each group from smaller subsets, at most $`2^a=m`$ gates per group plus shared zero. Each row now combines one wire per group, gated by the row selector. Including digit extraction and all checks, this takes $`O(m\lceil w/a\rceil)=O(mw/a)`$ gates. For movement put a record of $c$ column bits at every row delimiter. Save $I$ at delimiters, use the selected record to consume and save $J$, take one payload bit per delimiter and revisit the saved pairs backwards for the copies. A constant number of full or partial sweeps, checking all invalid cases and length as above, costs $`O(mc)=O(mw)`$. These bounds count every copy physically.

## How much information suffices to identify the table?

At order $`a+1`$, specify all $a$ digits of a row and require a particular data bit to be one. Its count over base rows is exactly that bit. This argument does not require distinctness. At order $a$ there is a sharper conclusion under the required column condition.

Suppose two allowed tables match through order $a$. If a data column differs, write $f,f'$ for its two versions. Fix any $`a-1`$ digits and count ones in this column. The difference $`f-f'`$ sums to zero on each cube edge, so by connectivity it is either zero everywhere or a global sign times $`(-1)^{\sum_i x_i}`$. In the nonzero case $f$ and $f'$ are opposite parities. Thus at most one data column can differ. Choose another $g$ since $`w\ge2`$. It is unchanged.

On every two-dimensional face fix the other $`a-2`$ digits and count the joint ones in the two columns. Equality forces the sum of $`(f-f')g`$ on that face to be zero. Hence the two diagonal sums of $g$ agree. The difference along any one coordinate is therefore independent of all the others, so $g$ is real affine in the digits. A binary-valued affine function on the cube is constant or a single digit or its complement. Indeed every nonzero coefficient has absolute value one and their absolute values sum to the range width, at most one. All these cases are forbidden. This proves uniqueness.

For sufficiently large $a$ and the widths (1), order $`a-1`$ can fail. On the half with first digit zero let one data column be the parity of the other $`a-1`$ digits, or its complement. Make it zero on the other half. Use different singleton indicators on that other half for all remaining data columns. There are enough since $`w\le a^2`$ for large $a$. These columns satisfy distinctness up to complement by their supports and weights. Any tested pattern involving the changed column leaves at least one of its parity digits free in the first half, with every other data bit there zero. Thus the counts match. The two tables differ on $`2^{a-1}`$ rows.

The [minimum trade classification](https://arxiv.org/pdf/1810.02296v2#page=6) also gives the conclusion at order $a$. This endpoint is a reconstruction fact. The $`a-1`$ example only shows ambiguity. The growing **cost** separation is proved above for every prescribed $`k=o(a)`$.

### A specified first difference for the separated pair

If desired the first distinguishing base marginal can be exactly of order $`k+1`$ while keeping both bounds. Include one additional local count in the grouping, the joint count of the first $k$ local digits zero and the first data column equal to 1. The extra factor $`h+1`$ in the number of groups is harmless. Reserve the all-zero high block, using the preceding construction in all other blocks. On that reserved block set all data bits to zero except on the face where the last $`\ell-k`$ local digits are zero. There, make the first data column the parity of the first $k$ digits for the easy table and the opposite parity for the hard choices.

Every pattern through order $k$ agrees by a free parity digit on that face. The added local count over all base rows differs by exactly one, since the ordinary blocks agree on it. Distinctness still follows from an ordinary block. There are $`2^{(1-o(1))T}`$ alternatives since only $`hw=o(T)`$ bits were reserved, so the same unrestricted bad-set count applies. The easy circuit can gate a second local table by the zero-block indicator, and a second lookup track in each region selected by one header flag suffices on tape. These modifications cost $O(m)$ in total. This extra statistic identifies a difference, with no guarantee it certifies a large cost. Either parity choice can itself be attached to a cheap repeated table.
