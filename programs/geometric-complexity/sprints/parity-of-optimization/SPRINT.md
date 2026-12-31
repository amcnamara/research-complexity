# Parity of Optimization

[Geometry and Topology of Computation](../../README.md) · [Decision model](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Proposed transfer](TRANSFER.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/parity-of-optimization/sprint.json)

**Proposed run `parity-dec31`.** Six hours from explicit launch. Seven authors, one independent reviewer and one supervisor. Use a separate roster and clock. No result or staffing decision in another run is a prerequisite.

## Can one bit of the optimum defeat every polynomial circuit?

Let $`p(x)=((x_i)_i,(x_ix_j)_{i\lt j})`$ for $`x\in\{0,1\}^n`$, $`D=n(n+1)/2`$, $`C_n=\mathrm{conv}\{p(x)\}`$ and $`h_n(w)=\max_x w^\top p(x)`$. Choose one acyclic circuit $F$ before seeing the prices. Its inputs are the $D$ price coordinates and zero. Each gate is ordinary addition or binary maximum. Allow arbitrary depth, fan-out, repeated inputs, shared computations and complete redesign. Count each physical gate once. There are no other gates, constants, weights or advice inputs. Evaluate over the integers at full precision. Only the last bit of the answer matters.

```math
 S(n)=\min_F\big\{\#\text{gates of }F:
 \ F(w)\equiv h_n(w)\pmod 2\ \text{for every }w\in\mathbb Z^D\big\}.
```

**Attack $`S(n)\ge 2^{\Omega(n^\delta)}`$ for some absolute $`\delta\gt0`$.** A decisive lower bound excludes every polynomial size bound on arbitrarily large lengths. The opposite decisive result is a polynomial-time generator on $`1^n`$ of polynomial-size valid circuits. Verify either direction under unlimited sharing and both signs of price. A polynomial nonuniform family refutes the size conjecture and has a separate uniformity question.

The [transfer note](TRANSFER.md) gives the proposed path to P versus NP. Under [V3, Corollary 1.5](https://arxiv.org/pdf/2612.21167v1#page=5), P = NP would supply the circuits. A uniform construction would decide CLIQUE directly. Neither implication transfers a lower bound to all real affine circuits or arbitrary pairs of real lifts. State the compiler assumption in any conclusion using it.

**Hold the line.** A new polynomial exponent, a depth bound, a cap on the extra summand or a result for formulas alone leaves the primary question open. Report an obstruction to a specific proof as a reason to stop that proof. Give no success credit for improving constants, increasing the number of probes, or rederiving the setup.

## What could break the lower bound?

The proposed reformulation asks how cheaply a circuit can build $`C_n+2Q`$ using Minkowski sums and convex hulls of unions, with **any lattice polytope** $Q$. No description of $Q$ is supplied or charged. The circuit producing the sum is charged in full. Its winning vertices reduce modulo two to the prescribed words on the prescribed cones. Four distinct words cannot form a parallelogram modulo two in these coordinates.

1. **Invisible terms.** Add $`\sum_i\max(0,w_i,2w_i)`$ to any valid answer. This costs linear work and changes every value by an even integer. The formal expansion now contains all residue vectors even over one original term. [Jukna's Sidon argument](https://doi.org/10.1137/16M1064738) and the [inside-set condition](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) need a check against these hidden terms. A proof pruning them must pay for the new graph.
2. **One comparison, many directions.** The last gate of $`\max(w_1,\sum_{i=2}^D\max(0,w_i))`$ can compare slopes with $`2^{D-1}`$ different residues. It is enough to choose the signs of the last inputs and set the first to their positive sum. The test must use where a comparison is active and where its output goes. Repeatedly counting that gate fails.
3. **Easy optimization with expensive positive support.** The [matching compiler](https://arxiv.org/pdf/2612.21167v1#page=4) and the pair conversion predict polynomial parity cost on perfect matching. There are [exponential bounds for exact positive computation](https://arxiv.org/abs/2607.11540). Identify the step using correlation that rules out this escape. A proof giving the same impossibility for matching needs repair.

One concrete attack is to assign each unordered pair of words to an eligible maximum as in [section 3](TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change). At size $s$, try to force one such assignment to use at least $`2^{n^\delta}`$ distinct gates. An alternative is a bound $`L\le 2^{(\log_2(s+2))^{O(1)}}`$ on the number of words $L$ served with all their mutual transitions. Here $`L=2^n`$. Any estimate must tolerate a different representative of the same word on every incident edge. Try to disprove the inference first when only the labels and edge incidences are required. Restore exact price cones if this relaxation is cheap.

## Opening assignments

Register `po-transfer` first and link `po-check` with `--verifies po-transfer`. Give each seat exactly its own decision. The opening reviewer receives only the neutral statement below.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · EDGE | Can one physical comparison serve many prescribed changes of winner? | `po-edge` · Fix a gate and its descendants. Bound the pairs for which it can be the earliest active odd change on the correct wall, allowing the optimizing child faces to vary. Defeat the single-comparison example above or construct an equally cheap realization on the required walls. |
| 2 · SUM | Which sums of competing terms must remain visible at one common price? | `po-sum` · On a shared sum gate test whether four recombinations survive through the same consumers. Seek a decomposition with few pieces and a bound on visible words per piece using the distinct-pair property. Allow interior terms and repeated residues. |
| 3 · LATTICE | Can simultaneous volume tests force a size bound at unrestricted depth? | `po-lattice` · Project exposed faces to $`2^j`$ integral coordinates and test normalized volume modulo two. Check the mixed terms for the even summand. Bound the number of independent required tests per physical computation or exhibit a cheap circuit with the same responses. Compare [the integral depth result](https://arxiv.org/abs/2302.12553). |
| 4 · GLUE | Do the odd changes on adjacent walls admit a globally consistent choice of representatives? | `po-glue` · Around exposed triangles track the actual changes in integral slopes, including even changes inside each word's cone. Seek a global cost for splitting one word into many representatives. Try arbitrary added zonotopes before using uniqueness. |
| 5 · CONSTRUCT | Can an even summand make the entire objective cheap to compute? | `po-construct` · Build one uniform graph for all integer prices, allowing exponential intermediate slopes by repeated doubling. First try a shared rule for combining two banks while keeping the parity of every mixed product correct. Give all signed-price identities and bit costs. |
| 6 · ESCAPE | How much of the proposed obstruction can a cheap circuit reproduce? | `po-escape` · Build a scalable counterexample to the strongest current implication from labeled edges to size. Separate free placement of walls from their required prices. Challenge any claimed universal invariant with matching and the invisible terms above. |
| 7 · TRANSFER | Is the one-bit formulation sufficient in both complexity directions? | `po-transfer` · Independently derive the algorithmic reductions including uniformity. Test whether a polynomial-size parity circuit can yield an exact signed value circuit with a polynomial overhead under the appropriate uniformity premise. Audit external theorem scope and prior attribution. |
| 8 · CHECK | Which of the three stated implications hold under full sharing? | `po-check` · Return separate verdicts on the two algorithmic directions, the lattice characterization and the gate assertion. The first complete attack on the size question gets the next eligible review. |

## Statement for CHECK

Before [freeze](../../../../harness/README.md#independent-review), supply only the dashboard question and the following statement. Withhold the brief, sources, tests and other work.

> For $`n\ge1`$ let $`C_n`$ be the hull of all single bits and unordered distinct pair products $`p(x)`$ of binary words of length $n$, in dimension $`D=n(n+1)/2`$. Let $`h_n`$ be its maximum support. Use a finite acyclic graph on the $D$ inputs and zero with free fan-out and only binary maximum and addition. Charge each gate once. Call the graph valid when the output equals $`h_n`$ modulo two for all signed integer inputs.
>
> Assuming polynomial-time integer objective evaluation for such integral families implies polynomial-time constructible binary maximum, addition and subtraction circuits for exact support, does P = NP imply a polynomial-time generator of polynomial-size valid graphs? Does the converse hold without that assumption? Use unary length and binary data.
>
> Assign a polytope to every wire by taking coordinate points and zero at leaves, Minkowski sums at additions and convex hulls of unions at maxima. Is validity equivalent to the output polytope having the form $`C_n+2Q`$ for some lattice polytope $Q$ of arbitrary complexity?
>
> For each distinct pair $x,y$, consider a generic relative interior price exposing exactly their segment in $`C_n`$. Follow all maximizing inputs and both inputs at sums from the output. In a valid graph must some reached tied maximum have an odd-length exposed segment parallel to $`p(y)-p(x)`$ and two exposed inputs of even length, allowing points of length zero? Measure lengths in primitive lattice units. Do the differences modulo two of the endpoints distinguish the unordered pairs?

After the exposure declaration and freeze, send the full pre-launch revision on `origin/main` and [TRANSFER.md](TRANSFER.md) as the sole registered `--source`. Pin it before evaluation. The opening scope covers only these claims. Later work requires its own linked review, fresh test and immutable source pin.

## Six hours from launch

| Time | Decision |
|---|---|
| First hour | Verify the class link and attack the three controls. Record the proposed route to excluding **every** polynomial or constructing a uniform family. |
| Hour 2 | Drop any inference already defeated under legal sharing. Require a precise missing inequality and a test that could falsify it. Preserve promising arguments through their review. |
| Hour 3 | Keep at most two approaches with a path to the decision. If both fail, verify the strongest failure and record the reopening condition. |
| Hours 3–5 | Attack the complete hypotheses of the survivors. Seek a published parent by hour 4½. Admit and pin the strongest available independent test before cutoff. |
| Hour 5 | End admissions, new claims and reassignments. Existing owners finish and hand back. |
| Hour 6 | Report the decision or **Open**, the first unpaid step, the best escape, verification scope, attribution and conditional consequences. No automatic continuation. |

Follow the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Use exact small cases to attack live claims and Lean for decisive steps. Report each verified main handback once, grouping nearby returns. Keep private rosters local. This brief starts no run.
