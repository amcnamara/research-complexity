# Returning to shared ANDs under semantic overlap

**WIDTH · sharing · candidate.** The [previous construction](https://github.com/amcnamara/research-complexity/blob/5423899c7be805f098ca73e7767b32ba18334823/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-overlaps/proof.md#full-promise-and-transfer) replaces each arc of an acyclic nondeterministic branching program (NBP) by one AND of a literal and a shared continuation, with OR over choices. This costs linear size and gives overlap at most one. Here is a quantitative converse. At overlap one it gives **quasipolynomial size in general, polynomial size with polynomially many distinct live stacks**. A long sequence of overlapping ANDs can have only the empty stack.

## Statement

Use a single-output acyclic negation normal form (NNF) on $n$ Boolean inputs. Leaves are constants and literals. Internal gates are binary AND and nonempty OR of any fan-in. Wires may be reused freely. Write $s$ for nodes plus wires and orient dependencies from parent to children. For every physical gate $g$ write $`f_g`$ for its total function and $`E_g`$ for its **essential** positions on the entire cube. Changing positions outside $`E_g`$ one at a time proves that agreement on $`E_g`$ suffices. For each AND with children $`u,v`$ assume only

```math
 |E_u\cap E_v|\le h .
```

The target has a start and an accepting sink in an acyclic graph. An arc tests a literal or a constant. A path succeeds when all its tests hold. Acceptance means that some path succeeds. Count vertices plus arcs. All positions are available immediately and rereads are allowed. Both models are nonuniform, exact and use no random bits. A final polarity bit, if allowed, passes through unchanged.

Put $`r=|E_{\rm root}|`$. Choose an integer $`b\ge\max(1,h)`$. Let $a$ count physical ANDs with both children essential on more than $b$ positions each, and $D$ be the maximum count of such ANDs on a dependency path. Set

```math
 k=\begin{cases}
 0 & r\le b,\\[0pt]
 \min\{D,\lfloor\log_2((r-h)/(b+1-h))\rfloor\} & r\gt b.
 \end{cases}
```

For the traversal below let $C$ be the number of distinct stacks reachable from the initial state, including the empty stack. Counting reachability with all literal tests enabled suffices. There is an NBP for the identical total function of size

```math
 O(2^b s C),\qquad C\le\sum_{i=0}^{k}\binom{a}{i}.
 \qquad (1)
```

In particular for $`h=b=1`$ this costs at most $`s^{O(1+\log(r+1))}`$ for $`s\ge2`$. For $`b=O(\log(s+1))`$ it costs polynomial size whenever the number of pending frames stays bounded by a constant, or even when just $`C=s^{O(1)}`$. Counting all ANDs on a path can give a much weaker bound. In the arc construction every AND has a literal or constant child. Then $`a=0`$, so the original linear size is recovered with $`b=1`$ regardless of depth.

## Traversal

Fix the input $x$ for the correctness argument. A job $`(g,B)`$ requests $`f_g(x|_B)`$, where $`x|_B`$ keeps the bits in $B$ and sets every other bit to zero. Start at the root with its essential positions as the mask $B$. The initial job therefore asks for the original answer. Pending jobs are conjunctions yet to be checked.

1. When $`|B\cap E_g|\le b`$, test the job directly by a binary decision tree on these positions with all other positions fixed to zero. Failure rejects. Success resumes the most recent pending job, or accepts if none remains. This covers all leaves.
2. At a remaining OR choose a child nondeterministically and continue with the **unchanged** mask.
3. At a remaining AND order the two children $`u,v`$ by increasing $`|B\cap E|`$, breaking ties by a fixed port order. Put $`B'=B\cap E_u`$. If $`|B'|\le b`$, test $u$ directly. On success go to $v$ with mask $B$, with no new frame. Otherwise save the address of $g$ and enter $u$ with mask $`B'`$. Success there resumes $v$ with mask $B$.

A job may have children using variables absent from its own support. For example $`(x\land y)\lor(\neg x\land y)`$ ignores $x$, and $`x\land(x\lor y)`$ ignores $y$. Masks are inherited across the OR and the tail call to $v$. The only mask shrink needed at a call is sound because

```math
 f_u(x|_{B\cap E_u})=f_u(x|_B).
```

Thus both children of an AND see consistent values even at shared sites. There are no guesses for hidden coordinates. The saved caller mask is restored even if the callee ignored some of its positions.

**One address per frame suffices.** All pending addresses are ancestors of the current gate along a single physical dependency path. A push extends that path. A pop deletes the excursion into the first child and takes the edge to the second child. The order of the pending addresses is therefore fixed by any one topological ordering, even if the graph has reconvergent paths. Given just their set, start with the root mask and replay them in that order. At each saved address the current mask determines both ports. Retain the second job with its old mask and intersect with the first support to obtain the next mask. The intervening tail steps never change masks. This recovers the entire pending list and active mask, independently of the input, OR choices, elapsed time and intervening gates.

**Termination and correctness.** Assign a positive integer $`w_g`$ to each gate. Use one for a leaf, one plus the maximum child weight for OR and one plus the sum for AND. The weight of the current job plus those of the pending second jobs strictly decreases at every move between configurations. In particular a pop deletes the completed current job and moves an already counted job to the front. This potential may be large. It proves acyclicity after merging identical configurations. Each local decision tree can be inserted as a separate acyclic block. Induction on the potential now shows that acceptance from any configuration is equivalent to truth of the current and all pending jobs. The OR chooses a true alternative, an AND replaces one obligation by its two conjuncts, and direct tests discharge exactly the indicated jobs. This proves equality on the entire cube.

## Accounting

Each push satisfies $`2|B'|\le |B|+h`$ by inclusion-exclusion inside the current mask. Thus after $i$ pending pushes the active mask has excess over $h$ at most $`(r-h)/2^i`$. If $`i\ge1`$ this excess is at least $`b+1-h`$. The path property gives the additional cap $D$. Each address belongs to the $a$ eligible ANDs. Counting sets gives (1).

For each stack and physical gate create at most one configuration. Each OR uses its original outdegree once per such configuration. Each AND or direct test uses at most $`O(2^b)`$ additional vertices and arcs including all exits. Replay and evaluation of the tiny truth tables determine the wiring **at construction time**. No stored input bits, calls to an oracle or free subcomputations occur in the resulting NBP. A path has length at most $`O((b+1)\min\{w_{\rm root},sC\})`$. The estimate uses physical states even if a formula expansion of the same DAG has many more paths. It gives no polynomial bound on finding the essential sets. Given these sets as advice, each table entry can be computed by ordinary circuit evaluation on the corresponding sparse word. Any supplied support supersets satisfying the same overlap guarantee also work.

For comparison, [Beame and Liew, Section 5, Definitions 5.1–5.2 and Lemmas 5.3–5.4](https://arxiv.org/pdf/1506.02639v2#page=11) already index states by sets of light edges, using counts of ANDs below a node in **syntactically disjoint** circuits. See also [Razgon](https://doi.org/10.1007/978-3-319-23219-5_26). They obtain nondeterministic read-once programs there. The argument here needs the caller-dependent mask and the excess bound to handle semantic overlap. Its target permits repeated queries, even when $`h=0`$. Priority of the extension remains open.

## Formal scope

[Stack.lean](Stack.lean) verifies support restriction, conjunction with a pending computation, exact recovery of the next job from a saved address, the two-child counting inequality and its iteration over a valid stack. Use a list of input indices without repetitions to interpret counts as cardinalities. The port selector supplies the two child functions and their support proofs. Order and overlap are explicit hypotheses on calls. The graph construction, topological set encoding, complexity estimates and applications remain mathematical arguments above. From this directory run the following with the repository toolchain.

```sh
file=$PWD/Stack.lean
cd "$(git rev-parse --show-toplevel)/lean"
~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true "$file"
```

Lean 4.19.0 accepted the file. The six axiom reports list `propext` for `shrink` and `propext` plus `Quot.sound` for the other five lemmas. This is author verification. No independent review is claimed.
