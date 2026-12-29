# Unsigned choice from triple agreement

**Theorem.** Fix one Boolean oracle $O$, or take ordinary circuits. Suppose a uniform deterministic polynomial time test answers at a proposed member of any printed predicate. On sets of size three it picks exactly one member. At fixed arity all descriptions of the same three-member set pick the same word. Make no assumption whatever about the answers on other sizes. Then a uniform deterministic polynomial time test at a proposed word rejects nonmembers and picks exactly one member whenever the predicate has one or three members. The same test works at size two. See [costs](cost.md) for the single clock and the role of nested calls.

The conclusion is per printed predicate. We do not require the new test to agree with the old winner on triples or to be identical across descriptions. The core step ensures a direct discovery in at least one direction between **every pair**. A discovery always comes with the actual word and is checked against the input.

## One pair and two presentations

Let $W$ be the accepting set of the given predicate on $m$ bits. Assume $`m\ge 1`$. To observe from a genuine member $a$, try both roles in an ordered pair and each predicate

```math
G_{a,i,b}(u)=[u\in W]\,[u\ne a]\,[u_i=b]
\qquad (1\le i\le m,\ b\in\{0,1\}).
```

Brackets denote truth values. For the proof fix two distinct members $x,y$. If there are at most three members, one of the predicates used by $x$ has sole word $y$. Indeed, if there is a third word, use any coordinate separating it from $y$. With just two members take any coordinate of $y$. Likewise one predicate used by $y$ has sole word $x$. The observers need not know which predicates these are. Write $G$ for the current target predicate in either role.

We prove that for **any** such pair of singleton tests, at least one of the following happens. The first role at $x$ finds $y$ using its predicate, or the second role at $y$ finds $x$ using the other. They need no common code, mask or coordinate. The only required agreement is on exact triples at the same width.

For integers $`0\le j,k\lt m`$ let $p$ be the first $j$ bits of $x$ and $q$ the first $k$ bits of $y$. Use the seven labels from [the four-view lemma](views.md). Each word has a distinct three-bit tag followed by two fields of width $m$. Here is the entire representation, with prefixes padded by trailing zeroes and a dash denoting the all-zero field.

| Name | Tag | First field | Second field |
|---|---|---|---|
| $P$ | `000` | $p$ | — |
| $X$ | `001` | $x$ | — |
| $Q$ | `010` | — | $q$ |
| $R$ | `011` | $p$ | $q$ |
| $Y$ | `100` | — | $y$ |
| $`H_1`$ | `101` | $x$ | $y$ |
| $`H_2`$ | `110` | $x$ | $y$ |

All seven are distinct even for empty prefixes, regardless of the endpoint labels or any similarity of the two words. The lengths are parameters of the experiments. Collisions between experiments at different lengths do not matter. For each fixed $j,k$ all descriptions in all four views refer to precisely these names.

## The two passes

An experiment on a view $V$ tries every nonempty subset $S$ of at most three of the five ordinary names with $`S\cap V\ne S`$ and every $`u\in S\cap V`$. Use the switch in [the lemma](views.md) at each target coordinate. Spelled out, the first pattern is $S$ with its fillers and the second is $`S\cap V`$ with its fillers. Print the shared visible part by equality to constants. On each other permitted tag, check the payload, derive a target word and use its coordinate to test that this tag belongs to the chosen pattern. Reject every unused tag or malformed field. Read the pick at the concrete word named by $u$. Test the resulting string and its complement by $G$. For non-singleton $G$ a fixed tie order suffices, and the proof will only use these experiments for singleton $G$.

**Pass with a supplied prefix.** In the first role give the observer an alleged prefix of the target $y$. At full length test that word directly by $G$ and return it on success. For a shorter prefix of length $k$ try every $j$ from zero to $m-1$. The observer knows $x$ and the supplied prefix, so the visible names are $P,X,Q,R$. The only hidden names are $Y$ and the two fillers. Each has the entire proposed $y$ in its second field. Test that field by $G$, require the supplied prefix, and check all remaining fields by the table. Thus when $G$ is a singleton and the prefix correct, every hidden name has exactly one legal spelling and gives the true $y$.

The second role at $y$ is the transpose. It receives a prefix of $x$ of length $j$ and tries every $k$ when $`j\lt m`$. It sees $P,Q,R,Y$. The only hidden names are $X$ and the fillers, with the whole target in the first field. In either role return the first verified target, or failure when none passes. This pass uses only the original test $G$ and calls to the given primitive on the predicates just described.

**Pass without a supplied prefix.** First run the supplied-prefix pass on the empty string. Keep any success. Then try every $j,k$ in the indicated range. At $x$ only $P,X$ are visible. For $Y$ and the fillers the full target is still present and can be checked directly. For the hidden names $Q,R$ the second field gives only an alleged prefix $q'$ of length $k$. Check the padding. Inside the printed predicate, run the supplied-prefix pass for $x$ with each of

```math
q'0,\qquad q'1 .
```

Require a success giving a word $w$ extending the corresponding trial prefix, check $G(w)$ again and check the entire proposed name using $w$ in place of $y$. Use $w$ for the switch. Break ties deterministically on arbitrary inputs. At $y$ only $Q,Y$ are visible. The analogous nested tests for $P,R$ use the first field and the two extensions of its prefix of length $j$. Only the pass with a supplied prefix occurs inside a predicate.

## Why at least one direction succeeds

Suppose both outer passes miss. For the correct target prefixes let $L(k)$ mean the supplied-prefix pass at $x$ succeeds on the first $k$ bits of $y$. Let $D(j)$ mean the transposed pass at $y$ succeeds on the first $j$ bits of $x$. These are separate one-variable conditions because each supplied-prefix pass tries **every** length on its own side. At length zero both fail by the initial tests. At length $m$ both succeed by direct verification. Choose transitions

```math
\neg L(k),\quad L(k+1),\qquad \neg D(j),\quad D(j+1).
```

There is no monotonicity assumption. Neither observer needs to locate a transition. Use this pair of lengths for the rest of the proof.

At these lengths, the first outer pass can indeed recognize $Q,R$. The correct prefix has a successful extension by $L(k+1)$. Any accepted spelling must use that very prefix since $G$ has only the target $y$ and the recheck requires the extension. Thus the nested tests admit exactly the intended words. The second outer pass similarly recognizes $P,R$ by $D(j+1)$. The full fields and fillers are checked directly in both roles.

Consequently every switch at these lengths in the four relevant experiments prints one of its two exact triples, **including switches whose codes contain other calls to the primitive**. If a projected bit changed, the stream would reveal the target up to complementation and one recheck would succeed. The two failed supplied-prefix passes force preservation of $PXQR$ and $PQRY$. The two failed outer passes force preservation of $PX$ and $QY$. These are four views of a single table, contradicting [the eight rows](views.md).

[Pair.lean](Pair.lean) checks recovery up to complementation, projection after failed switches, the two transitions, the exact prefix test from a successful extension and their combination with [Views.lean](Views.lean). The interpretation of the fields and realization of the switches by printed predicates are the written arguments above.

## From pairwise discovery to one bit

On the original predicate draw a directed edge from $a$ to each verified word returned by its trials. It suffices to retain one success per role and mask, since every mask used in the proof for a particular pair has a unique target. Recompute using the original input, fixed ordering and the same oracle at every observer. On sets of size two or three every pair has an edge in at least one direction. A singleton has no edges.

For the bit at $a$, reject if $a$ fails the original predicate. Explore the reachable words from $a$, including $a$ itself. Run the direct trials once at each reached word. If a fourth distinct word appears, return zero immediately. Otherwise finish the exploration and return one exactly when

1. every reached word has a path back to $a$, and
2. $a$ is lexicographically least among the reached words.

All directed paths starting at any reached word remain in the explored set, so the test uses only available data. On any nonempty promised set, contract the strongly connected components. There is a terminal component because the resulting finite directed graph is acyclic. Two such components could have no edge between them, contradicting the pair property. Every member of the unique terminal component reaches exactly that component. Every other word reaches a member with no return path. Thus exactly the least word of the terminal component passes. [Terminal.lean](Terminal.lean) proves existence and uniqueness directly by induction for the local rule on any finite linearly ordered set with the pair property.

At width zero simply return membership. Empty predicates have no positive words. At all other sizes the cap keeps the same clock, every accepted word is genuine, and there is no total requirement. No part of the construction has to recognize the promise.
