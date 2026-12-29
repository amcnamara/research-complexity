# Fixing both restricted maps using few old bits

The ordered print has at most two name places in every row. A position in the target print is a constant or one signed old bit. On a cube of independent old bits suppose every name satisfies the joint cap of three genuine uses, counting even ignored or repeated arguments. Activation uses a constant-size local header, a unique null name, or both. Real names have unique binary codes. Header-disabled places may contain arbitrary ignored strings. We charge each enabled real name.

Let $N$ be the original dimension of the cube, allowing some bits already fixed. Let $I$ be **any** fixed set of $h$ vertex coordinates. Restrict to words supported on $I$ by zero extension $e$, and project back to $I$ by $`\pi`$. For any fixed $`0\lt \nu\lt 1`$, one can fix at most

```math
                         \nu N/2+B_\nu h                         \qquad (1)
```

additional bits to make **both** $`\pi F e`$ and $`\pi G e`$ independent of all remaining bits. $`B_\nu`$ depends only on $`\nu`$ and the format. There is no cost proportional to the number of rows outside $I$, and their actions are allowed to change arbitrarily within the original model.

Here is the argument, using the weighted marking of [the earlier support calculation](../bit-approximate-labels/live.md) at `5ed01174db6581d1e13e566054be1268a13ae82b`. In that calculation both full proposals had support inside a small set. Here only the outputs **retained** in the two lists are inspected.

## Count possible names in the retained rows

First fix all remaining old variables in truth and local header positions in the retained rows of both lists. This costs at most $Lh$ for a format constant $L$, equal to 12 for four truth and two arity bits per row per direction. There are at most $4h$ remaining name fields to consider, including all enabled arguments. Ignore header-disabled places.

Each field has a support of distinct still free variables occurring literally in its address. While some variable has total weight at least one, fix it to zero and delete it from all supports. A field of current size $`s\ge1`$ contributes $1/(s(s+1))$ to each of its variables. The total charged to any field throughout deletion is at most one by the telescoping sum over its decreasing sizes. This costs at most $4h$ further pins. [Live.lean](../bit-approximate-labels/Live.lean) at the same revision verifies this potential with denominators cleared.

At termination, among fields of size $`s\ge1`$ each variable occurs in fewer than $s(s+1)$ fields. For a fixed $`i\in I`$, select a maximal group of pairwise disjoint supports among the size $s$ fields capable of naming $i$. They can realize $i$ simultaneously, so there are at most three. Each selected field covers itself and at most $`s^2(s+1)`$ intersecting fields. Thus at most $`3(1+s^2(s+1))`$ fields of that size can attain $i$.

In a field, any specified name imposes at most one full pattern on the remaining variables, even with repetitions and complements. Record the patterns for attaining each $`i\in I`$, and for attaining null if the format requires it. Null has no use cap but contributes at most one pattern per field. There are at most

```math
                    h\left(3(1+s^2(s+1))+4\right)
```

patterns of size $`s\ge1`$. Fields of size zero are already fixed.

## Eliminate the surviving patterns

Pin each remaining bit independently with probability $`\nu/8`$ and give pinned bits independent fair values. A pattern of size $s$ survives with probability $`(1-\nu/16)^s`$. This uses independence **within** a pattern. Patterns in different fields may share variables arbitrarily.

The expected number of pins is at most $`\nu N/8`$. The expected sum of original sizes of all surviving patterns is at most $`K_\nu h`$, where

```math
             K_\nu=\sum_{s\ge1}s\left(3(1+s^2(s+1))+4\right)(1-\nu/16)^s
                    <\infty .
```

By Markov's inequality and a union bound some fixing uses at most $`\nu N/2`$ pins and leaves size sum at most $`4K_\nu h`$. This also holds for zero expectations. Now fix every variable in every surviving pattern to zero if still free. There is no need to satisfy the patterns. Each is completely decided, and a previously killed pattern stays impossible. Every field now points to a fixed retained coordinate, is fixed null, or always reads outside $I$ and thus supplies zero on $e(u)$. The last case may still have many possible names. Both restricted maps are fixed on **all** $u$. This proves (1) with $`B_\nu=L+4+4K_\nu`$.

The distinction between a fixed restricted action and a fixed full action is essential. An unbounded opposite list could include a row for each address, with the index $j$ row reading the literal string $`A\mathbin{\oplus}j`$ in an aligned bank. Each position is used once but the row reaching position zero varies with the entire address $A$. The [first-departure argument](exit.md) permits every such outside row to vary.
