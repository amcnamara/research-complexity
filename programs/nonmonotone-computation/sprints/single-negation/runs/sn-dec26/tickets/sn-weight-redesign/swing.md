# What a change of guard actually buys

## Check the independent cube first

Let $`K=[|y|\ge p]`$. If a switch uses two arbitrary positive branches $`B'`$ below the threshold and $`A'`$ above, the two natural positive clips are

```math
L=B'\lor K,\qquad U=A'\land K .
```

They give $`L=g\lor K,\ U=g\land K`$ on every independent word for the switched bit $g$. For $g$ itself to be increasing, the remaining test is exactly

```math
B'(y)\le A'(z)
\quad\text{for every } y\le z,\quad |y|=p-1,\quad |z|=p .
\qquad (20)
```

All other one-bit steps stay on an increasing branch. Checking (20) only for image points can miss every obstruction. For example use $`G=x,\ A=0,\ B=x`$ and encode $`(x,G,G)`$. With $`p=2,\ B'=y_1,\ A'=0`$ the answer on the image is constant zero but the independent step from $`(1,0,0)`$ to $`(1,1,0)`$ drops the answer. This is the [repeated-guard control](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md#one-promised-call-suffices). The same function admits a constant total redesign. Thus failure of (20) rules out a proposed switch and says nothing by itself about the best price.

## A residual for arbitrary shared wires

For any increasing one-NOT source $`f=A\lor(B\land\neg G)`$ of size $s$, let $Y$ be the winners and $Z$ the losers on $`A=0,B=1`$. Suppose $`f=g(P)`$ at total price $t$, with both clips and $g$ increasing on independent labels. Consider **all** signals of the positive encoder, raw wires and output ports included.

* To form $`P^+`$, set to one every signal whose original value is one on all of $Z$.
* To form $`P^-`$, set to zero every signal whose original value is zero on all of $Y$.

These choices depend on the circuit and the source sets. They are free nonuniform choices of wiring. No circuit tests membership in a live set. Each map is obtained by evaluating its copy in topological order with the chosen overrides. Thus $`P^-\le P\le P^+`$, with $`P^-=P`$ on $Y$ and $`P^+=P`$ on $Z$. Gate induction gives equality on the indicated side even for nested replacements.

More generally allow a separate change at each use, raising any of the first kind of signal to one or lowering any of the second kind to zero. Changes at different uses may conflict. Every resulting word lies between the two extremes by the same induction. The scope is the stated unanimity conditions in the **original** circuit. The old guard itself satisfies both. This also allows any independently derived positive signals satisfying just the relevant condition. The endpoints already cover any adaptive choice among these interventions at a given word.

On $Y$ every intermediate word is above $P$ and on $Z$ it is below $P$. Hence its $g$ value is correct, by total monotonicity. Put

```math
Y'=Y\cap\{K(P^+)=0\},\qquad
Z'=Z\cap\{K(P^-)=1\}.
```

Write $`\sigma`$ for the minimum positive price of a bit $T$ separating $`Y'`$ from $`Z'`$. Then

```math
\begin{aligned}
f&=A\lor\left(B\land\left(U(P^+)\lor(L(P^-)\land T)\right)\right),\\[0pt]
\sigma&\le S_0(f)\le \sigma+2s+4t+4 .
\end{aligned}
\qquad (21)
```

On $Y$ the low clip at $`P^-`$ is one and the high clip at $`P^+`$ is precisely the high test. On $Z$ the high clip is zero and the low clip is precisely the low word's threshold value $`K(P^-)`$. This proves the first line. The positive circuit for $f$ is itself a separator. For the other inequality buy both old branches, up to two copies of the encoder and two independent clip evaluations, and four combining gates. Each copy costs at most the full gate price of its respective circuit. All sharing inside a copy survives. These are upper bounds even if the original implementation shared gates across outputs. See [the Lean proof](Width.lean) for the two directional hypotheses that suffice.

In particular, reaching a high word at **every** live winner, or reaching a low word at **every** live loser, suffices by taking a constant $T$. The result gives a positive computation on the whole original cube via the two old branches. It makes no claim that an arbitrary cofactor of $g$ is easy on unconstrained words. The [prior mixed-settings observation](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/history.md#mixing-the-guard-settings-at-different-ports) and the [special repeated-guard completion](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md#every-total-completion-on-that-code-already-pays-for-a-positive-rewrite) precede this test.

## How often can the threshold move?

Apply this to the expanded $F$ and [the two fixed measures](measures.md#a-uniform-lift-without-counting-inner-assignments). The signals $`U(P^+)`$ and $`L(P^-)`$ are standalone positive circuits of cost at most $`2t`$ safe on their respective sides. Equation (17) gives

```math
\mu_+(Y\setminus Y'),\quad\mu_-(Z\setminus Z')
\ \le\ 2(2t+3)T_0/H,\qquad T_0=1+n\ln(2r).
\qquad (22)
```

Here $`H=S_0(f)-2s-2`$ uses the **unexpanded** source, just as in (16). Thus on [the price example](cuts.md#a-quantitative-distinction-on-the-same-functions), under the stated premise and $`t\le l^{\alpha+o(1)}`$ for $`1\le\alpha\lt2`$, the exceptional fraction on each side is at most $`l^{\alpha-2+o(1)}`$. On every remaining winner even the maximal intervention stays low. On every remaining loser even the minimal intervention stays high. This holds for every redesign with its own internal gates and independent input length. For each such design the bound covers **all** the allowed interventions at once.

There is a positive control for the distinction between agreeing with the old guard and being able to move the threshold. Use the actual cheap representation there, $`P=D,\ g=f`$ with the split of the two children. Supply the original one-NOT source by switching at that split after $D$. Now $`K(P)`$ agrees exactly with the original guard at every input. Yet (22) applies to this very encoder. Adding the old guard to the available wires does not force a crossing in a total extension. A crossing on the required side would already give a priced part of a positive solution.
