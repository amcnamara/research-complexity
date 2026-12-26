# Ordered ranks after fixing bits or disclosing a pattern

The [proof-dependent count](menu.md) applies beyond one global weight. The rank may see a fixed small fraction of the bits individually and the remaining bits through separate counts. The resulting necessary condition still concerns implementations using the stated proofs. An arbitrary positive cut need not expose them.

## A common pattern for many low layers

Use $`L=\log n`$, $`\lambda=\log m`$, $`\tau=\log\lambda`$ and the fixed seed parameters in [the request estimate](requests.md). There are constants $`\kappa,\eta\gt0`$ for which the following extension holds.

* Fix any set $Z$ of at most $`\kappa m/\lambda`$ coordinates to zero. Among the others let $I$ be any fixed set of at most $`\eta m`$ individually observed coordinates.
* Partition the rest into $h$ nonempty blocks of lengths $`M_i`$ with $`M=\min_i M_i=\omega(m/\lambda)`$. In particular $`h=o(\lambda)`$. Write $`w_i(x)`$ for the number of ones in block $i$. Use $f$ for the fixed seed here to avoid a collision with the block count.
* Keep the [charged explanation rule](menu.md#the-representation-tested) with one common list of states, masks and signed sources. Include $Z$ in every cumulative set from the start. The internal sources meet the signed condition on that face. Terminals can certify $f(z)=1$ directly. If using a single upper-weight test instead, require a feasible extension of at most $d$ additional ones with the residual pattern on $I$ held fixed, and truth of every such extension at the specified weight. This follows from a positive signal on that residual face accepting $z$ and rejecting its upper no inputs. No observed bit needs to be restored within a path.

Let $`H=\log P_*\ge L`$ as in the menu proof. Fix $`1\le d\le c`$ with $`H2^{H/d}\le\epsilon c`$ for sufficiently small fixed $`\epsilon`$. There is **one** pattern $`o\subseteq I`$ such that for **every** vector

```math
2aM_i\le p_i\le 3aM_i\qquad (1\le i\le h)
\qquad (1)
```

of integer counts there is a true $X$ on the face with $`X\cap I=o`$, $`w_i(X)=p_i`$ and **no** explanation of depth $d$ in the list. Implementation and proof choices can depend on the entire input. In particular, merely selecting among many paid rank levels after seeing $X$ cannot give all these words long explanations.

## Proof of the extension

We give the changes to the [single-weight proof](menu.md#proof), including the order of the random choices.

**Product fillers.** Use an independent random permutation in each block. Take at most $`\lfloor4aM_i\rfloor`$ indices in that block, with an initial prefix and subsequent edits as before. Independently on $I$ sample a product filler of density $2a$, denoted by $`R_I`$. Keep the pattern $`o=(Y\cap I)\cup R_I`$ at every new invocation. Start with $U=Z$ and $`E=\varnothing`$. In a subsequent update adjoin only $`W\setminus I`$ to $U$, so it always avoids $I$. Choose the extra positions $`C_W`$ outside $`W\cup E\cup I`$, in fixed order. The full reservoir consists of $`R_I`$ and the maximal block prefixes. The chance it contains any specified $j$ coordinates is at most $`(4a)^j`$ by independence across blocks and sampling without replacement within each. The same filler bounds apply.

**Which positions to challenge.** Continue while more than $m/64$ positions are outside $`U\cup I`$. Measure the fresh size of a mask outside $`U\cup I`$. With $`b=\lceil P_*^{1/d}\rceil`$ call a mask small if its fresh size is at most $`\delta m/(2b)`$. The frequent positions outside $`U\cup I`$ occupy at most $`\delta m/2`$. Use $`s=\lceil2b/\delta\rceil`$ invocations. In [equation (5) of the path proof](menu.md#a-common-random-choice-for-all-invocations), keep the same $B,D$ and use the union of the block fillers and $`R_I`$ as $R$. Disclose also the observed positions by taking $A$ to be the intersection of $D$ with the union of $I$ and the frequent positions. With $`\eta\le\min(\delta/2,1/128)`$ we have $`|A|\le\delta m`$ and $`|D|\ge m/128`$ eventually. Positions in $`I\cap W`$ are grounded at this call. The required rare request therefore exists **outside** $I$. At stopping the complement of $U$ has size at most $`m/64+|I|\le m/32`$, so the previous small-complement bound still applies to $Y$.

**Why unequal densities work.** For a fixed tuple of index sets, use independent bits of density $`\rho_i=|J_i|/M_i`$ within each block, then condition each count to equal $`|J_i|`$. We only use $`a\le\rho_i\le4a`$. The cost of conditioning is at most $`(m+1)^h`$. In the [likelihood calculation](requests.md#why-disclosing-the-pool-does-not-identify-the-image) the density now depends on the coordinate. Each forced position contributes its own inverse density. In (6) each repeated exposure contributes the same inverse density at that position, at most $`1/a`$. Thus (7) and (8) there remain upper bounds. The uniform test (9) still has independent random bits after fixing the image, with unforced inclusion probabilities at most $`(1+4a)/2`$. Treating each tuple of fixed indices this way never conditions on which choice will later be successful.

The log of the number of choices, including the conditioning cost, is bounded by

```math
(s+O(1))H+O((s+1)h\log m)=O_\delta(\epsilon c)
```

since $`h\log m=o(L)`$. Thus the simultaneous estimates except for validity and avoidance of $Z$ have total failure probability at most $`2^{-\nu c}`$ for some fixed $`\nu\gt0`$ and sufficiently small $`\epsilon`$. This includes the reservoir bound with the $k/8$ threshold and all possible selections of added positions.

**The zero pins.** For clarity choose $`\kappa`$ last. By [the avoidance estimate (2)–(3) for the same seed](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md#avoiding-the-fixed-zeros),

```math
\Pr[Y\cap Z=\varnothing,\ |Y|\gt k/2]
\ge (1-o(1))(1-|Z|/m)^k
\ge 2^{-O(\kappa c)-o(1)} .
```

Indeed, truncate inclusion-exclusion for hits at an even order $`r=\Theta(c)`$ below $c-2$. Agreement through order $r$ with independent trials gives absolute error at most $`\binom kr(|Z|/m)^r`$, negligible relative to the avoidance probability for small $`\kappa`$. The calculation after prescribing two repeated values outside $Z$ has the same relative accuracy by using the two reserved degrees of independence. Conditional expected collisions are therefore $O(1)$, giving validity with probability $`1-o(1)`$. Take $`\kappa`$ small enough that the displayed probability exceeds $`2^{-\nu c}`$. We may fix a valid sample avoiding $Z$ with all simultaneous bounds. In particular the disclosure and menu estimates have **not** assumed independence conditional on avoidance.

**Restoring each count.** For any vector (1) start with the image and the observed pattern. Fill each block by a prefix to the desired count, possible since $`k=o(M)`$. After following the request path, update $U$ and add $`C_W`$ to $E$. Restoring the pattern $o$ may put back deleted positions of $I$. It adds none beyond the old pattern. The new temporary word contains the terminal word and, when needed, a true extension by at most $d$ positions outside $I$. This is the same spare-position argument as in [equation (6)](menu.md#keeping-weight-and-acceptance-while-changing-proofs), with feasibility on the residual face if there are fewer than $4c$ available positions.

Fix one current witness before repairing any count. Whenever block $i$ is too light, extend its filler list. If it has excess $`1\le t_i\le4c`$, its current list contains $`3k+1`$ disjoint blocks of length $`t_i`$, since

```math
(3k+1)4c=O(m/\lambda)=o(M).
```

Drop one avoiding the witness, the image and all extra fillers. This removes exactly the excess in that block, preserving the **same** witness through all coordinate groups. New list sizes are at least $`p_i-k-|E|\ge aM_i`$ eventually. No step changes the pattern on $I$. If all true words of the chosen vector had explanations, repetition would give the same small-complement contradiction as before. The simultaneous choice covered every editable index tuple, so the same observation works for every vector. This proves the extension.

## Consequence for one rank

On the face let $r$ have values in $`[0,u]`$, with all even and odd score cuts positive at the common price. Suppose that for each fixed observed pattern the rank obeys

```math
\left(\forall i,\ w_i(x)+g\le w_i(y)\right)
\quad\Longrightarrow\quad r(x)\le r(y)
\qquad (2)
```

for a nonnegative integer $g$. For $g=0$ this includes any nondecreasing rank computed from the observation and the vector of counts. Monotonicity of the rank follows from its positive even tests. A count-based rank then has (2) by taking nested representatives. For $`g\gt0`$ allow arbitrary asymmetry within the tolerance.

Here is the method hypothesis. When the rank is constant throughout a count box from $`(p_i)_i`$ to $`(p_i+d)_i`$ satisfying (1) at a fixed pattern, every low yes at that vector has an explanation of depth $d$ in the paid list. The odd cut there agrees with the seed, but agreement alone does not imply this hypothesis. We test it at

```math
d=\lceil(2C+1)L/\tau\rceil,\qquad n\le P_*\le n^C
```

for a fixed $`C\ge1`$. This fits the depth cap. Then $`H2^{H/d}=O(L\lambda^{C/(2C+1)})=o(c)`$. The common pattern above therefore precludes any such constant box.

Follow a nested chain with all counts initially $`\lceil2aM_i\rceil`$ and then increment every count by one per step for a total of $`\lfloor aM\rfloor`$ chain points. If two points $2g+d$ steps apart have the same rank, (2) gives a constant box between them after trimming $g$ steps at both ends. Thus the rank increases strictly every $2g+d$ steps along the chain. Consequently

```math
u+1\ \ge\ \frac{\lfloor aM\rfloor}{2g+d} .
\qquad (3)
```

For one block this excludes width $`O(m/L)`$ for $`g=o(L)`$ and gives $`\Omega(m\tau/L)`$ for $`g=O(L/\tau)`$.

**Uneven blocks.** Suppose a rank uses an observed set of at most $`\eta m/2`$ bits and $h$ arbitrary block counts on the rest, with $g=0$. If $`h\le\tau`$, absorb all blocks of size below $`\eta m/(2h)`$ into the observed positions. They use at most $`\eta m/2`$ new observed bits. Some block remains and $`M\ge\eta m/(2h)=\omega(m/\lambda)`$. Provided the same explanation rule holds on the boxes with those small blocks fixed, (3) gives $`u+1=\Omega(m\tau/(hL))`$. Thus width $`O(m/L)`$ in this model requires at least $`\Omega(\tau)`$ counts. The conclusion also holds trivially when $`h\gt\tau`$. This is a necessary condition, with no assertion of sufficiency at that many counts.

## Verification

Run from the repository root

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests
python3 -B "$p/boxes.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Boxes.lean")
```

[Boxes.lean](Boxes.lean) verifies constancy between equal endpoints after the two trims and the diagonal length inequality. Both Lean 4.19.0 reports use `propext` and `Quot.sound`. [The replay](boxes.py) uses [the small image generator](moments.py) to check 560 unequal-density likelihood moments and tests 25,650 tight diagonal extensions. It also checks 597 pattern restorations across three groups, including 473 cases where the weight repairs have opposite directions in different groups. The probability and circuit claims remain hand proofs.
