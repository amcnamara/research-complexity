# More complement bits and the cost of avoiding a physical interface

Use [the same exact decision and packed partition](selector.md#interface) with $`s=n^2`$. This time block $i$ has $`c_i`$ designated exterior bits, each a function of its complement only. Stop its message cone at **all** its designated ports. Require the same sufficiency for each fixed complement. Gates may still be shared arbitrarily. Let $L$ count the qualifying blocks and put $`C=\sum_i c_i`$, $`D=\sum_i D_i`$ and $`\bar c=C/L`$. For large $n$, $`L\sim N/B`$.

## Tolerance of several ports

For a fixed live pattern there is an attainable setting of the **whole port vector** isolating the pattern. Otherwise every time we visit a fresh copy the current vector admits an alternative. The [mask proof](Repeat.lean) takes an arbitrary port type, including the empty tuple. The analogue of (2) sums over at most $`2^{c_i}`$ images. Even if the port values are correlated, we can enlarge to all settings.

Let $Z$ now include all designated port vertices. With $`F_i`$ defined as before except for excluding all of block $i$'s own ports, [backward path ownership](Charge.lean) gives $`\sum_i k_i\le|Z|\le C`$. The uniform face bound from [Zhang v1, Theorem 4.6](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=12) and its topology argument in [the one-bit proof](selector.md#a-common-face-for-every-choice-of-constants) now give $`K\le c_i+k_i`$ whenever the size and width hypotheses hold. Replacing $`k_i+2`$ by $`c_i+k_i+1`$ in (4) yields

```math
S\ge 3LB-300\bigl(D+L(t+1)\bigr)
       -2340(2C+L)\frac{Bm}{t}.
\qquad (13)
```

The live radius for packed blocks can be increased. Adapt the [shared equality tests of SYNTH](../mag-synth/recovery.md#accepted-family), revision `9561db577c33ede7dcb5e2eb922c16ba67c7a0c2`, following [Zhang v1, Section 5.2](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=16), to the suffix alone. Here $`m=4\log_2 n+\log_2\log_2 n+O(1)`$. Split those bits into $`g=\lceil m/\lfloor\log_2 n\rfloor\rceil\le6`$ chunks for sufficiently large $n$. All equality indicators within a chunk cost at most $`4n`$ including negated literals and shared prefix conjunctions. Conjoining the $g$ tests per marked suffix and disjoining the terms takes at most $`tg`$ more gates. A zero pattern needs one constant. Thus $`t=\lfloor n^2/12\rfloor`$ works within the exact inner budget, even with room to fix a raw selector on the other half as in the one-bit control. Substituting into (13) and absorbing the polynomially many exceptional rows gives

```math
 S\ge 3N-300D-O\!\left(N(1+\bar c)\frac{\log n}{n^2}\right).
\qquad (14)
```

In particular $`D=o(N)`$ and $`\bar c=o(n^2/\log n)`$ suffice. For one exterior bit per block this sharpens the error term of (5). With arbitrary high-arity gates the mask proof still holds and the ordinary edge count still fails. The one-port recoding in [the oracle comparison](selector.md#matched-local-oracles) is a special case.

## Does every exact DAG expose such messages?

For any prescribed integer budget $`T=o(N)`$ on the **sum** of message widths and port counts, every exact decider admits a redesign at additive cost $`o(N)`$ which has **no** such physical interface. This holds simultaneously for every choice of the common prefix coordinates at the prescribed packed width. It separates the need for a physical cone from a semantic decomposition.

Pair table positions by bitwise complementation of their **addresses**. Each pair straddles blocks for every nonempty prefix coordinate set. Choose $P$ disjoint pairs in advance and call their $`2P`$ data bits protected. On each chosen pair of raw bits $`x,y`$ build

```math
 p=x\land y,\qquad q=x\land\neg y,\qquad r=\neg x\land y,
 \qquad x'=p\lor q,\qquad y'=p\lor r .
\qquad (15)
```

Replace every old reference to the paired inputs, including any output reference, by the corresponding primed wire. Both outputs equal the respective inputs. The overhead is seven charged De Morgan gates per pair and at most three extra levels. The only raw or negated occurrences of a protected bit now feed the gadget. All old gates are retained.

For a qualifying block $i$, let $`b_i`$ be its number of protected bits. Then every proposed physical interface on this DAG satisfies

```math
 D_i+c_i\ge b_i .
\qquad (16)
```

To prove this, fix a protected $x$ in the block. Zero is live. The [all-completions singleton result](../../reports/2026-12-27-035444-prefix.md#the-residual-classes-are-singletons-on-extendible-patterns) distinguishes the zero pattern from the pattern with just $x$ set to one in **some** fixed complement. The message must therefore change, while every local port stays fixed. Following a changing message signal backward gives a path to $x$ that avoids all local stops.

If the signal observed is $x$ or its immediate negation in (15), charge that message entry to $x$. Otherwise the path goes through one of $`p,q,r`$. This gate is strictly inside the stopped cone. Its other input has a path from the outside partner $y$, either directly or through the single negation. That path must hit a stop or else a foreign raw input would be inside the cone. Charge the stop at $y$ or its negation. Partners are distinct for distinct protected inputs. Charged entries are distinct within each type. This proves (16), including when both partners in a pair are protected and their common AND is shared.

At most $`U=(h+1)\lceil H\rceil B`$ rows can be nonqualifying, uniformly over the choice of the $h$ coordinates. Consequently $`D+C\ge2P-U`$. Take $`P=\lfloor(T+U)/2\rfloor+1`$, available since $`T+U=o(N)`$. This proves the claim at overhead $`7P=o(N)`$. In particular the minimum size among circuits avoiding the prescribed interfaces is within $`o(N)`$ of the unrestricted minimum. To cover all sublinear budgets with one redesign one can instead take every pair, at overhead $`7N/2`$.

This example exploits the **physical** condition. An optimizer could cancel (15), and the primed wires already equal the old raw values as functions. So the example does not exclude a normalization theorem, a forced interface in a minimum circuit, or a lower bound exploiting purely semantic sufficiency. A different [fixed-observation obstruction](../mag-synth/recovery.md#a-decision-redesign-defeating-every-fixed-observation) concerns recovery without the stopped-cone condition. The two obstructions have different conclusions and costs.
