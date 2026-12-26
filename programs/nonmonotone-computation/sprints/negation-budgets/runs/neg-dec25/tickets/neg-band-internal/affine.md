# A complementary merge using pairs of duties

The [parity lower bound](parity.md) is about the information a robust rule can extract from the domains of its immediate children. The following rule uses **exactly the same state language and terminal taps**. It permits a different calculation on their replies. It has a criterion independent of the choice of linear form and includes separate analyses of the two cofactors.

## Which strings can the two branches supply?

At a state $`(X,Y)`$ pair the child states by positions $`1\le i\le m`$ and symbols $`a=0,1`$. Write their two duties as $`X_{ia},Y_{ia}`$. Define boxes of strings over $`\mathbb F_2`$

```math
L(x)=\prod_i\{a:x\in X_{ia}\},\qquad
R(y)=\prod_i\{a:y\notin Y_{ia}\}. \qquad (15)
```

A position with no symbol makes a box empty. At a left word all symbols in its box are forced on. At a right word the symbols in its box are the most that can be on. A single position may offer both values. The construction needs no relation between the input sets of different child circuits, no choice of one input proof per occurrence and no uniqueness guarantee for replies.

For a set $D$ of strings, consider the monotone test that accepts exactly when some $`z\in D`$ has every selected reply $`h_{i,z_i}=1`$. Its robust validity is equivalent to

```math
(\forall x\in X)\ L(x)\cap D\ne\varnothing,\qquad
D\cap\bigcup_{y\in Y}R(y)=\varnothing. \qquad (16)
```

Necessity uses the minimum allowed vector at a left word and the maximum allowed vector at a right word. Sufficiency uses positivity. It is important to use **all** possible completions on the right. A separate choice there for each word can invalidate the inference. The predicates describing (15) are used in the argument, never supplied to the circuit.

## Exact affine criterion

Assume $X$ nonempty, handling an empty side by a constant. A test as above using one equation $`D=\{z:\lambda\cdot z=b\}`$ works if and only if there exist choices $`z_x\in L(x)`$ such that

```math
\mathrm{aff}_{2}\{z_x:x\in X\}\ \cap\space
\mathrm{aff}_{2}\!\left(\bigcup_{y\in Y}R(y)\right)=\varnothing . \qquad (17)
```

An empty hull is empty. If all right boxes are empty take the always valid equation $`0=0`$ and still require a complete left choice. Otherwise the two hulls are translates $`u+S,v+T`$ of subspaces. They miss each other exactly when $`u+v\notin S+T`$. Extend a basis of the sum by $`u+v`$ and then to a basis of the ambient space. The linear functional taking value one on this added vector and zero on the other basis elements separates the two translates. Conversely the passing and failing levels of one equation are affine, proving necessity by (16).

The calculation is independent of where the two branches checked their constraints. For instance suppose for a fixed guard subtree the left cofactor supplies witnesses obeying local parity checks in one grouping. Suppose the other cofactor forces all its possible completions to obey checks in a different grouping. If summing chosen checks on each side gives the same left-hand side and opposite constants, (17) holds. Overlaps are allowed. Multiplicities in those sums are taken modulo two. This gives a direct sufficient certificate without enumerating choices in (17).

For implementation keep two wires recording the attainable parity of prefixes of $z$ under the currently offered symbols. Start at parity zero. At position $i$ and state $b$ compute

```math
P_i(b)=\bigvee_{a=0,1}
   \left(h_{ia}\land P_{i-1}(b+\lambda_i a)\right). \qquad (18)
```

Taking $`\lambda_i=0`$ still requires some symbol at that position. Induction proves the existential interpretation even for empty and double positions. This uses at most $`6m`$ binary gates. A balanced version merges the two sets of possible contributions using (13).

## Several checks and sharing

More generally take a system $`Mz=b`$ of rank $q$, after removing redundant rows and rejecting an inconsistent system. For a consistent system use (18) on the $`2^q`$ possible vectors of accumulated sums, replacing $`\lambda_i`$ by the corresponding column. Cost at most $`3m2^q`$. The same single string must witness all equations. AND of separate existential tests would, for instance, accept a double position subject to both $`z_1=0`$ and $`z_1=1`$.

For a useful sufficient test let the left witnesses obey one affine system and the possible right strings obey another, with **no common solution**. Even if the two systems have high rank, their two solution sets are disjoint affine spaces. Thus one equation suffices by (17) when both systems are consistent. If the right system is inconsistent all right boxes are empty. This is different from having to enforce a particular high-rank set $D$.

A system of states may freely mix [weighted merges](votes.md), AND and OR and the present rule. Sum the relevant binary cost once for each distinct nonterminal. A repeated partial result with the same duties is a wire, including when used at many positions in (18). Add at most $`2(s-1)+2`$ gates for both original cofactors, retained guard and output assembly as in (3). Thus polynomially many child references and at most logarithmic rank per affine merge suffice for polynomial positive size.

## Tests and the boundary

On [the row and column example](parity.md), use the two data taps at each cell, each with terminal duties defined by its being one on the left and zero on the right. Low words supply row-even orientations. The possible right strings obey the column checks. Summing all checks in each grouping gives opposite parity of the entire matrix, so (17) applies. This proves an exponential separation from arbitrary weighted merges on the same domain language. The hard part for that language was the intermediate cases needed to justify the binary computation. The affine rule charges those gates while giving their correctness in one induction.

Disjointness alone does not imply (17). In two positions let the singleton left boxes be $`00,11`$ and the only right box contain just $`01`$. This example passes (17), by even parity. Add $`10`$ on the left. The three left words now affinely span the entire plane while the right word is still disjoint. A positive test on offered pairs accepting any of the three left words is inexpensive. Thus failure of (17) describes one merge rule. The general task of finding small shared separators remains open.
