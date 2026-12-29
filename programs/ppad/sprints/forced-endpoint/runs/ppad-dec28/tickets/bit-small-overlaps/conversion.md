# Conditioning a shared gate in different contexts

**WIDTH · structure · intermediate lemma.** This is a nonuniform size and depth comparison for exact Boolean functions. It applies to any redesigned circuit, including an arbitrary completion of a promise. It gives a cost for eliminating small intersections at AND gates. The cost can be exponential even if each intersection contains at most one position.

## Circuit and states

Use an acyclic negation normal form on $n$ distinct physical inputs with $L$ physical nodes including literal and constant leaves. AND gates are binary. Initially use binary OR as well. Depth $D$ counts internal gates on a longest path, and $A$ is the maximum number of ANDs on a path. Trace paths from the output towards the leaves. A reused node may be reached in different contexts. No tree, variable order or unique accepting trace is prescribed.

Write $`E(f)`$ for the sites where flipping that site alone can change the Boolean function $f$ on some input. Agreement on $`E(f)`$ suffices for equal values, by changing other sites one by one. At an AND $g$ with child functions $p,q$, let

```math
J_g=E(p)\cap E(q),\qquad h=\max_g |J_g|,\qquad
W=\max_{\pi}\sum_{g\in\pi}|J_g|\le hA .
```

Take $`J_g=\varnothing`$ elsewhere. Paths $`\pi`$ are physical output-to-leaf paths. All dependencies are evaluated on the full cube of the current inputs. In particular a promise cannot be used to declare a literal redundant. OR has no disjointness constraint.

A state is a physical gate with a partial assignment $`\rho`$ to input positions. Its meaning is the **total** residual function $`f_g[\rho]`$ obtained by overriding those positions on every input. Start at the output with the empty assignment. An entry is the initial state or a state reached by descending a physical wire. For counting, first allow a separate occurrence for each route. Expand as follows.

* A leaf becomes its restricted literal or a constant. At OR descend to the children with the inherited pins.
* At AND compute $`J=E(p[\rho])\cap E(q[\rho])`$. If empty, descend with the inherited pins and take the AND. Otherwise choose **any** $`i\in J`$ and stay at this gate. Make two states by adding $`i=0`$ or $`i=1`$. Reconstruct the function as

```math
(\neg x_i\land f_g[\rho,i=0])\lor(x_i\land f_g[\rho,i=1]).
\qquad (1)
```

* On descending a physical wire to a child with function $f$, one may drop any inherited settings outside $`E(f)`$. One may also retain them all. Do not discard the local settings while making consecutive splits at the same gate. In particular the product itself could ignore a variable essential to both factors.

The choices may depend on the occurrence and its earlier pins. They need no access to a future assignment of the still free variables. A constant residual may stop immediately. Keeping all original nodes is also valid.

This uses the familiar shared-variable split of [Friesen and Domingos, Algorithm 2](https://proceedings.mlr.press/v48/friesen16.pdf#page=4). The estimates below allow equality of residual functions to determine sharing, also across histories with different sets of pins. No efficient procedure to find essential inputs or detect all equalities is assumed.

## Correctness and depth

For any function $p$ one has

```math
E(p[\rho])\subseteq E(p)\setminus\mathrm{dom}(\rho).
\qquad (2)
```

Indeed any witnessing pair survives as a witnessing pair for $p$ after overwriting the pins, and it cannot differ effectively at a pinned site. Thus the current intersection uses only unassigned sites of $`J_g`$. Each split makes (1) valid and the literal and corresponding cofactor have disjoint essential inputs. Restricting the child pins to its support preserves its entire function. Even if a descendant of a child later reads a dropped position, the child's value remains correct on **all** inputs. No test of that position is required in the surrounding computation.

At a physical gate there are at most $`|J_g|`$ successive splits. A path in the expansion descends at most $D$ original internal gates and adds at most $W$ splits. Thus the expansion is finite. Reading (1) as two layers, the new depth is at most $`D+2W`$, and the AND-depth at most $`A+W`$. The resulting circuit has disjoint essential sets at every AND. The construction preserves the entire Boolean function, including every originally chosen off-promise value.

## Counting the actual residual functions

Write $M$ for the number of **distinct meanings** of all states, including intermediate states during the splits. Let $R$ count distinct meanings of entries only, across the whole expansion. Thus a state is counted by its Boolean truth function on the original named inputs, independently of its label, occurrence, domain of pins and physical gate. Let $`R_g`$ count distinct entry meanings at each physical gate separately. Let $B$ be the largest number of simultaneously pinned positions in a state. Then $`B\le W`$, and with

```math
V(n,B)=\sum_{j=0}^{B}2^j\binom{n}{j}
```

we have

```math
R\le\sum_g R_g\le L V(n,B),\qquad
M\le L V(n,B).
\qquad (3)
```

For the right sides simply index by the original physical gate and the current partial assignment. One never needs separate copies indexed by all routes to that pair.

There are two useful bounds for the size $S$ of a circuit with zero essential overlap and total depth at most $`D+2W`$. One may take the better of the two constructions,

```math
S\le 5\min\{M,\ (2^{h+1}-1)R\}.
\qquad (4)
```

**All states.** Give each occurrence a height equal to the depth of its fully expanded construction, charging two levels to a split and one to descending a physical gate. For each distinct meaning choose an occurrence of minimum height. Keep just its local instruction. Redirect every argument to the chosen representative of its own meaning. Heights strictly decrease along the new references, so this is acyclic, even for equivalent occurrences at different gates. Evaluate by induction on height. Each representative computes its stated function, so its essential inputs are unchanged. The old disjointness at each new AND remains valid. The same induction bounds depth. Each state costs at most five physical nodes including the two literals of a split. Leaves can be shared further.

**Entries only.** Choose representatives at entries and keep their entire local expansion up to the next physical wires. The binary tree of local states has at most $`2^{h+1}-1`$ nodes. Redirect the next entries by decreasing height as before. This proves the other bound.

**Depth conventions.** In (4) one may instead preserve the AND-depth bound alone by minimizing remaining AND-depth and breaking ties by total depth. A jump across a physical OR may have equal remaining AND-depth, but then total depth decreases. We do not require one globally merged circuit to optimize both metrics. For simultaneous bounds keep separate representatives at each physical gate and minimize the largest number of remaining local splits there. Each local reference decreases this number, and each downward reference follows an original physical wire. Thus both bounds hold at once for size at most $`5L V(n,B)`$. The application of (4) uses only size.

For $`1\le B\le n`$ the binomial theorem with weight $`B/n`$ gives $`V(n,B)\le(2en/B)^B`$. Also $`V(n,0)=1`$. Distinct masks of pinned sites are charged, even when all assigned values are zero. Formula (4) is an upper bound on the cost of compiling. It does not identify the smallest possible circuit with the number of pin histories.

## Two conventions

Under the rule that drops every pin outside the next child's essential set, a retained site was shared by children of an earlier AND, or chosen at the current one. After that choice it survived as an essential site of every subsequently entered physical gate. A position may be split again after being forgotten. The simultaneous count $B$ need not charge those visits twice.

With unrestricted OR fan-in the same arguments work, counting one node per OR and one physical wire per distinct input if wires are also charged. A circuit of $S$ nodes can be made binary using $`O(S^2)`$ nodes by removing repeated wires and grouping the OR inputs. This changes neither the original ANDs nor the AND-depth. Alternatively use the binary convention at the outset.

The [Lean checks](Pin.lean) prove (2), the support restriction, the validity and disjointness of the local branches, and the rank principle for global redirection. The path, size and graph application arguments are separate hand deductions.
