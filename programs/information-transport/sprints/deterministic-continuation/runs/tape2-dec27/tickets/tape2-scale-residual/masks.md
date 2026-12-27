# Many legal endings from a cheaper final block

**SCALE · candidate obstruction to the list test.** At the first cut of [SOURCE (1)](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#parameters-and-observations), a bound on the displayed YES columns alone misses a potentially much larger set. There is a choice of exact cores meeting the gate and data requirements with at least $`2^{\Omega(L\log L)}`$ legal endings on a specified exceptional set. They **all supply the right string**. Hence the same lower bound holds at the second cut. This exceeds every fixed power of $S$. The choice uses a variation of the saturation order, detailed below. The criterion for a given core is independent of how it was chosen.

## The two residuals

Use the source's raw binary addresses $`(Z,y,X,D_1,D_2,r_1,r_2,p)`$ in that order and its parameters. For clarity,

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log_2 S\rfloor,\quad
m=\lfloor(1-\epsilon)SL\rfloor,\quad a=\lceil\log_2 m\rceil,\\[0pt]
1&\le k\le\lfloor L/16\rfloor,\quad R=2^{4k+5},\quad d=n-a-4k-5,\quad c=S-2k-1.
\end{aligned}
```

Fix rational $`0\lt\mu\lt1/8`$ and $`0\lt\epsilon\lt1/2`$. Statements are for all sufficiently large $n$. Binary AND and OR and unary NOT each cost one. Fan-out, primary inputs and output selection are free. Propagating constants in a nonconstant circuit removes every use of a constant pin. Thus free and unit-price constants agree for these nonconstant words. All completed words here have an earlier one at the marker and an earlier zero with $y=1$.

Write $`X_A`$ for the conjunction of the $2k$ chosen variables out of $4k$. Let $G$ be the source core of minimum cost $c$. The common prefix is from $`G\land X_A`$, ending just before the last $m$ symbols of the final $y=0$ block. Write $`Y_1`$ for **all** YES completions there, and $`Y_2`$ for all YES completions after the matching $u$ of length $m$. Put $`b_2=(R/2)2^a`$ and $`b_1=m+b_2`$. Then $`u\Vert Y_2\subseteq Y_1`$. The displayed sets have only $`2^k`$ YES entries per row. Their second parts all use the same prescribed function $`E_\beta(p)`$ when $X$ is all ones.

There is no rescue from a small NO side. Each set of YES words injects into the catalogue of circuits on $n$ inputs with $S$ gates, by choosing one padded description per word. Its binary logarithm is at most $`\log_2 W+S\log_2(3W^2)=(2+o(1))SL`$ for $`W=n+S+2`$. Already $`b_2\ge 256m`$. The NO fraction among arbitrary fillings is $`1-2^{-\Omega(b_i)}`$ or greater at either cut.

## A sufficient cost gap for any core

Let $B$ equal $G$ at $y=0$ and equal the all-ones test on $Z$ at $y=1$. Write $C$ for minimum circuit size. Suppose $`C(B)\le c-h`$ and choose a positive integer $s$ with $`2s+2\le h`$ and $`s\le a/2`$. Then

```math
|Y_1|\ \ge\ |Y_2|\ \ge\ (a-s)^s . \qquad (4)
```

Number the $p$ bits from one to $a$. For **each map** $`f:[s]\to[a-s]`$, use the following circuit.

```math
M_f(p)=\bigwedge_{i=1}^s(p_i\lor p_{s+f(i)}),\qquad
F_f=B\land(\neg y\lor M_f)\land X_A .
```

There are $s$ binary clauses and at most $s$ gates for their conjunction, counting an initial true accumulator with free constants. The guard, outer AND and negation cost three. Appending the selected inputs costs $2k$. The whole computation uses at most $`c-h+2s+3+2k\le S`$ gates. The final circuit needs no constants. Every $y=0$ entry agrees with the original. All earlier $y=1$ entries are zero. In the remaining block set all $X$ high, all first $s$ bits high except bit $i$, and all other $p$ bits low except bit $`s+j`$. The result is one exactly when $`f(i)=j`$. Thus the maps give distinct words, even allowing repeated values of $f$. At $p$ all zero the mask vanishes, unlike every displayed completion at $X$ all ones.

Consequently a polynomial bound at **either** cut would require $`c-C(B)=O(L/\log L)`$ on the rows where it is asserted, by choosing the largest permitted $s$. This is a necessary condition only. For $`\beta=1`$ one has $B=G$, so this particular test cannot disprove sparsity there.

## An exact source with a large gap

Take $`\beta=0`$. Suppose $h$ coordinates of $p$ are ignored throughout $y=0$. Set $h-1$ of them to one successively and the last one to zero. At each step the coordinate matters at $y=1$ with final $Z$ and all other $p$ bits one. The marker and a nonfinal zero keep the restriction nonconstant. Every restriction removes at least one gate reading that input, even in a shared circuit. The remaining function is $B$. Hence $`C(B)\le c-h`$. The same argument applies to every legal core with this independence, including any selected by a point path.

Here is one way to arrange the hypothesis. Use the source's field parameter $`q=2^{\lfloor(\log_2(\epsilon SL/8))/2\rfloor}`$ and $`h=\log_2 q`$, so $`h\sim L/2`$ and $`a\sim L`$. Choose low coefficients first in the field evaluation. Take the event that

1. the $`q^2`$ seed bits $U$ are all equal, and
2. the $`2^a`$-entry string consisting of leading zeros followed by $u$ is constant within each aligned block of $q$ entries.

All choices of $A$ work. The marker, designated data, string and zeros now ignore the low $h$ bits of $p$ at $y=0$. The exact event probability under the source is

```math
2^{1-q^2}\, 2^{\lfloor m/q\rfloor-m}=2^{-\Theta(SL)}.
```

Only full blocks in the payload can be chosen freely. A partially padded block is forced to zero. In fact ignoring these particular low bits in the data region requires the constant seed under this coefficient convention. At fixed higher address the output must agree for every field point $x$. Constant polynomials force equality across $x$ in each column of $U$, and affine polynomials of slope one force agreement across columns. Both polynomial families occur because the leading-zero region has room for two full free coefficients. Even ignoring **one** arbitrary $p$ bit on the padded payload has probability at most $`a2^{-m/2}`$, by pairing addresses and taking a union bound. The construction gives no lower bound of this magnitude on the number of completions of typical rows.

### What choice is made at saturation?

Start exactly as in [the cheap starting circuit](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation). In the region with $y=0$ and $Z$ starting with $10$, use the same one-gate substitutions on $`r_1,r_2`$, testing points of the **remaining** $`d-2+a-h`$ address bits. Each addition now fills an entire cylinder over the low $h$ bits. From $`r_1\lor F`$ substitute $`r_1\gets r_1\lor r_2`$, append the literals of the point to $`r_2`$ and finally set $`r_2`$ to one. A negative literal uses negation, OR and negation in successive substitutions. Each step adds at most one gate to the previous minimum by feeding the new wire to every pin. The protected regions do not read either input. Every intermediate table still ignores the chosen bits at $y=0$.

The initial cost is below $c$ by the source's synthesis bound. There are $`2^{2^{d-2+a-h}}`$ different endpoints, as seen with $`r_1=0`$. The exponent $`N/(4Rq)`$ dominates $SL$ since $`R\le32S^{1/4}`$, $`q=O(\sqrt{SL})`$ and $`\mu\lt1/8`$. Some endpoint therefore exceeds $c$. Stop immediately before the first strict crossing to get cost **exactly** $c$. Use a fixed enumeration to make the choice before any machine. Outside the event use the original source's choices. All data requirements and the proof of its displayed labels survive unchanged. With $`s=\lfloor(h-2)/2\rfloor`$ equation (4) now gives $`2^{\Omega(L\log L)}=S^{\Omega(\log L)}`$.

This specifies the freedom used in the counterexample. Each completed cylinder can be expanded into $q$ individual point additions with the same endpoint. The final substitution of one for the auxiliary bit cannot increase minimum cost, since it is a restriction. Thus the upward crossing is either the introduction of that bit or a literal substitution. Do the retained literals first in a full point test, followed by the omitted ones. This reproduces the **same predecessor and the same upward crossing** somewhere on an individual-point path. The path can still finish at the original hard endpoint. **Being first need not survive expansion.** No bound on the intermediate costs of the previously expanded cylinders was used. During a partially filled cylinder the low bits can matter. The statement about a given core requires only the gap in (4). No claim of that gap for all first-crossing predecessors is made.

## Reproduction and scope

[The Lean extension](Masks.lean) imports [SOURCE's circuit traces](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/Loss.lean). `expose` recovers a shorter trace for the repeated cofactor from the exceptional corner under a primary-input reordering. `appendClauses`, `insert`, `charge` and `count` check the mask construction, selected inputs and gate ledger. `agree` and `probe` check preservation and the distinguishing evaluation. The finite indexing of the maps, realization of the address assignments, reordering and reintroduction of primary coordinates, choice of exact core, probabilities and asymptotics are hand arguments. With the repository's Lean 4.19.0, warnings fatal and trust zero, the seven declarations use at most `propext`, `Classical.choice` and `Quot.sound`.

[Finite tests](probe.py) examine 64 full words at six payload coordinates, 512 map probes, all 65,536 seeds of a four-element field, padded strings of lengths one through twelve, and 16 large parameter checks with exact integers. Expanding the thin paths gives 1,024 matching endpoints but 3,072 intermediate blocks sensitive to low bits. These tests do not compute the minimum sizes of the large cores.

```sh
q=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual
python3 -B "$q/proofs.py"
python3 -B "$q/probe.py"
node graph/github_math.cjs "$q/masks.md"
```

This is a same-author extension of [the residual list criterion](https://github.com/amcnamara/research-complexity/blob/0a3663823faa4cd2fe02b04beab5d23f4f511fb8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale/lists.md). Independent review and priority are open.
