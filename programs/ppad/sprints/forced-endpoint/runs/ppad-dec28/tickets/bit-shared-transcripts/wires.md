# Charging the joint observation circuit

**Candidate for sharing.** Keep [the 48 prefix orders, printed path and tensor model](proof.md). One circuit of linear gate and wire size separates this family. Suppose on the single all-zero history the computation of its trits factors through a fixed number of layers of shared gates as defined below. For linear total wire count in those layers and $`t=o(r)`$, **every** binary leaf completion has rank $`2^{\Omega(r)}`$ at some edge of its chosen tree. This includes implementations that multiply previously computed sums, without computing individual pair products. For a single layer with constant communication per gate, polynomial bond requires at least

```math
\Omega\left(r\log_2\frac{r}{t+\log_2 r}\right)
```

input wires when $`t=o(r)`$. No cost is multiplied by fan-out or by the number of transcripts.

## What is computed and paid for

The $`\ell\le t`$ trits on this path are still the exact adaptive sums of functions of pairs of raw records, with no access to internal values. Freeze earlier answers to those on this path. Consider a joint computation that on the parameter cube evaluates these fixed queries. More generally its prescribed response vector need only pick out exactly the same reached set. Internal computations need not be quadratic. This is a semantic condition on the final responses, so the degree bound in [the mask argument](proof.md#every-completion-pays) still comes from the original probes.

The charged part is one directed acyclic graph of depth $d$, arbitrary fan-out and $W$ wires, from the raw inputs to a bank of values. Count incoming wires once at their receiving gates, even when that gate serves many later computations. There is no expansion of a gate into a formula. Constants are free. At the end grant arbitrary affine combinations over $`\mathbb F_3`$ of the entire bank, including inputs and earlier gate outputs, to produce the $`\ell`$ responses. In particular a whole additional network of ternary additions and scalar multiples after the bank may be shared at no cost in this lower bound. An explicit dense final matrix with $s$ bank values takes $`O(t(s+1))`$ trits and that many arithmetic operations by direct evaluation. The claim does not require that implementation.

For each charged gate with $q$ incoming wires require that **for every split** of its inputs two parties holding the separate parts can compute and both know the output by a fixed deterministic protocol of at most $`a\sqrt q`$ bits, for constant $a$. Public arguments are allowed. Gate values have a fixed finite alphabet with fixed trit coordinates. This includes every fixed bounded fan-in Boolean basis and arbitrary unweighted symmetric gates on a fixed alphabet. For the latter, send a histogram, using $`O(\log(q+1))`$ bits. Modular sums need only constant communication. This hypothesis excludes a gate that takes an arbitrary unbounded-arity truth table at unit gate cost. It does not impose a rank bound on any trit. A joint computation on one path can reuse results across all the probes. If the actual controller has such an implementation after specializing previous responses, the argument applies to it as well.

## How a short protocol gives rank

Start with the crossing consecutive pairs and choose groups as in [the prefix proof](proof.md#choosing-the-comparisons-after-seeing-the-probes). Suppose that after selecting $k$ groups, for each fixed mask, an exact deterministic protocol on the selected left and right words decides whether the transcript was reached. Let its cost be $c$ bits. No protocol for the bit itself is supplied. The protocol is only an analysis of the observations.

There are at least $`2^{k-4\ell}`$ reached diagonals for one pinned mask with the inactive pairs fixed equal. The accepted transcripts of the protocol partition its yes inputs into at most $`2^c`$ rectangles, since each successive message restricts just one party's input at a fixed history. The largest class of reached diagonals in a rectangle again supplies an actual identity. Thus

```math
\log_2 D+4t+c\ge k .
```

If both parties can evaluate the charged gates so that each output is known to one of them, with a publicly determined owner, they can handle the final affine combinations by exchanging one partial trit per response in one direction. The receiving party decides acceptance. For a rectangle partition we charge one further bit announcing the decision. This costs at most $`2t+1`$ bits besides the gate protocols.

## One layer and all dyadic scales

Suppose first that a bank of gates directly on input bits has split communication bounded by a constant $a$ per gate. An example is a product of two fixed linear forms over the ternary field, evaluated by exchanging the partial sums. Different gates can have overlapping input sets, and each output can be reused arbitrarily in the final trits. Shared computations **inside** the bank are treated in the next section.

Use a block size $`b=2^j`$. Put a forbidden pair between every two opposite-side data bits meeting at a gate with $`q\le b`$. The number of pairs is at most $`\sum_{q\le b} q^2`$, summing once per gate. After offset selection and deletion, each such gate has data from at most one side. The masks have been pinned before running the protocol. Exchange at most $a$ bits for each gate of larger fan-in. For $`P=6t+\log_2 D+2`$ the rank inequality therefore gives

```math
h \le bP + \sum_{q\le b} q^2/b + a\sum_{q>b} b .
```

Sum over $`b=1,2,4,\ldots`$ through $`h/(2P)`$. Each wire is charged a bounded total. A gate of fan-in $q$ contributes at most $`2q`$ in the first sum across scales and at most $`2aq`$ in the second. Each scale needs at least $`h/2`$ beyond $bP$. This proves the claimed logarithmic factor for one layer since $`h\ge r/576`$. In particular charging just one unit for a dense linear form irrespective of its input wires would change the result.

## Any fixed number of shared layers

Fix integers $`C,d,a\ge1`$ and suppose $`W\le Cr`$. Give each nonconstant gate a level from $1$ to $d$ above its predecessors. Wires may skip levels. We exhibit constants $M,b$ independent of $r$ such that

```math
\log_2 D+6t+2\ge r/(4608 b),
\qquad b=4096CM^2 .
```

The particular $M$ may vary with the circuit but has a uniform bound below. This proves the exponential price at sublinear depth. The gates may be redesigned at every length.

### Picking cutoffs without assuming a limit distribution

For level $j$ write $`w_j(s)`$ for the number of incoming wires at gates of fan-in strictly below $s$. These nondecreasing functions are bounded by $`B=Cr`$. Choose positive integers $`s_j`$ and put $`M_0=1`$, $`M_j=M_{j-1}s_j`$, $`M=M_d`$. Define

```math
K=4096Cd,\qquad b(M)=4096CM^2,\qquad H(M)=(8192aCb(M))^2 .
```

We need all levels simultaneously to satisfy

```math
K M_{j-1}\left(w_j(H(M))-w_j(s_j)\right)\le B .
```

Here is an explicit finite bound. With previous product $u$ and $p$ levels remaining, take $`R(0,u)=H(u)`$. For $`p\gt0`$ start with $`v_0=1`$ and set

```math
v_{i+1}=v_i+R(p-1,uv_i)+1,\qquad R(p,u)=v_{Ku}.
```

For the next level some $`i\lt Ku`$ satisfies $`Ku(w_j(v_{i+1})-w_j(v_i))\le B`$ by telescoping. Set $`s_j=v_i`$ and recurse with previous product $`uv_i`$. Induction gives $`H(M)\le R(p-1,uv_i)\lt v_{i+1}`$, proving the needed inequality by monotonicity. In particular $`H(M)\le R(d,1)`$. The large constant is independent of the number of data sites. [Wires.lean](Wires.lean) proves this simultaneous choice as `cutoffs` with general integer histograms and a general terminal bound. Its natural subtraction is harmless here since $`H(M)\ge M\ge s_j`$.

### Restrict once and simulate each gate once

At level $j$ call gates with $`q\lt s_j`$ small, those with $`s_j\le q\lt H(M)`$ intermediate and the rest large. Cut incoming wires to the large gates for purposes of **tracking dependencies only**, treating their outputs as public placeholders.

1. Process the levels in increasing order. For each intermediate gate, remove from the available data sites all its remaining data ancestors in this cut graph, fixing them to zero. A raw bit has at most one data ancestor. At any earlier level $i$, a small gate has at most $`M_i`$ remaining data ancestors by induction, an intermediate gate has none after its deletion, and a large placeholder has none. Thus at level $j$ the number deleted is at most $`M_{j-1}(w_j(H(M))-w_j(s_j))\le r/(4096d)`$. Sharing or repeated paths can only reduce the size of the union. All mask variables stay available.
2. Discard crossing consecutive pairs touching a deleted data bit. At least $`h'\ge r/576-r/4096\ge r/1152`$ remain. Put a forbidden pair between any opposite-side data ancestors of a single small gate in the cut graph. There are at most $`Cr M^2`$ such pairs since positive fan-in gates number at most $W$. Use block size $`b=b(M)`$ on the remaining crossing pairs. As $`b\ge 2CrM^2/h'`$, [offset selection](proof.md#choosing-the-comparisons-after-seeing-the-probes) leaves $`k\ge r/(2304b)-1`$ usable groups.
3. Pin all unused data and masks to zero, then apply mask survival. For the resulting fixed mask, evaluate the original graph in topological order. All prior large outputs are public. Every other gate has remaining data ancestors on at most one side in the cut graph, and that side can evaluate it locally. If an earlier value has no such ancestor it is public, since the mask, constants and large outputs are shared. The split of the arguments at each large gate is fixed by this graph. Run its protocol once and make its output public. This induction restores the cut wires without paying for paths.
4. The communication at large gates is bounded by $`\sum_{q\ge H(M)}a\sqrt q\le aCr/\sqrt{H(M)}=r/(8192b)`$. Add the $`2t+1`$ bits for final responses and acceptance. Substitution in the rank inequality proves the displayed price.

Neither the gate classification nor the order selection uses the eventual mask. In particular the numerous mask parameters do not have to be sent between the parties.

### Growing bounded fan-in depth

For fan-in at most two one can instead forbid all opposite-side ancestor pairs below each gate of a $d$-deep bank. There are at most $`W4^d`$ such pairs. On selected data all gates are then local, and only the final combinations need communication. The same bound with $`b=\max(1,\lceil 2W4^d/h\rceil)`$ gives

```math
(r+W4^d)(2+t+\log_2 D)=\Omega(r^2).
```

In particular for a linear-size bounded fan-in bank at polynomial bond, $`d\ge\frac12\log_2(r/(t+\log_2 r))-O(1)`$ when $`t=o(r)`$. This measures the depth of physical preprocessing **before** free linear mixing, independently of the adaptive trit count.

## Scope and checks

The [earlier all-cut rectangle obstruction](../bit-reached-rank/tests.md#no-large-fully-reached-rectangles-across-any-cut) at `dfb324f053c5abc5e8a2c25ee075e914b1bb98f7` applies to all fixed wirings, including the prefix family. Some sets of $`o(r)`$ dense probes admit only small complete rectangles. The proof above forces exponentially large complete rectangles on one path when the joint computation meets the wire conditions, **before** invoking any bound on $D$. Thus those dense probe systems themselves require superlinear wire count in this bounded-depth model. The argument does not charge the coefficients of an implicitly produced dense matrix as if they were separate multiplications.

The restrictions apply to the observation stage of a representation. A general Boolean separator can use different computations. The ordinary prefix circuit uses growing depth. A conversion that takes a circuit of size $s$ to $`(s+N)^{O(1)}`$ wires with unrestricted physical depth, $`t=o(r)`$ and polynomial bond is still outside this obstruction. The evidence uses the required bit only and leaves all mixed answers free.

Size-depth tradeoffs via graph structure also appear for encoders. [Drucker and Li, Theorem 1.2](https://arxiv.org/pdf/2402.00378#page=3), crediting Gál et al. and Pudlák, obtain an inverse-Ackermann depth lower bound for linear-wire good-code encoders, allowing arbitrary gates. See also the [published record](https://doi.org/10.1007/978-3-031-49193-1_30). A good code has many output bits at large minimum distance. Here we use no distance property of the observation vector. We choose and erase sites using the fan-in distributions and then communicate the surviving large gates. A bound for an encoder alone would not establish this result for a single promised bit.

The threshold selection is formalized. The wiring interpretation, simulated protocols, dyadic charge, and all asymptotic consequences are hand derivations. With the [same Lean and Mathlib versions](proof.md#formal-coverage), the report for `cutoffs` contained only `propext`, `Classical.choice` and `Quot.sound`.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-transcripts
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Wires.lean")
```
