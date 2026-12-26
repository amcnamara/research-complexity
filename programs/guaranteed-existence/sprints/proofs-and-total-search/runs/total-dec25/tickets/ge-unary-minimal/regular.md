# Deletion minimality with three literals and four occurrences

**Candidate.** For $`n\ge512`$ there is one explicit minimally unsatisfiable CNF with $`N=\Theta(n^3)`$ variables, each occurring exactly four times, and $4N/3$ clauses on exactly three distinct variables each. It has the following simultaneous proof bounds. All auxiliary variables count toward $N$.

| Proof | Width or degree at most | Cost |
| --- | --- | --- |
| Resolution | 18 | $`O(n^3)`$ steps |
| Unary Sherali–Adams | 63 | $`O(n^3\log n)`$ units including slack |
| Binary integer Nullstellensatz | 63 | $`O(n^3\log n)`$ terms, $`O(n^4\log n)`$ bits |
| Unary Nullstellensatz | Unrestricted | Minimum $`2^{\Theta(n)}`$ units |

Four is the smallest possible occurrence cap for these clause lengths. With cap three every set of clauses has at least as many variables in its union as clauses, by counting incidences. Hall's theorem would give distinct variables to satisfy them.

This result uses the [simultaneous three-literal instance](../ge-unary-three/simultaneous.md) at `d4337517778b933262517898188bfa71777b55a6`. For $`q=\lfloor n/8\rfloor`$ the following property of that input survives without loss. Every real identity with support $S$ and absolute coefficient sum $L$, even using arbitrary extra tests, satisfies

```math
S\ge (4/3)^{q/(16\cdot1682)}
\quad\text{or}\quad L\ge 2^{\lfloor n/2\rfloor-q}.
\qquad (6)
```

The proof gives a general transformation of **any** minimally unsatisfiable exact three-literal CNF to one with exactly four occurrences. The earlier [four-occurrence construction](../ge-unary-three/four.md) at `3196cb25c9e761a94437950b8a624065cbcce549` uses directed triangles with a common completion, but some of its clauses can be deleted. Here two freely chosen shares encode each original value. They let a private assignment realize either orientation of a broken implication. A second change fills occurrence deficits by replacing an indispensable clause.

## Obtain a minimal triple formula

First apply the [two-switch transformation](guard.md) at `6a9daa7b5e29d9ffd791c66f6cf7daa9588540e0` to the cited three-literal instance. Its starting parameters are input width three, proof degree at most 15 for each algebraic upper bound and Resolution width at most six. After the switches the parameters are at most six, 19 and eight respectively. All three short proof counts are $`O(n^3)`$ and no coefficient requires more than $O(n)$ bits. The input is minimally unsatisfiable.

Turn each width-two violation into its two extensions on one fresh pad bit. Leave triples unchanged. For a violation of width $r$ from four through six use $r-2$ blocks of its literals, the first and last of length two and each internal block a singleton. Let $`z_0=1`$, $`z_{r-2}=0`$ and give that violation $r-3$ fresh internal bits. For each block $`U_j`$, forbid

```math
z_{j-1}\bar z_j U_j.
```

A violated old pattern forces a failure because there is a descent. A satisfied pattern admits a filling with a single descent at a mismatching block. Therefore the old witness violating just this source gives a witness for **each** of its triples by choosing its unique descent there and filling every other group successfully. The width-two case uses the desired pad value. Every term extending an old violation partitions by the first zero of its split word or by its pad. This covers arbitrary internal bits at a cost of at most four terms with at most three additional literals each. Resolve along the word, or on the pad, to recover the original clause at width at most six. We now have degree at most 22 and Resolution width at most eight.

**The lower-bound map must also specify the split bits.** In the switch restriction every non-main violation contains an impossible pinned literal. Set the unique descent at a block containing such a literal. In a main violation write the three old falsifying literals as $u,v,w$. Use blocks $(u,a)$, $`(g_i)`$, $(v,w)$ and set both internal bits to the value of $u$. Since $`a=g_i=1`$, the first two triples vanish as violations and the last becomes $uvw$. Fix pads arbitrarily. The map uses just constants and signed coordinates. Thus every admissible refined violation becomes zero or a single old admissible term. No case expansion is needed on a competing large proof.

## Two shares for each variable

Let $F$ be any minimally unsatisfiable formula of $m$ triples on distinct variables within each clause. Omit unused variables. Every variable occurs with both signs, since a pure literal could satisfy all its clauses while a proper subfamily omitting them was satisfied.

For each variable $x$ build two separate trees, one per share. Their leaves are indexed by its occurrences. In each tree the root has two children, one for the positive and one for the negative occurrences. Inside either part, divide a list as evenly as possible into two nonempty lists recursively, stopping at singletons. Every vertex is a new bit. For a parent $P$ and its children $U,V$ require the directed triangle

```math
P\longrightarrow U\longrightarrow V\longrightarrow P. \qquad (7)
```

All bits in one tree must agree. Decode $x$ as the XOR of its two roots. There are linearly many vertices and the longest path has length $`O(\log m)`$.

For each occurrence give the copied original clause its own bit $r$, with the original sign. Write $v$ for the value falsifying that literal. If the two leaf bits at this occurrence have XOR equal to $v$, require $r=v$. Use one triple for each of the two such leaf patterns, forbidding the pattern together with $`r\ne v`$. For the other parity there is no requirement. Thus satisfaction of the new formula would satisfy $F$ on the root parities. Setting each $r$ to its leaf parity is always legal for the decoder.

For each implication $`u\to v`$ use a separate triple $`\neg u\lor v\lor\neg t`$ and the following [Berman–Karpinski–Scott enforcer, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3), with five fresh bits $t,a,b,c,d$ per edge.

```math
\begin{array}{lll}
(t\lor a\lor\neg b)&(a\lor b\lor\neg c)&(b\lor c\lor\neg d)\\[0pt]
(b\lor c\lor d)&(t\lor\neg a\lor\neg d)&(t\lor\neg a\lor d)
\end{array}
```

With $t=0$ the last two force $a=0$, the first two force $b=c=0$, and the middle pair conflict. With $t=1$ one can set the other four bits to one. With $t=0$ the following words on $(a,b,c,d)$ isolate the six failures in row order.

```math
0100,\quad 0010,\quad 0001,\quad 0000,\quad 1011,\quad 1010.
```

## Why every occurrence constraint is essential

* For a copied original clause, use its old private witness, choose any consistent shares encoding it and set every occurrence bit to its decoded value. Use all-ones enforcers.
* For a decoder triple use the old witness of the clause containing the occurrence. Choose the two constant shares for its variable to realize the designated leaf pattern. Flip only this occurrence bit from its decoded value. Its copied clause is now satisfied, and only that decoder triple fails.
* For a directed edge of (7), select one incident child whose whole subtree will flip. For the three edges in cyclic order use the following final triples $(P,U,V)$.

```math
(1,0,1),\qquad(0,1,0),\qquad(0,0,1).
```

Each differs from its parent's constant triple at just one child and violates just that edge. Choose an occurrence below this child. Start with the old witness for its clause. Choose the constant value in this share tree to be the required parent value, using the other share to give the desired old value. Flip just the chosen subtree. All other triangles are still constant. Exactly the occurrences in that subtree change parity. They have the same literal sign, so all these literals change from false to true, satisfying the designated clause without harming any other one. Use exact leaf parities for the occurrence bits. With all enforcers true just the padded implication fails. To isolate a specified enforcer clause instead, turn its $t$ off and use the corresponding word above. This disables the padded implication. This argument also covers the root triangle where its two child groups have opposite signs.

The root occurs twice, a non-root internal vertex four times and a leaf four times, twice on the triangle and twice for the decoder. Each occurrence bit occurs three times. The enforcer counts including the padded implication are $4,4,4,3,4$ in order. All clauses are triples.

## Fill one missing occurrence

Given any clause $`x\lor y\lor z`$ in **literal truth** notation, add fresh bits $a,b$ and replace the clause by four triples. For $(a,b)$ equal to $00,01,10,11$ respectively require the literal $z,y,x,x$. The triples are the implications from the corresponding two-bit patterns. The variable of $x$ gains one occurrence, the other two counts are unchanged and each new bit has four.

The replacement has a satisfying filling exactly when the old clause holds. In fact set $a=x,b=y$. Under this substitution the only surviving violation is the $00$ case, equal to the old violation. Each pattern on $(a,b)$ isolates one of the four clauses on the old private witness. For witnesses of other clauses use the satisfying filling. Resolve on $b$ and then $a$ to recover the old clause at width three. For an upper term extending its violation, split on the four values to obtain legal terms with two more literals.

Do this for every deficit, always choosing a current clause containing the desired variable. Each starting triple and all its descendants can undergo at most six replacements in total. Only its three initial variables have deficits and each needs at most two. Thus each proof term acquires at most 12 further literals and the overhead for this step is bounded by an absolute constant. This construction alone regularizes any minimal triple formula of occurrence at most four.

**Full lower bound.** Undo these replacements by the literal substitutions in their chronological order when filling the new bits. In the underlying share trees use $x,0$ as the two share values throughout each pair of trees, set each occurrence bit to $x$ and all enforcer bits to one. Only the copied original violations survive. Compose with the split and switch filling. Every new variable is a constant or a signed copy of a seed bit. Every answer to the filled search instance decodes to a seed violation. Every term of every competing proof projects to zero or one legal seed term, with support, degree and absolute mass nonincreasing after collection. This proves (6), including terms mixing every type of auxiliary bit. For integers use $`L\ge S`$.

## Signed upper bounds on arbitrary assignments

Before the deficit step, take any identity on $F$ of degree $D$, with optional conical slack. Replace each old literal by the two patterns realizing its value on the two root bits. Thus a term gives at most $`2^D`$ words of width at most $2D$. For the slack, keep this expansion unchanged. For a left word move the six positions corresponding to its source triple from the roots to the appropriate leaves. All other positions may stay at roots.

For one coordinate change the old product equals the changed product plus the unchanged factors times the old literal minus the new one, with the difference taken before multiplication. Telescope the difference along the tree path. For a negative literal reverse the sign. If $u,v,w$ are cyclically successive in (7), use

```math
u-v=u(1-v)-v(1-w)(1-u)-w(1-u)v. \qquad (8)
```

For the other order negate this expression. Each summand extends a directed edge failure. Realize $u(1-v)$ by the padded edge violation with $t=1$ and all 16 refinements with $t=0$ splitting on $a,b,c,d$. Each such refinement contains some enforcer failure. This uses 17 units with width at most seven. Consequently a difference costs at most 51 units of width at most eight, on **all** assignments, as in (5) of [the earlier calculation](../ge-unary-three/four.md). This gives degree at most $2D-1+8$ for the corrections.

The final leaf word forces the falsifying parity at each of the three occurrences. Split on their three occurrence bits. Either the copied source fails or some decoder triple fails. This costs at most eight terms of width at most $2D+3$. Apply the four-pattern padding step to every term according to its source. Total degree is at most $`2D+19\le63`$ when $`D\le22`$. The term count and unary cost each increase by at most $`O_D(\log m)`$, with unchanged absolute weights on each copy. The old slack remains nonnegative and negative left terms may be moved across if needed.

For the binary upper bound this gives $`O(n^3\log n)`$ terms with $O(n)$ bits per coefficient and $`O(\log n)`$ per name. The concrete binary list before unit expansion has absolute mass at most $`O(n^3 2^n\log n)`$ by the seed bound and the unit correction counts. This gives the other direction of the unary estimate. For formal twin proofs apply the multilinear completion of [guard.md](guard.md) at the actual upper degree only, charging a constant factor for side equations. All stated polynomial-size upper lists can be printed in polynomial time.

## Resolution

After undoing the deficit replacements derive $t$ in each enforcer by resolving the middle pair to $`b\lor c`$, then deriving $`a\lor b`$ and $`t\lor a`$ with the second and first clauses. The last pair yields $`t\lor\neg a`$. Resolve to get $t$ and then the edge. Within each triangle derive the reverse implications by two-edge paths. Propagate both directions between the root and every descendant once per tree edge. Resolve the decoder literals from leaves to roots, without increasing width. In each copied clause choose one of the two falsifying root patterns at each position. Resolving against the corresponding three decoder clauses removes the occurrence bits and derives the prohibition of those six root bits. This produces all eight preimages per original triple.

Simulate each old resolution by deriving all preimages of its conclusion. For each such pattern query the two pivot shares. Each of their four assignments extends a preimage of one of the antecedents. Weaken and resolve those bits away. Old weakenings use a subset of the pattern. This uses width at most $2W+2$ and constant cost per old inference for fixed old width $W$. Removing weakening by retaining subclauses gives the same bounds. With $`W\le8`$ this gives the table.

## Verification

* [Regular.lean](Regular.lean) proves eight local assertions on padding, directed isolation, the two choices of mask, decoder failures and all enforcer deletions. They print no axioms. The product telescope and (8) also have the earlier [Lean checks](../ge-unary-three/Four.lean). The full trees, deletion witnesses, general proof translations, degree estimates and inherited lower bound are hand arguments.
* [regular.py](regular.py) verifies the split projection and private witnesses for 250 triples. For two full regularizations of small partitions it constructs a private assignment for every one of 1,424 and 1,232 clauses, checks exact occurrences and performs the full literal projection. It checks 82,784 and 56,288 signed source uses at degree at most 15. It verifies the local partition and enforcer sums by multilinear expansion, then expands the reduced list exactly to one. Those finite degrees do not replace the asymptotic estimate above.
* [resolution.py](resolution.py) checks a single transcript through the switches, split clauses, share trees, enforcers and deficit replacements. On the example from the eight complete words of three bits it obtains 30,450 variables and 40,600 clauses. It reaches the empty clause in 123,741 checked weakenings and resolutions at width 14.

Run from the ticket directory with the pinned Lean toolchain and sibling Mathlib.

```sh
python3 -B regular.py
python3 -B resolution.py
file="$PWD/Regular.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The [one-extra theorem](one.md) at `0e8643337d7978a26c3417ce5789cdb219e585ba` is a separate result for uniform widths at least 15. Here minimality together with overlaps rules out degree three. In particular at the switch restriction the original simultaneous blocks can fail together, and the projection preserves a separate surviving clause for each such violation. Whether degree four suffices for this separation with exact three literals and four occurrences remains open here.
