# Preserving two completed functions can cost twice the individual cap

**PRIOR · candidate comparison.** On the [frozen ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) let $P=16v$, $H=\lceil\log_2 P\rceil$ and $S=P^8$. For every sufficiently large order there are two increasing total Boolean functions, each an exact separator of **both** closures, with these properties.

* Each has a circuit of size at most $S$ with at most $H-16$ NOTs.
* For the **same pair**, computing their exact AND on the whole cube and computing their exact OR on the whole cube each require at least $`(2-o(1))S`$ gates, even with unrestricted NOTs. Returning both bits also costs at least this much. All three tasks admit size $`2S+1`$ with at most $H-16$ NOTs.
* If the final answer is required only on the two closures, a single circuit of size $`O(P^6)`$ with that same NOT allowance suffices.

Thus two **individual** size allowances cannot imply a single equal allowance for exact composition. Even a fixed fraction strictly above one half of $P^8$ per component can fail. The example has a shared NOT computation from the start. It isolates the price of preserving prescribed values on free inputs. It says nothing against a better realization of a given joint network of size $S$, or against a cheaper separator after redesign.

## A place to prescribe independent answers

Lift2 already used [a free interval and two positive guards](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/extension.md#an-interval-where-both-answers-are-free) on $`15(v-5)`$ ports to force parallel inversions for one prescribed extension. See also its [single-output control](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/obstruction.md#separate-control-for-a-single-whole-cube-answer). Below it suffices to freeze three vertices. The further step is to count pairs of increasing tables with recoverable parts through **each** Boolean combination, charging total physical size even with unlimited inversions.

Use the [Lift2 convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), including the matching and the singleton charge at the first core vertex. Supersets of a coherent edge-address assignment must be accepted. Subsets of one word passing the local parity equations for shared two-entry edge tables must be rejected. Charge binary AND, binary OR and unary NOT once per physical gate including input NOTs. Inputs, constants, wires, fan-out and depth are free. Circuits are deterministic, nonuniform and exact.

Take the increasing function $F$ equal to one precisely outside the negative closure. The [split review](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) supplies its cost. Use the width-four grouped separator at size $`O(P^6)`$ after the local hull map of $434v$ binary gates. This costs $`O(P^6)`$ in all with at most $H-16$ NOTs. This is the only input specific to the ordered construction. No lower-bound premise enters.

Enlarge [Lift2's three-tuple example](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#separate-directly-on-the-boundary) to an interval $[L,U]$. At a vertex choose two incident edges. At that vertex both endpoints of the interval allow exactly the two corresponding unit tuples and their sum. At the two distinct neighbors along those edges both allow just zero. Elsewhere $L$ permits only zero and $U$ permits everything.

1. No coherent assignment fits in $U$. Both chosen bits are forced to zero at the neighbors, and every allowed central tuple has one of them set.
2. No table word covers $L$. At the center a local test is an affine equation over the binary field. Adding the three equations on the allowed tuples gives the equation at zero. The zero tuple is already present elsewhere. Summing the zero-tuple equations counts each edge twice and gives the impossible odd total charge.
3. The interval therefore consists entirely of free inputs, with $`15(v-3)`$ independent ports. This construction works on any simple four-regular graph of odd charge.

Write $`A=[x\ge L]`$ and $`J=[x\not\le U]`$. These are a conjunction of $v+2$ inputs and a disjunction of $43$ inputs respectively. For any monotone circuit $f$ on the free positions take

```math
 C_f=(A\land f)\lor(J\land F).
```

On a positive $J=F=1$, on a negative $A=F=0$, and inside the interval $A=1$ and $J=0$. The result is increasing and agrees with $f$ throughout the interval. Charge $v+46$ binary gates beyond $F$ and $f$. Reuse $F,A,J$ between the two outputs.

## Counting choices at the physical price

All logs below are binary. More generally let $`S=\lfloor\lambda P^a\rfloor`$ for any fixed $a\gt6$ and $\lambda\gt0$. Put

```math
 d=\lceil\log S\rceil,\qquad m=\lfloor S/(d+10)\rfloor,\qquad r=\lceil\log m\rceil.
```

Use two disjoint blocks of $4r$ free ports each. They fit eventually. For **one** block take two banks of $r$ pairs of input wires. A codeword for an index sets one wire of each pair high according to its digits. The pair contains independent ports, so no complemented input is free. In each bank form the $m$ positive terms for indices zero through $m-1$ by conjoining the chosen wires. On a codeword exactly the matching term is true. Sharing conjunctions of prefixes costs less than $`2^{r+1}\le4m`$ gates per bank for large $m$.

Call the two sets of terms $`u_i,v_j`$. For each $i$ independently choose a $d$-element subset $`D_i`$ of the $m$ indices, and form

```math
 f_D=\bigvee_i\left(u_i\land\bigvee_{j\in D_i}v_j\right).
```

The remaining bill is $`m(d-1)+m+(m-1)`$ binary gates. Thus $`f_D`$ costs less than $m(d+9)$, leaving at least $m$ gates for the common computation and wrapper, enough since $`P^6=o(m)`$. No NOTs enter the table. Reading two codewords recovers membership of any $j$ in any $`D_i`$. All functions are zero at all zeros and one at all ones. There are $`M=\left(\binom{m}{d}\right)^m`$ distinct functions, with

```math
 \log M\ge md(\log m-\log d)\ge S\big(\log S-2\log\log S-O(1)\big).
```

Indeed $`\binom md\ge(m/d)^d`$ by comparing the factors, $`md=S(1-O(1/d))`$ and $`\log m=\log S-\log d-O(1)`$.

Choose a table independently for each block. The whole-cube AND determines **both** choices by restricting to the interval and setting the other block to all ones. For OR use all zeros. Each operation separately gives $M^2$ distinct answers.

## A single hard pair for both operations

For the classical counting argument see [Jukna, Lemma 1.12 and Theorems 1.14–1.15](https://web.vu.lt/mif/s.jukna/boolean/chapter1.pdf). Here is an encoding for our precise price. Traverse the output cone in depth-first order starting at the output, with fixed order on the two pins. On first visiting a gate record its type and visit its arguments. Otherwise record a reference to a port, constant or previously numbered gate. The visit number among newly encountered gates gives the label. With at most $T$ gates there are at most $`2T+1`$ tokens, at most $T+1$ of them references, since each binary gate contributes one extra leaf and each unary gate none. A token needs two bits for the three types or reference. Use a separate array of reference indices with $`\lceil\log(P+T+2)\rceil`$ bits per entry. Both arrays can be padded since a full traversal is self-delimiting. This counts even circuits sharing arbitrary subgraphs.

Hence the number of functions of size at most $T$ is bounded by $`2^{B(T)}`$, where

```math
 B(T)=2(2T+1)+(T+1)\lceil\log(P+T+2)\rceil.
```

At most $`2\cdot2^{B(T)}`$ pairs have **either** aggregate this cheap. Take $`T=\lfloor(2-12\lceil\log d\rceil/d)S\rfloor`$. Then $`B(T)\le 2S\log S-12S\log\log S+O(S)`$, so $`1+B(T)\lt2\log M`$ eventually. Some pair avoids both short descriptions. Adding one AND to a two-output network proves the joint lower bound to within one gate. Conversely sharing the common part and paying one final gate proves the upper bound. For $a=8$ and $`1/2\lt\lambda\le1`$ the lower bound exceeds $P^8$ eventually. Any fixed positive increase of the degree absorbs this factor.

The table choices are existential, with no explicit hard family asserted. The deduction combines Shannon counting with a free interval on this promise and the low-cost increasing completion. The conclusion concerns this constructed pair. Independent verification belongs to CHECK. Priority remains open.

## Checks

[Gap.lean](Gap.lean) checks the wrapper truth conditions, recovery of the table pair given the face identities and neutral probes, and simultaneous avoidance given a finite description space satisfying the cardinality inequality. At trust zero `#print axioms` reports `propext` for `promised` and `inside`, adds `Quot.sound` for `recover`, and also `Classical.choice` for `hardPair`. The graph realization, gates, encoding and asymptotics are by hand.

[check.py](check.py) checks the local parity identity, free coordinates, all $729$ ordered pairs of three-row tables with two entries per row, and the integer counting inequalities for $`P=2^h`$ with $`h\in\{16,32,64,128,256\}`$ at degree eight. These sample sizes test arithmetic only. No finite threshold for the cost of $F$ is inferred.

Replay with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prior
python3 -B "$d/check.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean && "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/Gap.lean"
)
```
