# The same-length comparison

[The equivariant law](law.md) recovers ordinary separator size up to a constant at the **same** printed length. With the full promised domain, locality two, $`m=2^w`$ and $`w\to\infty`$,

```math
(2-o(1))N\le H_N\le C_N\le (10+o(1))H_N. \qquad (3)
```

The two lower estimates on directed size still hold if the witness may choose a different order on every row. The upper estimate uses a single circuit for all orders. The coefficient ten is an upper estimate on the loss. The linear lower bound does not imply superpolynomial growth.

## Correcting the exceptional rows

Let the passing circuit have $s$ gates. Its ordinary output $A$ is already correct except possibly on the probe set $T$ and at most $`k=\lfloor s/(m+1)\rfloor`$ other words, by [the mark count](law.md#individual-versus-simultaneous-errors). The following calculation would also work for arbitrary labels off $T$.

Take a batch of $t$ distinct $N$-bit exceptional words $`X_j`$. Group input positions $i$ by their pattern $`p=(X_j(i))_j`$. For each of the $`2^t`$ possible patterns make two wires testing that all the inputs in its group are one and that all are zero. Use AND and negated OR. Even an empty group contributes two true tests. The cost over all groups is at most $`2N+2^t`$. A point indicator for $`X_j`$ is the conjunction over groups of the tests selected by $`p_j`$. This gives **all** point indicators for at most

```math
2N+(t+1)2^t
```

gates. This grouping is classical. Compare [Finikov, 1957, pp. 247–248](https://www.mathnet.ru/eng/dan22158) and [Red'kin, 2004, pp. 21–22, 29–30](https://www.mathnet.ru/eng/dm172). Here we retain every equality wire. Overwrite the running answer with one or zero on each point, using OR or AND with a negated indicator, at most two extra gates per point. Choosing the corrections and their values is nonuniform. These are constants in a size proof. No labels are consulted by the gate law.

Let $`b=\lfloor\log_2 N-2\log_2\log_2 N\rfloor`$. Each batch of at most $b$ words costs at most $`(2+o(1))N`$ gates including the overwrites, with the little-oh uniform over batches. There are at most $`1+s/(b(m+1))`$ batches. On $T$ all predecessor tables are zero. On the entire promised slice where every predecessor table is zero, the unique edge is from the origin to $`S(0)`$. The first truth entry of the colour successor is therefore correct. Override the result on that slice with this bit using at most $`4m+4`$ gates for testing the $`4m`$ predecessor table bits and selecting. This guard handles every probe and introduces no errors elsewhere.

Since $`b/w\to1`$ and $`N/(b(m+1))\to4`$, the price is

```math
C_N \le s+(2+o(1))N\left(1+\frac{s}{b(m+1)}\right)+4m+4
    \le (9+o(1))s+(2+o(1))N. \qquad (4)
```

In particular this step corrects an arbitrary shared DAG. It does not simulate a gate on a table of Boolean columns. Neither pointwise coverage nor a large set of possible state values alone would give (4).

## Why a passing circuit still pays twice the printed length

We extend the [sensitivity and restriction arguments](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md) to the exceptions allowed here, at every sufficiently large width. We may assume $`s\lt 2N`$, giving only $`O(w)`$ outside errors.

**All name bits must still reach the output.** There are $`W=4mw`$ of them. For each bit the two [single-name examples](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#all-name-positions-matter) give a pair differing only on that bit with opposite answers and with nonzero predecessor proposal. For clarity, choose two addresses $`a,a'`$ differing in the specified bit outside colour and the tested output coordinate. Use the selected address in its requested slot, and a separate dummy $d$ in the other. The tested predicate is the selected input AND the negated dummy. Other unmentioned records are zero.

* To vary predecessor output $i$, put the predicate there and set $`S_a=x_i`$. If $`i\ne0`$ take $`S_i=1,S_0=x_i`$. If $`i=0`$ take $`S_0=\neg x_0`$.
* To vary successor output $j$, put the predicate there and take $`i=a`$, $`S_i=1,P_i=y_j`$. If $`j\ne0`$, set $`S_0=x_i`$.

Here $d$ also avoids the addresses, colour and tested coordinate. In both cases only the source and $`e_i`$ are possible tails. The first head is $`e_i`$, whose outgoing edge exists precisely with the choice $a$, and that edge changes colour. Thus the free mixed answers do not enter this test.

Choose one more unused coordinate $h$ and vary $`S_h=x_\ell`$ over the $`m-O(1)`$ choices of fresh $`\ell`$. No predecessor reads $h$, and the new output vanishes on both possible tails. This yields disjoint pairs for the chosen bit, all outside $T$. Some pair survives the exceptions. The ordinary answer must therefore depend on this input. This holds separately at every bit, so all $W$ name bits feed its output cone.

**One full parity restriction survives.** Take $`r=w-\lceil\log_2 w\rceil-1`$, $`q=2^r`$ and $`p=m-2-q`$. Use colour $c$, a phase $u$, $q$ data coordinates $z$ at aligned addresses $`[q,2q)`$ and $p$ flags $y$. Let $`D_*`$ be the truth table of parity on $r$ bits, used as a fixed data word. For independent $r$-bit names $`a_j,b_j`$ within that block use the [two-local restriction](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md),

```math
\begin{aligned}
 S(c,u,z,y)&=(u,\neg u,D_*,(z_{a_j}\land\neg y_j)_j),\\[0pt]
 P(c,u,z,y)&=(0,c,cD_*,(z_{b_j}\land y_j)_j).
\end{aligned}
```

Every word is outside $T$ by its phase predecessor. The tail equations require $`c=0,z=uD_*`$ and $`y_j=D_*(b_j)\land uD_*(a_j)\land\neg y_j`$. The origin has the unique possible additional tail as its head. That tail exists exactly when all flag products vanish at $`u=1`$, in which case the second head is red. Hence the forced answer is the conjunction of $`\neg D_*(a_j)\lor\neg D_*(b_j)`$.

Freeze the first pair to any even-parity first name and any second name. The resulting $`q^2/2`$ disjoint full subcubes exceed the number of exceptions. Choose one untouched cube. Its free bits form $`k'=2(p-1)`$ blocks and $`n=k'r`$ individual printed inputs. The ordinary answer is correct everywhere there. By [block elimination](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#restrict-any-separator-and-eliminate-physical-gates) it costs at least $`3n-2k'-1`$ binary AND and OR gates with free negations.

**Add the cost of the fixed inputs.** Push negations onto signed wires and retain the ordinary output cone. Mark the fixed terminals and recursively any gate with both parents marked. Each marked vertex feeds at least one gate. Counting marked parent positions, a gate with one or two marked parents contributes one plus another one if the gate itself is marked. Cancel the marked gates from this inequality. At least $`W-n`$ gates have a marked parent and disappear under restriction. Thus

```math
s\ge W-n+3n-2k'-1=W+2n-2k'-1=(2-o(1))N,
```

since $`W/N\to1`$, $`r/w\to1`$, $`p/m\to1`$ and $`n/N\to1/2`$. Together with (4) and the ordinary upper bound, this proves (3).

## Scope and checks

The padding in (1) is dispensable for (3). No row contains an extra field used by the gate rule. In particular the phase and flags above occur only within an adversarial restriction for the lower bound. Any nonuniform separator on the whole domain has to handle those rows. They occupy only a subfamily, and that subfamily itself admits linear circuits. A proof that $`H_N`$ grows faster than every polynomial along a sequence would suffice for the unrestricted obligation. Equation (3) leaves that proof open.

[Batch.lean](Batch.lean) formalizes the shared construction of every point indicator in one batch on the full Boolean cube, including the gate count. Its wire bank exposes all previous outputs. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `regroup` and `batch`. The selection of batches, overwrites, guard, asymptotic estimates, sensitivity amplification and application of block elimination are hand arguments. Use the [same setup](law.md#proof-coverage) with `Batch.lean` and run

```sh
python3 -B "$here/probes.py"
```

[probes.py](probes.py) implements the actual rule on a closed test domain with $`m=4,N=85`$. It constructs all $139$ probes and $26$ outside controls, evaluates the mutual graphs, tests all six noncolour renamings and verifies that transporting a raw name bit can leave the set of signed terminals. Each outside control is reached by a $73$-gate chain. The $`12{,}252`$ gate and permutation checks include all intermediate chain states, repeated parents, complements and seeded malformed inputs. The controls include both fully symmetric prints, a second pair of endpoints and four disconnected cycles for each colour. A mixed control stays mixed under all renamings and is excluded from answer checks. These are finite tests of the hand argument. They do not sample arbitrary large circuits or verify asymptotic constants.
