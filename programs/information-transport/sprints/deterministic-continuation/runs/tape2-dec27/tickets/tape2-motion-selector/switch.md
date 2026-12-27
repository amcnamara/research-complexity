# Exact gate cost of switching the first pair

**MOTION · [update](../../../../../../OBLIGATIONS.md) · candidate.** The repeated diagonal and its prescribed wrong selector test a short interval of **minimum** circuit costs. Switching the first pair adds exactly $`h+3`$ gates for every nonconstant core. In particular the wrong-selector table is three gates over budget at saturation. If the core is cheaper by three gates, the same switch gives a YES. A sound rejection shortcut therefore needs information about circuit cost even when it has compared every displayed bit successfully.

## Fixed pair of actual inputs

Use [the repeated law](https://github.com/amcnamara/research-complexity/blob/411a536e95d630e248df0833f01a49d38fcb0621/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/repeat.md#the-family-and-cuts) and [consecutive low padding](https://github.com/amcnamara/research-complexity/blob/411a536e95d630e248df0833f01a49d38fcb0621/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/price.md#more-copies-in-the-very-same-placement). All choices are fixed before the machine. In increasing binary address order use

```math
N=2^n,\quad S=\lfloor N^\mu\rfloor,\quad
h=\lceil n/2\rceil,\quad L=2^{n-h},\quad
k=\lfloor n/32\rfloor,\quad d=n-h-1-2k,\quad c=S-h-k
```

with fixed rational $`0\lt\mu\lt1/8`$ and sufficiently large $n$. Each address is $`H,D,X,z`$ with $h$ high bits, one ignored bit, $k$ pairs and $d$ low bits. Take $A$ uniformly and independently by choosing one variable per pair. Call the chosen variable of the first pair $x$ and the other $y$. Put $`B=A\setminus\{x\}`$, $`A'=B\cup\{y\}`$, $`X_B=\bigwedge_{i\in B}X_i`$ and $`P_H=\bigwedge_i H_i`$. For an arbitrary nonconstant low core $g$ the two functions are

```math
F_0=g\land X_B\land x,\qquad
F_1=g\land X_B\land ((\neg P_H\land x)\lor(P_H\land y)).
```

They agree on the entire prefix of length $`N-L`$. Cut I is just after consuming that prefix and before testing the first bit of the final block. The whole final block, **both** halves of it, changes on the second input. The common prefix on the original law uses exactly [SOURCE's core](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#many-exact-cores-with-a-prescribed-ending) $`g=g_u`$ for the independent uniform payload $`u\in\{0,1\}^m`$, $`m\sim S\log_2 S`$, so $`C(g)=c`$. Allowing other cores below tests full-domain soundness. It does not change this distribution.

Count binary AND and OR and unary NOT at one gate each, with primary inputs, sharing and output selection free. In a restriction, propagate constants and discard unused gates. A nonconstant output needs no paid constants after this simplification. Thus all minima here agree for free and unit-cost constants. Ignored inputs have no effect on a nonconstant minimum.

## The exact test

For any such $g$,

```math
C(F_0)=C(g)+k,\qquad C(F_1)=C(g)+k+h+3 .
\qquad (1)
```

In particular all three cases below are already forced by the Boolean functions on the whole table, with no assumption on how a candidate circuit implements the switch.

| Core cost | Matching selector | Switched selector |
|---|---|---|
| $`C(g)\le c-3`$ | YES | YES |
| $`c-2\le C(g)\le c+h`$ | YES | NO |
| $`C(g)\ge c+h+1`$ | NO | NO |

The original row is in the middle case. The [one-wire rule](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#why-an-extra-gate-matters) already certifies this particular NO. Its argument at the saturated budget does not decide the entire middle interval.

## Proof on a single control bit

Use $t=C(g)$ just in this proof. The variables $w,x,y$ are fresh. Work with minimum circuits after discarding every unused gate. For a nonconstant residual, fixing an essential raw variable deletes at least its first reader. In particular adjoining a fresh conjunct costs exactly one. If setting an input to one deletes **only** one gate, that input has one direct reader and it must be AND with another signal. Indeed an OR or NOT would become constant and remove a successor too, or make the result constant. At zero the corresponding single reader must be OR. Duplicating the same pin on both sides of a binary gate cannot help a minimum circuit. These tests count distinct gates, even with fan-out.

### A preliminary cost

We claim

```math
C(g\land(\neg w\lor y))=t+3.
```

The displayed implementation suffices. Suppose at most $`t+2`$ gates suffice. At $`w=1`$ the residual is $`g\land y`$, of cost $`t+1`$. At $`y=0`$ the residual is $`g\land\neg w`$, costing **at least** $`t+1`$ by further restriction to $`w=0`$. Both variables are essential. Hence the only reader of $w$ is an AND and the only reader of $y$ an OR. These are distinct.

Now set $`w=y=0`$ together. Both readers disappear and the AND is forced zero. A successor of that AND also disappears. If its only successor is the named OR, that OR is itself forced zero, so one further gate must disappear. In all cases at least three gates disappear because the remaining function $g$ is nonconstant. This contradicts its minimum $t$.

### The switch

Write $`J=g\land((\neg w\land x)\lor(w\land y))`$. There is a circuit of size $`t+5`$. Suppose an optimum has at most $`t+4`$.

1. Setting $`x=1`$ leaves exactly the preliminary function. Thus $x$ has the sole reader $`a=x\land R`$. Setting $`x=0`$ leaves $`G=g\land w\land y`$, of cost exactly $`t+2`$. Here $a$ becomes zero. It must have exactly one successor, an OR $`b=a\lor B_0`$. A second successor would cost a third deletion. A NOT or AND successor would become constant, likewise impossible. Replacing all uses of $b$ by $`B_0`$ and deleting these two gates leaves an optimum for $G$. No other gate can be lost, even to disuse.
2. In that optimum for $G$ each of $w,y$ has just one direct reader, an AND, by setting it to one. Neither $R$ nor $`B_0`$ is a raw $w$ or $y$. For $R$ this follows because at $`w=y=0`$ the output must still depend on $x$. For $`B_0`$, suppose for example it is $w$. After bypassing $b$, the new optimum for $G$ has exactly one occurrence of raw $w$. That occurrence must be the redirected use, since $b$ was used and $G$ is not a raw input. Restoring $b$ thus replaces the entire $w$ input of this circuit for $G$ by the value of $b$. At $`y=0`$ that circuit outputs zero for every such value, whereas $J$ can be one there. The argument with $`B_0=y`$ uses $`w=0`$. In both cases $`w=y=0`$, $`x=1`$ and a one of $g$ give the contradiction.
3. Consequently $w$ and $y$ each still have exactly one direct reader in the original optimum for $J$, both ANDs. If the readers coincide, the output at $`y=0`$ cannot depend on $w$. But it equals $`g\land x\land\neg w`$. For distinct readers set $`w=y=0`$. Both readers are forced zero, leaving $`g\land x`$ of cost $`t+1`$. At most three gates disappear. There can thus be only one further gate directly consuming either reader, and there must be one since the result is nonconstant. It cannot consume both, for then it too is constant and a fourth gate disappears. In topological order the later reader must feed that further gate. The earlier reader can therefore feed only the later reader. This chain again hides all dependence on $w$ at $`y=0`$, in either order. This is the final contradiction.

This proves $`C(J)=t+5`$. In particular the proof did not assume a disjoint minimum circuit for the low core inside a competing implementation, or that negating a conjunct always costs an additional gate.

### Return to the high address

The matching case of (1) is successive fresh conjunction. For the switch fix the $`k-1`$ common chosen variables to one and $`h-1`$ high bits successively to one. Each is essential at its turn. For a high bit set all others to one and take $`x\ne y`$ on a one of the low core. Every residual stays nonconstant. This saves at least $`k+h-2`$ gates and leaves exactly $J$. The converse construction computes $`P_H`$ in $`h-1`$ gates, uses the displayed switch with $g$, then attaches the remaining $`k-1`$ variables. This proves (1).
