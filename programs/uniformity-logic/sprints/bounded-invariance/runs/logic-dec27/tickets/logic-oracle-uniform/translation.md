# The clock distinction for proof translation

[Theorem 34, items 1 and 2](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) motivates a direct test of the two oracles in [the construction](uniform.md). This note proves the required directions with an explicit target. Every computation, including proof verification, simulated programs and translation, has the same charged access to $A$.

## Claim

Write $`K^A`$ for the classical language of valid pairs $`(M,1^n)`$ with **no** acceptance through $n$. Take any $`Q\in\mathrm{coNP}^A`$ with a fixed polynomial-time many-one reduction $R$ from $`K^A`$ using $A$. Examples include $`K^A`$ itself and tautologies of Boolean circuits with oracle gates as described below.

A proof system for $Q$ is a total deterministic polynomial-time oracle function onto $Q$. A system $P$ is p-optimal when for every such $G$ some polynomial-time oracle translator $D$ satisfies $`P(D(x))=G(x)`$ on all strings. Effective p-optimality additionally asks for two total computable maps on a program $G$ and polynomial $p$. Whenever $G$ is a proof system clocked by $p$, the maps must give a translator program and a polynomial time bound for it. See [Chen and Flum, Definition 22](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=10).

* At **both** recursive oracles there is a p-optimal system with a computable choice of translator code, yet no effectively p-optimal system.
* At $`A_1`$ the positive system even supplies a computable bound on the eventual degree of its translators from the competitor and clock.
* At $`A_\infty`$ **no system** has a total computable function $`g(G,p)`$ bounding the eventual degree of **some** correct polynomial-time translator for every valid clocked competitor. This remains true if translator codes, constant factors and thresholds can be chosen without any effectivity.

The quantification over target systems and alternative translators is important. Artificially slowing one family of correct translators would not suffice.

## From inspection to translation

Fix a refutation verifier for $Q$ with an explicit polynomial time and witness bound, and a fixed $`y_0\in Q`$, available by applying $R$ to a trivial absence instance. For any program $G$ compile a blank nondeterministic machine $`B_G`$. It guesses a finite string $x$, simulates $G(x)$ until it outputs a result and halts, and guesses and checks a refutation of that output. Only a verified refutation gives acceptance. If $G$ is sound this source never accepts.

If $G(x)$ halts within $t$ steps and gives an output outside $Q$, then $`B_G`$ accepts by

```math
H=(2+|G|+|x|+t)^a
```

for one sufficiently large fixed integer $a$. To see uniformity, use explicit program encodings, print the hardwired code once, guess the length-terminated string, and use a fixed universal simulator. It can scan the transition list and full finite tape encodings at each step, copying a query of length at most $t$ to the common oracle. The total represented tape size is polynomial in the displayed base, with tape count bounded by the code size. Output length is bounded by $t$ on an initially blank output tape. Refutation guesses and verification fit another fixed polynomial. The compiler writes a transition list for the fixed interpreter plus a linear chain for the code in time polynomial in $`|G|+1`$.

Define $P$ on framed tuples $`(G,x,1^t,1^h)`$. Run $G(x)$ up to $t$ steps and the slice-polynomial inspector for $`U^A(B_G,H)`$ up to $h$ steps. Return the output only if both terminate within budget and the inspector reports absence. Use $y_0$ on every failure, including malformed tuples. This is polynomial time in the **whole** proof even for false clocks, since $H$ is jointly polynomial and the inspector is cut off. The implication defining $H$ proves soundness. A constant program printing a chosen member of $Q$ has no refutation, so sufficient finite budgets show surjectivity.

For a competitor $G$ a translator runs $G(x)$ counting its steps $t$, then runs the inspector on the indicated source and bound, counting its steps $h$. Print the tuple with the two unary budgets. It works on every proof. This same code with $G$ embedded is obtainable computably without knowing the inspector's polynomial. Its running time is polynomial for each fixed competitor.

For clarity, if $p$ has degree $k$, then $H$ grows at most as $`O_{G,p}((|x|+2)^{a(k+1)})`$ and tends to infinity. At $`A_1`$, the inspector on $`B_G`$ eventually costs at most a constant times $H+1$. The universal simulation, timing and tuple production cost at most $`(2+|G|+|x|+t+H+h)^c`$ for a fixed integer $c$. Hence $`ca(k+1)`$ is a computable eventual translation degree. This argument uses no computable cutoff.

## Why no target system evades the obstruction

Fix any proposed system $P$ with a polynomial bound hardwired in the argument. From each valid source $M$ produce a program $`G_M`$ with the following outputs.

* On $0x$ print $P(x)$.
* On $1x$ print $`R(M,1^{|x|})`$.
* On the empty string print $y_0$.

A sufficient polynomial $`p_M`$ is computable from $M$, using the fixed clocks of $P$ and $R$. For every globally empty $M$, $`G_M`$ is a proof system. The first branch ensures surjectivity. For other $M$ the program is still total, but its soundness is not promised.

Suppose there are effective maps giving translator and time bound. Compute both for $`(G_M,p_M)`$, simulate that translator on $`1\,0^n`$ up to the supplied time, and assert absence only if it finishes with a proof $z$ satisfying

```math
P(z)=R(M,1^n).
```

Even on unsound competitors this test is sound, because the range of $P$ lies in $Q$ and $R$ is exact. On every globally empty source it succeeds at **all** bounds. All setup, including the running times of the two total maps on the fixed description, is computably bounded in $M$ by running and timing them. Their output lengths and polynomial coefficients are then known. Fixed polynomial simulation and verification overhead give a computable whole exponent after absorbing these constants into the base $`n+2+|M|`$. This contradicts [the lower bound on absence assertions](uniform.md#why-the-lower-bounds-survive-adaptive-queries) at either oracle.

Now suppose only the degree function $g$ exists. Search in parallel through all oracle programs on $`1\,0^n`$, verifying the same equality for any completed output. In round $j$ try the first $j$ binary program codes for $j$ steps each from scratch. The work through round $j$ is bounded by a fixed polynomial in $`j+n+|M|+2`$, including verification, since output is charged and checked even for incorrect programs. The test is sound on every pair and may run forever without making an assertion. On a globally empty source, some program at a fixed, possibly unknown index succeeds within $`O_M((n+2)^{g(G_M,p_M)})`$ steps for large $n$. Once the round exceeds both its index and its running time the search has succeeded. Thus the eventual search degree is bounded computably by an absolute constant times $`1+g(G_M,p_M)`$. The repeated-round oracle excludes precisely this possibility. One can always run exhaustive bounded inspection alongside this search to get a total inspector.

## Targets and limits

For the identity target, a through-acceptance branch and its oracle replies can be checked in polynomial time using the common oracle. The same universal simulation as above handles variable source size. Thus $`K^A\in\mathrm{coNP}^A`$.

For the circuit target, include a gate of fan-in $q$ for membership of a $q$-bit string in $A$, with an ordered, explicit wire list. A non-tautology is witnessed by a falsifying assignment or malformed encoding. To reduce a valid absence pair, unroll the polynomial-time deterministic branch checker on the fixed pair and free choice bits. Each time step updates finite arrays by Boolean gates. At a query step produce all candidate membership gates for lengths zero through the checker time bound and select the indicated length, discarding other answers. This preserves adaptive calls exactly without padding the queried word. Negate the final branch-acceptance bit. The construction is polynomial with charged wire lists, and invalid pairs map to a constant false circuit.

These conclusions concern time to translate, with explicit simulation costs. They do not establish a separation for proof lengths alone, for ordinary propositional TAUT, or for descriptions of a logic that carry extra semantic information. They show a failure of the effective upgrade on the proof side of the comparison in the same access model.
