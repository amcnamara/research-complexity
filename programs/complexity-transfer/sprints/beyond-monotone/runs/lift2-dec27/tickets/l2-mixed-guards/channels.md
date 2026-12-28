# Keeping one physical port per change after a shallow restriction

**GLOBAL · local lemma for the mixed guards.** A balanced restriction can simplify signed tests while leaving a choice of interchangeable single ports. The choice must be possible after seeing the transcript, even though a test can read the routing and every fixed coefficient. The role of a channel below is to let one distinguished port control one binary flag. The flag is a variable in an affine feasibility problem inside the host.

## Why fixing the first attainable rule can fail

Consider the direct allocation in [the earlier comparison](../l2-common-cut/adaptive.md#place-dispersed-sites-with-no-minor-premise) at `9a8c4ba9d6068d3a6d93e9da072637ac276f52c0`. In a data group a coefficient is permitted if any of that group's channels is enabled. On this specified placement take the first rule to be the conjunction of **all negated permission ports of one group**, returning zero, with default one. This is an increasing OR at the input of a single NOT, implementable with linear binary cost in the group size. The first rule is attainable. Forcing it consumes the whole group. Forcing its failure by fixing one permission on makes the coefficient available even at a logical zero. An all-on dummy group has a dual problem for a single positive conjunction if removals there are required. A circuit can likewise inspect future groups. This example concerns the attempted placement. It gives neither a lower bound for arbitrary placements nor a separator saving negations.

We will instead use just one copy of the matrix, with private reserve bits, and choices of data and dummy sites that survive **all** preliminary operations. No future dummy group is needed.

## The earlier switching test and the stages here

Use [sn-weight-redesign, signed.md, (23)](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-weight-redesign/signed.md#balanced-version-of-a-blockwise-switching-argument) and compare its [layer construction](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-weight-redesign/layers.md#random-triples-with-one-final-law). For any number of disjoint sets of odd size $b$, leave exactly one free variable in each and assign as many zeros as ones to the others, uniformly and independently between sets. For any Boolean test with $`\min(C_0,C_1)\le u`$ the restricted minimum decision depth $D$ satisfies

```math
\Pr[D\ge a]\le (32u/(b+1))^a\qquad (a\ge1).
\qquad (1)
```

Here $a$ is a tail threshold, distinct from the description depth. This statement includes signed conjunctions. For clarity the count in (23) uses $`A=(b+1)/2`$ and $`F=\binom bA`$. Orient the function as a DNF of width $u$ or complement it. Take a path querying all unresolved literals of the first nonfalsified term at each step. Stop at the first whole term reaching $a$ distinct queries, say $`a\le l\lt a+u`$. Each query touches a new set. With $m$ sets there are $`(AF)^m`$ restrictions. After satisfying the queried literals, complete each untouched set either way. Record literal positions, group endings and actual path answers, then the free positions of untouched sets among their majority positions. The first satisfied term is recovered since earlier terms were already falsified. Restore the recorded path answers and repeat. This decoder gives a bound for length $l$ of

```math
 (2F)^m(4u)^l A^{m-l}/\big(2^{m-l}(AF)^m\big)=(8u/A)^l .
```

Summing proves (1), trivially if $`8u/A\ge1/2`$. This credits the earlier recovery argument, which avoids a loss exponential in the number of balanced sets.

Consider polynomially many descriptions of fixed depth $`h\ge1`$ over unbounded AND and OR, literals of either sign and constants. Take $`W=\lceil(D_0+10)\log P\rceil`$ where $`P^{D_0}`$ bounds their total number of gates, including all contemplated specializations. Logs are binary. Put

```math
u_1=1,\quad u_i=W\ (2\le i\le h),\quad
b_i=256u_i-1,\qquad B=\prod_{i=1}^h b_i=255(256W-1)^{h-1}.
\qquad (2)
```

In each designated set of $B$ raw permissions apply (1) in successive stages. At stage $i$ form groups of $`b_i`$ live variables inside each set by a fixed ordering, then use fresh balanced choices independently for every group. Exactly one variable per original set remains in the end. Each specified raw position survives with probability $1/B$, by multiplying conditional survival probabilities. In total exactly $`(B-1)/2`$ ones are assigned per original set. There is no assumption of a uniform final law on all balanced fillings of that set.

At height one apply (1) with $u=1$. At each later height, on success so far, write child trees as DNFs of accepting paths or CNFs excluding rejecting paths, whichever lets the next gate merge the terms or clauses. This gives $`u\le W`$ even for signed tests. Condition only on the history before each stage. By (1) the probability of depth at least $W$ at a given gate at its stage is at most $`8^{-W}`$. Thus all final tests have decision trees of depth below $W$ except with probability $`o(1)`$. Deeper restrictions preserve smaller tree depths. Sample all stages even after a failure. A signed decision list is covered with $h=3$. OR over rules returning one, ANDing each rule's literals with one clause falsifying each earlier conjunction. Include the default as an empty conjunction. Repeated literals can be deleted. This has polynomial size for a polynomial list and makes no claim of a free physical implementation.

## Turning surviving positions into optional coefficients

For each channel take $`r=\lceil 8\log P\rceil`$ disjoint sets of $B$ raw permissions. One position of the first set is the distinguished site, fixed before the random choices. Think of the other $`r-1`$ sets as reserves. All sets use (2). Write

```math
m=rB,\qquad F_0=r(B-1)/2,\qquad L=F_0+r .
```

Before routing, choose $m$ independent uniform columns $`a_i`$ of $`\mathbb F_2^L`$, independently for each channel. Fix a nonzero target $e$ there. For a flag $z$ require

```math
 \sum_{i=1}^m a_i y_i=z e,\qquad y_i\le X_i.
\qquad (3)
```

Each $`X_i`$ is a separate physical unary permission. A zero flag is always possible. A one flag is possible exactly when the enabled columns span $e$. The whole gadget, including copying, costs $`O(m^2)`$ binary equation occurrences. This is polylogarithmic host space per distinguished site. When the flag is unused we can simply leave it unconstrained, creating a dummy channel.

After the stages let $U$ be the indices fixed to one, and $R$ the $`r-1`$ surviving reserve indices. There are $`F_0`$ indices in $U$. The base is safe if $e$ is outside their span. A site is **usable** if it survives, the columns in $`U\cup R`$ together with $e$ form a basis, and the distinguished column lies outside the span of $`U\cup R`$.

1. For any sampled restriction indices the chance of an unsafe base is at most $`2^{-r}`$. Each nonempty sum of columns of $U$ is uniform, so a union bound costs less than $`2^{F_0-L}`$. Thus for any collection of at most $P$ channels, **all** bases are safe with probability $`1-o(1)`$.
2. Conditional on survival of the distinguished position and on the indices, the $`L-1`$ columns for $`U\cup R`$ are independent and uniform. Together with $e$ they form a basis with probability $`\prod_{i=1}^{L-1}(1-2^{-i})\ge1/4`$. The first factor is $1/2$ and the remaining product is at least one minus the sum of the remaining deficits. The distinguished column independently avoids that hyperplane with probability $1/2$. Usability is therefore at least $`1/(8B)`$, independently across channels, **before** conditioning on any success event.
3. For each usable channel turn on all its reserve survivors. Set its distinguished survivor to zero for data and one for dummy use. In a usable data channel the admissible flag values are now exactly zero alone when the distinguished bit is zero, and either bit when it is one. In any other channel set all survivors to zero. Safety keeps every such data flag disabled. All dummy flags are unconstrained by the outside system. Changing a usable data bit or removing a usable dummy bit now changes precisely **one** physical port each.

This proves an independent supply assertion for any polynomial family of preassigned classes of channels, each of size $`P^{\Omega(1)}`$. With probability $`1-o(1)`$ every class has at least its cardinality divided by $`16B`$ usable sites by a binomial tail and a union bound. Classes may overlap. They must be fixed independently of columns and restrictions. They will be determined by physical positions and the given port subsets.

## Compatible quantifiers

Choose the locations and classes first. Sample columns, realize all the fixed affine wiring and specialize any unrelated inputs. The wiring may depend on the columns. The balanced choices still have exactly their stated law at the designated raw variables. Conditional on any such layout, (1)–(2) apply to polynomially many tests including tests that read the whole layout. For safety and usability, instead expose the indices independently of the columns. We can do this because the ordering of raw variables and the stage partition rule are fixed by abstract channel indices. This is the same joint experiment. Use a union bound on the unconditional failure probabilities. In particular, we never assert that usability remains independent given switching success, or that switching remains likely given an adversarial choice of the survivors.

This is different from [the shallow-prefix restriction (7)–(10)](https://github.com/amcnamara/research-complexity/blob/24b928064313c9f8e30e5e94afe55a916f64afd0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shallow-front/proof.md#reducing-the-first-tests-while-preserving-flexible-groups). There the tilted law allowed random numbers of stars and nonzero imbalance, and a majority permission could use repeated input wires. Here (1) applies separately to singleton-survivor groups, with many such groups **inside** a channel. The random binary columns make the single port pivotal. Repeated wires on physical sites with unrelated subset memberships would spoil the count matching. Routing and both closures still require the separate argument in the main proof.
