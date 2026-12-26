# One pointer bit per earlier answer

**Transfer for separate bit trees.** Suppose a total relation admits $k$ adaptive yes-or-no questions on the same input. At a fixed earlier answer string, computing the next Boolean response takes a deterministic tree of depth at most $d$. At each completed string one further tree of depth at most $g$ outputs an answer, correct whenever that string is the true transcript. Then there are both End-of-Line and End-of-Potential-Line formulations of log size $O(k+1)$, pointer-bit depth at most $d$ and decoder depth at most $g$. The root is always a proper source. There is precisely one other endpoint, a sink. The question trees need not have disjoint input supports. This is a sufficient condition, with no converse asserted.

Here the same assignment is accessible anew to every coordinate tree and decoder. Each tree learns its own node name as a parameter. It receives no query transcript from another tree. The earlier **proposed answers** can be read from that fixed name. The address may encode an impossible sequence, even at a site never visited by the true path. We deal with these sites explicitly.

## Conventions

Use the mutual-pointer problems of [Göös et al., v3, §3.2](https://arxiv.org/pdf/2205.02168v3#page=12). In the line a vertex has one successor, and all except the distinguished root have a predecessor. Count only edges proposed from both ends. A defective root and every other proper sink and proper source are valid outputs. A proper endpoint has exactly one of an incoming and an outgoing edge. In particular an isolated nonroot is silent.

In the square grid a pointer specifies a column in the next or previous row, or null. The distinguished site is the upper left. A site above the last row is active if its outgoing edge is mutual. A last-row site is active if it has a non-null flag. The root when inactive, active last-row sites, proper sinks and nonroot proper sources must all decode correctly. We set all last-row flags null and use only mutual edges between successive rows.

For both models count $m$ **total sites** and use ordinary binary coordinates for labels, zero for null where applicable. The logarithm of encoded input length is $`\Theta(\log(2m))`$ as well. In the bit convention each bit of each pointer is a separate deterministic decision tree, with the **entire answer label** produced by one decoder tree for each possible output. Charge $`\log_2 m+\max(d,g)`$. This follows [Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) with literal Boolean target coordinates. In the whole-pointer convention each pointer value has one tree, as in the use of [Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=22). The same bit trees can be concatenated there, paying for every bit. These bounds concern formulation complexity. They do not charge the time to traverse the realized path.

## Construction

Pad to exactly $`k\ge1`$ responses using a constant if necessary. Complete missing questions or decoders on impossible histories arbitrarily within budget. Write $`f_h(x)`$ for the Boolean question after history $h$. For $`h=h_1\cdots h_j`$ use the binary name consisting of one followed by $h$. The root name is 1. Set
```math
T_x(h)_i=f_{h_1\cdots h_{i-1}}(x),\qquad 1\le i\le j .
```
Each coordinate asks the question for the **stored** prefix. It does not calculate any earlier response. A proposal from $h$ with $`j\lt k`$ names the child string
```math
T_x(h)\, f_h(x). \qquad (1)
```
The high bit and unused padding are constants. Thus each output coordinate uses at most $d$ observations. The predecessor at any nonempty string is its prefix with the last bit removed, costing zero.

In the line, use all $`2^{k+1}-1`$ names. At depth $k$ point to the root, which has no predecessor. In the grid use side length $`2^{k+1}-1`$, with row $j+1$ housing strings of length $j$ in their named columns. Assign all unused pointers and every leaf successor null. The names encompass only an initial segment of the rows. In either graph the edge in (1) is mutual precisely if $T_x(h)=h$. Induction on $j$ shows there is exactly one such string at each length, the true history. Its proposed child is the true history one bit longer. Hence no incorrect history has any mutual incident edge, including at a leaf. The terminal decoder runs only the given procedure of depth $g$ on the history encoded in its label. In particular, no endpoint needs to know its neighbor.

**Failure of appending alone.** Take two questions both constantly zero. Sending $h$ followed by zero without recomputing produces an additional edge from string 1 to string 10. Their numeric names are 3 and 6. Both endpoints need answers despite the impossible history. The line and grid exhibit this same problem.

**Preserving the full set of answers.** A reduction only requires that every legal output decode correctly. If all $M$ answer predicates also have trees of depth at most $d$, we can make the image of the legal outputs equal the entire valid answer set on each input. For each answer add a private source-sink pair and enable its one edge exactly on that predicate. The tail proposes the head when enabled and the root or null otherwise. The head always accepts and has no outgoing edge. In the line give the head successor 1 and the tail predecessor the head. In the grid use new columns on rows one and two with all unmentioned pointers null. Both labels have that fixed answer. These disjoint pairs raise log size by at most $`O(\log(M+1))`$. For a CNF of width $w$ these tests cost at most $w$. No answer has to report a transcript or a certificate beyond the original clause index.

## What carries to a tagged residual model

In [the tagged model](../ge-parity-mobile/proof.md#model-and-reduction-to-a-signed-identity) at `eb4a39e6bbd1deb9cebe4b6dffb1bc2cf4c52cfd` on $t$ sites each label has a fixed tag $w$ and receives the residual $R(w)$ for free. A pointer bit has its separate budgets of $q$ row reads and $a$ further residual reads. A decoder has its own single pair of budgets $r$ and $`\ell`$. These replies are whole vectors. There is no identification of a row or residual with one input bit.

For this model use just the line and null for absent proposals. The exact sufficient hypothesis is that at every later named history, **each** earlier response on the indicated prefix can be recomputed in a separate legal pointer-bit call there. In particular it suffices to use the same tag at all history nodes and ask questions answerable with that common initial view and the two stated budgets. A different initial tag requires a separate access argument or a paid residual query. The final decoder must work from its own label and view on every realization of the true transcript. It need not return its own tag. This transfer preserves the proper-source requirement, permits repeated tags and uses no advice from pointer calls.

A scan of a list of clause predicates does not by itself meet these conditions for tags. For example let $B=0$ and vary the two-bit targets arbitrarily. A valid tag $z$ must satisfy $`z_i\ne0`$ precisely at sites with $`b_i=0`$. These targets force all $`2^t`$ supports. Consequently even a list guaranteed to contain *one* valid fixed tag on each input needs at least that many tags. This is an obstruction only to fixed answer lists. On this very restriction the free residual already reveals the entire target to a variable-output decoder. A separate argument is required for those decoders. Neither the number of observations nor the amount of information in their joint answer is the same as in the CNF experiment.

## Verification

[Replay.lean](Replay.lean) proves that the fixed histories are exactly the true histories and characterizes both mutual edges and incoming edges. It stores the newest bit first. All five declarations report only `propext` with Lean 4.19. [The finite test](replay.py) checks the edge set and all outputs in both graphs for every response table through depth three with all four settings of two extra validity predicates, 552 pairs of graphs in total. It also checks the two spurious endpoints without replay. The binary encoding, charges, grid rules and transfers are hand arguments.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-pointer-bits
python3 -B "$d/replay.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Replay.lean")
```
