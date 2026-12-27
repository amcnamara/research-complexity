# Which distance caps can preserve a linear gap?

The [clock construction](clock.md) gives a criterion even for caps with dips at arbitrarily large lengths. It also separates checking the distance on a proposed word from promising that an automaton obeys it on every input.

## A criterion for this type of representation

Use the one-way model of [clock.md](clock.md), including markers, pauses, terminal positions and rejection of a loop. Fix an integer $`q\ge 2`$ and any function $`f:\mathbb N\to\mathbb N`$. Consider a compiler with the following requirements.

* For each source machine $M$ produce one automaton and a strictly increasing effective length map $`G_M`$. Its accepted lengths are exactly $`G_M(t)`$ for the legal accepting times $t$. For the **all-input promise** every word of length $m$, including every rejected word, must have peak gap at most $`f(m)`$.
* There are positive integers $`B_M,a_M`$ such that $`G_M(t)\le B_M(t+1)^q`$, and for each positive accepting time $t$ at least one corresponding word has peak gap $g$ satisfying $`t\le a_M(g+1)`$. This last assumption captures scans retaining a gap at least linear in time, up to constants.

Such a compiler exists for this fixed cap if and only if there is a positive integer $K$ with

```math
m \lt K(1+f(m))^q \qquad\text{for every } m\ge0. \qquad (1)
```

Equivalently, $`f(m)=\Omega(m^{1/q})`$ eventually. Finite exceptions can be absorbed in $K$. The same criterion holds under a **per-word check** if $f$ is nondecreasing, counting only words that pass both acceptance and the check. The two questions can differ for general $f$.

**Sufficiency.** Use $`d=q`$ in the [verified clock](clock.md) and multiply *both* the header length and the number of cycles by $K$. This uses $K$ as a fixed constant. It multiplies all lengths by $K$ without changing the block alphabet, local scan or peak on a complete word. For a partially read word, the earlier complete groups and the header provide at least $`K P_i`$ bits whenever the old proof used $`P_i`$. The header itself has gap zero. Thus $`Kg^q\le m`$ for a word of length $m$. By (1) and integrality $`g\le f(m)`$. The achieved peak on a complete word is $`2b(t+1)`$, so even $`a_M=1`$ suffices. This is constructive given $K$. There is no assertion that $K$ can be found from arbitrary code for $f$.

**Why the peak persists.** If a word has peak $g$, every extension of that word has peak at least $g$. The two computations see the same symbols until the first head arrives at the shorter word's right marker. The positions when it **arrives** still agree, before it can react to that marker. On the shorter word the first head to get there can no longer advance. The other cannot move left or pass it. Thus separation cannot increase thereafter. A computation that never reaches the right marker is identical on the extension. Treat halts as stuttering. A repeated configuration can only repeat already observed gaps. This argument would need rechecking for a head that could move left or a machine given the input length in advance.

In particular the all-input promise at $f$ is identical to the all-input promise at its nondecreasing lower bound

```math
f_*(n)=\min_{m\ge n} f(m).
```

The minimum exists because the range consists of natural numbers. For any length $n$ and any $`m\ge n`$, extend a given word by $`m-n`$ bits and apply the promise there. The converse follows from $`f_*(n)\le f(n)`$. This argument does not require computing the minimum.

**Necessity.** Use just one fixed machine that can loop or enter an accepting halt, so that every positive time occurs. Write $`B=B_M`$ and $`a=a_M`$. Choose a witnessing word of length $`G_M(t)`$ and peak $`g(t)`$ for each such time. By extension under the promise, or by monotonicity under the checked rule, $`G_M(t)\le m`$ implies $`g(t)\le f(m)`$. For a given $m$ take $`t=a(f(m)+1)+1`$. If $`G_M(t)\le m`$, then $`t\le a(g(t)+1)\le a(f(m)+1)=t-1`$, a contradiction. Hence

```math
m\lt G_M(t)\le B(t+1)^q\le B(a+2)^q(f(m)+1)^q .
```

This gives (1) without a uniform bound on the compiler's constants. [Envelope.lean](Envelope.lean) checks the trace lemma `extension` assuming the one-way motion and common prefix transition laws, and the integer inequalities `necessary` and `scaled`. The Lean 4.19.0 axiom reports use at most `propext` and `Quot.sound`. Run `cd lean` and then `"$HOME/.elan/bin/lean" ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock/Envelope.lean`.

## A cap that separates the two settings

For even $m$ use $`f(m)=\lfloor m^{1/q}\rfloor`$. For odd $m$ use $`f(m)=0`$. Then $`f_*(n)=0`$ everywhere.

* **Checked.** All complete lengths $`G(t)`$ in the unscaled construction are even since $C$ is even. Every intended word still qualifies. Rejected odd-length words cannot create a positive answer. The cap test uses parity and an integer power, so the return clock also applies. Both the bounded and exact comparisons in [clock.md](clock.md) survive.
* **Promised.** Every reachable configuration on every word must have coincident heads. This is a finite-state single-head scan. For each state and current symbol, follow stationary transitions to rejection, acceptance, repetition or the next move. At the right marker treat a clamped move as stationary. This gives an ordinary finite automaton, with absorbing states for early decisions. On a promised description different head movements away from the right marker cannot occur on a reachable input. Give those unused cases arbitrary rejecting transitions. Propagate reachable state sets over both bits up to $L$, testing the final marker after each length or only at $L$. Even for a varying explicit table this takes time polynomial in its size and $L$.
* **Unconditional language difference.** Under the checked rule the looping machine above gives a qualifying language with infinitely many lengths whose successive differences tend to infinity. For an example independent of the source verifier use the toy rows of [padding.py](padding.py) with the actual constants. Allow any number of continuation groups followed by one stop group, keeping the same widths and counter. A regular language has ultimately periodic length support, since the subset of states reachable by words of a given length evolves by iterating one map on a finite set. An infinite ultimately periodic set has bounded gaps. Hence this qualifying language cannot be realized under the promise. This proves a language difference without claiming a running-time separation of the two inspectors.

[The interface test](interface.py) appends one bit to a legal even word of length 21,233,664. The answer changes to rejection and the peak stays 16. That one extension alone violates the odd-length promise. This illustrates the distinction from [Ibarra and Tran's constant synchronization questions](https://doi.org/10.1016/j.tcs.2012.04.006), which do not have these parity dips.

**Scope.** For checked caps satisfying (1), the reverse clock needs a polynomial-time test of the cap with the length in unary. For all-input promises the uncapped verifier suffices. The necessity argument concerns polynomial representations with the stipulated gap and with a witness for every stopping time. It gives no lower bound for arbitrary inspectors or representations of the first acceptance alone. In particular it leaves open the interval between the logarithmic algorithm and every fixed positive power.
