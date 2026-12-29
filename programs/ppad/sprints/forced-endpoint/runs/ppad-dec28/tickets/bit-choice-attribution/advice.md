# How much agreement across advice strings is needed?

[Uniform obligation](../../../../../../OBLIGATIONS.md) · [List derivation and notation](composition.md) · [Formal incidence bound](Menus.lean)

**Deduction.** Once there is a uniformly specified polynomial list hitting every hidden set for every legal reply vector, the [earlier common-length argument for triples](https://github.com/amcnamara/research-complexity/blob/2a785879b4886536b4a8fb0e5a8c6d88a24d0985/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-060248-alignment.md#a-uniform-consequence-for-triples) applies at a logarithmic cap as well. There is no need to infer an advice string from a Boolean transcript. One can even allow different strings at different outer positions of the [two-stage comparison](composition.md#use-the-list-on-short-symbols), with a polynomial change in the field size. An independent string at every Boolean query is insufficient for this reasoning.

## The single-length implication

Fix $`K\ge2`$. Let the allowed domain at width $m$ have every odd count through $`r(m)`$, where $`1\le r(m)\le C\lceil\log_2(m+1)\rceil`$. Only the constant upper estimate is needed to specify the labels. Denote that integer estimate by $R$, rounding up if needed. The input never supplies $`t=|E|`$. The following argument applies to actual counts within the domain, on mixed as well as agreeing original rows.

Assume a single deterministic clocked machine $A$ and a polynomial time bound on the full printed length. Let $`D_b`$ denote the valid unanimous prints of colour $b$ within the cap. At target printed length $`n'`$ the hypothesis is

```math
\exists u_{n'},\quad |u_{n'}|\le a(n'),\quad
\forall b\in\{0,1\}\ \forall Y\in D_b,\quad
|Y|=n'\ \Longrightarrow\ A(Y,u_{n'})=b .
```

Take $`a(n')\le c\lceil\log_2(n'+2)\rceil`$ for a fixed integer $c$. Include all shorter strings in the enumeration. Truncate timeouts and define a default bit on every malformed output. Take the [deterministic short-symbol construction](composition.md) and pad the labelled copies to one common width $M$ at the same locality $K$, with $`M\ge c_{K,C}m`$ and $M$ polynomial in $m$. This gives $`n'=N_K(M)`$. Padding must be part of the chosen syntax. All variable address widths, arities, tables, width fields and any padding are counted. The all-copies hypothesis needed on this input is **$`t\le r(M)`$**, even if a particular label takes only one value. The upper estimate $R$ used to generate labels may exceed $`r(M)`$. No question increases the number of endpoints.

There are at most $`2^{a(n')+1}-1`$ strings to try. For each one the simulation of $`s q^2`$ queries and both list stages takes polynomial time in $m$, also for strings that produce illegal transcripts. For the correct string every unanimous print is answered correctly. Every mixed print permits either bit. Thus one list contains an original endpoint. Its verification uses $`x\ne0`$ and exactly one of the two reciprocal incidence tests on the **original** description. Every success gives the correct colour if that original was unanimous, regardless of which advice generated it. On a mixed original there is still a joint witness. No consistency of hidden witnesses, recognition of the promise or identification of a globally correct string is required.

This shows that a logarithmically advised separator implies uniform joint choice, which implies an unadvised separator by projection. The reverse advice implication is immediate. The conclusion uses the uniform list construction. Existence of polynomial unrestricted DAGs alone supplies neither a short advice description nor a fixed polynomial-time procedure for generating their gates.

## Selecting the length

For nondecreasing $r$, a single sufficiently large linear $M$ suffices. More generally, assume for every large $m$ and each actual count $t$ under consideration there is **some** integer

```math
c_{K,C}m\le M\le m^d,\qquad r(M)\ge t ,
```

with fixed $d$. No program for $r$ or rule for finding this width is needed. Sweep all widths in the interval, using a new advice enumeration at each width. Only one width need be suitable. The total number of experiments is at most

```math
\sum_M \big(2^{c\lceil\log_2(N_K(M)+2)\rceil+1}-1\big)=m^{O_{K,c,d}(1)} .
```

The same original verifier handles proposals from unsuitable widths. The sweep charges a **sum** because a successful width alone suffices. If one instead splits a required batch across unrelated lengths and guesses an entire set of correct strings simultaneously, the direct cost is a product. One cannot assign the same correct string to different lengths without a hypothesis.

For $`m_1=4`$, $`m_{i+1}=2^{m_i}`$, allow counts through the largest odd integer at most $`\log_2 m_i`$ on those widths and one elsewhere. For any fixed expansion factor greater than one and any fixed polynomial ceiling, all larger widths in the interval at a sufficiently large spike have cap one. Even a unanimous transformed triple there receives no forced reply. This is the [candidate's irregular-cap limitation](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#domains-prices-and-the-width-change). It is a failure of the padding inference. It yields no separation on that schedule.

## A weaker sufficient condition

In [the two-stage construction](composition.md#use-the-list-on-short-symbols), each outer evaluation point $a$ uses a batch of $`q^2`$ Boolean questions. Suppose each point has at most $B$ uniformly available reply vectors, with $B$ polynomial in $m$. An entry is one complete vector for that point, for example the output of one simulated program or advice string on its entire batch. Some vectors can be arbitrary. Suppose at least $`s/J`$ of the $s$ points have **one** legal vector each, for a positive integer $J$ polynomial in $m$. This is a condition on a fixed input. Which points and which vectors work can vary with that input.

Union the short lists within each point, capping each at $Rq$. The resulting list has size at most $BRq$ there. At every good point it contains a true symbol. Thus a single true word hits at least $`s/(JR)`$ lists. [Grishin–Zabokritskiy v1, Lemma 3.3](https://arxiv.org/pdf/2612.40947v1#page=8) applies for degree below $m$, list cap $BRq$ and agreement $`1/(JR)`$ whenever

```math
s=2^w\gt 4m B J^2 R^3 q .
```

One may use known polynomial upper bounds for $`B,J`$ in advance, recomputing $q$ from $`w,R`$ as in the first comparison. Since $`q\le(256Rw16^{R-1})^2`$, the least successful power-of-two width $w$ is $`O(R+\log(m+1)+\log(BJ+1))`$. Indeed the logarithm of the right side has only the additional term $`2\log_2 w`$ depending on $w$, absorbed by a sufficiently large constant multiplier. Thus $`w=O(\log m)`$, and linear vertex width per label still suffices. This condition is for the family with the enlarged field, not a claim that changing the family preserves a fraction of good positions. For polynomially bounded query widths through $`m^d`$ the menu sizes from advice are bounded independently of $w$ by using the budget at $`N_K(m^d)`$.

A common correct string per length automatically gives all points when every batch uses a suitable common length. The weaker premise also permits different suitable lengths at different points. For a finite distinction take one hidden word and split the positions into two nonempty groups. Let token zero give its exact vector in the first group and the bitwise complement in the other. Let token one do the reverse. Every point has a good token and no token works everywhere. This tests the order of quantifiers on replies only.

The universal advice hypothesis of the preceding section is stronger still. It gives one string per length that works over **all** promised prints of that length. The ordinary union proof only uses the existence of a fully legal vector in the enumerated menu for the particular input. The [earlier fixed-block result](https://github.com/amcnamara/research-complexity/blob/639125b80b039893ca59c33ab1ceb731bb489116/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-machine/pairs.md#the-price-of-shared-advice) prices advice shared by a reader across successive promised inputs with previous histories revealed. That is a different budget and observation schedule.

## Why a token per bit fails

At each question the menu of the two constant programs zero and one always includes a legal answer. Even the singleton target vector $`(0,1)`$ cannot be obtained by either program on both questions together. In the actual short-list comparison one can make this a failure of **all** final proposals from those two constant transcripts. For fixed $m$, these transcripts give fixed lists independent of the original graph. Their combined size is less than $2s$, polynomial in $m$ at logarithmic cap. For large $m$ take a nonzero $y$ outside both lists. Use constant maps $`S(x)=y`$, $`P(x)=0`$. There is exactly the mutual edge $`0\to y`$, so the strict source test holds. The sole witness is missed. The same counting argument works for the enlarged position-wise union if one uses only these two full vectors in each batch and keeps the stated output cap.

This refutes replacing a good vector by separate legal *options* at each bit. It gives no hardness conclusion for a circuit reading the full graph. In this example the head is visible directly. The constant pair of programs leaves the two bits available even on unanimous questions, whereas a legal separator is forced there.

## Checks and dependencies

[Pooling.lean](Pooling.lean) proves the single-token quantifier step under the two list implications. [Menus.lean](Menus.lean) proves the position-dependent union bound and the agreement threshold. Both use only `propext`, `Classical.choice` and `Quot.sound`. [controls.py](controls.py) checks 5,050 small incidence patterns and the two-constant test. The imported list theorems, algorithms' clocks, field sizes and print-cost calculations remain hand steps. Use the [pinned checkout](composition.md#verification-boundary) for Lean 4.19.0.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-choice-attribution
python3 -B -Werror "$d/controls.py"
python3 - "$d" <<'PY'
import os, subprocess, sys, tempfile
from pathlib import Path
root = Path(sys.argv[1]).resolve()
home = Path.home()
deps = sorted((home/'Workspace/math/.lake/packages').glob('*/.lake/build/lib/lean'))
lean = [home/'.elan/bin/lean', '-j2', '--trust=0', '-DwarningAsError=true', f'--root={root}']
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp, *map(str,deps)]))
    subprocess.run([*lean, '-o', Path(tmp)/'Pooling.olean', root/'Pooling.lean'], env=env, cwd='lean', check=True)
    subprocess.run([*lean, root/'Menus.lean'], env=env, cwd='lean', check=True)
PY
```
