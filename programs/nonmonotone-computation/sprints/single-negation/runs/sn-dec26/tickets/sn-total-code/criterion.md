# From totality to intersecting short proofs and back

This proves the [review statement](statement.md). The equivalence is for a single bit with arbitrary nonuniform choices. It applies to **any** redesign and imposes no conditions on the old guard. Write $`H^*(w)=1-H(\bar w)`$. For a positive DAG $H$, exchange AND with OR and zero with one. The resulting positive DAG computes $`H^*`$ with identical gate count. Thus dualizing is a construction of a new positive circuit, with no input complements.

Throughout, a subset denotes the corresponding Boolean word. If a positive circuit $U$ accepts $S$, then there is a proof using a subset of the labels in $S$. Choose one true child at each OR and both at each AND, ending at one or a present label. Conversely any such proof forces acceptance whenever all its labels are present. Repeated labels are counted once in a support, and the original physical gates are counted once for size. No unfolded proof is stored as a circuit.

## Necessity with two extra labels

Start with any total code on $`r\ge3`$ independent ports. Write $`t=\lceil r/2\rceil`$. For the new left tests use the old encoder $E$ followed by the two new coordinates

```math
p=A(E(x)),\qquad q=B(E(x)).
```

Use the dual of this entire computation for the right tests. Evaluated on $`\bar x`$ these produce exactly the complementary vector. Use these two positive proof circuits on arbitrary label sets, with $z$ the original $r$ labels and $u,v$ the new labels in the order of $p,q$.

```math
U(z,u,v)=v\land(u\lor B(z)),\qquad
V(z,u,v)=u\land(v\lor A^*(z)).
\qquad (2)
```

Set $`m=r+2,\ a=t,\ b=r-t+1`$. Then $`a+b=m-1`$ and both budgets are at least two. For a true input with $`p=1`$, use both new labels on the left. For $`p=0`$ the code is below the threshold and $`q=1`$. Use $v$ and the whole old code, at cost at most $`1+t-1=a`$. For a false input with $`q=0`$ use both new labels on the right. Otherwise $`p=0`$, the code is high and its complement enables $`A^*`$. Use $u$ and that complement, at cost at most $`1+r-t=b`$.

Suppose two short accepting sets were disjoint. The left uses $v$ and the right uses $u$, so neither can use both. Their old parts $S,T$ must satisfy

```math
B(S)=A^*(T)=1,\qquad |S|\le t-1,\qquad |T|\le r-t.
```

But $`S\subseteq\bar T`$, and the switched bit is one at $S$ and zero at $`\bar T`$. This contradicts totality on the independent cube. Neither word has to be a codeword. This is where the promise-only construction fails.

Each bank of tests costs at most the original gate count, as does each copied branch. Add four gates in (2). For $`r\le2`$ the output on at most two raw inputs is positive with at most one binary gate. Use one label equal to this output, its dual on the right and the single-label test on each side. Add two unused labels and use $`a=b=1`$. In all cases add $d$ unused labels for any prescribed deficit $d$. Unused tests can be complementary constants.

## A positive test through a chosen number of layers

Conversely, take $`a+b=m-1-d`$. Only the left test bank $P$ will be wired into the encoder. At every input $`Q(\bar x)\subseteq\overline{P(x)}`$ by the disjointness of the test pairs. Hence we may enlarge the right tests to the dual of the left bank without losing a required proof. The intersection condition involves only $U,V$.

For a positive circuit $U$ on $m$ labels and budget $a$, consider the semantic condition

```math
J_a(U,z)=[\exists S\subseteq z,\ |S|\le a,\ U(S)=1].
```

We do not assume a small positive circuit computing it on all inputs. Use the single-deletion operation of [the earlier deletion test (7)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) and [the supervisor's bounded-excess argument](https://github.com/amcnamara/research-complexity/blob/3f87b2fd16da787a58a870a875232ecea4340871/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/majority.md#proof). Put

```math
D_0(z)=U(z),\qquad
D_{j+1}(z)=U(z)\land
\left[\sum_{i=1}^m D_j(z\setminus\{i\})\ge m-a\right].
\qquad (3)
```

Then $`J_a(U,z)\le D_j(z)\le U(z)`$ everywhere, with $`D_j(z)=J_a(U,z)`$ whenever $`|z|\le a+j`$. For persistence, a short support survives deletion of any of the at least $`m-a`$ coordinates outside it, by induction. For exactness the claim at depth zero is immediate. At the next depth, if $`|z|\le a`$, use $`U(z)`$ itself. Otherwise fewer than $`m-a`$ coordinates are absent. Success requires some deletion of a **present** coordinate to succeed one level earlier. It now has weight at most $`a+j`$, giving the short support inside it. This also covers $`a=0`$.

For cost, a state is the set of deleted indices together with the remaining depth. Repeated deletions may keep the same set at a lower depth. With $`u`$ gates in $U$, depth $h$ costs at most

```math
C(u,h)=(h+1)(u+2m^2+1)\sum_{j=0}^h\binom mj.
\qquad (4)
```

At each state pay for one copy with the deleted bits wired to zero, a binary prefix counting table and one AND. A prefix threshold at position $i$ and level $k$ is the OR of the preceding value at level $k$ with the AND of bit $i$ and the preceding value at level $`k-1`$. Boundary entries are constants. Use at most $`2m^2`$ binary gates. At depth zero use the exact cost $u$.

## Totality on all label words

Split $`d=h+k`$ arbitrarily. Apply (3) to $U$ with $a,h$ and to $V$ with $b,k$, obtaining positive circuits $L$ and $R_0$. Use threshold $`T=a+h+1=m-b-k`$. The following test on **independent** label words is the desired total intermediate function.

```math
H(z)=R_0^*(z)\lor \big(L(z)\land\neg[|z|\ge T]\big).
\qquad (5)
```

Below $T$, its branch is $`R_0^*\lor L`$. At or above $T$, it is $`R_0^*`$. Each branch is increasing and they are ordered. A fall under inclusion across the threshold would give $`z\subseteq w`$, $`L(z)=1`$ and $`R_0(\bar w)=1`$. Since $`|z|\le a+h`$ and $`|\bar w|\le b+k`$, exactness in (3) yields a short left support in $z$ and a short right support in $`\bar w`$. They are disjoint, which is forbidden.

A true input supplies an enabled short left support inside $`P(x)`$. So $`L(P(x))=1`$. If the code is high then $`R_0(\overline{P(x)})`$ must vanish by exactness and intersection. A false input has a short right support in the complementary code, so $`R_0^*(P(x))=0`$. If the code is low then $L$ must vanish there. Thus $`H(P(x))=f(x)`$ with **no requirement on the weight of any codeword**.

This proof uses exact short-support membership only on the respective sides of the threshold. An equivalent view is to specify partial values one on the upper closure of short left supports and zero on the lower closure of complements of short right supports. The two closures are disjoint. Their coverage of the code is complete. A single switch completes them everywhere with paid positive branches.

## Paying for raw majority and all original inputs

Use the [projection decoder](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md#making-one-integer-threshold-into-a-full-majority) with spare raw inputs. Put $`q=n+1,\ R=qm+n`$. Take $`2R`$ independent ports. The code starts with the $n$ original bits, then $q$ copies of each feature $`P_i`$, then $`R-qT`$ ones and $`qT`$ zeros. These counts are nonnegative since $`1\le T\le m`$. The majority bit $C$ accepts ties. On the image it equals $`[|P(x)|\ge T]`$ because the raw bits contribute between zero and $`q-1`$.

At arbitrary port word $y$, let $`l_i`$ require all copies of feature $i$ and all designated ones. Let $`u_i`$ test for at least one copy of feature $i$ or any designated zero being set to one. Set

```math
z_i(y)=l_i\lor(C(y)\land u_i).
```

This positive map recovers $`P(x)`$ on the code. For $`C=0`$ it either gives the zero vector or there are too few full groups to reach $T$. Indeed $T$ full groups and all designated ones give at least $R$ ones. For $`C=1`$ it gives all ones if a designated zero is present. Otherwise fewer than $T$ nonempty groups could contribute at most $`q(T-1)+(R-qT)+n=R-1`$ ones in total, impossible. Thus $`[|z(y)|\ge T]=C(y)`$ on the entire cube. The switched function is exactly $`H(z(y))`$, so it is increasing everywhere. The two positive branches are $`R_0^*(z)`$ and its OR with $`L(z)`$. The positive computation of $C$ may be shared with the NOT.

Use at most $`8R^2`$ binary gates for the threshold table. Computing both constant group tests and both tests on each repeated group takes at most $`2R+2qm`$ gates. The remaining combinations cost at most $`4m`$ gates. Add at most four gates for the two branches and the final switch, including the NOT. With encoder cost $p$ and original positive circuit costs $u,v$, the total is at most

```math
p+C(u,h)+C(v,k)+8R^2+8R+4.
\qquad (6)
```

Shared gates may be copied when bounding $p,u,v$ separately by $c$. Taking $`h=d,k=0`$ gives (1). Splitting as evenly as possible improves the dependence to a sum through $`\lceil d/2\rceil`$. No unpriced gate is used to provide negative features. The original input length is at most $`s+1`$ in the question, by counting incoming edges of the used cone. Hence these are polynomial comparisons in the stated parameter for fixed $d$.
