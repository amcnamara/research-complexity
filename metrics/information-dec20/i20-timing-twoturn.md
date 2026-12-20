# A paid first send can be essential even for transitive erasures

TIMING · `i20-timing-twoturn` · 20 December 2026 · starting revision `d73e106be`

**Spare bits in Alice's final answer cannot always replace randomness needed by Bob before that answer.** When half the sites are requested and half the requested bits are erased, the minimum total traffic with no external seed is about 0.811278 bits per input site. On that minimum, Bob must send at least 0.311278 if he speaks first in a two-message protocol. A paid initial send by Alice lets Bob send only 0.081704. The two minimum receiver information rates coincide between these models at their respective splits.

## Model and exact minimum-total comparison

Use [the private erasure setting](i20-timing-private.md#setting-and-claim) at `b72185d80`. Alice has an arbitrary bit word of length $n$. Bob has any subset of size $l$, with $`l/n\to\rho\in(0,1)`$. There are no side observations. Bob's requested report reveals the correct bit with probability $`t\in(0,1]`$ independently at each requested site, with blanks otherwise and dummies off the request. Require TV at most fixed $`0\lt\varepsilon\lt1`$ on the joint answer at **every pair** after averaging all coins. No other record is tested.

Allow independent private tapes. Charge $`s,r,f`$ bits per input site for fixed shared seed length and reverse and forward wire bounds respectively, allowing sublinear overhead. Every header, branch signal and replacement seed bit counts. Compare exactly one Bob word followed by one Alice word with arbitrary finite interactive trees. Write $`j_f,j_r`$ for caps on the worst receiver informations per site. Each measures transcript information about the sender input given shared seed and receiver tape, maximized over sender priors and fixed receiver inputs. Set $`\beta=1-\varepsilon`$ and use binary entropy $H$.

Let $`w=\rho t\lt1/2`$ and define

```math
a=2w,\qquad z=\frac{w}{1-w},\qquad p=t+(1-t)z,
\qquad R=H(a)-\rho H(p)-(1-\rho)H(z),\qquad G=H(w)-a .
\qquad (1)
```

On the minimum-total plane $`s+r+f=H(w)`$ the exact conditions on nonnegative budgets are

| Protocol | Forward | Reverse | Extra condition |
|---|---|---|---|
| Arbitrary finite interaction | $`f\ge a`$ | $`r\ge R`$ | None |
| Bob then Alice | $`f=a`$ | $`r\ge R`$ | $`s+r=G`$ |

Both rows, if receiver caps are imposed, further require exactly

```math
j_f\ge\beta a,\qquad j_r\ge\beta R .
\qquad (2)
```

The unrestricted row needs at most three turns. Whenever $`t\lt1`$ we have $`G\gt R`$, so the two rows differ at zero seed and at all $`0\le s\lt G-R`$. The price gap is directional. At a fixed minimum total, moving part of Bob's traffic to an initial forward send is possible, whereas postponing the same bits until his message has ended can preclude the target.

## Why total equality determines the mark

Use a uniform bit $X$ independent of membership $S$ of mean $\rho$, with requested output $Z$ and actual reveal indicator $L$. The latter has mean $w$ and is read from $Z$. Consider any mark $A$ such that $`L\le A`$, and write $`v=\Pr(A=1)`$. Then

```math
v+I(S,L;A)\ \ge\ v+I(L;A)
=v+H(w)-vH(w/v)\ \ge\ H(w).
\qquad (3)
```

Equality throughout requires $`v=2w`$ and $`S\perp A\mid L`$, since entropy is at most one with equality only at a fair bit. Thus the mark is certain on reveals and has probability $z$ on every nonreveal. Its probabilities conditional on membership one and zero are $`p,z`$ in (1). In particular

```math
I(S;A)=R,\qquad I(S,L;A)=G,\qquad
G-R=\rho[H(t)-pH(t/p)] .
\qquad (4)
```

This last quantity is strictly positive at $`t\lt1`$. Within requests the reveal is nonconstant and can occur only on a mark, with mark probability strictly below one.

[The unrestricted theorem (1)–(3)](i20-timing-private.md#setting-and-claim) gives exactly a mark of this form as a necessary description, initially with arbitrary $`v\ge w`$. The three charges together dominate $`v+I(S,L;A)`$, while forward and reverse prices dominate $v$ and $`I(S;A)`$. Thus equality in (3) proves necessity of the unrestricted row and (2). Sufficiency follows by [the paid split construction](i20-timing-private.md#replacing-the-missing-shared-bits) supplying $`G-R`$ bits of coordination per site via seed and the two traffic surpluses. This reasoning leaves open whether the forward surplus can be used if its entire word comes last.

## Why Bob must know the mark at the first turn

We use [SYNTH's first-message converse (1)](i20-synth-firstturn.md#model-and-statement) at `87c6e85f3`. The transfer gives the same finite auxiliaries for the directional, first-message and total constraints, including receiver charges at fixed error. [Yassaee, Gohari and Aref, v2, Theorem 1 (3)](https://arxiv.org/pdf/1203.3217v2#page=3) give the physical inequalities for a prescribed iid prior and vanishing TV. The local overlap argument applies them here to fixed-weight requests and fixed positive TV.

For the independent prior there are finite $`U,V`$ with joint factorization

```math
P_X P_S P_{U\mid S} P_{V\mid X,U} P_{Z\mid S,U,V}
```

giving the exact one-letter output law. With $`D=(U,V)`$ we have

```math
\begin{aligned}
R'&=I(S;D\mid X)=I(S;U),\qquad F'=I(X;D\mid S),\\[0pt]
R'&\le\min(r,j_r/\beta),\qquad F'\le\min(f,j_f/\beta),\\[0pt]
s+r&\ge R'+I(Z;U\mid X,S),\\[0pt]
s+r+f&\ge F'+R'+I(Z;D\mid X,S).
\end{aligned}
\qquad (5)
```

From the factorization $`S\perp(X,V)\mid U`$, whence $`I(S;D)=I(S;U)`$ and $`X\perp S\mid D`$. Also $`L\perp X\mid S`$ under the target. Therefore, for $`W=U`$ or $`W=D`$,

```math
R'+I(Z;W\mid X,S)\ge I(S;W)+I(L;W\mid S)=I(S,L;W).
\qquad (6)
```

Here $`I(L;W\mid X,S)=I(L;W,X\mid S)\ge I(L;W\mid S)`$.

Define $`A=1`$ when the bit posterior given $D$ is a point mass and zero otherwise. A revealed value is always correct. At a fixed $D$ with positive membership posterior, the decoder has no additional access to $X$, and membership does not change the bit posterior. Thus a reveal can occur only at a point mass, proving $`L\le A`$. We have $`F'=1-H(X\mid D)\ge v`$. Consequently

```math
H(w)=s+r+f
\ge v+I(S,L;D)
\ge v+I(S,L;A)
\ge H(w).
\qquad (7)
```

All inequalities are equalities. Besides (1) and (4), this gives $`(S,L)\perp D\mid A`$ since $A$ is a function of $D$.

**The two membership posteriors are distinct.** Write $`h=(\rho-w)/(1-w)\lt1`$. The probability of membership given no mark is $h$, since an unmarked position is a nonreveal and the mark is independent of membership given reveal status. On a mark it is $`(1+h)/2`$ since exactly half of marked mass consists of reveals. The difference is positive.

Now $`S\perp A\mid U`$ by the factorization. If some first label $U$ permitted both mark values, the membership probabilities conditional on that label and either mark would coincide. But $`S\perp U\mid A`$ by (7), so these conditional probabilities must be the distinct numbers just computed. Thus the mark $A$ is a function of $U$ alone on its support. Equations (5)–(6) give

```math
s+r\ge I(S,L;U)\ge I(S,L;A)=G .
```

This forces $`f=a`$, $`s+r=G`$, proving necessity of the second row. The same information argument gives $`r\ge R`$. Because (5) is a limiting necessary condition, a sequence with sublinear slack cannot evade this conclusion.

For sufficiency Alice needs no initial send on this row. Bob supplies any missing $`G-R-s`$ coordination bits as an independent prefix to his message. He then sends the mask index in [the thinning construction](i20-timing-private.md#matching-construction). Alice returns the marked bits. To obtain the information factor in (2), Bob includes the independent activation bit at the start of his own word, with active probability approaching $\beta$ from above. Fixed padding on inactive paths preserves the budgets. Neither the activation bit nor the replacement bits use any sender input information. This accounts for every bit using only the two prescribed turns.

## Examples and limits

At $`\rho=t=1/2`$, the mark probabilities are $`p=2/3,z=1/3`$. At zero seed the unrestricted point

```math
r=1-H(1/3)\simeq0.081704,\qquad
f=H(1/4)-r\simeq0.729574
```

includes about 0.229574 initial forward bits per site of paid randomness. With Bob first, the only two-message split at this total with zero seed is $`f=1/2`$ and $`r=H(1/4)-1/2\simeq0.311278`$. Both splits can attain (2). In particular at the former reverse cap even the larger forward budget cannot recover the two-turn implementation. This is a strict rate separation since the limiting necessary set (5) is closed by the finite support bounds in the cited converse.

For noiseless reports $`t=1`$, (4) vanishes in its last difference. Deterministic covering already gives the two-message physical boundary, with a paid activation bit for the receiver discounts. For $`w\ge1/2`$ the minimum total is one and requires $`v=1`$, by minimizing the middle expression in (3) using derivative $`1+\log_2(1-w/v)`$. Sending all bits followed by local thinning suffices with a constant Bob message or an activation bit. Finally with at least $`\rho H(t)`$ external seed per site, [the two-message boundary construction](i20-timing-seed.md) at `49eb303e4` attains the unrestricted physical boundary at each reverse rate. The hidden coordination cost identified here matters when the seed is limited.

The [Lean checks](i20-timing-twoturn.lean) verify saturation, the distinct posterior inequality, the conditional support implication and the budget consequence. All four report propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-twoturn.py) enumerate 390,625 integer first-label, mark and membership tables. Of 3,177 satisfying both conditional independences, all 1,024 with distinct mark posteriors determine the mark from the first label. The script also checks the scalar identities on 835 parameter pairs.

```sh
p="$PWD/metrics/information-dec20/i20-timing-twoturn"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Entropy and coding arguments are hand proofs. Independent verification and literature priority remain open. This result describes the minimum-total plane exactly and refutes an unrestricted two-turn reduction. It leaves the full off-plane two-message region open.
