# One arbitrary symbol question on one more block than symbols

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** On the [cycle family](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/cycles.md) let $n\ge3$ and $r=n+1$. With at most one arbitrary $n$-symbol question about the whole endpoint, the exact zero-error budget for $v$ membership tests and a final list of length $`\ell\ge1`$ is

```math
v+\ell\ \ge\ C_n(n).
```

This includes questions for which **no** reply retains a whole slice. For three symbols and four blocks it costs five candidates. Five suffice with a local question. Four fail even with global support.

## Removing the graph and the tests

Put $`D=\{0,\ldots,n-1\}`$ and let $J$ index the $r$ blocks. Define $`B_d=\{z\in D^J:\forall j,\ z_j\ne d_j\}`$. The minimum number of boxes covering $`D^J`$ is the skirting number $`C_n(r)`$. Each hidden index $z$ specifies one comparison per block. Every label fails at least one comparison per block. Its first failure word $d$ gives a necessary condition $`z\in B_d`$ for membership in the answer set. Conversely there is a canonical eligible label of type $B$ for precisely these indices, with only the named failure in each block. The payload word with failure at position $j$ is zero through position $j$ and one thereafter. This is the [all-label calculation](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/cycles.md#the-family).

The decoder sees no data about $z$ except the charged tests and the witnessed symbol. It is deterministic and may compute arbitrarily. Follow negative answers to all membership tests, adding each candidate to the list on every continuation. A hit earlier on that path is covered automatically. Conversely a list of size $`v+\ell`$ can be implemented by testing up to $v$ members before returning the rest. Truncate impossible paths at the budgets and pad missing questions by constants. Thus for the lower bound there is one question, and for each reply $a$ a list $`P_a`$ of at most $`v+\ell`$ box centres. The list includes the candidates tested on the path to and from $a$.

Restrict any question to the canonical labels to get a colouring $`F:D^J\to D`$. If $F(d)=a$, the entire box $`B_d`$ must be covered by the list $`P_a`$. Each index there either already passed a test or can use that actual witness on the query. Conversely a colouring with this property works on all endpoints by applying it to their first failure words and returning the canonical candidates. This equivalence holds at arbitrary $r$.

Write $`H_a=D^J\setminus\bigcup_{d\in P_a} B_d`$ for the **holes** of list $a$. A colouring exists if and only if **every** choice of rows $`x^a\in H_a`$, one per reply, has a column containing all $n$ symbols. Indeed, a tuple without such a column permits a word $d$ of missing symbols. Then $`B_d`$ contains all the chosen holes and no colour can be used for $d$. In reverse, the absence of any such tuple permits choosing one colour for each box disjoint from that colour's holes, settling ties once. This argument gives an adversarial reply and one common hidden input on its path.

## What a short list leaves uncovered

Now take $r=n+1$. Suppose every list has fewer than $`C_n(n)`$ entries and every tuple of holes has a full column.

1. For each $a$ and direction $j$, $`H_a`$ contains a whole line parallel to $j$. Project the list onto the other $n$ coordinates. It leaves a hole there. Every extension is still missed. Fix one such line per pair and denote its constant entries by $`L_{aj}(i)`$ for $`i\ne j`$.
2. No $`H_a`$ contains a whole slice $`x_i=t`$. If it did, choose a row from another class on its line parallel to $i$ with entry $t$ there. Copy this row in class $a$ using the slice. Fill the remaining classes from their lines. Two identical rows rule out a full column. In particular each list uses at least two different digits on **every** axis.
3. Fix a class $a$, a coordinate $i$ and any digit $v$. Some centre of that list has digit $`t\ne v`$ there. On the slice $`x_i=t`$ that centre covers nothing. If there were at most one hole on the slice, projecting the other centres and patching the possible missing point with one new box would cover the $n$ remaining coordinates using fewer than $`C_n(n)`$ boxes. Thus two distinct holes of class $a$ share an entry different from $v$ at $i$.

## The line argument

Fix a coordinate $i$. Assign the $n$ directions other than $i$ bijectively to the $n$ classes, writing $`j_a`$ for the direction assigned to $a$. On each selected line, fill its free entry to match any other selected row at that coordinate. These choices are independent because the other row is fixed there. Every column other than $i$ has a repetition. Hence

```math
\bigl(L_{a j_a}(i)\bigr)_{a\in D}\quad\text{is a permutation of }D
```

for every assignment.

Replace one selected row $a$ by an arbitrary $`x\in H_a`$. Fill all other selected lines to match $x$ in their free positions. Only $i$ and $`j_a`$ can be full. If $`x_i\ne L_{a j_a}(i)`$, column $i$ can no longer be full. Thus $`x_{j_a}`$ is forced to be the missing entry in the other $n-1$ rows at $`j_a`$. It follows that for fixed $a,i$ the values $`L_{aj}(i)`$ over $`j\ne i`$ cannot be constant. If they were all $v$, the two holes of step 3 would be equal on every remaining coordinate by assigning that direction to $a$.

Take classes $`a\ne b`$, direction $`j\ne i`$ and another direction $`k\ne i`$ with $`L_{ak}(i)\ne L_{aj}(i)`$. Compare assignments using $`(j,k)`$ and $`(k,j)`$ for $`(a,b)`$ with every other choice fixed. Both columns at $i$ are permutations. Since $a$ changes value, its old value must move to $b$. This gives

```math
L_{bj}(i)=L_{aj}(i).
```

Therefore for each direction the chosen lines coincide in every class. Taking a common point in all classes contradicts the required full column. One local first-failure question and a minimum cover of the remaining $n$ blocks give equality.

## Checks and scope

[Lines.lean](Lines.lean) verifies the combinatorial argument from the three properties of short lists. The hypotheses `Lines` and `Thick` encode steps 1 and 3. `Separates` is the full-column requirement. The finite inputs are two inhabited types, another class for each class, surjectivity implying injectivity on the alphabet, and the ability to place one direction or interchange two in a bijection onto the coordinates other than $i$. The placements exist by matching the remaining $n-1$ or $n-2$ elements in any order. The graph reduction, short-list properties and these counting facts are hand deductions. Lean 4.19.0 gives `propext`, `Classical.choice` and `Quot.sound` for `diagonal`, `two_choices` and `impossible`. From the root run

```sh
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-global-symbols/Lines.lean)
```

The five-candidate value follows from the [earlier finite enumeration](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/check.py). For skirting terminology and the general length-equals-alphabet upper bound see Adriaensen et al., [v1, Section 1 and Lemma 4](https://arxiv.org/pdf/2602.01080v1#page=3). The proof needs no external cover estimate. I wrote the [previous slice result](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/slices.md) and had considered projected holes before starting this extension. Neither priority nor independent review is claimed. This argument uses the exact number of free line directions and one question. It gives no bound for unrestricted access to the printed graph.
