# Concentrating many binary addresses at once

A print has $M$ fields of $`w\ge1`$ bits. Each bit is fixed or a literal, positive or negative, of one of $D$ independent Boolean digits. Count each digit that appears once in $D$, whatever its multiplicity. Use $`V=2^w`$ possible codes. Some choice of the digits gives at most

```math
                     M-\frac{D}{w}+\frac{8V}{w}+w                 \qquad (1)
```

**distinct** fields. This applies to partial address fields, repeated digits within or between fields, fixed high bits and any signs. If some names are inactive, counting only active names can only decrease the result.

For a simultaneous map on $n$ bits reading at most $J$ named bits per output, apply (1) with $`M=Jn`$ to one description under a restriction of its inputs. Any single setting using $s$ distinct names gives a map of image size at most $`2^s`$. At that setting the tables are fixed, even if some of the same digits occur in them. Mutual edges have distinct heads, so their number is at most this image size.

## Grouping the fields

Start with no digits assigned. In each remaining field keep the **set** of its unassigned digits. Let $t$ be the largest set size. Take a maximal collection of size-$t$ sets from distinct remaining fields with pairwise disjoint digits. In the case $`t=0`$ take all remaining fields. Make assignments for the chosen fields as below, fix their digits permanently, then drop those fields. Every remaining field of the previous maximum size lost a digit, so the maximum strictly decreases whenever any fields remain.

Write $`M_t`$ for the number of fields taken at this stage, zero for skipped stages. Every digit is assigned at exactly one stage. Consequently

```math
          \sum_{t=0}^w M_t=M,\qquad \sum_{t=0}^w t M_t=D.
```

Each chosen field now has exactly $`2^t`$ possible codes. Flipping any of its free digits changes at least one actual bit of the code. Even when the code sets overlap, choices **for the different fields** are independent, by disjointness of the digits still to be assigned.

## Cost at a stage

For $`0\lt t\lt w`$, take up to

```math
           b_t=\left\lceil\frac{Vt}{(w-t)2^t}\right\rceil
```

codes. At each step with $E$ uncovered fields, some code covers at least $`E2^t/V`$ of them by double counting. Choose such a code, using it in every newly covered field.

After $b$ choices the uncovered number $`E_b`$ satisfies

```math
             E_b(V+b2^t)\le M_tV .
```

Indeed $`E_{b+1}2^t\le E_b2^t\le (E_b-E_{b+1})V`$ pays for the extra term in the next step. When $`b=b_t`$, at most $`M_t(1-t/w)`$ fields remain uncovered. Give each of those any allowed code. The cost in distinct names is at most this last quantity plus $`b_t`$. At $`t=0`$ pay at most $`M_0`$. At $`t=w`$ every field admits every code, so pay at most one.

The cost summed over stages bounds the total even if earlier codes are never reused. Its first part is $`M-D/w`$. For the rest, use $`w\le(t+1)(w-t)`$ on the interior stages. Then

```math
  1+\sum_{t=1}^{w-1} b_t
  \le w+\frac Vw\sum_{t=1}^{w-1}\frac{t(t+1)}{2^t}
  \le w+\frac{8V}{w}.
```

The terms of the last sum are $`a_t-a_{t+1}`$ for $`a_t=2^{1-t}(t^2+3t+4)`$, with $`a_1=8`$. This proves (1).

The greedy choice is classical. Compare [Chvátal, 1979, pp. 233–234](https://people.stfx.ca/tjsmith/lec/W25CSCI435/Chv79.pdf#page=2), [journal record](https://doi.org/10.1287/moor.4.3.233). We need partial coverage, and the disjointness argument above explains why a choice of codes gives **one consistent assignment** despite overlaps across the print. No set-cover approximation theorem is required.

## What this bound alone can see

Let $`m=2^p`$, $`p\ge2`$, $`n=5m/2`$, $`w=p+2`$. Put all $4m$ old $p$-bit names in **each** of two maps, once each. In the first $m$ rows, indexed by $`0\le i\lt m`$, name $i$ and $`m+X_i`$, where $`X_i`$ is one old name. Return the first argument. The remaining $`3m/2`$ rows each take two of the remaining names $`X,Y`$ as $`X,m+Y`$ and return zero. This is a fixed projection with sorted distinct target names.

Every assignment reads at least $m$ different names in the first slots alone. For formal independent fields, setting all variables to zero gives exactly $`m+1`$ names. Repeating the same two distinct legal old names per record still gives at most $`m+2`$. Both maps have image size $`2^m`$ and there are $`2^m`$ mutual loops. If every one of the $`O(m)`$ remaining old table or arity bits must appear once overall, add $`O(m/\log m)`$ zero rows. In one direction put batches of at most $p$ bits in the low digits of the second name, whose high part is $m$, with first name zero. Fill unused bits by zero and keep constant zero outputs in both maps. Old nonmemory rows and all added rows are forced zero at **both** ends of a mutual edge.

Thus the leading cost in (1) can be tight even with a large mutual graph. This example ignores the required graph and source. It only tests the inference from a number of edges to a number of names.

## Verification

[Hit.lean](Hit.lean) proves the disjointness test for tied maxima, the incidence average and the finite greedy covering assertion with its residual bound. Each uses only `propext`, `Classical.choice` and `Quot.sound` in its axiom report.

[Fields.lean](Fields.lean) imports that proof and establishes the full inequality in `FieldSelection.printed`. Its inputs are an arbitrary finite set of field indices, an optional digit per bit and a sign per bit. No hypothesis of independence between occurrences is needed. The proof uses a floor plus one instead of a ceiling for the interior-stage budget. This has the same upper bound. Its telescoping potential before stage $t$ is $`2^{w+1-t}(t^2+3t+4)`$. The final theorem and all intermediate axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Connecting the fields to the target graph is a separate argument.

[hitting.py](hitting.py) implements the grouping and assignment. It compares with all assignments on all 46,656 three-field prints of width two over two digits, both constants and both signs. It tests 175 larger prints of widths three through nine and seven examples with the two disjoint name ranges. These finite checks do not establish the asymptotic assertion.
