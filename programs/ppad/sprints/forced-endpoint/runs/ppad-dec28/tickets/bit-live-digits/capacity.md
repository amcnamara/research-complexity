# Which successor records can carry live addresses?

Use two arrays of $m$ old records and two of $n$ new records as in [the earlier width bound](../bit-subdivision-width/proof.md) at `c74266c09c0979b41a8743d3b0b73af4a580e25a`. Each record gives two binary arguments and $`O(1)`$ other bits. Use zero-based names, with $`\ell=\lceil\log_2m\rceil`$ and $`w=\lceil\log_2n\rceil`$, allowing bounded additional high padding in the print. Use $w$ for the actual printed target name width. A printed bit is constant or a positive or complemented old bit. Allow arbitrary repetition, omission and a different fixed layout for each old width. All tests allow sorted distinct names and full arity with ignored arguments. Old arity and table bits can be repeated in new names as well.

Suppose

```math
                         m\le n\le 2.51m .
```

The first inequality follows from embedding. We use the following consequences of exact coloured subdivision with the prescribed counts.

- A fixed blue edge from zero to a nonzero blue word and all other old words isolated must give at least $`2^{m-1}`$ crossings, even when **all** the names are free in constant tables.
- The earlier two-digit tests on acyclic all-blue-endpoint inputs have a common total crossing count, preserve zero and colours, and leave no additional nontrivial component.
- The empty selection of the [two-record controls](arms.md) has at least $`2^{m-1}`$ crossings after subdivision. Here all ordinary records read helpers of value zero or are themselves constant zero. Thus the old graph has just the source edge and two detached two-edge paths, one per value of the free bit at tag one.

These assumptions hold for either prescribed count formula. All bounds below are for sufficiently large $m$.

## 1. Many variable positions in the successor

Write $`F,G`$ for the target successor and predecessor. Call the low $`k=\ell-12`$ positions in **each** old name the digits. These $4mk$ Boolean positions can all be varied independently in the first test, by placing the two columns in disjoint aligned blocks. The following occurrence count holds in the entire target successor print.

```math
  \#\{\text{different digits in successor name fields}\}
                        \ \ge\ 4mk-O(m)=(4-o(1))mw .                \qquad (1)
```

For clarity, the [two-position argument](../bit-subdivision-width/proof.md#step-2-force-occurrences-even-with-unlimited-reuse) at the pin above works for any such $k$. Outside four special old coordinates, any two digits at different output indices can be compared in a separate fixed choice of the other bits. In each of their two chosen columns the names differ at only the chosen digit and select between a helper zero and a helper carrying a tag. Copy the selected bit in the chosen map and the output itself in the other map. The two selected outputs and their XOR are fixed on every mutual pair. Enable a detached path blue–red–blue by the tag and the XOR. Otherwise there is only the edge at zero. The two helper pairs may use disjoint indices in $`[2^k,2^{k+1})`$ with full sorted padding on the two sides. These comparisons change neither the printer nor the support of any digit.

If both digits are missing from $F$, some $G$ record must contain both. Otherwise the shorter diagonal path from zero survives recordwise selection of a mismatch predecessor, already using all crossings. For $h$ missing digits outside the four indices this gives $`h^2\le4kh+n(2w+O(1))^2`$ by counting ordered pairs within one old index or one new predecessor record. Therefore $`h=O(\sqrt m\log m)`$. Only $`O(m)`$ other digits can occur exclusively in successor non-name positions. The same bound absorbs the distinguished old indices and any fixed headers.

## 2. Concentrating fields with shared digits

There are $2n$ fields in $F$, each a $w$-bit target name. Count a digit's multiplicity here by the number of **fields** containing it. At most $`O(mw/w^{1/8})=o(mw)`$ different digits have multiplicity above $`w^{1/8}`$. Freeze those arbitrarily. Call a field large if it contains at least $`w^{7/8}`$ different remaining digits. Let $H$ count large fields.

**Claim.** In the first test one assignment puts all but $`o(m)`$ large fields in a set of $`o(m)`$ codes.

For each remaining digit select independently and uniformly a field containing it. Match one chosen occurrence there, using a deterministic tie rule within the field. For a large field the expected number of matches assigned to it is at least $`w^{3/4}`$. The variance is at most the mean by independence. Thus the probability of receiving fewer than half that bound is $`o(1)`$. Fix ownership with only $`o(m)`$ such exceptions by averaging.

Colour the graph of fields joined by a shared remaining digit. Greedy colouring uses at most $`1+w^{9/8}`$ colours. Give each colour an independent uniform $w$-bit target. Set every digit to match its chosen occurrence to the corresponding target bit, accounting for its sign.

Consider one field and condition on all other colours. Its assigned positions agree with its target. At every other position the printed value is determined by other colours, constants and at most the target bits at its assigned positions. Indeed a digit assigned elsewhere cannot be assigned in a different field of this colour. Repeated occurrences within this field can use the same chosen target bit with different signs. Conditional on the assigned target bits, the remaining disagreements with the target are independent fair bits.

A field receiving at least $`w^{3/4}/2`$ matches has expected distance at most $`w/2-w^{3/4}/4`$ and conditional variance at most $`w/4`$. By Chebyshev, all but $`o(m)`$ such fields can simultaneously be brought within $`w/2-w^{3/4}/8`$ of their targets. The union of these balls over the colours has size at most

```math
        (1+w^{9/8})\,2^w\exp(-\sqrt{w}/32)=o(m).
```

For the tail estimate, a fair bit centred at its mean has exponential moment $`\cosh(s/2)\le\exp(s^2/8)`$ by the series. Multiplying moments and using Markov at $`s=4a/w`$ gives $`\exp(-2a^2/w)`$ for a deviation $a$ below the mean of $w$ bits. This proves the claim. The random choices only show existence of an input to the fixed printer.

Since different mutual edges require different heads, $F$ must read at least $`m-1`$ distinct names on that input. Thus

```math
                   H\le 2n-m+o(m)\le (4.02+o(1))m.             \qquad (2)
```

This estimate counts **fields**. The earlier [finite address lemma](../bit-subdivision-width/names.md) bounds the number of codes in terms of all digits, which by itself would allow many large fields to share those digits.

## 3. Private digits and retained fields

Discard from consideration the digits frozen for high multiplicity, those in any nonlarge field and those in any non-name position of $F$. The latter two losses are at most $`2n w^{7/8}`$ and $`O(m)`$ respectively. We may also exclude $`o(m)`$ entire old coordinates specified in advance for controls and helpers. They cost $`o(mw)`$ digits. All these exclusions refer to which digits we count. The following assignments will set the others as needed.

Let $d$ be the number of remaining different digits that occur in $F$, and $p$ the number that occur there exactly once. Call those $p$ digits private. There is **no** restriction on their occurrences in $G$. For large enough $m$, (1) and (2) give

```math
 d\ge 3.99999mw,\qquad Hw\le 4.02001mw,\qquad 2d\le Hw+p .
```

Keep every large field with at least $`0.01w`$ private digits. If $Q$ fields are kept and $`q_*`$ private positions remain in them, then

```math
             99(p-q_*)\le Hw-p,\qquad
             Qw\ge q_*\ge3.9795mw .                             \qquad (3)
```

Indeed every discarded large field has at least 99 times as many nonprivate positions as private ones. The lower bound is obtained by substituting the preceding three inequalities. From here on use only the $`q_*`$ private digits in kept fields as adjustable bits. This is a physical restriction on the old printed positions. Their target locations in $F$ are all distinct.

Call an ordinary old record eligible if each of its two names has at most $`\lfloor w/5\rfloor`$ of the $k$ low positions outside this adjustable set. Ineligible records can be constant zero with ignored names left free. Each costs more than $`w/5`$ lost positions, out of at most $`4mk-q_*\le0.0205mw`$. Thus there are at most $`0.1025m`$ such records across **both** old maps. With the $`o(m)`$ reserved records we can use $`0.103m`$ as an upper bound.

## 4. The second image

Fix all source positions except the adjustable digits. This fixes every nonkept successor name. Let $`\mathcal P`$ be the set of all $w$-bit words whose Hamming weight differs from $`w/2`$ by at least $`10^{-5}w/4`$. This set has size $`o(m)`$ by the same tail estimate. Define $R$ to contain the first-bit index, all legal codes in $`\mathcal P`$ and all legal names of nonkept fields. Then

```math
                |R|+Q\le 2n+o(m),\qquad |R|\le1.0406m .
```

Suppose the third test above can be realized by the remaining adjustable digits with **all kept fields** in $`\mathcal P`$. Only this one baseline setting is used in the next calculation. Let $V$ count kept fields in rows whose output index lies in $R$.

The value of $`F^2`$ depends only on coordinates read by $F$ in the rows of $R$, since the outer $F$ reads only $R$. Their number is at most $`2|R|-V+|\mathcal P|`$. Every edge except the first in each of the three subdivided paths has a distinct head in the image of $`F^2`$. Thus at least $`2^{m-1}-3`$ heads are required, and

```math
            m-2\le 2|R|-V+|\mathcal P|,\qquad V\le1.082m .       \qquad (4)
```

In particular, a field reading an address in $R$ need not itself lie in a row of $R$. The loss in (4) is charged specifically to where the **outputs** of the kept records lie. This is what leaves room to place the changing records outside $R$.

The baseline assumption will follow by giving the ordinary names access to helpers with a small number of corrections. If a kept field still has at least $`10^{-5}w`$ individually adjustable positions, setting them all to zero or all to one puts its weight at least $`10^{-5}w/2`$ away from $`w/2`$ for one of the two choices. A further $`o(w)`$ changes keep it in $`\mathcal P`$. Complemented literals are handled by the corresponding assignments at the input.

## Verification

[Budget.lean](Budget.lean) checks the involution behind the conditional fair-bit argument. It keeps the assigned target bits and replaces every other target bit by its disagreement with a prediction depending only on those assigned bits. It also checks the private and retained counts, record and visibility budgets, two conditions for selecting addresses, the subsequent pair-count margin and the weight perturbation. Each printed lemma uses only `propext` and `Quot.sound`. The sampling, incidence interpretation and asymptotics are by hand.

[budget.py](budget.py) tests all 4,163 width-five choices of owned positions with constant or signed-copy predictions at the other positions. Across 133,216 targets it compares the full disagreement histograms with the binomial counts. It also computes the numerical losses with rational arithmetic.
