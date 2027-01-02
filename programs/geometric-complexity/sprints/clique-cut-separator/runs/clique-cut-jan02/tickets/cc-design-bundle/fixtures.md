# Sparse splits of rare groups on the actual grid

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [replay](splits.py)

Use [the signed promise](../../../../MODEL.md#the-registered-test). At mask size $s$ the normalized loss is $F(S)=1-h(S)+z(E(S))$. A mask contributes $g(j)=(j-1)(j-2)/2$ at $j$ hits. Each fixture below is a positive integer array after clearing. Before clearing, brackets around a pattern of nonfillers denote its uniform completion to $s$ labels using the fillers. We specify genuine arrays by masks only for the proof. The decision input is always the two full fields per pair.

## Many ties involving very few labels per group

Take $`m\ge3`$ disjoint cells $C$ of options of sizes at least two, total $s$. Use $m$ markers and $f=2s-m$ fillers for $3s$ labels. Write $`L=2^{8s}`$. Give weight $L$ to each entire cell and to each consecutive marker pair around a cycle on all markers. Give weight one to each additional pattern below, adding to earlier weights if repeated.

* A single marker or any two markers.
* One entire cell with one marker.
* Two entire cells.

There may also be at most $`s^3`$ prescribed conflicts between options from different cells, each implemented by the two options plus one fixed marker with weight one. All these are legitimate patterns, with $`f\ge s+2`$. All pairs are positive. Even two options in the same cell occur together. There is no compulsory label, and no nonempty set of labels is forced to contain exactly one mask member. A set of at least two would contradict positivity of their joint entry.

The ties are precisely **all markers, no fillers and one option in each cell, avoiding conflicts**. Three selected fillers could give at least three hits in a single-marker pattern. With at most two selected fillers, each such pattern can avoid them, so every marker is selected. Two markers now exclude any filler. A cell alone forces at least one selected option, and with a marker it forces at most one. The conflict patterns impose exactly the stated exclusions. Conversely all listed patterns hit once or twice at every such choice.

The total extra weight is at most $`4s^3`$, far below $L$. The dominant patterns alone give one or two hits equally often. Every tie has mean in $(7/5,8/5)$, so the covariance window keeps it. Each option has mean between $1/(3m)$ and $1/m$. For any option $i$ and tied cut $S$,

```math
      \frac{z(i,S)}{h_i}
       \ \le\ \mathbf1[i\notin S]+ 2^{-4s},                        \qquad (1)
```

where the diagonal is zero. In the weight $L$ pattern for its own cell the residual hit count is exactly the indicator. All remaining patterns use at most two hits at this cut, and $`8s^3/L\le2^{-4s}`$. This observation is independent of the law selected to explain the pairs.

To generate the arrays multiply all weights by 32 times the least common multiple of $`\binom f{s-j}`$ over pattern sizes $j$. The number of sizes is at most $s+1$, so the clearing needs $`O(s^2)`$ bits even by taking their product. Count completions through any pair by fixing its nonfillers and requiring its zero, one or two fillers. All masses, singletons in mass units, and pairs are multiples of 32. All arithmetic including binomial generation is polynomial bit work. This fits the registered field width $`\Theta(s^7)`$ for large $s$. In the code the stronger bit check uses just $`\binom{3s}2`$ as a lower bound on this width.

The simultaneous family is related to the [binary face construction](../cc-marginal-coupling/faces.md) at `40d790857fd93590e367000b2fee15cab73212bc`. The large mass here is on **whole cells** and on marker pairs. That choice controls (1) even when a mask contains many options of one cell. [The pool argument](pools.md) first uses equal cell sizes $q$ with no conflicts, selecting only $1/q$ of every cell. [The moving group argument](views.md) also uses cells of size $`q^2`$.

## A unit defect invisible on intact groups

Take two equal-size cells without conflicts and distinct options $a,b$ in the first and $c,d$ in the second. Add the four-edge change

```math
                 D= [ac]+[bd]-[ad]-[bc],                           \qquad (2)
```

where the brackets in this display alone denote single entries in the **cleared** pair array. Row sums and total mass stay fixed. At a tied cut selecting $a,d$ the change in unnormalized loss is $-1$, and selecting $a,c$ gives $+1$. The reading on every cut is $`(x_a-x_b)(x_c-x_d)`$, zero if either cell is intact. Even the sums of the external profiles at every label outside the first cell are unchanged. Opposite perturbations swap the two readings. Any test whose decision factors through those collapsed data and accepts the center would accept a forbidden neighbor.

Use fields $`(Y_e+18,18)`$ for each cleared entry of the center. On a changed edge increment the first field for a positive unit and the second for a negative one. Exactly four bits differ, all entries stay positive, and all singleton and degree equations remain exact. The center has a genuine law. The two perturbations are each forbidden, generally by different cuts. This argument needs no assumption on a test at a free point.

## Equal external profiles and nonconstant internal pairs

Here is a distinct example at even $`q\ge8`$. Use $s=2q$, one cell of $q$ options, $q$ markers and $4q$ fillers. Dominant weight $L$ goes to every single marker and every consecutive marker pair. Add unit weights to all marker pairs, every marker with each single option, and the cell with each of the $q/2$ edges of a fixed perfect matching omitted in turn. Use the same completion and clearing.

All external profiles of the options coincide, even against individual fillers. Every option occurs in $q/2-1$ deletion patterns. Two matched options occur together in $q/2-1$, while two unmatched options occur together in $q/2-2$. Hence internal pairs are nonconstant but have equal row sums. Take the cut of all markers and two unmatched options. It hits every pattern once or twice. Matched choices instead miss one deletion pattern entirely.

Choose $a,b,c,d$ from four different matched edges and use (2) inside the cell. The same tied cut with $a,d$ loses one unit. Every external entry, every singleton, every internal row sum and every intact-group loss is preserved. Thus even exact agreement across the boundary does not make the internal sum dispensable.

Run `python3 -B splits.py`. The sparse trials use $(m,q)=(3,2),(4,3),(5,7),(4,12)$, including the pressure check on each option at the indicated cut. The internal cases use $q=8,16$. The replay checks both directions of each unit move, exact distance in the two fields, mass, degrees and the split signs. The [view checks](views.md) use the remaining outputs.
