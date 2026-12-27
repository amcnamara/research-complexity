# Exponential cost if the sums for the labels forget most private bits

**Candidate, positive product only.** Use the [bare relation](scan.md) with independent inputs, $`w_i=a_i b_i`$, $`N=n(n+1)/2`$ sites and any field $K$. Partition the terms of an exact identity into groups, each carrying one label. A group's **sum** may depend arbitrarily on all the products and additionally on both private bits at up to $d$ sites of its choice. The terms within the group need not obey this restriction. Write $r$ for the total term count. For $`n\ge16`$,

```math
2^d r\ \ge\ \tfrac12(1-2^{-32})^{-\lfloor n/4\rfloor-1}. \qquad (1)
```

Thus if the sums at each label depend only on products, or if the groups require $`d=o(n)`$ exceptional sites, the true count in that model is $`2^{\Theta(n)}`$. The upper tree can be grouped by label. Its outputs depend only on the products. This result concerns the **identity**. The [linear-order bound on decoded rank tests](toggles.md) concerns the **test matrix** in a different lower-bound argument and is compatible with (1).

## From groups to monomials

Use the same section of the product map in every group, namely $`a=w`$, $`b=\mathbf1`$. This gives an identity on the ordinary Boolean cube in $w$ with each grouped function still supported on its label's violation. For a group of $k$ terms with exceptional set $E$, fix the $a$ bits there to any pattern and the $b$ bits there to ones. On the other sites the group now depends only on their products. Its rank on these inputs equals its multilinear monomial count by the two monomial bases and is at most $k$. We need to keep track of rank **across** slices. Fix only the $b$ bits on $E$ to ones, and use the two monomial bases outside $E$. The resulting matrix has one separate block column for each monomial outside $E$, supported on a disjoint block of rows. That block is the corresponding coefficient vector indexed by $`a_E`$. Thus at most $k$ such vectors are nonzero. Each contributes at most $`2^{|E|}`$ monomials on the section. The total monomial count is at most $`2^d r`$, with repetitions charged.

## A random set of deletions

Independently set sites to zero in $w$ with probability $`q=2^{-32}`$, leaving the set $R$ free. For a set $S$ of sites let $`E(S)`$ be the bottom positions reached by all-in-$S$ paths from the apex. With probability greater than one half both of these properties hold.

1. $`E(R)`$ is nonempty.
2. For every $`S\subseteq R`$ with exactly one reached endpoint, $`|R\setminus S|\gt \lfloor n/4\rfloor`$.

Here is the contour argument, adapting the [path estimate, (5)](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md). In the square grid of indices $`(i,t-i)`$, a step goes east or south. If the apex belongs to $S$, take the union of unit cells for reached sites. Orient the cell boundaries clockwise and cancel shared edges. A simple directed cycle containing the top edge of the apex cell exists by balance. Its interior contains every reached center, since it contains the apex center by the upward ray test and paths between centers do not cross boundary edges. A length-$`\ell`$ cycle has $`\ell/2`$ edges facing east or south by closure. If there is no reached bottom cell all these edges lead to absent sites inside the triangle. With exactly one reached endpoint at most two edges lead outside. Each missing site is counted at most twice. These requirements on absent sites are determined by the cycle alone.

There are at most $`3^\ell`$ possible cycles from the fixed directed edge. Failure of property 1 costs at most $q$ for the apex deletion plus the sum over $`\ell\ge4`$ of $`3^\ell q^{\ell/4}`$. For property 2, necessarily $`\ell\ge2(n+1)`$ by the two spans from the apex to a reached bottom cell. Of at least $`\ell/4-1`$ missing sites, at most $`\lfloor n/4\rfloor`$ can be missing by choice if property 2 fails. At least $`\ell/8-1`$ must have been randomly deleted. There are at most $`2^\ell`$ ways to specify a subset of the boundary neighbors. Thus with $`\beta=6q^{1/8}=3/8`$ the combined failure probability is at most

```math
q+\frac{\beta^4}{1-\beta}+\frac{\beta^{2(n+1)}}{q(1-\beta)}\lt\frac12.
```

The union bound includes choices of the remaining set after the random deletions are known.

## Why some large monomial must remain

On such a successful restriction take the polynomial

```math
P_R(w)=\sum_{S\subseteq R:E(S)\ne\varnothing} (-1)^{|R|-|S|}\prod_{i\in S}w_i.
```

Its full coefficient is one. It vanishes at apex-condition failures and internal failures. In the latter case both children are zero, including children permanently removed. Toggling the parent then leaves the existence of a path unchanged, giving cancellation. If the parent itself is removed that internal failure is impossible. At a surviving bottom failure at $v$, putting $`w_v=1`$ leaves exactly the supports $`S\setminus\{v\}`$ for which $`E(S)=\{v\}`$. Hence the degree there is at most $`|R|-\lfloor n/4\rfloor-2`$.

Multiply the restricted identity by $`P_R`$ in the Boolean quotient. In each grouped term the test can be replaced by its restriction on that term's own violation, because the term vanishes everywhere else. If no monomial above degree $`\lfloor n/4\rfloor`$ survives the deletions, no grouped contribution can supply the full coefficient. Multilinear uniqueness gives a contradiction. Each original monomial of larger degree survives with probability at most $`(1-q)^{\lfloor n/4\rfloor+1}`$. The union bound and the monomial estimate prove (1).

## One low-rank term defeats even signed projection

A universal projection applied separately to each original term would need another idea. Choose one bottom site $v$ and $`4m`$ other sites, with $`m=\lfloor(N-1)/4\rfloor`$. Let $`A,B`$ be the sets of private ones of Alice and Bob on those other sites. The term

```math
a_v1[|A|\ge3m]\ b_v1[|B|\ge3m]
```

has rank one and a legal bottom label. Project each product word to any signed average of inputs realizing it, with weights in $K$ summing to one in that fiber. This includes any deterministic section. Fix $`w_v=1`$ and the unused products arbitrarily. On the remaining $`4m`$ variables the projected function is forced to be one at weights at least $`3m`$, and zero at weights below $`2m`$, because the latter intersection is too small.

Every coefficient of degree below $`2m`$ is zero by multilinear uniqueness on the smaller supports. Each set of size $`3m`$ must contain a nonzero monomial. Any monomial of degree at least $`2m`$ lies in at most a $`(3/4)^{2m}`$ fraction of those sets, by sampling without replacement. Thus at least $`(4/3)^{2m}`$ monomials are necessary, even if the weights depend on the word and the term. Fixing extra variables could only have decreased the count. It can even occur in a disjoint identity. Test its two private factors first and use their common success as a terminal, running ordinary descent on each of the two failure rectangles. This counterexample rules out the per-term projection bound. It does not rule out reorganizing an entire identity before projecting.

[Lean](Threshold.lean) proves the forced small and large cases and the required monomial containment under the two evaluation conditions. [The deletion replay](deletions.py) checks the exact surviving top degree at each successful apex-to-bottom restriction through side five, as well as the tail constants. The contour estimate, rank argument and combinatorial count are by hand. This uses my previous path polynomial. Independent verification and priority remain open.
