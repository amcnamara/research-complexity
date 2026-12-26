# Address changes forced at the two promised weights

The result below prices **physical ports**. It permits a port to give a different address on each input and a shared gate to be used on arbitrarily many paths. There is no bound on how many different deletion sets are used across the domain. The test at the upper weight concerns simultaneous address signals on **yes** inputs. This is a method hypothesis, separate from output soundness on upper no inputs.

## Interface and result

Take the [fixed seed, weights and depth rules](cap.md#the-claim), $`L/\tau\le d\le K L`$ for fixed $K$. Write $`P_*\ge n`$ for the price and $`H=\log P_*`$. In particular count all binary gates once, including the positive address computation, evaluators, union gates, guards, choices, error corrections and wiring logic. Wires, constants and fan-out are free. Permit up to $`P_*`$ physical input ports to the residual computations. A port can be a tuple of existing wires. A call on a different tuple needs its own input binding. Pay for any additional gates even when both calls use the same function. Allow up to $`P_*`$ signed sources per residual of size at most $`P_*`$ each, as in [the explanation test](cap.md#what-counts-as-a-step). These last allowances are individual bounds for the obstruction. An actual construction must fit its total circuit budget.

At a port $j$ there are $`r_j\le m^{K_0}`$ pairs of positive wires, for a fixed $`K_0`$. For example, the address can give one pair per deletion bit. Each pair says which of the values zero and one are supported. Write $00$ for a hole and $11$ for a conflict. A complete code chooses one supported value from each pair. A fixed decoder at the port maps a code to a cumulative set $W$ or to an invalid symbol. We even allow arbitrary decoding for this count. A legitimate explanation at $X$ can use a different supported code at every occurrence of $j$. No common semantic choice is required across occurrences, and some ports may never be used. But every cumulative set it relies on, except the empty root, must have such a code somewhere on the **same** input $X$. Arbitrary addressing of continuations by the preceding path is allowed within these conditions.

Let $b$ bound the number of holes at any one port on any weight $p$ yes and $g$ bound the number of conflicts at any one port on any weight $p+d$ yes. Measure the wires also at idle ports. An unused port can present a complete dummy word. If every weight $p$ yes has the specified explanation, then for a fixed positive constant,

```math
\big(\tau+\log(1+2b+g)\big) H\,2^{H/d}=\Omega(c).
\qquad (1)
```

Two consequences hold at a fixed polynomial price $`P_*\le n^C`$.

* If $`d=\Theta(L)`$, some port needs $`2^{\Omega(\sqrt{\lambda})}`$ holes or conflicts on one input at its respective endpoint. With complete pairs on low yes inputs this forces that many conflicts at an upper yes. If all binary choices at a port are counted, $g'$ conflicts with no holes support $`2^{g'}`$ different words simultaneously. A polynomial bound on this number gives $`g'=O(L)`$, which by itself is **too weak** to imply a contradiction. A bounded number, or even $`2^{\lambda^{O(1)}}`$ words, suffices for the obstruction with complete low pairs.
* If $`b+g\le \lambda^{O(1)}`$, then $`d\le(2C+o(1))L/\tau`$. More generally $`\log(1+2b+g)\le\lambda^{1/2-\nu}`$ for fixed $`0\lt\nu\lt1/2`$ gives $`d\le(C/\nu+o(1))L/\tau`$. In both cases depth $`\Theta(L)`$ costs $`2^{\Omega(L\tau)}`$.

The growing base in the first bullet is in terms of the seed length. In particular $`2^{\Omega(\sqrt\lambda)}`$ is much smaller than $L$. Counting conflicts and counting coexisting binary strings are different measures. If legality or later cancellation discards almost all those strings, a cap on the number of **legal** strings gives no such bound on $g$.

## Proof

Set $`\omega=\lceil\log(1+2b+g)+8\tau\rceil`$. If $`\omega\gt\sqrt\lambda`$, (1) follows from $`H\ge L`$ and $`c=\Theta(L\sqrt\lambda)`$. Otherwise choose $t,F$ as in [the hard set of inputs](cap.md). All arguments below take place after fixing $F$.

**A short walk.** For $`X,X'\in\mathcal X_F`$, choose witnessing images $`S\subseteq X`$, $`S'\subseteq X'`$. Eventually $`2k\le t`$, so some word $Z$ of weight $p$ contains $`F\cup S\cup S'`$. From $X$ to $Z$ replace at most $d$ ones by as many missing positions of $Z$ at each step. The common pins and $S$ survive. Continue from $Z$ to $X'$ retaining the pins and $S'$. This gives at most $`2\lceil t/d\rceil`$ steps on yes words. A consecutive pair lies below a common word of weight $p+d$ by extending its union. That word is also a yes.

**Variation at one port.** Assign any supported bit at a nonempty pair and fill a hole arbitrarily. If two such completions on consecutive low words disagree at coordinate $i$, either one end had a hole there or both values reach $i$ on the common upper input by positivity. Hence their Hamming distance is at most $2b+g$. This includes unused ports and arbitrary choices when both values are present. The same bound holds directly on a single input using any upper extension. Fix one completed word at a reference low input for each port. By the triangle inequality every possible code is within radius

```math
R=(1+2\lceil t/d\rceil)(2b+g)
\qquad (2)
```

of its reference word. Even if the physical circuits share every possible subgate, the wires read at a fixed input cannot change with a path through the circuit.

**Number of descriptions on this set of inputs.** Each ball has at most $`(1+m^{K_0})^R`$ words, by listing changed positions and padding the list. Moreover $`2b+g\le 2^\omega/\lambda^8`$ and $`t/d\to\infty`$. Therefore

```math
R\log(1+m^{K_0})
=O_{K_0}\left(\frac{m}{d\lambda^7}\right)=o(d),
```

using $`m=\Theta(L^2\lambda^3)`$ and $`d\ge L/\tau`$. Taking the union over ports and the empty set costs log at most $`H+o(d)`$. For this $F$ we now have fixed lists of masks and implementations, irrespective of the actual choices. Use [equation (1) of the pinned proof](cap.md#the-claim) at $`H'=H+o(d)`$. Since $`d\le KL`$ and $`H\ge L`$, replacing $H'$ by $H$ changes the bound by a factor tending to one. This proves (1). Taking logs with $`H\le CL`$ gives the two bullets. For the price conclusion at $`d\ge\alpha L`$, take $`H\le(\alpha\nu/2)L\tau`$ and observe that $`\lambda^{1/2-\nu}H 2^{H/d}=o(c)`$.

**Partial domains.** There is a version counting only active uses. At each port restrict low words to those where some complete code is used. Connect two such words if they fit below one upper input. If there are at most $A$ components on the pinned set and each has diameter at most $D$ in this graph, the same proof gives log list size at most

```math
1+H+\log A+(D+1)g\log(1+m^{K_0}) .
```

Count conflicts only at common extensions for those edges and at an upper extension of each isolated vertex. Compare one reference per component. This version allows completely silent ports away from the active words. A fragmented active domain can make the estimate ineffective. Connectivity for the whole low yes set does not prove connectivity after restriction to a port.

## Two controls

**Changing the side of the promise.** On the easy function $`f(x)=x_1`$ take zero and one rails at $i$ to be

```math
[|x\setminus\{i\}|\ge p],\qquad x_i\land x_1 .
```

On low yes words they encode the whole input without holes or conflicts. On upper no words they give the unique all-zero address. Nevertheless every upper yes has $p+d$ conflicting pairs. These positive wires cost $O(m^3)$ even buying an independent quadratic threshold table per omission. Thus correctness and unambiguous addresses on upper no words alone do not give the upper yes condition in (1).

**Wrong debit for inconsistent negative inputs.** There is a false proof rule that already admits cheap explanations on the actual seed. Suppose a present position used negatively can count toward $d$ simply because the child deletes it. For $`d=\Theta(L)`$ buy a list of $`O(m)a^{-d}`$ sets $D$ of size $d$ such that every $p$-set $X$ and every witness $`S\subseteq X`$ have some $`D\subseteq X\setminus S`$. A random $D$ succeeds on a fixed pair with probability at least $`((p-k-d)/m)^d\ge a^d`$. A union bound over at most $4^m$ pairs suffices. Fix an order in each set and use all prefixes. This is a polynomial list.

At each step with next position $i$, augment an exact signed seed source by $`z_i\land N_i`$ in OR, where $`N_i`$ is the negative input at $i$. The augmentation vanishes on complementary signs. Feed just this negative wire the child's answer and the other negative inputs zero. Use a terminal accepting weight above $p-d$ unconditionally, agreeing with the residual seed at $p-d$ and zero below. The terminal is positive by the weight guard and the omission thresholds at $p-d$ on an exact signed source, with an OR for greater weights. On a weight $p$ yes, a suitable $D$ retains a witness through every deletion. Each visited contradiction term succeeds, using a single **incorrect** negative. Under the wrong rule they give $d$ purported steps with a true terminal.

The OR over the list has size at most $`O(m)a^{-d}(d+1)(2s+O(m^3))`$ for ordinary seed size $s$. On an upper no containing a listed $D$, the terminal weight is $p$, so the whole path accepts in error. Such a no exists even for any one fixed $D$. A uniform extension of $D$ to weight $p+d$ has seed acceptance probability at most $`m^c(4a)^{k/2-d}=o(1)`$. The discrepancy is precisely the extra unit of gap charged without a difference between the two deletions. In [the stated rule](cap.md#what-counts-as-a-step) this path earns zero progress. The example also explains why one must specify how contradictions are resolved in an upper construction.

## Verification

Run the following from the repository root.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed
python3 -B "$p/variation.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Variation.lean")
```

[Variation.lean](Variation.lean) checks the single-coordinate implication, local cost, triangle inequality and path bound with arbitrary fillings. Extend a finite walk constantly for the lemma on natural indices. The four Lean 4.19.0 axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The witness walk, volume, probability and circuit arguments remain hand proofs.

[The replay](variation.py) checks 58 one-coordinate cases and 8,836 pairs connected by 19,142 steps using positive rails. The controls include 456 low encodings, 521 upper no and 759 upper yes words, with 3,554 erroneous accepting paths under the wrong debit. The controls use small increasing functions. They test the local rules, with no claim about asymptotic hardness from the data.
