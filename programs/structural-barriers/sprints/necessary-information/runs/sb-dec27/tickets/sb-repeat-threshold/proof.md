# Spend the extra queries only on a failed comparison

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate proof · [Gate compiler](checks.py)

Let $`n\ge1`$, $`h=2^n`$ and let $`k\ge0`$ be an integer. The two addresses $x,i$ have $n$ bits each. The table $V$ has $h$ bits indexed from zero. Compute $`[x=i]V_i`$ exactly on all inputs. In a deterministic finite acyclic binary branching program use one wire test per nonterminal and only the gate as state. Charge every gate, including terminals. On each actual execution read all table wires exactly once and every address wire at least once, using at most $2n+k$ address tests. The program can choose the order and all repetitions adaptively.

Write $`N(n,k)`$ for the minimum size. For every $`1\le b\le n`$ the bounds are

```math
N(n,2b)\le (2\lceil n/b\rceil+11)h-4,\qquad
nh\le 1014\cdot 2^k N(n,k).
\qquad (1)
```

Therefore, on **any** sequence with $`n\to\infty`$, the optimal ratio to $nh$ tends to zero exactly when $`k\to\infty`$. Indeed, take $`b=\min(n,\lfloor k/2\rfloor)`$ once $`k\ge2`$. If $k$ fails to diverge there is a bounded subsequence, to which the second bound applies. In particular $`k=\lceil\log_2 n\rceil`$ suffices on the whole tail, with size $`O(nh/\log n)`$. At zero or one extra test the [ordinary sibling scan](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md#exact-construction) gives the upper order $nh$. The bounds in (1) need not match for growing $k$.

## A digit that checks itself

Split the positions, most significant first, into digits of $b$ bits with a possibly shorter final digit. In one digit of length $d$, label the two wires at each position by $0$ for $x$ and $1$ for $i$. There are two passes, possibly separated by a long table scan.

1. Start a parity bit $p$ at zero. At each position read the wire numbered $p$, append its reply to a word $J$, and toggle $p$ on reply one. This defines $J$ even when the addresses differ.
2. Keep the final parity of $J$ but forget $J$ itself after selecting the entrance to the table scan below. Start a new parity $q$ at zero. At each position read the wire numbered $1-q$, append its reply to a word $Q$, and toggle $q$ on reply one. Accept the digit exactly when the final parities agree.

**Why it works.** Until the first unequal pair the running parities before each position agree. The passes read opposite wires and get the same bit. At the first unequal pair the replies differ, so the parities become opposite. From then on the second pass reads the very wire used by the first pass at the current position. On an actual input its reply is forced, preserving the parity difference. Thus $J,Q$ differ at exactly the first unequal position, if one exists. An accepted digit has equal address strings, recovers $Q=J$ and reads both wires once at each position.

For example take $x=00$ and $i=11$. The first pass reads both bits of $x$. The second reads the first bit of $i$ and the second bit of $x$, giving $Q=10$. Ordinary parity of the addresses would miss this error. A directed walk that instead takes reply one at the repeated second bit of $x$ would give $Q=11$ and pass. It is inconsistent. The construction uses exactly the actual-input convention in the question.

## The branching program

A prefix already accepted defines an aligned interval of table cells. On entry to the corresponding node all cells before its left endpoint $L$ have been read and no others. All earlier address pairs were equal and tested once, and none of the later wires have been tested. The initial interval is the whole table.

Suppose the current digit has $d$ bits and $t$ positions follow it. The node has $`r=2^d`$ children of size $`s=2^t`$. Interpret $J$ as an integer $j$. After the first pass enter a decreasing scan at cell $L+js-1$, ending with cell $L$. Skip it if $j=0$. The two final parities index **two chains per node**, each covering at most the first $r-1$ children. The entrance remembers the correct stopping boundary for the earlier children by its position. All scans with the same parity end at the same decoder. Neither chain needs the value of $j$ as extra state.

* On acceptance enter child $j$ using the recovered word. The invariant holds there. Later siblings are left unread.
* On rejection the output is already zero. Enter a common failure branch at this node. Read both wires of all $t$ later positions and discard the replies. Recompute $J$ from the current digit by running the first pass again and testing the opposite wire immediately after each test, ignoring that opposite reply. This costs $2d$ further tests and ensures both wires at every current position have been seen. It recovers the actual $j$ even on a bad digit. The unread table is exactly the suffix starting at $L+js$. Enter its ascending scan with output zero and finish.
* At a singleton all digits have passed. The index is $i=L$. Query cell $i$ and enter the ascending scan at $i+1$ with that cell's value as the answer.

Use one global ascending suffix chain per answer, ignoring replies and ending at the corresponding terminal. Starting at $h$ means going straight to the terminal. Suffixes include all deferred siblings. Success has $2n$ address tests. Failure at a digit of length $d$ has $2n+2d$ tests, regardless of the mismatch position. It never visits another decoder. Every actual execution covers every table wire exactly once.

All passes can be binary trees with replies encoded by the node reached. A discarded test has both edges to the same successor. Edges go forward within a pass or scan, onward from a node to a deeper node, or into a finishing suffix. This is a finite acyclic program with no auxiliary register.

## Cost of forgetting and relearning the digit

At each node the first tree costs $r-1$ gates. The two decoders together cost $2(r-1)$. The recovery tree uses $3(r-1)$ since each branching test has two outgoing edges with one discarded test per edge. All failures at the node share the same $2t$ tests of later wires. The decreasing chains use at most $2(r-1)s$ gates. Neither shared suffixes nor deeper subtrees are duplicated.

Over the tree, the sum of $r-1$ is $h-1$ by counting child edges. At a given depth the intervals are disjoint so the decreasing chains cost at most $2h$. At a level with $t$ later positions there are $`h/(r2^t)`$ nodes, so testing the later wires on failure costs at most $`ht/2^t`$ that level. The values of $t$ decrease strictly. Using $`\sum_{t\ge0}t/2^t=2`$, the total, including $h$ singleton tests, two finishing chains and two terminals, is at most

```math
6(h-1)+2h\lceil n/b\rceil+2h+h+2h+2
=(2\lceil n/b\rceil+11)h-4 .
\qquad (2)
```

The difference from recovering the digit by rereading $d$ stored address bits at **every** level is decisive. That method spends $n$ repeats along a successful path. Here successful decoders use only fresh wires. For a full first digit, the parity-zero chain at the last cell of its first child has $`2^{b-1}-1`$ distinct earlier table sets, one for each nonzero even-parity digit. All occur even with equal addresses. Large multiplicity is real, and recovery after an error is paid only once.

## Why bounded allowances do not suffice

Here is the parameter change to the [one-revisit proof](https://github.com/amcnamara/research-complexity/blob/213f0790617bbef4b9c1369aae65a09d823da713/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit/proof.md). Let $N$ denote the size of any allowed program. If $`n\lt32`$ or $`k\ge n`$, use $`N\ge h+1`$. We can also suppose $`N\lt nh`$. A record is a gate paired with a realizable set of preceding table cells. The independent fair-edge argument gives at most $`2^k`$ records per gate. Indeed, after fixing a real prefix at most $k$ replies are forced on each consistent continuation. Every such continuation reads exactly the complementary table set. Thus its label event has independent mass at least $`2^{-k}`$. Different complements are disjoint. This is the [general mass lemma](https://github.com/amcnamara/research-complexity/blob/213f0790617bbef4b9c1369aae65a09d823da713/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit/Pasts.lean).

Set $`m=n+k+1`$ and $`F=2^{\lfloor m/2\rfloor}\ge n^2`$. There is one table such that every record serves fewer than $6n$ diagonal targets in its uninterrupted stretch of table tests. To see this, fix an entry and a proposed exit. Conditional on all bits outside the difference of their pasts, the diagonal visitors whose targets are in the difference are fixed by their prefixes. Starting from the proposed exit with those cells zeroed predicts their bits. If the exit is actual, the suffix never reads the altered cells and every prediction must hold. For $6n$ or more targets this has probability at most $`2^{-6n}`$ on a uniform table. No conditioning on the chosen exit is used. The number of pairs is at most $`(2^kN)^2\lt2^{6n}`$. See the [fixed-exit proof](https://github.com/amcnamara/research-complexity/blob/213f0790617bbef4b9c1369aae65a09d823da713/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit/proof.md#targets-deep-in-a-table-run) and [finite counting lemma](https://github.com/amcnamara/research-complexity/blob/213f0790617bbef4b9c1369aae65a09d823da713/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit/Menus.lean).

Use that table. Let $B$ count targets preceded immediately by at least $F$ consecutive table tests on their diagonal paths. Each is served from $F$ distinct records, so $`FB\le 6n2^kN`$ and $`nB\le6\cdot2^kN`$. For the other $h-B$ paths use the [same table-rank traces](https://github.com/amcnamara/research-complexity/blob/213f0790617bbef4b9c1369aae65a09d823da713/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit/proof.md#targets-close-to-an-address-query), padded to $`2^m`$. Mark zero and $j-1$ after an address test with $`j\ge1`$ preceding table reads. There are at most $`2n+k+1\le2m`$ markers. For a pivot with at least $F$ earlier table reads there is a strictly preceding marker within distance $F$. At a positive table rank the lag to the next marker, when present, is the remaining uninterrupted table run length minus one. This is determined by the gate on the fixed table. The root has lag zero. Padding with full pasts preserves inclusion and the progress bound. With one auxiliary label per rank from zero to $`2^m`$, the label count $C$ satisfies

```math
2^m+1\le C\le 2^k N+2^m+1\le 3\cdot2^k N .
```

The [trace bound](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Volume.lean) now gives $`n(h-B)\le m(h-B)\le336 C`$. Combining both cases gives the second inequality of (1). This converse relies on full-domain coverage even though only the equal-address outputs are used.
