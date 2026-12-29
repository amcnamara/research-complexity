# Discoveries from identical choices

Use the [membership interface](https://github.com/amcnamara/research-complexity/blob/71b65a854ff34f9147bac7cc334655149b933218/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-small-tags/coupling.md) with one extra requirement. For a fixed word width, whenever two descriptions have exactly the same accepting set, a deterministic test gives the same pick bit at each of its members. Call this **extensionality**. With exactly three members just one must have bit one. Asking about a member returns a bit, never the identity of a different word. We have no test for logical equivalence.

Think of a set $W$ accepted by a printed circuit on $m$ bits. The main case in this note is a triple, unknown except for a given genuine word $x$. A *discovery* by $x$ is another actual member recovered by deterministic queries and rechecked on the original circuit. We write $`x\to y`$ when $y$ is discovered directly by the following procedure. This relation is computed afresh from $W$ and $x$. No one has to construct a table indexed by all words.

## Three types of test at one arity

All selector inputs here have width $m+1$. Write $`x_0,x_1`$ for the two words obtained by appending the indicated bit. For a mask $p$ on original words, put

```math
T=\{y\in W:y\ne x,\ p(y)=1\}.
```

Test the following printed predicates. Each row specifies the entire accepting set and the only bits to read. The last response is a Boolean OR, even on inputs where several picks are allowed.

| Type | Always include | For each $y$ in $T$ include | Response |
|---|---|---|---|
| Ordinary | $`x_0`$ | $`y_0`$ | Pick at $`x_0`$ |
| Double the others | $`x_0`$ | $`y_0,y_1`$ | Pick at $`x_0`$ |
| Double the given word | $`x_0,x_1`$ | $`y_0`$ | Either pick at $`x_0,x_1`$ |

Each circuit checks whether the prefix is $x$ and otherwise checks the original circuit and the mask. It tests the appended bit as needed. Thus all printed costs are polynomial and the known probes are always members. If two descriptions have the same accepting set, there is no requirement that they have identical syntax, gate count or clock bound.

Let $`b_x`$ be the ordinary response with the empty mask, $`d_x`$ the last response with the empty mask, and $`a_x`$ the ordinary response with the full mask. These are bits. In a triple, all three full ordinary descriptions accept precisely the same three extended words. Hence

```math
\sum_{x\in W} a_x=1. \qquad (1)
```

We use no prescribed value of a singleton or two-word response.

## How to read an address from the masks

For each response type, coordinate $i$, bit $c$ and bit $r$, use the following masks. On words whose $i$-th bit differs from $c$, set the mask to $r$. On the remaining words use first the constant zero, then the constant one. If the responses agree, skip this test. Otherwise, for each $j$ use the $j$-th bit of the word on that same side. Record bit one in position $j$ exactly when the answer matches the constant-one experiment. Accept the resulting address as a discovery only if it differs from $x$ and passes the original predicate. Discard repetitions. Use the union of the discoveries from the three types.

Here is the reason for retaining both settings of $r$. Let the other two members be $y,z$. Choose a coordinate with $`y_i\ne z_i`$ and take $`c=y_i`$. For this choice, $r$ fixes the presence of $z$ and each experiment on the other side affects only the presence of $y$. If the response changes when $y$ is added with that setting of $z$, then the two extremes differ. Each subsequent mask gives the same accepting set as one of those extremes, selected by $`y_j`$. Extensionality therefore recovers **all bits** of $y$. The procedure tries every $i,c,r$ without knowing the other members.

There are at most $4m(m+2)$ masks per response type, counting the extremes and every coordinate read. The three responses together take four pick-bit queries per mask. Two additional masks suffice for all the recorded attributes. There are at most $12m$ decoded candidates to recheck, even on arbitrarily dense inputs. The case $m=0$ has no coordinate experiments and cannot have a triple.

## Two consequences for a triple

**No discoveries from a word.** If $x$ has no outgoing edge, then $`a_x=b_x`$. In fact a difference would give a change in the ordinary response along the chain

```math
\varnothing,\quad \{z\},\quad \{z,y\}.
```

A change at the first step recovers $z$ and one at the second step recovers $y$.

**No edge in either direction.** Suppose $x,y$ do not directly discover each other. Double the others at $x$ and keep just $y$ as the other member. The response must be $`b_x`$ since a change from the empty mask would recover $y$. Double the given word at $y$ and keep just $x$ as the other member. Its response must be $`d_y`$ for the same reason. Both descriptions specify exactly

```math
\{x_0,y_0,y_1\}.
```

One pick is required and the responses inspect complementary parts of this very same set. Repeating with the roles exchanged gives

```math
b_x+d_y=b_y+d_x=1. \qquad (2)
```

In this comparison, adjoining one companion to the two copies is what triggers the exact-three guarantee. Merely resubmitting a reported word as a new singleton can clear its bit, since membership in a selected triple imposes no condition on the singleton pick. Adding another copy when the third member is still present can produce four or five words, outside the exact-three requirement. The split masks separate these cases without being told the companion.

Only equalities on accepting sets of sizes **one through three** entered the proof. In (2) we fixed $r=0$ to exclude the third member. The other masks in a doubled test may refer to larger sets, but they can only add genuine edges after rechecking. This also explains why the argument is compatible with arbitrary mixed totals.

[Discover.lean](Discover.lean) checks the coordinate recovery, the no-discovery implication and the complementary responses for one ordering in (2). Its hypotheses specify exactly the mask responses that factor through the presence bits, and the use of a common pick on the three-element set. The construction of the printed predicates and their time bounds are written arguments.
