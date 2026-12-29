# Charge by genuine uses even when many target coordinates are never read

Take the [two-edge cube](physical.md) with $`k=\Theta(\log m)`$, keeping all $qk+n$ variables independent until the marked set is chosen. Put $`W=m\log_2(m+1)`$. For each map $D$ in $`\{F,G\}`$ let $`c_{D,j}(x)`$ count occurrences of target name $j$ in the list on print $x$. Use

```math
 R_D=\max_x\sum_j c_{D,j}(x),\qquad
 B_D=\sum_j \max_x c_{D,j}(x),\qquad
 \phi(z)=(1+z)\log_2(2+z).
```

The maxima are on this cube. $`R_D`$ measures simultaneous physical reads. $`B_D`$ permits a different maximizing print for each coordinate. In particular $`R_D\le B_D\le 3M`$ under the joint cap. If only $U$ coordinates can ever be named across the cube, the last bound is $3U$. A peak joint count $`R=\max_x\sum_j(c_{F,j}(x)+c_{G,j}(x))`$ obeys $`R_F+R_G\le 2R`$. Neither $R$ nor $`B_D`$ counts occurrences of old literals in the printed description.

For any constant $`\eta\gt 0`$, mark at most $`\eta mk`$ old variables. After any fixing of the marked variables and any further restriction leaving only address bits free, the signed endpoint tensor on any $`t\le m`$ specified readable positions has trivalent volume over any field at most

```math
             O_\eta\left(W+\sum_{D\in\{F,G\}} R_D\phi(B_D/W)\right).             \qquad (5)
```

The topology is fixed on the remaining cube. The implicit constant also depends on the fixed header convention and the lower constant in $`k=\Theta(\log m)`$. This is a restriction statement for literal projections. No compression premise enters (5).

## Controlling every argument

Use the field argument of [the parent restriction](../bit-variable-projection/restriction.md) at `4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b` separately on the lists. Let $a$ be a constant bound on activation header bits per argument. A real name has a unique binary string. An inactive slot has a unique null code unless a local header disables it, in which case ignored strings are allowed. Invalid active names are excluded since every print in the cube is legal. Keep only fields active somewhere. Each is active on a fraction at least $`2^{-a-1}`$ of the cube. Match the header of a witness and, if necessary, one bit distinguishing the name from null. Thus there are at most $`2^{a+1}R_D`$ such fields for list $D$.

Count the distinct free variables of a field, including its local activation. In any subcollection let $`r_i`$ count those private to field $i$. Freeze all shared variables at random fair bits. Field $i$ can attain in expectation at least $`2^{r_i-2a-1}`$ genuine names using its private bits. Indeed, shared header variables match an active witness with probability at least $`2^{-a}`$. Match the private header variables as well. Each remaining private variable in the address occurs literally, giving distinct strings. At most one string is null. With no private address variables left, matching one shared bit suffices if the header alone does not ensure a real name.

For each fixed choice of shared bits, all fields capable of the same genuine name $j$ can realize it simultaneously, since their remaining variables are private. Their number is at most $`\max_x c_{D,j}(x)`$. Summing and averaging gives

```math
        \sum_i 2^{r_i}\le A_D,\qquad A_D=2^{2a+1} B_D.
```

Repeatedly delete a field with fewest private variables. With $i$ fields left, if this loses $`l_i`$ variables from the union then $`i2^{l_i}\le A_D`$. Every variable in the original union is lost exactly once. For $j$ fields and an integer $`s\ge1`$ their union size $L$ satisfies

```math
             L=\sum_{i=1}^j l_i
             \le js+\sum_{v>s}\left\lfloor A_D/2^v\right\rfloor
             \le js+\left\lfloor A_D/2^s\right\rfloor.
```

Now greedily add fields contributing at least $s+1$ new variables until none remain. For these $j$ fields, $`j(s+1)\le L`$, so $`j\le\lfloor A_D/2^s\rfloor`$ and

```math
                         L\le(s+1)\left\lfloor A_D/2^s\right\rfloor.
```

Mark that union. All fields then have at most $s$ unmarked variables. Compared with adding fields at threshold $2s$, this charges fewer switches when $`B_D/W`$ grows.

Choose $s$ separately for each map so $`(s+1)A_D/2^s\le\eta mk/2`$ and $`2^s=O_\eta(\phi(B_D/W))`$. For example with $`z=B_D/W`$, use $`s=\lceil\log_2(C\phi(z))\rceil`$ for sufficiently large constant $C$. The ratio $`(s+1)z/2^s`$ is $`O((1+\log C)/C)`$ uniformly in $z$, since $`s+1=O(1+\log C+\log(2+z))`$. Take the union of the two marked sets **before** choosing any value, including the table. A potentially active argument now has at most $`2^s`$ possible names. A binary multiplexer of size $`O(2^s)`$ retrieves its value, outputting zero on inactive branches. Its truth and activation tests and all uses of literals are charged.

## Summing out unobserved coordinates

After restriction, keep the set $I$ of all possible genuine names in both directions on the remaining cube, together with the selected label positions. Then

```math
                  |I|\le t+O_\eta\left(\sum_D R_D\phi(B_D/W)\right).
```

Evaluate just the rows in $I$ of each map, giving maps $f,g$ on $I$. Every row of each full map depends on the vertex only through $I$, even if its output is outside $I$. Hence both full compositions are constant over completions of any one word $w$ on $I$. For either fixed-point test there is exactly one full completion if the restricted test holds, and none otherwise. The two full completions can differ. This argument sums the two tests separately.

Write $L(w)$ for the selected labels, including any repetitions. The full nonzero signed mass at label $y$ is exactly

```math
       \sum_{w\in\{0,1\}^I}[L(w)=y]\,
       \left([f(g(w))=w]-[g(f(w))=w]+[w=0]\right).                 \qquad (6)
```

Indeed the full word zero has weight $-1$ and projects to zero. Restoring that one unit after summing over completions gives the last term. Excluding the shorter zero word instead can delete contributions of other full words. In (6) all support guarantees are inherited from the **full** endpoint sum. There is no assumption that the shortened maps form a valid instance.

Implement four restricted evaluations, all comparisons, a three-input weight tensor for the signed expression and equality trees for every repeated bit. Use the $t$ outputs as exterior bits and sum over each guessed bit once. A retained row costs constant overhead for truth and arity, plus the multiplexer costs already charged per field. There are $`O_\eta(R_D\phi(B_D/W))`$ such selector gates in each evaluation of $D$. No row outside $I$ needs an evaluation. Wires including exterior bits, pins and fork trees are covered by these bounds plus $O(W)$ for the inputs, proving (5).

[Prune.lean](Prune.lean) verifies the summation over dropped bits for arbitrary fixed complementary values, the arithmetic of the $s+1$ threshold and the separate read inequalities. The deletion tail bound is the one in [Freeze.lean](../bit-variable-projection/Freeze.lean) at the parent revision. The probabilistic and network arguments are by hand. In `python3 -B physical.py`, [576 synthetic comparisons](physical.py) including varying names, varying discarded outputs and repeated label positions all agree with (6). Dropping reduced zero instead fails on 132 of them.
