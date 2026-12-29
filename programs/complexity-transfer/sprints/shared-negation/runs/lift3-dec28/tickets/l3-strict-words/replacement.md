# Which prescribed digits can be necessary?

Fix two disjoint required sets $U,V$ of a Boolean cube, accepting the first and rejecting the second. Write $x\le y$ for portwise order. Prescribe a nondecreasing $k$-bit label $q(x)$ everywhere, most significant digit first. Assume the gates of [the numerical comparison](tails.md#actual-nots-and-the-single-output) are available, so one has positive cuts of $q$ and a positive computation in the raw inputs and NOT outputs giving the right answer when the decoded label is true. This is sufficient for the construction. The impossibility statements apply to **any** implementation with exactly this word.

Changing a gate means replacing its **output at every use** by one constant, retaining every other gate and wire. A direction has a witness if some promised answer then becomes wrong. The two directions at a gate may have different witnesses. For any one label there is a single implementation realizing **all** individually possible witnesses in this sense. More precisely, it realizes every feasible choice of gate and replacement value. No extra NOTs are needed.

## Criterion

Let $h$ be a place value among $`2^{k-1},\ldots,1`$, with digit $`d_h`$. At a word $x$ put

```math
          z=2h\lfloor q(x)/(2h)\rfloor,\quad s=z+h,\quad t=s-1 .
```

Thus the zero half ends at $t$ and the one half begins at $s$. All conditions in a row concern the same value of $h$. A replacement can have a witness **if and only if** at least one of its two entries holds.

| Replacement | Direct witness | Alternative witness |
|---|---|---|
| Output one | Some $`x\in V`$ with $`d_h(x)=1`$ | Some $`X\in U`$ with $`s\le q(X)\lt t+h`$ and no $`x\in U`$ with $`x\le X`$ and $`q(x)=t`$. Use the block at $X$. |
| Output zero | Some $`x\in U`$ with $`d_h(x)=0`$ | Some $`Y\in V`$ with $`s-h\lt q(Y)\le t`$ and no $`x\in V`$ with $`Y\le x`$ and $`q(x)=s`$. Use the block at $Y$. |

The open condition skips the last label in the one half or the first in the zero half, respectively. Thus the least significant place allows only the direct cases.

### Necessity

Cut **all** the NOT outputs in an arbitrary physical DAG. Its final decision is a positive circuit in the raw vector and the vector of output supplies. Earlier NOTs are unchanged by replacing this gate in the specified order. Later ones may react in any way.

For replacement by one the original digit must be one on any witness. If the input is positive, a failure would require reducing the answer to zero. If all lower digits were one, all their original supplies were zero. The new supplies would dominate the true supplies coordinatewise. Hence $`q(X)\lt t+h`$ is necessary. Also the supply vector on any genuine word at label $t$ is the common higher prefix of supplies followed by one and then all zeros. This too is dominated by the new supplies. Any positive subword of $X$ at that label would prevent failure by monotonicity.

For replacement by zero the original digit must be zero. A negative cannot become accepted when the true lower supplies were all ones. So $`q(Y)\gt s-h`$ is necessary. A genuine word at $s$ has the same higher prefix of supplies followed by zero and then all ones. A negative superword of $Y$ there would force rejection. These arguments include interleaved gates, bypasses and arbitrary uses of the signs. The first obstruction is literal. If a digit is constant even on the promise, retaining its true complement always works.

## Attain all directions together

Use [equations (2)–(3)](tails.md#actual-nots-and-the-single-output). Write $o$ for the vector of actual supplies to the positive decoder and $a$ for the integer with complemented supply digits. A wrong replacement by one forces $a=t$ exactly. A wrong replacement by zero forces $a=s$ exactly. Indeed when the decoded higher prefix has value $u$ the next question is $`[q\ge u+h]`$. After a wrong choice all remaining comparisons go to the nearest endpoint of the selected half. [Boundary.lean](Boundary.lean) proves this projection formula for every remaining length.

Write $`j\preceq a`$ for inclusion of the one bits of $j$ among those of $a$. For fixed $j$, the predicate $`j\npreceq a`$ is an OR of supply bits where $j$ has ones. The predicate $`a\preceq j`$ is an AND of supplies where $j$ has zeros. Neither calculation complements any wire.

Prioritize the direct witnesses. When none exists for a particular replacement but the alternative exists, choose one such witness as a circuit constant. Let $`\mathcal H`$ contain the resulting pairs $`(X,t)`$ for replacement by one and $`\mathcal L`$ the pairs $`(Y,s)`$ for replacement by zero. For the answer $G$ of (3) use the positive continuation

```math
 \left(G\land\bigwedge_{(X,t)\in\mathcal H}([x\nleq X]\lor[t\npreceq a])\right)\lor\bigvee_{(Y,s)\in\mathcal L}([x\ge Y]\land[a\preceq s]).                         \qquad (5)
```

The raw tests are ORs of bits outside $X$ and ANDs of the ones of $Y$. This implements lower and upper sets in the actual cut variables. It needs $`O(k(P+k))`$ additional gates. The choice of a witness is nonuniform. There is no input carrying an extra test result. Every NOT still supplies the comparison for the decision. No unattached circuit or extra reported history is involved.

For a boundary from place $h$, $t$ has its lowest zero at place $h$, and $s$ has its lowest one there. Thus a proper bitwise superset of $t$ has value at least $`t+h`$, and a proper subset of $s$ has value at most $`s-h`$. In particular each of $t,s$ identifies its own place when its boundary type is given.

* **Correctness.** On a genuine positive a failed conjunction in (5) would require $`t\preceq a=q(x)\le q(X)\lt t+h`$, hence $`q(x)=t`$ and $`x\le X`$, excluded. On a genuine negative a passing disjunct requires $`s-h\lt q(Y)\le q(x)=a\preceq s`$, hence $`q(x)=s`$ and $`Y\le x`$, excluded.
* **Direct cases.** At the chosen negative for replacement by one, $`a=t'`$ at the altered place and $`G=1`$ since $`q(x)\gt a`$. A veto would give $`t\preceq t'\lt q(x)\le q(X)\lt t+h`$, forcing $`t=t'`$. This would use a veto at the very place with a direct witness, which was omitted. At the chosen positive for replacement by zero, $`a=s'`$ and $`G=0`$. An added term would give $`s-h\lt q(Y)\le q(x)\lt s'\preceq s`$, forcing $`s=s'`$, again impossible.
* **Alternative cases.** At $X$ its own conjunct fails on the wrong supply and decoded value $t$. No extra disjunct can restore acceptance. Every chosen $t$ is odd and every chosen $s$ even, since the alternative cases require $`h\gt1`$. At $Y$ its own disjunct makes the output one at decoded value $s$.

This proves the criterion including both signs on one implementation. Some corrections can alter the behavior only on cut assignments inconsistent with honest computation. The claim concerns the specified replacement experiment. It does not imply that unused behavior must be retained by redesign. The all-orders dense example below needs **none** of these corrections.

### Unconditional strict implementation

For the strict word $`q=|x|+R(x)`$ this construction and (3) require no assumption on WINDOW. Use the same physical prefix gates and the weighted supply count $O$. With honest supplies $`q+O=K=2^k-1`$. The complementary raw bit at $i$ is supplied by

```math
                [O+R(x)+\sum_{j\ne i}x_j\ge K].
```

Use both rails for ordinary binary elimination of [the port columns](tails.md#preserve-the-entire-record) as in [the physical calculation](../l3-projected-budget/budget.md#physical-circuit-cost), and use this result for $W$ in (3). All omissions, two-rail elimination, prefix logic and (5) take $`O(P^3)`$ gates in addition to the joint record price. In particular all negative rails are generated internally from the same actual NOT outputs. This realizes the strict decision and replacement criterion within the cap independently of a logarithmic positive band. The **common hit set** for its actual labels still uses the reviewed WINDOW positive band. It is a property of the labels on the promise, independent of which of these strict decoders produced them.

## How many digits can be exceptions?

On the split host, every word missing all ports at one vertex belongs to $V$. Use constant edge tables whose incidences sum to the charge except at that vertex. The discrepancy from zero has even total and can be realized along a spanning tree. The missing vertex has no allowed tuple to check. Thus a nested chain of negatives runs from weight zero to $`P-16`$. A nested positive chain from one coherent row runs from $v$ to $P$.

On either chain the unscaled $p$ increases by at least one per move. Each label $`Q_b`$ occurs on at most $b$ words. For any $d$ selected digit positions and a nested chain of $n$ words, the number of patterns is at least

```math
                   \frac{n}{b\,2^{k_b-d}} .
```

Since $`b2^{k_b}\le2(N+b)=O(P)`$, each linear chain sees a constant fraction of all patterns on **every** selection. Take all positions that lack a direct negative witness. They show just the zero pattern on the negative chain and thus number $`O(1)`$. The same reasoning bounds the number lacking a direct positive. Constants depend on the linear bound for the record but are uniform in the width. This also bounds the number of constant digits.

Consequently all but $`O(1)`$ positions resist **every joint replacement restricted to those positions** in (3). An adversarial record cannot in general have an implementation where all the paid NOTs are necessary. For $`R(x)=|x|`$ the strict label is always even. In particular if dead code is taken to include a gate whose output is constant, the exact word already makes that version of a universal requirement impossible. Syntactically every place in (2) feeds the output, and the positive example below has both replacement witnesses at every place.

## Dense records with opposite replacement behavior

Here density means attaining every integer from zero to the maximum. These examples use only positive counts and work at every sufficiently large order.

**A dense obstruction even without constant digits.** Set $`m=2^{\lceil\log_2 P\rceil}`$. Let $R$ count a fixed set of $`m-P`$ ports, so these have total weight two and the others weight one. There is at least one weight-one port because $`m\lt 2P`$. All labels through $m$ occur, since the intervals obtained by varying the unit ports overlap or touch. Only the full input has leading digit one. Deleting one weight-one port leaves a positive at $`m-1`$, as a coherent assignment can avoid any one star. With the leading supply forced to one, monotonicity from this predecessor prevents error at the full input in **every** implementation. No other promised input changes. This includes raw weight on powers of two.

**A dense implementation resisting all nonempty sets of replacements.** Use the same record for all widths through $g$. If $`P=b2^j`$ for some integer $`1\le b\le g`$ and $`j\ge0`$, take as $R$ the count at all sixteen ports of a fixed vertex. Otherwise take zero. Write $N$ for the maximum. The label $p$ is dense. So is every $`Q_b`$. For a width $b$, let $m$ be the highest power of two at most $`\lfloor N/b\rfloor`$. Then

```math
                    bm\le N-16,\qquad bm/2\ge v+1.             \qquad (6)
```

Indeed $`bm\gt N/2`$ so $m$ is eventually a multiple of 32, uniformly for $`g=O(\ell)`$. In the zero-bonus case equality $`bm=P`$ was excluded and both are multiples of sixteen. With the bonus, $P$ itself is a multiple of 32 by the same large-power observation. Thus $`bm\le P+16`$ implies $`bm\le P`$. The second inequality follows from $`P=16v`$.

Omit all ports of a different vertex to realize every $p$ from zero through $`N-16`$ on negatives. Start with a coherent row to realize every value from at most $`v+1`$ through $N$ on positives. In both cases many unit ports remain free. On the negative side use labels $m$ and $`m-1`$ for $`Q_b`$. They give ones at the leading and every lower place respectively. On the positive side use $`m/2`$ and $m$ for zeros at the leading and every lower place respectively. By (6) all four labels are available. This proves necessity even under arbitrary simultaneous substitutions, by the first changed digit in (3). The same physical order has the full-tail bounds of [the first construction](tails.md). Strictness, dense labels, many patterns on every long chain and this strong local necessity still leave only $`O(P/\ell)`$ common hits.

[Boundary.lean](Boundary.lean) checks endpoint projection, the gap for proper bit inclusions and forcing by monotonicity. [faults.py](faults.py) compares the criterion with an independent finite order test. [scales.py](scales.py) tests the two dense examples and the separate [simultaneous removal example](suffix.md).
