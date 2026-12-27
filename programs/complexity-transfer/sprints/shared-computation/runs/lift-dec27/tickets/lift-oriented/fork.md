# Exact monotone game and a lower bound on reuse

**Candidate for $`w=ab`$.** Recall the [total function with four rules per internal site](generation.md). Restrict each site's rule table to be upward closed in the set of children. Introduce two bits $`p\le q`$ and take the function

```math
F(p,q,x)=p\lor(q\land G_n(x)).
```

All tables are independent subject to the local order. At an internal site its four bits, indexed by $`\varnothing,L,R,LR`$, represent any one of the six monotone binary functions on its two children. A bottom table consists of one bit. The value at a site equals the bit indexed by the **exact set** of children evaluating to one. Use monotone span programs and monotone circuits required to be correct only on these inputs.

Let $`N=n(n+1)/2`$, $`J=N-n`$, $`L_\ast=2+4J+n`$. For the positive product on the whole bare pyramid the following costs coincide.

* Over each field the minimum number of terms equals the minimum number of vectors for $F$.
* The minimum number of internal covering DAG nodes equals the minimum number of binary AND and OR gates for $F$. The minimum **total** nodes is this number plus $`L_\ast`$. The comparison uses one shared input per variable and arbitrary fan-out, counting neither wires nor their lengths.

In particular, for $`n\ge2`$ the number $`A_n`$ of nodes in a minimum binary covering DAG satisfies

```math
2L_\ast-1+1+\lfloor(n-1)^2/4\rfloor\ \le\ A_n\ \le\ 4+10J+n. \qquad (1)
```

This improves the [sink accounting](scan.md) by forcing many branching vertices in the reverse graph. The two bounds agree at $`n=2`$. For $`n=1`$ the minimum is five by the sink and scan bounds.

## A fixed coordinate on every whole rectangle

With $`C_v`$ the set of children, map each Alice word $a$ to the positive input and each Bob word $b$ to the negative input as follows.

```math
X(a)=\left(1-a_o,1,\left(a_v\prod_{u\in C_v\setminus S}(1-a_u)\right)_{v,S}\right),\quad Y(b)=\left(0,b_o,\left(1-b_v\prod_{u\in S}(1-b_u)\right)_{v,S}\right).
```

The site values are $`a_v`$ and $`1-b_v`$, respectively. The controls ensure the required output at the apex $o$ regardless of its private bits. The oriented differences on $`p,q`$ correspond to the two ways of forcing a missing apex product. A difference at $`(v,S)`$ certifies $`a_v=b_v=1`$, Alice zero on children outside $S$ and Bob zero on children inside $S$. These are exactly the [maximal legal rectangles](scan.md#strongest-single-rectangle-for-either-polarity). Thus every nonempty legal product rectangle can be assigned one coordinate on its **entire** support. Conversely any oriented coordinate difference is legal for its associated product label.

For an arbitrary positive input $x$ on the promise take $a$ all zero if $`p=1`$. Otherwise take $`a_v`$ equal to the site values. Then $`X(a)\le x`$, since on a true site every superset of the actual true children must enable the rule. For an arbitrary negative input $y$ take $b$ all zero if $`q=0`$. Otherwise take $`b_v`$ equal to one minus the site values. Then $`y\le Y(b)`$, since at a false site no subset of its true children can enable the rule. Both statements include the constraints at $`p,q`$. Any oriented difference on the images persists on the given pair. This proves both reductions by separate input maps with one fixed label per rectangle, including overlapping terms of arbitrary sign. The [vector argument](generation.md#the-exact-term-models) applies to promised inputs without change. The factor four for the earlier **total** function need no longer be paid here.

A monotone circuit gives a covering DAG on the images, using at each gate the rectangle where it is one for Alice and zero for Bob. At OR both child zeros are forced for Bob and Alice has a choice of ones. At AND the roles reverse. In the other direction start with a covering DAG. Assign each terminal one coordinate as above. Inductively make each internal node a gate that separates all its rows and columns. If one child already covers the node, use that child's circuit. Otherwise the two child rectangles both contain the entire parent row set or both contain the entire parent column set. Indeed if one misses a row and the other misses a column, their cross is uncovered. If one misses both and the other misses neither, one child already covers. With all rows present use AND, and with all columns present use OR. Empty nodes may be discarded by shortcutting a parent to the other child. At the root the resulting monotone circuit separates $`X,Y`$, hence computes $F$ by domination. This conversion counts each gate once even with many incoming uses. The [forced pairs](scan.md#sharp-forced-local-charges) require all $`L_\ast`$ coordinates, since every one of their product witnesses belongs to just one maximal rectangle. Thus the optimum internal count can be achieved with exactly that many input nodes.

## When a pair of inputs forces branching

Orient a circuit from inputs toward the output and discard unused nodes. For every input follow its unique outgoing edge up to the first vertex with at least two outgoing uses, stopping at the output if none occurs. Suppose two different inputs stop at the same vertex. Their chains first meet at a fixed AND or OR. On any restriction leaving just these two variables independently free, all other arguments on the chains up to that meeting are constants. No route can carry either variable around this meeting. If the restricted function depends on both, each chain has to transmit its variable to the meeting and the rest must transmit the meeting bit unchanged, by unary monotonicity. Thus one pair of these inputs cannot realize both AND and OR on two such restrictions.

Consequently $m$ inputs with both restrictions available for **each pair** require at least $`m-1`$ distinct vertices with multiple uses. For $I$ gates and $`L_\ast`$ inputs, the sum over non-output vertices of outdegree minus one equals

```math
2I-(I+L_\ast-1)=I-L_\ast+1.
```

This gives $`I\ge L_\ast-1+(m-1)`$. It remains to obtain the restrictions on the promised tables, where four independent bits cannot in general be varied at one site.

## Two free coordinates

Number a site by row $t$ and position $i$, with $`0\le i\le t\lt n`$. Use both extreme bottom sites. In rows $`t=n-1,n-3,\ldots`$ also use all strictly interior sites. This gives

```math
m=2+\sum_{t=n-1,n-3,\ldots,\ t\ge2}(t-1)=2+\lfloor(n-1)^2/4\rfloor.
```

At the bottom use the single bit. At a selected internal site mark the singleton coordinate for the child with **even** position. Let $x$ be this bit. Set the other singleton and empty bits to zero and the full bit to one. With child values $u$ at the even position and $v$ at the odd one, this gate computes $`u\land(v\lor x)`$. In particular the constants one at even and zero at odd give the free bit $x$. These constants agree when neighboring sites share a child. For the following restrictions take $`p=0,q=1`$ and fix all other tables to constants, projections, AND or OR as needed.

Take two chosen sites $`(t,i),(s,j)`$ with $`t\le s`$. Write $`x,y`$ for their free bits. Use the indicated constants below the second site so it evaluates to $y$. Two distinct positions on a common row can always be combined by either gate above. Take paths from the apex using left steps first, then right steps, to their respective positions. After splitting they remain disjoint. Use copies along each path and the desired gate at the split.

* If $`s=t`$, set the same constants below the first site and combine $`x,y`$ in that row.
* Otherwise $`h=s-t\ge2`$ and $`0\lt i\lt t`$. If $`i\lt j\lt i+h`$, either child of the first site can copy $y$ along a path. To get AND put $y$ on the even child and zero on the odd one. To get OR put one on the even child and $y$ on the odd one. Copy the resulting bit to the apex.
* If $`j\le i`$, take position $`r=\min(j,i-1)`$ in row $t$. Its child at $r$ avoids the two children of $i$ and reaches $j$ in $`h-1`$ steps. If $`j\ge i+h`$, take $`r=\max(i+1,j-h)`$ in row $t$ and use its child at $`r+1`$. This again avoids both children and reaches $j$. In either case copy $y$ to $r$, fix the children of $i$ to transmit $x$ and combine $`x,y`$ in row $t$.

This completes the proof of (1). The argument gives only a lower bound on the number of required branches. It does not prove the scan DAG optimal for larger sides.

[Lean](Fork.lean) checks local domination, the two functions of one marked table, the incompatibility of the two gate outputs and the numerical alternatives for bypassing a site. [The replay](fork.py) checks domination on all promised inputs through side three and builds and evaluates 6,158 restrictions through side fourteen. It imports [generation.py](generation.py) and [scan.py](scan.py). The circuit correspondence, unary-chain argument and general layout are written proofs. These findings await independent review.
