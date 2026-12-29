# Two lists with at most eight references in total per coordinate

Use the [mutual graph and zero source](../../../../../../CONTROL.md). Here is a fixed set of essential old tables admitting both individual digit tests and a large family of simultaneous switches. These replace the high multiplicities in [the earlier template](../bit-essential-inputs/template.md) and [its return test](../bit-essential-inputs/switch.md) at `547f1e8f361a90463962eb286f2c8baf793c7a76`. We count **all** named occurrences in both old maps together. A slot is one name in one output record.

## Blocks and gates

Put $`\ell=\lceil\log_2 m\rceil`$, $`k=\ell-\lceil(\log_2\ell)/4\rceil`$ and $`s=2^k`$. Reserve a sufficiently large constant number of aligned blocks of length $s$ for auxiliary work, plus the final fragment. There are $`\Theta(\ell^{1/4})`$ remaining blocks, which we take consecutive and call layers. Reserve one zero guard block on each side of this sequence and keep the first block for the special coordinates. Each layer has the same sparse set of helper offsets, specified below. All other layer positions are ordinary.

Write $X$ for the departure, $Y$ for the arrival. A record of $S$ defines $`Y_i`$ from $X$. A record of $P$ defines $`X_i`$ from $Y$. Every ordinary record in both maps uses the sorted names $`a\lt b`$ and table

```math
                        D(a,b)=a\land\neg b
```

where the arguments on the right are the named values. Call its two slots positive and negative. The base names at index $i$ are $`i-s,i+s`$. This gives **four** uses per interior ordinary coordinate, two positive and two negative. Boundary coordinates and guards receive at most two from the layers. The two outer layers can be omitted from all digit counts. These rules, with the auxiliary settings below, are actual printed maps.

## Source, flags and distribution

Take indices $`0,1,2,3,4`$ for $`q,t,b,r,f`$, the colour, tag, path bit, witness and flag. In the following rules $`z,z'`$ denote distinct zero supplies where used together. We choose their indices above the special coordinates. A hat denotes a distributed copy.

```math
\begin{aligned}
 S_q&=t\land\neg q, &P_q&=t\land b,\\[0pt]
 S_t&=t\oplus z,    &P_t&=t\land f,\\[0pt]
 S_b&=\neg t\lor q, &P_b&=z\oplus z',\\[0pt]
 S_r&=t\land u,     &P_r&=r\oplus z,\\[0pt]
 S_f&=v\oplus w,    &P_f&=f\oplus z .
\end{aligned}
```

Use $`u=r`$ for simultaneous switches, $`u=z`$ for a fixed zero witness. The default flag takes $`v=\hat t,w=z`$. We also use two distinct ordinary names for $`v,w`$. Only names change. The tables are sorted with their arguments. The varying nonsymmetric record at $r$ has $t$ first in either case. Each truth table in the construction depends on both distinct arguments on the Boolean cube.

A pair of zero anchors both compute the XOR of that same pair in **both** maps. At a mutual pair the two arrival values coincide, so both departures vanish, hence both arrivals vanish. This costs four uses per anchor. We can use each for up to four further references. A fresh zero with no internal uses takes the XOR of two anchors in each list. Guards can use anchor pairs directly. Supply $`t,r`$ separately by putting an XOR with zero at the first copy in both maps and branching by the same rule in binary trees. These signals agree across a mutual pair. Their leaves give separate supplies to the helper records, using distinct zero supplies for XOR copies.

Here is the complete budget for these operations.

| Coordinate | Named references across both maps |
|---|---|
| $t$ | Six in the special records and two at the first copy |
| $r$ | At most two in the special records and two at the first copy |
| $`q,b,f`$ | Respectively two, one and two in the special records, with two more for $q$ in the motion test circuitry below |
| Tree coordinate | At most four for children or at most two for a dedicated final use in both lists |
| Zero anchor | Four internally and at most four more, including any guard uses |
| Fresh helper | No internal use, up to four requests within one switch and disjoint destinations between switches |
| Ordinary name in the simultaneous test | At most four base references plus at most one new ordinary destination use |

Supplies and helper outputs are different indices. Use disjoint pools for the anchors and the ordinary destinations. In particular a zero at a heavily read bank location uses the fresh version. All auxiliary outputs except the two flags of choice $`u,(v,w)`$ have fixed names. There are $`O(s)`$ requested outputs, hence $`O(s)`$ internal copies and anchor positions. The constant number of reserved blocks can be chosen in advance since the number of layer helpers below is $`o(s)`$. Fill unused space with anchor pairs, with one fresh zero if needed for parity. Every coordinate costs two printed records and four name fields even when known to vanish.

The source calculation is the [two-anchor and path calculation](../bit-essential-inputs/Template.lean) at the same pin. The tag, witness and flag agree across the edge. At tag zero the witness vanishes. At tag one the flag has to equal one. The only possibilities for $`(q,b)`$ are

```math
              00\to01\quad(t=0),\qquad
              00\to10,\quad 10\to01\quad(t=1).
```

All auxiliary signals vanish at tag zero. All ordinary data will then be zero as well. The unique such edge is from zero to the unit vector at $b$. The printed predecessor takes zero and that unit vector to zero.

## Sparse helpers in every layer

The four types are $`0,t,t\land r,t\land\neg r`$ in both maps. Require the following choices for any fixed constant $`\alpha\gt0`$ and all large $k$. Starting at any low address, with any $`\alpha k`$ or more editable digits, we can find each type by changing at most $20$ of those digits. We can also prescribe two distinct additional digits and request **any** four types in order at their four corners, with the same edits on the editable digits. In this version the two additional digits are freely set at each corner. Every address has $`o(k)`$ helper neighbours at distance one.

To see this, label the $s$ positions independently with probability $`k^{-4}`$ per type and otherwise leave ordinary. For a square there are at least $`\binom{\lceil\alpha k\rceil}{20}`$ disjoint trials, one per choice of exactly $20$ changes. Each succeeds with probability $`k^{-16}`$. The failure probability is $`\exp(-\Omega_\alpha(k^4))`$, sufficient for all $`\exp(O(k))`$ requests. A single type is easier. For $`d=\lceil k/\sqrt{\log_2 k}\rceil`$ the probability of at least $d$ helper neighbours is at most $`\binom kd(4k^{-4})^d=\exp(-\omega(k))`$. Take a successful choice of size $`O(s/k^4)`$ by Markov and the union bound. Repeat it in every layer. This argument even permits one choice for which the conclusions eventually hold at every fixed $`\alpha`$, by using $`1/\log_2 k`$ in the trials. No layout information is used.

## A comparison for any two digits

Reserve a comparison block carrying zero at even low parity and $t$ at odd low parity on each word, using separate supplies. Put fixed zero and tag outputs both before and after it, away from ordinary indices. At any two different interior ordinary indices choose a map, column and digit below $k$ independently. At the chosen slot read two alternatives differing just in that digit $e$. For a positive slot take the base of even parity when $`e=0`$ and a later zero companion. For a negative slot use an odd base when $`e=0`$ and an earlier tag companion. A different low position can set the parity. In either case the result is $`t\land e`$. At the opposite record of that same index use its own index positively and a later zero negatively. Thus the bit has the same value at both ends.

Redirect other base positive reads of either selected index to ordinary unselected positions of its layer, taking fresh destinations. Set $`u=z`$ and feed the two selected indices to the flag. There are at most four redirections. Each selected index loses its two usual positive uses and gains a self read and a flag read. The comparison bank receives at most two uses per coordinate and the common zero companion at most four. All other ordinary data are zero by induction on the positive input from the preceding layer. At tag one the flag passes exactly when the two digits differ. In that case the red word agrees at the two incidences, with precisely the two selected data values. We have exactly one detached blue–red–blue path. Otherwise there is only the source edge. All four prints differ only at the two old name digits.

## Reciprocal switches

Choose a lower ordinary index $i$ with an ordinary upper index $`j=i+s`$. Leave a layer below and above them. Choose either map at $i$ and the opposite map at $j$. Keep the two reciprocal **ports**, the negative name at the lower record and the positive name at the upper record. The other two slots in those records are the offsets. At the lower and upper offsets request helpers $`A,B`$ from the preceding and following layer respectively. Use either of the following orientations $p$, with $c$ the condition on $r$. An idle switch has $`c=1`$. An active one asks $`r=0`$ or $`r=1`$.

| $p$ | $A$ | $B$ | Slot that changes |
|---|---|---|---|
| $0$ | $`t\land\neg c`$ | $0$ | Lower positive |
| $1$ | $t$ | $`t\land c`$ | Upper negative |

Use a square with idle, require zero and require one at $`00,10,11`$ respectively. The unused corner can repeat a type. At the **other** two records of these indices set the analogous lower positive and upper negative slots both to $`p\land t`$. They are two further helper requests. Distinct switches use disjoint old index pairs and distinct helper destinations between switches.

We permit additional changes of ordinary names within their prescribed neighbouring layers to ordinary positions. Keep the two ports. Keep the four helper requests. Each new ordinary destination is used at most once in total and avoids the indices of every switch. This includes changes to the two as yet unspecified names at the other records. No new name crosses the sorted column boundary. We may also change a single name several times in designing the final print. Only the final references are charged.

On any mutual edge let $`x,y`$ be the two chosen lower and upper outputs. Directly,

```math
    x=D(A,y),\quad y=D(x,B)
    \quad\Longleftrightarrow\quad
    (A=0\ \lor\ B=1),\quad x=A,\quad y=0 .
```

At tag zero this forces both zero. At tag one the condition must pass, giving $`x=p,y=0`$. For the other two records, the lower output is zero if $`pt=0`$. If $`pt=1`$ the upper output vanishes by its negative helper. All ordinary outputs away from the switches are zero by increasing layer order. Indeed the only possible nonzero ordinary positions are the lower indices with $`pt=1`$, and the only unmodified positive names reading those positions occur at their own upper indices. At an upper index with $`pt=0`$ the other record therefore also has zero positive input. This argument uses only the preceding layer and the forced upper zeros when $`pt=1`$. Now every negative ordinary argument at the other lower records is zero, since it is either its own upper neighbour or a new ordinary destination. Thus their outputs are precisely $pt$. Both lists give the same lower and upper data at red. The extra return is essential to this conclusion when $`p=1`$.

Use $`u=r`$ and the default flag. Each passing $r$ gives exactly one detached path. Different witnesses have disjoint paths. For two active switches asking $`r=a`$ and $`r=1-b'`$ with all others idle, the diagonal $`a=b'`$ has just the source edge. Off the diagonal there is exactly one additional path, and changing either requirement alters one printed digit. This proof determined every coordinate on an arbitrary mutual edge and supplies every such pair. There are no other edges, including loops. All endpoints are blue.

## What remains independent under the cap?

For any literal cube of low choices in distinct old name positions, let $`d_j`$ be the number free in slot $j$. All slots that could read a given coordinate can simultaneously do so by independence. Summing those capacities gives $`\sum_j2^{d_j}\le8m`$. There are $4m$ slots. Since $`2^d\ge1+d`$ for nonnegative integers, $`\sum_jd_j\le4m`$. The earlier cube of almost $`4m\log_2m`$ independent positions cannot survive this restriction. Nor can arbitrary literal **field** copies always be made to read $`o(m)`$ distinct addresses. Simply lift each entire old name once into a separate successor field with high zeros. These $4m$ fields read at least $`m/2`$ addresses on every capped print. This last example tests a proposed concentration lemma only.

There is genuine simultaneous endpoint movement under the cap. Install a fixed pulse $`t\land\neg q`$ in both maps, taking $q$ from the opposite word. It is one just at red. Copy it an even number of times by XOR with zero in both lists, so the last copy is again the same word's pulse. Use a tree with even leaf depth, allowing a final extra level. Two separate aligned banks of size $s$ receive the pulse at odd and even low parity respectively, and fresh zeros everywhere else. These outputs too are fixed across all tests.

Take up to $2s$ ordinary indices in the last two layers by using all ordinary positions there. For every group of at most four such indices use a distinct adjacent pair in **each** bank. At both maps of each index use the first bank positively and the second negatively. In each slot the two adjacent addresses are independently selectable by the bottom digit. A full group uses eight names in each bank across both lists, so even unanimous choices fit and bind the cap. The other ordinary records still vanish since their positive inputs come from below. Use $`u=z`$ and the default flag. At a blue input both banks vanish, forcing the red data to zero. At red start all choices at odd parity. Every selected record then sees $`(1,0)`$. Flipping either slot alone changes its output to zero and moves precisely one bit of one blue endpoint. Fixing either column gives one independent movement per selected record even under simultaneous changes. The two columns together can mask one another. We do not use independence between arbitrary slots in the width proof.

## Checks

[Gates.lean](Gates.lean) checks six identities including both orientations and the other two records under the stated condition on their input. Its axiom reports use at most `propext`. [controls.py](controls.py) prints and reparses $`2{,}240`$-coordinate fixtures, each with $`8{,}960`$ references and $28$ bits per record. It checks sorted order, dependence of every argument, one fixed truth vector, the source, fan-out and the whole edge list after forcing anchor pairs, zero positive inputs and reciprocal upper zeros. All remaining guessed and inferred values are checked against both complete maps. It covers $256$ digit comparisons, $144$ two-switch prints including $16$ idle diagnostics with five edges, and $64$ individual endpoint moves. The sparse selection and asymptotic arguments are by hand.
