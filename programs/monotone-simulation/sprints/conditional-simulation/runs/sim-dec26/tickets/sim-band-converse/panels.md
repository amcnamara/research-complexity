# Fixed panels and a host chosen after the size bound

The [ordinary nested proof](graphs.md) extends to the [layout with matching panels](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#building-two-alternatives-under-one-clique) if the host is fixed first and has shore $`a=O(L)`$. Here $`L=\log_2 n`$, $`h\le L^2`$ and all actual selector flags on the placements are zero. Keep the same branch conditions, allowed exterior lists and common code as in that proof. One can include this layout together with the two simpler ones when they share the designated data edges. The cost remains polynomial with degree depending on the constant in $`a=O(L)`$. No matching lower bound enters this construction.

At any fixed **final** polynomial price, a sufficiently large multiple of $L$ in reserve allows a different conclusion for a host chosen for that price, under the three-slot matching premise. The distinction is relevant even with zero flags in both placements.

## Reduction to the panel side

Use data clique target $`b=\lceil u/2\rceil`$ and global target $`B=\lceil v/2\rceil`$. Eventually $`b\gt a+1`$. As in [the fixed layout](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#staying-inside-the-original-interval), take a common clique of size $`B-b`$ joined to two sides, with all cross-side edges absent. One side is the data. On the other, a private clique of size $`b-a-1`$ joins every panel vertex and selector. The selectors are independent and all selector to panel edges start low. Different panels have no edges between them. Each panel has at most $`3a`$ vertices and clique number at most $a$ because two adjacent vertices must have distinct left endpoints. Outsiders are independent with the same list rule as before.

Include all fixed ones and zeros of this layout in [the masks (7) and (8)](graphs.md#turning-the-graphs-into-masks). On the deletion domain the panel side cannot complete a clique even before deletions. All of (6) applies unchanged. The test $`B_i`$ in (8) is still necessary. On the extension domain $`V_i`$ every fixed one is present, with fewer than $h$ violations of the zero positions, including any extra edges among outsiders, across sides or between groups on the panel side.

A clique with $k$ outsiders has $`\binom k2\lt h`$, hence $`k\le h`$. If it uses both sides it needs at least $`b-k`$ vertices from them combined, so at least $`b-k-1\gt h`$ new cross edges, impossible. If it avoids the panel side, use the [reserved pairs](graphs.md#keeping-outsiders-out-of-the-data-clique) and the data test in (8). It remains to OR in an exact positive test on the panel side together with the common clique and the outsiders.

## A positive test with groups of logarithmic size

The common and private cliques together form a known clique $`U_*`$ of $`B-a-1`$ vertices. The other vertices are outsiders and groups consisting of one panel each or one selector each. Mark as **special** the outsider pairs and all pairs across different groups. All special edges start low. Fewer than $h$ are present on $`V_i`$. Other incidences, including those to $`U_*`$, may be tested directly.

Consider a potential clique. Guess a largest used group and the exact subset used there, including a separate empty option for no groups. There are $`n^{O(1)}2^{3a}`$ choices. Suppose it uses $j$ group vertices in total and $r$ outside this largest group. For group counts $`j_i`$,

```math
h\gt \frac12\sum_i j_i(j-j_i)\ge jr/2 .
```

Thus $`r\le\sqrt{2h}`$. Each of these $r$ remaining group vertices belongs to a group of size at most $`j/2`$ within the clique and hence meets at least $`r/2`$ present special edges. There are $`k\le1+\sqrt{2h}`$ outsiders. For $`k=1`$ take a literal choice of this vertex. For $`k\ge2`$ every one of them meets at least $`k/2`$ present special edges. Guess both counts in these ranges. All guesses are paid for by parallel positive circuits.

### Compressing the marked choices

For each nonempty class of remaining slots, of size $`t=r`$ or $`t=k\ge2`$ as applicable, require its vertices to have special degree at least $`\lceil t/2\rceil`$. This is a positive threshold. There are at most $`A=\lceil4h/t\rceil`$ eligible vertices, since the total special degree is below $`2h`$. For group slots exclude the explicitly chosen group.

Fix a family of colorings such that each eligible set of size at most $A$ has an injective coloring somewhere in the family. One can take

```math
q=\lceil 2A+A^2/L\rceil\quad\text{colors},\qquad
2^{O(L)}\quad\text{colorings}.
```

Indeed independent uniform colors separate a fixed set with probability at least $`\prod_{i=0}^{A-1}(1-i/q)\ge\exp(-A^2/q)\ge\exp(-L)`$. Use $`\ln(1-x)\ge-2x`$ up to one half. A union bound over at most $`2^n`$ sets gives the asserted family by taking $`\lceil(n+1)\exp(L)\rceil`$ independent colorings. Families are fixed nonuniformly, with no randomness on the actual inputs. Use all pairs of family members for the two classes. A missing class has one trivial choice.

For a fixed coloring try every **multiset** of $t$ colors in that class. Slots of the same class are interchangeable. Repetitions must be allowed for a noninjective coloring. The number is at most

```math
\binom{q+t-1}t \le (e(1+q/t))^t=2^{O(L)} . \qquad (9)
```

In fact $`q/t=O(1+(L/t)^2+(L/t)^3)`$ since $`h\le L^2`$, and $`t=O(L)`$. Use boundedness of $`x\log(1/x)`$ on $`0\lt x\le1`$. Counting ordered tuples at a large fixed palette would lose this estimate.

### Why all colorings may be required

The guesses now give one slot per chosen vertex outside $`U_*`$. A literal slot is a singleton. For a colored slot use the set of eligible vertices of that color. Test the following by AND of positive conditions.

1. Every slot is nonempty.
2. For every two distinct slots there is an edge between some two members, one from each. There are no loops.
3. Count the vertices of $`U_*`$ having a neighbor in every slot, with these neighbors permitted to be chosen separately. Require at least $B$ minus the number of slots.

Use the OR over multisets for each coloring pair, then AND over coloring pairs, and OR over the initial guesses. A real clique passes for all colorings by its own color multisets, even with collisions. Conversely one pair of colorings is injective on both full eligible sets simultaneously. For that pair the slots in any passing term are singletons. The no-loop convention makes their vertices distinct and condition 3 supplies the rest of a clique inside $`U_*`$. This proves exactness. Each existence test is an OR over vertices or pairs with the appropriate positive membership tests. All counts and incidences cost polynomially many gates per term. The additional cost per template is $`2^{O(L+a)}n^{O(1)}`$. Thus (2) still gives the same prescribed keys. The argument also works with arbitrary exterior fillings and lists.

The use of hash families to separate small obstructions has precedent in [Andreev and Jukna, preliminary Theorem 2.2](https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol06111/DagSemProc.06111.22/DagSemProc.06111.22.pdf#page=3) and [the local control](https://github.com/amcnamara/research-complexity/blob/d7759f4f6136efab2cde06cad027bd78fe6e4df6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions/control.md#two-lists-of-necessary-tests). Here the isolated sets are the entire eligible populations defined by **present special edges**. Estimate (9) uses the degree cutoff and multisets to allow a quadratic logarithmic bound on those edges.

## The reverse order of choices

Use the [three-slot input and its free-constant convention](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#the-logarithmic-scale-and-what-survives), from [Artsemyeu's pinned declaration](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L120-L156). Assume there is a fixed $`c_0`$ such that for all sufficiently large shores $a$ some degree-three bipartite host requires more than $`2^{\lfloor3a/c_0\rfloor}`$ positive gates for perfect matching on three edge slots per left vertex. Discard edges in no perfect matching and unused slots. A circuit on the remaining $`l\le3a`$ bits still works on the original slots by ignoring the rest.

Fix the final signed size at most $`n^D`$ **first**, and take $`a=\lceil c_0(D+1)L/3\rceil`$. Then the indicated host requires positive size greater than $`n^D`$ eventually. Choose the panel layout for this host with at least one complete set of $l$ flags. Suppose a mixed block is placed with those flags zero and at least $l$ layers in reserve above its last weight. Retaining all runs implies a no at maximum rank, by [the last-fall argument](cones.md#necessity-on-comparable-words) for $`M\gt1`$, and by mixedness for $`M=1`$. At this very no fix the data graph and all other pins and allow the $l$ flags of one selector and one panel to vary. All extensions are comparable to that same no and stay on the promise. By [the panel identity (8)](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#building-two-alternatives-under-one-clique) the answer is exactly matching. The last odd cut would therefore be a positive circuit for the whole matching cube of size at most $`n^D`$. This contradicts the premise.

In particular when $`h\gt3a`$, $`d\ge h`$ and the full outer and mixed placements fit, take $`x=d-l`$ aligned at the bottom. The parent's exterior padding admits this block, and the reserve buys one complete set of flags. So one cannot cover **all** such hosts at a single final price. With a fixed host coefficient the earlier construction may spend exponential size in $a$, polynomial in $n$ with a different exponent. It gives no reason to meet the smaller price tested against that host.

## Verification

[Buckets.lean](Buckets.lean) proves the two implications for projected slots, arbitrary pair relations and a monotone condition on the common neighbors, assuming one separating coloring. In Lean 4.19.0 at trust zero it reports only `Classical.choice`. Use a tautology for self-pairs there. [panels.py](panels.py) compares the slot tests to all clique subsets on 1,160 small graphs, of which 457 were positive. A single collapsed coloring gave 537 false positives. A bank including an injective coloring made no errors. The counts, asymptotics, layouts and matching application are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse
python3 -B "$dir/panels.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Buckets.lean")
node graph/github_math.cjs "$dir/panels.md"
```
