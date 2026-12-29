# Shared traces with bounded use

Let $S,P$ be [the printed proposals](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`, on $`m\ge1`$ bits with at most two inputs per output. Require $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$. Write $`o(x)=[P(S(x))=x]`$ and $`i(x)=[S(P(x))=x]`$. Old edges are precisely the pairs $`y=S(x),x=P(y)`$.

We first build a set of valid words, with two moves $f,g$, port flags $O,I$ and a **list** of failure tests. Nothing here assumes the proposed moves on invalid words give the desired graph. The [second step](compiler.md) will implement these obligations on the whole cube.

* The width $w$, number of tests and size of their joint circuit with the moves and flags are $O(m)$. The circuit has constant depth, fan-in at most two and **constant** fan-out including all input uses. It supplies $m$ copies of $I$.
* On the valid set the open ports give inverse moves along a subdivision, with one hub per old word, including isolates. The first $m$ bits of a hub are its old label. The distinguished hub is zero. The two port flags there are $1,0$.
* For fixed old wiring the circuit layout is independent of all old truth bits. A variable table bit $`\theta`$ enters only as the unary gate $`b\mapsto b\land\theta`$, at most ten such gates per bit. Every such gate sees zero at the distinguished hub.

The starting point is the [shared pair of traces](../bit-agreement/traces.md) at `b0788d5989d3f34732c4eefdc782c913de70b683`. The additional issue is that shifting, testing and selecting a phase can spend a linear number of reads of one control bit. We distribute these uses while keeping the two data registers.

## Old trace and its value at zero

Build a fan-in-two acyclic trace $A(x)$ of $a$ wires, including the $m$ inputs on level one. Constants have level two, other gates one level beyond their last parent. The largest level is $D$. First compute $`N=[x\ne0]`$ by a binary OR tree. For each use of an old table with arguments $u$ evaluate the table by selecting from the entries $`N\land\theta`$ according to $u$. This costs bounded size per table because its arity is at most two. Use the same enable $N$ from the original $x$ in both stages of the compositions. Denote a masked proposal evaluated at $v$ by $`S_N(v)`$ or $`P_N(v)`$. Compute

```math
 s=S_N(x),\quad p=P_N(x),\quad
 o=[P_N(s)=x],\quad i=N\land[S_N(p)=x].
```

For $`x\ne0`$ these are the ordinary values. At zero all four masked vectors vanish. The two flags are therefore one and zero as required by source validity, and $p=P(0)=0$. The only missing data are the bits $`\sigma_l=S_l(0)`$, each a single entry of an old table. The actual $`S_l(x)`$ is $`s_l\lor(\neg N\land\sigma_l)`$. We will introduce the latter term only under a phase test false at the hub.

Use balanced binary trees of copies for every group of wire uses. Supply separate terminal leaves for each bit of $s,p$, for $m$ copies of $N$, one copy of $o$ and $m$ copies of $i$. Each wire, including every root, feeds at most two gate positions. Even if one old name occurs in every table, a binary tree with $t$ destinations costs $O(t)$ wires. The unbuffered circuit has a linear number of gate positions and terminal requests, so $a=O(m)$. There are only constantly many stages requiring distribution, namely to the first evaluations, the second evaluations and the terminal demands, with balanced reductions and constant-size logic between them. Use single-consumer internal wires in the reductions. Thus $`D=O(\log(m+1))`$. Each old entry is used twice in this trace, once in each stage. Every value of $A(0)$ is independent of the old entries. A variable gate in this trace reads a copy of $N$, hence zero there.

## The words and their validation

Write $`A_j(x)`$ for the first $j$ levels padded to length $a$ with zeros, $`A_0=0`$. Use two registers $L,B$ of length $a$, with the roots of $L$ first. Set $J=2D+2$. Phase $`t\in[0,J]`$ has clock bits $`c_l=[l\le t]`$ for $`1\le l\le J`$. Take $`c_0=1`$, $`c_{J+1}=0`$ as constants. Several copies of each real clock bit will be used. The valid words before translation are exactly these.

| Phase | Name | $L$ | $B$ | Requirement |
|---|---|---|---|---|
| $0$ | $H(x)$ | $A(x)$ | $0$ | Any $x$ |
| $1+j$ | $`U_j(x)`$ | $A(x)$ | $`A_j(S(x))`$ | $o(x)=1$ |
| $J-j$ | $`V_j(y)`$ | $`A_j(P(y))`$ | $A(y)$ | $i(y)=1$ |

Both indexed rows run from $j=0$ to $j=D$. Check adjacent copies for equality and neighbouring clock positions for nonincrease. The end constants make the unique phase well-defined. The $U$ region is $`c_1\land\neg c_{D+2}`$, the $V$ region is $`c_{D+2}`$.

A wire at level $k$ in $L$ is present exactly when $`\neg c_{J-k+1}`$, and one in $B$ when $`c_{k+1}`$. Require zero at absent positions. Check each present gate against the corresponding parents in that register. For present roots of $B$ in the $U$ region require the appropriate $S$ bit from $L$, using

```math
 s_l(L)\lor\bigl((c_2\land\neg N_l(L))\land\sigma_l\bigr).
```

Here $`N_l`$ is the copy for root $l$. The extra $`c_2`$ is true whenever this test matters. It makes the variable gate for $`\sigma_l`$ see zero at the hub. For present roots of $L$ in the $V$ region require $`p_l(B)`$. Check $o(L)=1$ throughout $U$, and $i(B)=1$ throughout $V$. These are individual failure tests. Induction through a full register and then the present prefix proves the table in both directions. No test of a large conjunction is used.

The flags are $`O=c_1\lor o(L)`$ and $`I=c_1\lor i(L)`$. Supply $m$ versions of $I$ using the separate leaves. Only one copy is needed for the test on $B$.

## Moves

The forward clock update is $`c'_l=c_{l-1}\land\neg c_J`$. The backward update is $`c'_l=c_{l+1}\lor\neg c_1`$. They implement addition and subtraction of one modulo $J+1$. In the following rules a phase test $t=b$ is just $`c_b\land\neg c_{b+1}`$. All reads are of current bits.

* Forward at $t=J$, write $`(L',B')=(B,0)`$. Otherwise clear each level $k$ of $L$ when $t=J-k$, keeping the other bits. In $B$ write level $k$ when $t=k$, keeping every other level. A new gate uses its old parents in $B$. For a new root use the displayed $S$ formula on $L$ with $`c_2`$ replaced by $`[t=1]`$.
* Backward at $t=0$, write $`(L',B')=(0,L)`$. Otherwise clear each level $k$ of $B$ when $t=k+1$. In $L$ write level $k$ when $t=J-k+1$. Keep every other level. New gates use old parents in $L$ and new roots use $p(B)$.

For either move each condition selects among constantly many local values. Off the valid set the same formulas define total functions. A missing port puts no condition on the value of that move. In particular the backward move at the zero hub need not fix zero. The second step supplies the required predecessor at zero.

On open ports the moves in opposite directions give exactly

```math
 H(x)\to U_0(x)\to\cdots\to U_D(x)\to V_D(y)
 \to\cdots\to V_0(y)\to H(y)
 \quad\text{for }x\to y .
```

The middle step changes only the clock. The full traces there agree since $`y=S(x),x=P(y)`$. Every interior word determines the unique edge by its full register and degree flag. These are $J+1$ steps for every edge, including old loops. An isolated hub has no open port. All validity and incidence claims concern every component. Translate the whole word by XOR with the raw $H(0)$, conjugating the moves and precomposing the tests and flags. This preserves the first $m$ hub bits and has a mask independent of the truth entries.

## Copy counts for the clock

Count the clock requests in both data updates, all data tests and the flags, including distinct occurrences in local formulas. For each position $l$ let $`w_l`$ equal one plus that number, and put $`W=\sum_l w_l=O(m)`$. The count excludes copy checks, neighbouring clock checks and clock updates. Put

```math
\begin{aligned}
 d_l &= w_l+W[l=1]+W[l=J],\\[0pt]
 u_0&=v_{J+1}=0,\\[0pt]
 u_l&=\max(d_l,\lceil u_{l-1}/2\rceil),\qquad
 v_l=\max(d_l,\lceil v_{l+1}/2\rceil),\\[0pt]
 r_l&=\max(u_l,v_l).
\end{aligned}
```

Allocate $`r_l`$ copies at position $l$. Each neighbour has at most twice as many. For example $`u_l\le2u_{l+1}`$ and $`v_l\le\max(u_l,v_{l+1})`$. Also $`2u_l\le2d_l+u_{l-1}+1`$. Summing in both directions gives $`\sum_l r_l\le4\sum_l d_l+2J\le14W`$. Thus the following choices work even if one level contains almost all the wires.

* Give each counted request its own copy. Use a chain for equality at one position, and one representative per position for comparison with neighbouring positions.
* For each neighbour shift distribute its requests cyclically over the source copies. This takes at most two reads per copy in each direction.
* For reset by $`c_J`$ or $`c_1`$, distribute all the corresponding requests cyclically over that end. There are at most $14W$ requests per end and at least $W$ copies there.

This gives at most $1+2+2+4+14=23$ raw uses per clock copy in the local circuit when each local formula takes each specified argument once. One can use additional buffer gates to repeat a formal argument within a bounded-size formula. There is no dependence on $m$ in this fan-out. The width is $`w=2a+\sum_l r_l=O(m)`$. Data bits are used a bounded number of times because the old trace has bounded fan-out, direct retention and wrap cost only constantly many copies, and the external reads are of designated leaves. Each test and move has a constant-depth binary implementation. There are $O(m)$ of them counting the clock copies.

Each variable gate of the old trace is computed once per register for validation and once per register for a possible growth step. This uses at most eight unary parameter gates per old truth position. The two gated uses of $`\sigma_l`$ cost at most two more. At the hub all such gates see zero, including in unselected alternatives, since $N$ is zero in the full zero trace, the other register is blank, and $t=0$. This proves the interface guarantees. [Clock.lean](Clock.lean) checks the scan budget, adjacent ratios, both cyclic shifts and recovery of a prefix clock from local inequalities.
