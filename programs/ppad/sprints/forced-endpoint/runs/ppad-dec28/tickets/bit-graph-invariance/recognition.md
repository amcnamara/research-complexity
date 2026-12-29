# Recognizing the graph without an equivalence oracle

Consider the [reference graph](outputs.md#two-ordinary-maps) with its specified width and arbitrary **known** matrices, and any legal prefix with at most $`g_*`$ gates. We can decide deterministically in polynomial time whether its $S,P$ outputs agree on the entire cube with those of the reference. The algorithm reads the gate list. Even if the matrix has a very rare counterexample, no search for one is needed.

## Read the names from the outputs

Check that the $`g_*`$ designated nonraw output positions refer to distinct gates, hence bijectively to the whole prefix, and that the other positions use exactly their specified raw wires. This is necessary by [distinctness](outputs.md#why-changing-the-circuit-cannot-expose-another-wire). Each gate now has a name from its **output position**. That name determines a proposed Boolean function, independent of the way the gate was actually computed.

For each gate check the identity

```math
Y=\phi(X_1,X_2)
```

on **reference functions**, using the actual two references and truth table. A source can be raw, constant, or any named earlier gate. Neither source can be the target gate. The sources may coincide. The checks are necessary since every gate is observed. If they all hold, induction in the supplied topological order proves equality everywhere. The check concerns the maps alone, so an additional shared readout reference need not be used to infer a gate name.

## The two types of signal

Call the private-independent functions *core* signals. These include constants, raw nonprivate bits, steps 1–4 and the two output controls. For the other signals, including private raw bits, use the normalized polarity of the [distinctness proof](outputs.md#why-changing-the-circuit-cannot-expose-another-wire), absorbing changes of polarity in $`\phi`$. Such a signal is called a *tail* here. It has form

```math
Y=[u|_{I_Y}=u_*|_{I_Y}]\land K_Y,\qquad I_Y\ne\varnothing .
```

The private index set $`I_Y`$ lies among the $h,f$ bits and the condition $`K_Y`$ is satisfiable and independent of all private bits. The latter is a conjunction of literals on $c,r,a,F$ and possibly negative tag literals. The condition for a private raw bit is true. Every normalized tail vanishes if all private bits are off target.

## Two small enumerations

**Only core signals.** We can obtain the exact joint range of any fixed constant number of core signals. At $c=0$ the implemented gates of steps 1–4 are zero and the other signals use only raw bits, their negations or constants. At $c=1$ choose the $B$ values as independent variables and recover the tags in order. In these variables each operation result is a truth table of two free bits. A tag is the XOR of a free bit with a raw operand, a constant or an earlier table of two free bits. This last assertion uses the restriction on operands in step 3. In particular an earlier result need never be expanded recursively. Each requested signal therefore reads at most three free bits, plus raw data and the simple functions of steps 1–2.

For $s$ requested core signals retain the values of all free bits they read and clear the rest. Keep $c,r,a$. In $x$ retain each individually read bit and at most one witnessing term for each requested positive OR or pair, including a witness for $D=1$ when $F$ is needed. Each term uses at most two bits. Clearing the rest preserves false positive-literal disjunctions as well. Thus it suffices to enumerate $x$ and the free bits separately up to weight $3s$ each and reconstruct the actual tags. At $c=0$ use the same weight bounds directly on raw data and tags. This is polynomial for constant $s$ and gives the exact range even with additional requests for a fixed number of raw tags, controls or $F$.

**Only tails.** For up to three normalized tails it suffices to enumerate all controls, $x$ of weight at most two, and at most three deviations from $`u_*`$ in the entire padding. Preserve $F$ with a witness of size at most two for $D$ if necessary. From any proposed joint value keep one violated private or tag literal for each false conjunction that needs it. Resetting the rest to target values preserves every true conjunction. This enumeration also works with requests for $c$ or its complement or constants.

These two calculations use different coordinates. In general, constraining *all* the tags to zero while testing an arbitrary operation result can restore the full matrix computation. We avoid such a range query below.

## Mixed identities

Use the first enumeration for all-core identities, and the second for all-tail identities including constant operands. The remaining cases have direct decision procedures.

**Core target.** It cannot follow from two tails or from a tail and a constant, since it varies on the slice where all private bits are off target. With one tail and a nonconstant core input $X$, the same slice requires $Y$ to be a unary function of $X$ on **every** core assignment. Thus $X$ must be identical or complementary to $Y$. The first possibility is excluded by output distinctness and acyclicity. The only complementary pair among nonconstant core signals is $`c,\neg c`$. Indeed, at control zero all step gates vanish and vary at control one. Other raw bits vary at control zero, where $`P_c`$ is just $r$. Hence the only surviving case is covered by the second enumeration.

**Tail target with two core inputs.** Impossible by variation in a private bit while fixing the core at any assignment satisfying $`K_Y`$.

**Tail target with tail input $V$ and nonconstant core input $X$.** Put $V$ first in the table. Disabling all private bits forces $`\phi(0,0)=\phi(0,1)=0`$ since $X$ varies. Thus $Y$ implies $V$ and in particular $`K_Y`$ implies $`K_V`$ by setting all private bits on target. Also

```math
I_V=I_Y .
```

Indeed, at an assignment activating $`K_Y`$, start with all private bits on target. Flipping a bit of $`I_V\setminus I_Y`$ would force a one from a disabled input. Flipping a bit of $`I_Y\setminus I_V`$ would change the result without changing either input. This proves necessity without having to test the implication between arbitrary circuits.

Reject unequal sets. On the full set, different signals have incomparable conditions, so reject there too. A signal cannot be its own input. By the list of [private sets](outputs.md#why-changing-the-circuit-cannot-expose-another-wire), all remaining coincidences are on a singleton set. Then the two conditions together consult only $c,r,a,F$ and **at most one** raw tag. Use the first enumeration on these core values together with $X$, and vary the one private bit freely. Test the actual table on the resulting pairs. This is exact.

This exhausts the cases, even for a table ignoring an operand. The largest core enumeration uses at most six requested bits. Generating all words of weight at most eighteen in each of two polynomial widths, recovering the tags and evaluating the lists for each gate gives a fixed polynomial bound. The procedure need not produce a smaller equivalent implementation. On acceptance it also labels every tap of an arbitrary suffix by its reference function in polynomial time.
