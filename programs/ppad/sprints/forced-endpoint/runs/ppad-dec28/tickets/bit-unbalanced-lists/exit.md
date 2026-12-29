# A short list of possible terminal labels

The argument concerns the actual mutual path from zero. It uses its first departure from a fixed set of coordinates. No time bound on reaching the departure is needed.

## Statement

Let $F,G$ be target successor and predecessor proposals, varying with a print. Require a valid zero source. Use the [mutual edge convention](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. Fix a set $I$ of $h$ coordinates, containing every readable label position. Write $e$ for extension by zeros outside $I$ and $`\pi`$ for projection to $I$. Suppose on the family under consideration that

1. $`f=\pi F e`$ and $`g=\pi G e`$ are both fixed.
2. One fixed direction, $F$ or $G$, has all its outputs supported on $I$ on **all** vertex inputs. The other direction can use as many outside rows as desired, each reading at most two coordinates.

Then the projection of the terminal sink of the zero path belongs to a fixed list of at most $`4(1+h^2)`$ words, even for target width much greater than $h$. The same bound holds after reading any fixed sequence of the retained coordinates, with repetitions.

## Proof

There is a finite mutual path with at least one edge from zero to a nonzero sink. In a finite graph of indegree and outdegree at most one a first repetition would give a predecessor to zero or two predecessors at the first repeated vertex. Write the path as $`v_0,\ldots,v_T`$. Every vertex before the sink is supported on $I$. For the small forward direction this follows from zero and the preceding forward edge. For the small backward direction it follows from the following backward edge. Here “small” refers only to the image support.

Define $`z_0=0`$ and $`z_{j+1}=f(z_j)`$ for all $j$. This sequence is fixed, even beyond any particular path. Induction gives $`v_j=e(z_j)`$ for $`j\lt T`$ and $`\pi(v_T)=z_T`$. Call time $j$ good if

```math
              F(e(z_j))=e(z_{j+1}),\qquad G(e(z_{j+1}))=e(z_j).
```

If the sink is supported on $I$, the first failure is at $T$, by the absence of an outgoing mutual edge. If the sink has an outside bit, the first failure is at $T-1$. Thus for first failure time $j$ the retained answer is $`z_j`$ or $`z_{j+1}`$. This also handles a departure on the very first edge. Failure of a restricted step alone does not distinguish an actual stop from an extra mutual step leaving $I$.

A failure is exactly the disjunction of the fixed test $`g(z_{j+1})\ne z_j`$ and the presence of a one outside $I$ in one of the displayed proposals. Only the direction without the image restriction can have such a one. Its rows are evaluated on $`e(z_j)`$ if this direction is forward, and $`e(z_{j+1})`$ if backward. Substitute zero at every outside argument. For any fixed print a row can output one only according to its truth table on at most two distinct retained coordinates. Express its one set as the union of the corresponding assignments on those coordinates. Combine these assignments over **all** outside rows. This gives a subset of a common dictionary of size

```math
                    1+2h+4\binom{h}{2}=1+2h^2 .
```

The empty pattern permits a constant one. Each pattern has a fixed set of occurrence times on the relevant sequence. A print determines which patterns are enabled, with no restriction on how that subset varies. Add one always-enabled key for the fixed projected mismatch. When the first failure occurs, at least one enabled key fires, and it cannot have fired earlier. The time is therefore a **first occurrence** of a dictionary key. Give each key that occurs its first time and list both projected words at that transition. Keys that never occur can be omitted. This gives at most $`2(2+2h^2)`$ words. This is an existence bound. There is no claim about computing the first occurrences efficiently.

## Checks and limits

[Exit.lean](Exit.lean) proves the two possible sink positions for an arbitrary nonempty mutual path under the image condition, the test decomposition, the first-occurrence argument and the list length. The count of distinct local assignments and finiteness of the zero path are hand arguments. No assumption about detached components enters the proof. In particular the promise that every nonzero endpoint obeys the accuracy rule can be weakened to that sink alone here.

Run `python3 -B exits.py`. [The controls](exits.py) prescribe counter trajectories on two, four and seven retained bits. They vary up to two outside rows over all patterns, testing both image directions and two backward responses to a forward departure. Across 10,511 valid settings, 5,555 have a sink outside the retained set. With seven retained bits the two cases give 28 and 44 distinct projected sinks, in lists of 44 and 45 words respectively. One two-bit pattern gives both outcomes at the same time by changing the off-support response. These tests isolate the lemma. The retained counter need not have local rows and no physical-use hypothesis is needed for this step.
