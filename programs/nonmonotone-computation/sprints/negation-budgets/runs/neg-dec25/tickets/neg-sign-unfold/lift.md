# Using the two branches to validate independent ports

In the [charged model](barrier.md#model) let $`F=A\lor(B\land\neg G)`$ be increasing. Call an input **live** if $`A(x)=0`$ and $`B(x)=1`$. Only there does the shared negation affect the answer.

## What a retraction would force

For an increasing encoding $E$ and one increasing decoder with $`D(E(x))=x`$ and $`G(D(z))=W(z)`$, the [earlier projection test](../neg-sign-tribes/transfer.md#when-can-the-guard-itself-be-recovered) at `c113d262ec3b2848ba59da2e69b7088e9d5d231a` already forces $G$ to be a projection of $W$.

Even different positive maps $R,S$ suffice for this obstruction. Assume $`G(R(z))\le W(z)\le G(S(z))`$ for all port words. Require just

```math
i\in R(E(\{i\})),\qquad i\notin S(E([n]\setminus\{i\}))
\qquad (9)
```

for every original variable $i$. At each port project to zero, to $`x_i`$ or to one according as the number of singleton inputs turning it on is zero, one with index $i$, or larger. Call the resulting projection $P$. For each present $i$, $`P(x)\ge E(\{i\})`$. For each absent $i$, $`P(x)\le E([n]\setminus\{i\})`$ since every present port has some other supplier. Consequently $`R(P(x))\ge x\ge S(P(x))`$, forcing $`W(P(x))=G(x)`$. No cross-order of the decoders is needed. In particular using one reconstruction at true low answers and a separate one at false high answers throughout the two sides of the guard cannot suffice on the shared family in (4). Its singletons are low and its co-singletons high.

Even one reused wire shows why retaining the original branches while just moving the NOT can fail. Let $`h=a\land b`$, $`G=(h\land c)\lor(h\land d)`$, $`A=G\land c`$, $`B=G\lor c`$. The original answer is $c$. Replace $h$ by one independent port $y$ only in the guard. At $`(a,b,c,d)=(0,0,1,0)`$ raising $y$ from zero to one drops the answer. This happens despite using the **same** port at both consumers, and despite exact agreement on the encoding.

## A sufficient condition with an exact test for its output

Use a positive formula $W$ on fresh ports and raw inputs. An increasing encoding $E$ keeps the raw word and satisfies $`W(E(x))=G(x)`$. Denote the raw part of $z$ by $`x(z)`$. Choose two nonempty finite lists of positive DAG maps into original words such that for all $i,j,z$

```math
R_i(z)\subseteq S_j(z),\qquad
G(R_i(z))\le W(z)\le G(S_j(z)).
\qquad (10)
```

The maps need not recover the input. Put

```math
\begin{aligned}
L(z)&=\bigvee_i B(R_i(z)),& U(z)&=\bigwedge_j A(S_j(z)),\\[0pt]
J(z)&=U(z)\lor(L(z)\land\neg W(z)),\\[0pt]
\widehat F(z)&=A(x(z))\lor(B(x(z))\land J(z)).
\end{aligned}
\qquad (11)
```

This output is increasing on every port word. The only transition needing proof is a success through $`B(R_i(z))`$ with $`W(z)=0`$ followed by $`W(z')=1`$ at a larger word. Then $`F(R_i(z))=1`$, and $`R_i(z)\subseteq S_j(z')`$ for every $j$. Total monotonicity forces $`F(S_j(z'))=1`$. The high guard there forces $`A(S_j(z'))=1`$. This proves the claim, including transitions between inconsistent assignments.

Exact recovery on substitution is **equivalent** to these two tests on live inputs only.

* If $`G(x)=0`$, require $`U(E(x))=1`$ or $`L(E(x))=1`$.
* If $`G(x)=1`$, require $`U(E(x))=0`$.

Indeed on the live set $`\widehat F(E(x))=J(E(x))`$ must equal $`\neg G(x)`$. Off it the outside gates already give the answer. [Lift.lean](Lift.lean) checks the comparisons and the equivalence. This is a semantic criterion, with no claim of efficient recognition.

For lists of lengths $l,r$ and total map cost $m$ including any processing of $z$, a guard formula of $T$ gates and original one-NOT cost $s$, a lifted source uses at most

```math
(l+r+2)(s-1)+m+T+(l+r-2)+5
\qquad (12)
```

gates. Each frozen copy costs at most $`s-1`$, each list has a binary combining tree, and the remaining cost is one NOT and four binary gates. Thus there is one shared NOT on a formula over **independent ports**. If the lifted output gets any positive redesign of size $u$, a positive substitution of cost $e$ gives size at most $`u+e`$ by evaluating the encoder once. This includes every draw of an input-independent pointwise simulation. No correspondence of gates after redesign is assumed.

## Cutting actual shared gates

Suppose

```math
G(x)=W(x,h_1(x),\ldots,h_b(x))
```

with a polynomial positive formula at the top and arbitrary nonconstant increasing DAGs below, possibly sharing internal gates and overlapping on inputs. Take independent $`y_i`$ in place of the $`h_i`$, and encode by evaluating the original shared DAG once. To build one lower map choose, for each $i$, a set $`D_i`$ whose simultaneous clearing forces $`h_i=0`$. To build one upper map choose a set $`C_i`$ whose simultaneous insertion forces $`h_i=1`$. The sets may simply be the full supports. Use

```math
R_j=x_j\land\bigwedge_{i:j\in D_i} y_i,\qquad
S_j=x_j\lor\bigvee_{i:j\in C_i} y_i .
\qquad (13)
```

In (13) the index $j$ denotes a coordinate within one list entry. Thus $`R\le x\le S`$ and $`h_i(R)\le y_i\le h_i(S)`$. Positivity of $W$ gives (10) even when the same bit is needed by several gates. The map cost is at most the sum of set sizes. Different mask choices give the lists. These claims require no ability to check a gate equation on an inconsistent port word.

For one cut on disjoint data $v$ with $`y=h(v)`$, clearing and filling its whole support gives a particularly simple sufficient test. At $`h(v)=0`$ it suffices that $B$ retain every live low success on clearing $v$. At $`h(v)=1`$ it suffices that $A$ retain every live high failure on filling $v$. In the other two cases the relevant map leaves the word unchanged. Neither branch must factor through $h$ on the whole cube.

The live tests can fail. In the four-bit example above, change the target from $c$ to $a$ by using $`A=G\land a`$, $`B=G\lor a`$, and clear or fill both $a,b$ as prescribed for the cut at $h$. At $`(1,0,1,0)`$ the encoded port is zero. The lower map erases $a$, and the upper map leaves $G$ false. Both terms of $J$ fail on a live true input. The lifted output is still increasing, but recovery fails.

## Example beyond formula agreement on the live set

Take any total increasing one-NOT source on inputs $u$ with positive formula guard $C$, positive branches $`A_0\le B_0`$ and output $`F_0`$. Suppose some $`u_0`$ satisfies $`C=B_0=1`$, $`A_0=0`$. On new variables $v$ let $`h=h(v)`$ be the connectivity DAG from [the shared guard test](barrier.md#the-shared-guard-and-a-control), or any increasing nonconstant bit. Add a selector $a$ and set

```math
G=h\land C,\qquad
A=h\land(a\lor A_0),\qquad
B=a\lor(h\land B_0).
```

Here $`A\le B`$, and the output equals $`a\lor(h\land F_0)`$, as is seen by fixing $h$. It is increasing. For the lift use $`W=y\land C`$. In (13) clear all $v$ when $`y=0`$ and fill all $v$ when $`y=1`$. With one map per side $`B(R(E(x)))=B(x)`$ and $`A(S(E(x)))=A(x)`$, since the clear and fill preserve the appropriate value of $h$ on the encoding. Thus (11) works. One can even replace $`B_0`$ in $B$ by $`B_0\lor (C\land b(v))`$ for a raw positive predicate $b$. The change can occur only at $`G=1`$, where the output uses $A$. The same lift works since the lower map changes $v$ on the encoding only at $`h=0`$. Thus $B$ can depend on $v$ beyond the value of $h$ whenever $`C=1,B_0=0`$ occurs and $b$ varies on the high inputs of $h$.

In contrast, suppose a positive formula $K$ on the **original** inputs agrees with $G$ just on the live words. Fix $`u=u_0`$. If $`h(v)=1`$, the word with $`a=0`$ is live and $K$ must accept. If $`h(v)=0`$, the word with $`a=1`$ is live and $K$ must reject, hence also reject at $`a=0`$. Thus $`K(u_0,v,0)=h(v)`$ everywhere. For connectivity this rules out every polynomial positive formula even under that restricted agreement. Independent ports and adjusted branches permit an exact lift in this example. A different redesign on the original variables is also possible from the displayed expression for the output.

## Uniform lists are covered by the obstruction

Suppose the maps in (10), the encoder and formula are chosen independently of the two branches. If polynomial lists passed the live tests for every pair under the source cap, then (11) would supply [the forbidden common lift](barrier.md) on the connectivity family (4), even allowing arbitrary positive processing of the port words. This includes any lists recovering every low word from below in the sense that some lower image contains that word, and every high word from above in the sense that some upper image is contained in that word. Such recoveries force the two tests by positivity of the branches. The example above passes for a restricted collection of sources. Its success does not imply that one choice works for all sources on its guard.
