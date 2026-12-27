# Independent check by two flags and repeated threshold votes

This is my statement-first argument for `sn-check-code`. I worked out the maps and tests before opening the source proof. My earlier related exposure is recorded in the freeze. The argument is independent of any assertion about priority.

Write $I$ for the first minimum, $W$ for the second with compatibility and $D$ for the second with equality. Fix a total increasing Boolean function $f$ on $n$ bits and an integer $`d\ge 0`$. Use exact nonuniform DAGs of unrestricted depth. Inputs, wires, constants and fan-out are free. Pay for every binary AND or OR and every unary NOT, including those at inputs. A positive DAG has no NOT gates. In $I$ add the full port count $r$ and charge the threshold. In either bank model add $`n+m`$ for $m$ labels. The constructions below give

```math
W\le D\le 10(I+1)+d+6,\qquad I\le (100+2d)(W+1)^{\max(4,d+2)}.
```

All three minima exist. For example a finite positive DNF gives the first model by retaining raw inputs and setting both branches equal to the DNF, and the first map below supplies both bank models. A dummy port is harmless even at arity zero.

For any joint positive DAG $G$ the dual $`G^*(u)=\overline{G(\bar u)}`$ costs one copy with constants and AND/OR exchanged. This follows gate by gate with inputs unchanged. An abstract second bank can use $`Q=P^*`$. Even starting from weak compatibility, changing $Q$ this way preserves coverage since $`Q(\bar x)\subseteq\overline{P(x)}`$ originally. The intersection condition concerns the two verifiers alone. No encoder receives complemented inputs.

## From ports to bounded witnesses

Let $`y=E(x)`$ include all raw ports. With $`A\le B`$ positive, the total increasing switch $F$ reads $B$ below $`c=\lceil r/2\rceil`$ and $A$ at or above $c$. First suppose $`r\ge 3`$. Use the following first bank, with equality by dualization and zero on the unused positions of the first bank.

```math
P(x)=(y,A(y),B(y),0^d),\qquad m=r+2+d,\quad a=c,\quad b=r-c+1.
```

Thus $`a+b=m-1-d`$ and both caps are at least two. Denote the two flag labels by $p$ and $q$ in that order. Subscript $0$ denotes restriction to the $r$ data labels. Read a set as its indicator and use

```math
U(S)=S_q\land(S_p\lor B(S_0)),\qquad V(T)=T_p\land(T_q\lor A^*(T_0)).
```

For a true input with $`A(y)=1`$, both flags suffice. Otherwise use $q$ and the ones of $y$, at most $`1+(c-1)`$ labels. For a false input with $`B(y)=0`$, both flags are in the second bank. Otherwise $`A(y)=0`$ and the word is high, so use $p$ and the zeros of $y$, at most $`1+r-c`$ labels.

Suppose two accepted short sets are disjoint. Drop unused labels. The true set must have $q$ alone among the flags, the false set $p$ alone. Hence

```math
S_0\subseteq\overline{T_0},\quad |S_0|\le c-1,\quad |\overline{T_0}|\ge c,\quad F(S_0)=B(S_0)=1,\quad F(\overline{T_0})=A(\overline{T_0})=0.
```

This contradicts total increase on independent port words. No simultaneous realizability is needed. In fact a falling pair for the ordered branches must cross this cut and supplies disjoint short sets by reversing these choices.

For $`r\lt 3`$ we have $`n\le 2`$. Every increasing function here is a constant, projection, AND or OR, by listing the minimal true words. Use one label computing $f$, its dual on the second side, and $`d+2`$ unused labels. Both caps are one and both tests read the first label. For the general construction, charge at most one copy of the encoder and one copy of the joint branch circuit for $P$, the same again for $Q$, a copy each of $B$ and the dual of $A$ for the verifiers, and four combining gates. Each copy costs at most $I$. Also $`n\le r\le I`$. This gives the stated generous bound even if sharing has to be rebuilt.

## From compatible banks to a total switch

Fix any feasible bank representation of cost $w$. Let $`Y=P(x)`$. A true input has a short accepted $`S\subseteq Y`$ and a false input has a short accepted $`T\subseteq\bar Y`$ by compatibility. Short means size at most $a$ or $b$ respectively. Here $`m=a+b+1+d`$.

For arbitrary label words $Y$ form the positive circuits

```math
R_0(Y)=V^*(Y),\qquad R_{j+1}(Y)=\left[\sum_{i=1}^m R_j(Y\cup\{i\})\ge b+1\right].
```

Votes count labels, including those already present. Each restriction sets one input to a constant. By induction all these tests increase. Two implications hold at every round.

1. A short accepted $T$ disjoint from $Y$ forces $`R_j(Y)=0`$. At round zero use increase of $V$. At the next round only labels in $T$ could give a one, at most $b$ votes.
2. A short accepted $`S\subseteq Y`$ forces $`R_j(Y)=1`$ whenever $`|Y|+b+j\ge m`$. At zero the complement is short and must fail $V$ by global intersection. At the next round, if the previous size condition holds, every label gives a one and $`m\gt b`$. Otherwise $`|Y|+b+j=m-1`$ for a word newly covered at round $`j+1`$. All $`b+j+1`$ missing labels give ones by the inductive hypothesis.

At round $d$ the second implication holds as soon as $`|Y|\ge a+1`$. This is the point of the deficit equation.

### Raw ports and arbitrary padding bits

Set $`q=n+1`$, $`p=n+qm`$, $`C=q(a+1)`$. Output the raw $x$, a block of $q$ copies of each $`Y_i`$, then $p$ ones and $`2C`$ zeros. This is a positive encoder with $`r=2(p+C)`$. Its charged majority changes at weight $`p+C`$, including ties on the high side.

Evaluate **every** independent word $z$ as follows. Let $`L(z)`$ consist of full blocks and $`H(z)`$ of nonempty blocks. Let $J$ require every one-pad high and let $Z$ detect any zero-pad high. Use the ordered positive branches

```math
A'=Z\lor(J\land R_d(H)),\qquad B'=A'\lor(J\land U(L)).
```

On a low word with $J$, $`p+q|L|\le |z|\lt p+C`$ implies $`|L|\le a`$. On a high word without $Z$, $`p+C\le |z|\le p+n+q|H|`$ implies $`|H|\ge a+1`$ since $`n\lt q`$.

For $`z\le z'`$, acceptance by $A'$ persists. The only other way to win is on a low word with $J$ and $`U(L(z))=1`$. These two tests persist as well. If the upper word is high and $Z$ has stayed zero, then $`L(z)\subseteq H(z')`$ and the two size estimates apply. Implication 2 gives $`R_d(H(z'))=1`$. This proves total increase.

On the image, $`L=H=Y`$, $`J=1`$ and $`Z=0`$. True low words pass $U$ by increase and true high words pass by implication 2. False words fail $`R_d`$ by implication 1. On false low words $Y$ is short, so $`U(Y)=1`$ would violate intersection with $T$. This proves exactness, even if one kind of witness is empty or one class is absent.

### Gate counts

A threshold of $t$ bits costs at most $`2t^2`$ binary gates by computing prefix thresholds $`D_{i,k}=D_{i-1,k}\lor(v_i\land D_{i-1,k-1})`$ for $`1\le i,k\le t`$, with constant boundary values for zero bits and threshold zero. The recurrence splits according to use of the last bit. Let $`g_j`$ be the cost for $`R_j`$. We may discard the original second bank. The dual verifier has $`g_0\le w`$, and $`g_{j+1}\le m g_j+2m^2`$. Thus $`g_d\le (2d+1)(w+1)^{d+2}`$ by induction. Since $`r\le 6(w+1)^2`$, the following sum fits the claimed bound.

```math
r+w+(2qm+p+2C)+g_d+w+3+2r^2+3.
```

The terms pay for ports, the joint first bank, block reductions and pad tests, the high test, the low verifier, three branch gates, the entire majority and the final NOT, AND and OR. The first bank is shared across repetitions. Each port is paid even when it carries a copy or a constant. The constants in this comparison are uniform in $f$ and $n$ for each fixed $d$. No conclusion for arbitrary growing deficits follows from this estimate.

## Independent verification

[Flags.lean](Flags.lean) proves `caps`, `yes`, `no` and `intersect` for finite data sets with two flags after deleting unused labels. [Gap.lean](Gap.lean) proves `increasing`, `reject`, `accept` and `transfer` for the votes and `lowCount`, `highCount`, `total`, `trueCode` and `falseCode` for port maps satisfying the displayed monotonicity, containment and weight bounds. These premises follow by the block definitions above. The formal results concern predicates and finite sets. Actual port layout, dummy deletion, tiny functions, dual DAG implementation, gate counts and minimization are hand arguments.

I checked both files with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root with this dependency built in the sibling Mathlib environment run

```sh
dir="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-code"
python3 -B "$dir/checks.py"
cd ../math
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
for src in Gap Flags; do
  lean -t0 -DwarningAsError=true -j 2 --root="$dir" "$dir/$src.lean" || exit 1
done
```

The printed axioms are confined to `propext`, `Classical.choice` and `Quot.sound`. The vote filter uses classical decidability for predicates. The threshold construction above gives the finite circuit realization.

[checks.py](checks.py) uses integer truth tables, counting masks and weight profiles. For $`r=3,4`$ it finds 83 and 3,471 total switches and 85 and 4,110 falling ones among all ordered increasing branches. It checks both coverages on every data word and equivalence of intersection with totality for the flag construction. For $`1\le m\le4`$ it tests all increasing verifier pairs and cap choices with nonnegative deficit. The 266,616 crossing cases pass the two coverage tests and monotonicity on label words. Four separate physical layouts of lengths 4, 22, 40 and 26 use the verifiers in the script. Grouping by raw weight, both pad weights and every block weight preserves the value. Every single-bit addition increments one group by one. The script checks all such steps and counts their multiplicities against the full cube. This samples layouts, with exhaustive words per layout.

Three adverse controls isolate the hypotheses.

* With $`a=b=1`$, $`m=d+3`$, $U$ reading label one and $V$ reading label one OR weight at least two, $`Y=\{1,2\}`$ still fails at round $`d-1`$ and passes at round $d$ for $`1\le d\le4`$ in the test. This concerns early stopping of this particular recursion.
* Let $`n=1`$, $`P(x)=(x,x,0)`$, $`Q=P^*`$, $`f(x)=x`$, $`a=b=1`$ and $`d=0`$. Read label one for $U$ and label two for $V$. Image coverage holds, but the singletons are disjoint. With correct pads and raw bit one, changing block weights from $`(2,0,0)`$ to $`(2,0,1)`$ makes the switch fall at the tie.
* Restore intersection using $V$ from the first example and keep the same encoder bank. Reduce the block length to one and recompute padding. With correct pads and block weights $`(1,0,0)`$, raising the raw bit alone makes this modified switch fall. Neither failure concerns the stated maps under their hypotheses.
