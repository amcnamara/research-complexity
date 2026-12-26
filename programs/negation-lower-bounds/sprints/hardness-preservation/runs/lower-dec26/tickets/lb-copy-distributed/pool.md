# Selecting whole inputs after arbitrary copies are fixed high

The [earlier path construction](https://github.com/amcnamara/research-complexity/blob/e03b052200df3006938923979b534145cbb62429/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/guards.md) reads ordinary controls from a fixed $`o(t)`$ copies. Fixing those copies high defeats it. Here each group of copies provides **one selectable data copy and independent site bits for the routing choices**. We can use many groups even when all surviving copies are chosen adversarially. There is no rewiring after the choice.

## Fixed data and intended application

Use the [same three-slot sequence](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) and [site bits](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names) as in [the original identity](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/result.md). The two sides have lengths $h$ and $`b=\lfloor\log_2 h\rfloor`$. With fixed $`0\lt\delta\lt1`$, let

```math
t=\lfloor\delta h/b\rfloor,\qquad
n=\lfloor\sqrt{b/C}\rfloor^2,\qquad
M=tn=\Theta_\delta(h).
```

There are $n$ sites per copy, one per point of its logical unit graph, and $`3b-n`$ ordinary controls per copy, including the other flags and any padding. Here $C$ is the fixed split count. Use binary logarithms. As in [the parent experiment](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md),

```math
D_0=\log_2 b,\qquad J=\log_2 D_0,\qquad
m=\lfloor hJ^3/D_0\rfloor,\qquad B=\lceil D_0^2\rceil,\qquad
L=\lceil C_0J\rceil.
```

The path length constant is the same sufficiently large fixed $`C_0`$. The construction is nonuniform and all estimates are for sufficiently large $h$. A positive map to the physical slots has free wires, constants and fan-out and pays once per binary AND or OR gate.

Write $R$ for the copies retained on their full input cubes. All other flags, including **all** sites outside $R$, are set to one. We work simultaneously for

```math
|R|\ge\lceil t/J\rceil,
\qquad (1)
```

which includes $`\lfloor\delta h/(2b)\rfloor`$ retained copies eventually. The input size of the physical host is unchanged. The broader range (1) is a property of the adverse construction. We only invoke the inherited necessity of the matching test at fixed positive density.

## One set of wires

Set

```math
p=\lceil32mJ^6/n\rceil,\qquad c=\lfloor n/(2J^5)\rfloor,\qquad d=pc .
\qquad (2)
```

Partition the $t$ copies into $p$ groups of sizes differing by at most one. Each group will supply $c$ cells of the later experiment. We have $`pn=\Theta(mJ^6)`$, $`d=\Theta(mJ)`$ and $`p=o(t/J)`$. Indeed $`n=\Theta(b)=o(m)`$ and $`mJ^7/h=O(J^{10}/D_0)=o(1)`$.

In each copy $i$, reserve 13 different sites as selector bits $`s_{i,0},\ldots,s_{i,12}`$. Use the same indices in every copy. Write $`z_{i,v}`$ for the other $`n-13`$ sites and $`u_{i,j}`$ for the ordinary controls. In group $G$ compute the following signals.

```math
\begin{aligned}
U_{G,j}&=\bigwedge_{i\in G}(s_{i,0}\lor u_{i,j}),\\[0pt]
X_{G,v}&=\bigwedge_{i\in G}(s_{i,0}\lor z_{i,v}),\\[0pt]
T_{G,f,v}&=\bigwedge_{i\in G}(s_{i,f}\lor z_{i,v})
\qquad (1\le f\le12).
\end{aligned}
\qquad (3)
```

Put $`X_{G,v}=0`$ at the 13 reserved indices, using no gates. The signals $T$ will be guards. The cost over all groups is bounded by

```math
2t\big(3b-n+13(n-13)\big)=O_\delta(h).
\qquad (4)
```

This includes every use of a flag in different fields. The same signals can be reused freely in later gates. The formulas use no complement, even at a selector that will be set low.

## What survives every restriction

Call a group usable when at least 13 copies there survive. The unusable groups contain at most $`12p`$ retained copies in total. Each group contains at most $`2t/p`$ copies. By (1) and (2), the number $g$ of usable groups satisfies

```math
g\ \ge\ \frac{|R|-12p}{2t/p}\ \ge\ \frac p{4J}.
\qquad (5)
```

In particular $`gc\ge 2m`$ eventually since $`c\ge n/(3J^5)`$. For each usable group choose 13 distinct survivors, one for each index $`0,\ldots,12`$. Set all selectors high except the selector in the chosen copy for its own index. Set that one low. These settings are allowed at nonendpoints. No flag of a discarded copy is ever lowered.

For the resulting restriction, (3) passes through **every** ordinary control of the chosen data copy at index zero, independently of what the other copies do. It also passes through each unreserved site there. Each other field reads its own chosen copy's unreserved sites unchanged. The resulting $`12(n-13)`$ independent guards suffice for $`10n+c`$ different bits per usable group. In an unusable group all selectors are high so every signal in (3) is high and each cell can be bypassed. The same applies to any usable group we choose to leave inactive.

This is a statement about functions on the input cube. To use it we need no promise that a realization of the sparse experiment sets any ordinary control in a preferred way. The selected copies, selector values and guard values will be held fixed across a family of path systems. The selected **control flags** remain the actual flags of the prescribed realizations. In particular we have no license to pick the values of $`U_{G,j}`$ separately.

## Sites for distinct outputs

Use

```math
a=\lfloor M/(64mJ)\rfloor,\qquad
\tau=\lceil4mJ/t\rceil .
\qquad (6)
```

For each of $`a+1`$ output rows, take $`\tau`$ separate unreserved sites per real copy as tags. Use distinct sites across all rows and tag positions. This fits since $`a\to\infty`$, $`4mJ/t\to\infty`$ and $`(a+1)\tau\sim n/16`$. Thus we need fewer than $h$ physical slots for the tagged outputs.

The tags can also be inputs of (3). For the proof use only tags in retained copies chosen for **no** index. There are at least

```math
\tau(|R|-13p)\ge 2m
\qquad (7)
```

such tags in each row. Their sites are independent of the selected data and guards when the selectors are held as above. All their selectors stay high. It is legal to give the other tags whatever values the active experiment requires. We will need only one low tag in the extra row to witness the desired rejection on the endpoint cube.
