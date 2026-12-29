# What a first binary input port can buy

Use the notation and printed families of [the dense construction](dense.md). Every lower bound here applies to the final output alone, regardless of the arrangement or accuracy of the internal signals. We work in the output cone, tracing through NOTs for counting. Each binary input is still a separate port, including parallel uses of the same source. Signs stay attached to their paths. Every binary is charged once. Discarded gates and the NOTs can only add cost.

## Ordinary restriction

The parent [first-fork argument](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/grid.md#why-the-ordinary-circuit-pays-for-a-second-use) applies verbatim to the retained family $X$. Each pair of distinct representatives has an OR and an AND restriction, varying exactly those two raw bits. Meeting before a first fork would force the two restrictions to agree up to output sign. With $`L=4(m-2)w`$ required raw bits, at least $`k-1`$ distinct forks give at least $`L+k-2=3k-O(m)`$ binary gates. This is the ordinary lower bound for every choice of $`\mathcal A`$.

The new tests strengthen a different constraint. Call a representative **targeted** if its array belongs to $`\mathcal A`$. For each targeted representative $z$ and each *other* one of the $`2k`$ cell positions $p$, the following holds for **both** fixed values of $p$.

* There are two prints differing only at $z$, with that value of $p$, whose required answers differ.

For another representative $p$ use the OR test at zero and the AND test at one. For a partner use (2) at $`Z=0`$. In particular a targeted representative used at only one binary port cannot meet any such $p$ at the opposite port. Fix $p$ to make its signed literal control the gate. The differing pair then has identical ordinary outputs. This obstruction uses ordinary evaluation only, even when $p$ has many further uses.

## Stable restriction

Let $I$ consist of the cell positions with the [single-bit common pairs](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#common-errors-on-sensitive-pairs). There are at most $`e=4r`$ omissions, one per bank. Write $Q$ for the targeted representatives. Thus $`|I|\ge 2k-e`$ and $`|I\cap Q|\ge a-e`$. All these positions in $I$ must reach the root. Let $b$ be the binary count. There is a final binary since the answer depends on more than one bit.

Use the parent [sole-path test](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/stable.md#what-a-single-difference-forces). On $E$ a binary with a signed terminal constant on $D$ is a guard. Every other binary is plain. A plain gate reached on either input from another plain gate through any NOTs flips its ordinary operation on the actual inputs at freezing. Other binaries are locally ordinary on $E$. This holds independently of the rest of the order, using the tags of columns on **all** of $D$. In particular there is no influence on these rows via probes outside the physical paths.

No flipping binary can be on every path from some $`i\in I`$ to the root. At that binary's step, all descendants are still ordinary. The rest of the evaluation to the root would be the same unary function of this gate for both rows of the pair for $i$. Indeed every side computation bypassing the gate is independent of the differing bit at that step. Stability before and after the flip even on one of those rows makes the unary function constant, contradicting opposite answers. We need no further information about the values taken by any intermediate gate.

## Paying with distinct ports

Reserve one port per source in $I$ and one per binary source except the last. The unreserved ports and **one** extra virtual slot for the last binary form a set $B$ of size

```math
|B|=2b-|I|-(b-1)+1=b+2-|I|.
```

Assign each $`i\in I`$ one slot by the following rules.

| Physical uses of $i$ | Slot |
|---|---|
| Two or more | An unreserved port supplied by $i$ |
| One, at a guard | That guard's constant input port |
| One, at a plain gate $g$ with at least two outgoing ports | An unreserved port supplied by $g$ |
| One, at a plain $g$ with exactly one outgoing port | The constant input port of the guard receiving that sole use |
| One, at the last binary, plain | The virtual slot |

In the fourth line the sole use must go to a guard. Otherwise its receiving plain gate would flip on every row of $E$ and be on every path from $i$ to the root. In the second and fourth lines the constant port is unreserved, since the guard has a separate input from a raw variable or a binary gate. A constant created by a binary gate cannot qualify for this charge, by the tag test.

Only two single-use inputs entering the **same first plain binary** can be charged to the same slot. Indeed the source of each repeated-use slot or fork slot specifies its owner, the virtual slot identifies the final binary, and a guard's constant port leaves only one port for the charged predecessor. This argument allows a guard's output to feed arbitrarily many other gates. Thus each slot receives at most two charges. A charge for a targeted representative is alone by the ordinary restriction. Giving it weight two and every other charge weight one yields

```math
|I|+|I\cap Q|\le 2|B|,\qquad
6k+a\le 2b+4+4e .
```

This proves the lower side of (1). [Ports.lean](Ports.lean) checks the finite weighted capacity inequality and the arithmetic given the slot and coverage hypotheses. The printed pairs, graph assignments and stability implications are hand proofs. In particular, the argument does not require an optimal circuit to retain a single gate from any proposed construction.
