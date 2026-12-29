# What common facts can justify

Use [one pinned layer](pins.md#one-actual-color), with all its words $`z(y)`$. This section gives an elementary obstruction. No depth, order, variable separation, fixed cut or read-once assumption is used. The premises concern **what is certified at a merge**. There is also a stronger version allowing arbitrary fixed-depth Boolean descriptions, with a different test.

## Facts

A merge can record that every continuation through a state supports some requested directions in its partial span. Allow the following generalized fact on words of the layer.

* In the physical vector space of [(1)](quotient.md#the-actual-branch), its quotient by the fixed exterior, the quotient by all permanently enabled columns, or directly in the space of [(5)](pins.md#one-actual-color), choose a fixed linear map $`\pi`$ to the latter space taking each option to $`a_{i,b}`$ and the permanent columns to zero. This is available by [(3)](quotient.md#exact-representation-on-the-concentrated-placement) and its proof. It is fixed across the layer in each representation.
* Mask the ports arbitrarily, once per fact. In $`S(y)`$ take the span of the enabled columns in this mask, plus any fixed subspace killed by $`\pi`$. Thus one can include or exclude permanent columns individually. Any constant zero-permission columns from the extra padding also have zero image.
* Choose arbitrary fixed subspaces $`D,R`$ and a nonnegative integer loss $r$. The fact is
```math
 \dim D-\dim\bigl(D\cap(S(y)+R)\bigr)\le r .                      \qquad (7)
```
The allowance is $`r+\dim\pi R\le b`$. The dimension of $D$ is unrestricted. Take $`R=0,r=0`$ for exact common directions. Large fixed kernel parts of $R$ may always be put into $S$ by taking a complement of $`R\cap\ker\pi`$ in $R$. Thus assume $`\dim R=\dim\pi R`$ below.

The mask can include either, both or neither option at each position. It can vary arbitrarily between facts about the same state. No algorithm for generating or storing these spaces is charged in the lower test. Charging them cannot evade a prohibition even with free descriptions.

For a fixed fact define
```math
 G=D\oplus R,\qquad
 V_y=\{(v,e)\in G:v+e\in S(y)\}.
```
This is an external direct sum. Projecting $`V_y`$ to $D$ gives exactly the intersection in (7), so when (7) holds, $`\dim G-\dim V_y\le b`$. For $`g=(v,e)`$ write $`\pi(v+e)=(\mathbf1_{I(g)},w(g))`$. Membership of $g$ in $`V_y`$ requires

```math
 w(g)=\sum_{i\in I(g)}y_i H_i .                                  \qquad (8)
```

In fact membership depends only on $y$ on $`I(g)`$. In any representation using $`S(y)`$, the first coordinates after $`\pi`$ force precisely the selected options at those positions and no others. If some are masked out, membership fails. Otherwise the remaining vector must belong to the fixed part. This proves locality without assuming the projection detects every failure. It also proves the same locality for a fixed subspace of witnesses using the union of its positions.

## A single changed position

Fix integers $`1\le b\le h-1`$ and $t$ with $`3\le t\le h/2`$. Consider a fixed vocabulary of $M$ facts. Choose $x$ uniformly from $K$. Except with probability at most

```math
  M\,2^{b+1-\lfloor t/3\rfloor},                                  \qquad (9)
```

for every true fact at $x$ the following dichotomy holds.

1. That fact survives all but at most $`2t`$ single changes of position.
2. It survives at most $`2t+b`$ such changes.

To prove this, exclude any true fact for which $`V_x`$ has a vector with mask size in $`[t,n-t]`$. If it does, at least half of $`V_x`$ has mask size between $`\lfloor t/3\rfloor`$ and $`n-\lfloor t/3\rfloor`$. Pair each vector with its translate by that vector. Two extreme masks have symmetric difference smaller than $t$ or larger than $`n-t`$. Thus a uniform element of $G$ has probability at least $`2^{-b-1}`$ of being such a witness. For each fixed element with mask in this wider middle range the probability over $x$ is at most $`2^{-\lfloor t/3\rfloor}`$ by (4) and (8). Averaging and summing gives (9).

The witnesses with masks smaller than $t$ now form a subspace $`V_0`$ of $`V_x`$. Closure follows by adding two masks and using the excluded range. Their union has size at most $`2t`$, since a uniform element is one at each used position with probability one half. If their projection to $D$ has dimension at least $`\dim D-r`$, locality gives case 1.

Otherwise the large masks form exactly one other coset in $`V_x`$, since the sum of two of them has mask smaller than $`2t`$. The projection of $`V_x`$ has dimension exactly $`\dim D-r`$, one more than the projection of $`V_0`$.

At all but at most $`2t`$ positions $i$, **every** large mask uses $i$. Indeed in the large coset each bit that can be zero is zero with probability at least one half, and the expected number of zeros is below $t$. On flipping any such universally used position, new witnesses avoiding $i$ lie in $`V_x`$ by locality, hence in $`V_0`$. For the fact to survive there must be a new witness using $i$. By (8) this requires $`H_i`$ in the image of the linear map on $G$ given by

```math
 g\longmapsto w(g)+\sum_{j\in I(g)}x_j H_j .
```

Its rank is at most $b$ since it kills $`V_x`$. Property 1 of [the matrix](pins.md#the-correlation) bounds the number of such positions by $b$. This proves case 2, with no need for a unique witness in $R$.

## Application to local inferences

For example take $`s=\lfloor n^{1/3}/4\rfloor`$, $`b=s`$, $`M\le2^s`$, $`t=12s`$. A positive derivation is allowed at each $`x\in K`$, choosing its entire graph, repeated facts and justifications after observing the word. Each state asserts a conjunction of at most $s$ true facts from this vocabulary and arbitrary true tests on a total of at most $s$ additional positions. State masks can overlap and be unrelated across the derivation. Require the following.

* At a step use at most $s$ previous states and a true local guard on at most $s$ further positions. Given their assertions and the guard, the new assertion must follow on the tested inputs. It suffices that this implication hold just on the single changes of $x$. A source has no previous states.
* Reaching the final assertion must exclude each of those negative words. For instance it may assert that the full span contains the target.

For a center outside (9), every assertion either fails on at most $`2ts+s`$ single changes or holds on at most $`2t+b`$. A first assertion of the second kind is impossible. Its antecedent fails on at most $`s(2ts+s)+s`$ single changes, and the sum of this bound and $`2t+b`$ is $`24s^3+s^2+26s\le51s^3\lt64s^3\le n`$ for $`s\ge1`$. So the final assertion is impossible. The bound (9) is exponentially small in $s$. The same argument works with local errors in the implication provided their counts are added and the strict inequality remains. In particular no positive proof for **every** required positive can have this form.

Here is the specific sharing rule this excludes. At a union of partial bases retain any common requested subspace in their spans, with (7) allowing exceptions, extra directions and sublists. Transfer from a chosen branch must validate its new assertions from those retained there. At a combination, the child assertions together with directly read bits must suffice to validate the new assertions. Union of known subspaces in the sense of taking their linear span, discarding directions and selecting partial lists in any order are all allowed when justified this way. Branching into alternatives, reusing facts at many steps and having exponentially many paths are free. A polynomial-size table of these states with bounded fan-in and valid justifications would give a prohibited derivation by following a successful trace. This formulation needs no equality between the actual set reaching a state and all words satisfying its assertions. The first possible failure is using an extra constraint on reachability that does **not** follow from the displayed assertions and local guard. The next test addresses exact descriptions of reachability as well.
