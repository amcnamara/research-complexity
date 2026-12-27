# Ambiguity that erasure alone forces

[Assignments at shared gates](ambiguity.md) treat one independently selected proof on each side. There is a stronger pointwise fact for a different count, obtained by varying **all** rejecting proofs at a fixed column. It distinguishes a unique selected path from a unique feasible path in the actual mask problem.

Take a partial word $y$ with $j$ stars, and let $m=N-j$ and $`0\le b\le m`$. For $J$ among its known positions write $`y^J`$ for additionally offering both signs on $J$. Write $`\epsilon_b(y)`$ for the fraction of size $b$ choices giving acceptance. For a uniformly positioned base mask of size $j$ on a uniform word, the mean of $`\epsilon_b(y)`$ is exactly the acceptance probability for a uniform mask of size $j+b$.

## Feasible terminal labels

Fix **any** $`x\in E`$ and **any** one accepting proof $P$ at $x$. At $y$ let $S(P,y)$ consist of the positions of all terminals reached by a path from the output following $P$ and some rejecting proof at $y$ throughout. Equivalently follow the fixed OR choices in $P$ and at each AND allow every child false at $y$, maintaining a discrepancy. Every such path can be extended to a rejecting proof by fixing its choices on the path and arbitrary false choices elsewhere. Choices can be shared at a physical gate because a path never repeats one. These are actual paths of discrepancies, a stricter requirement than separate reachability of their endpoints. At a given position only one opposite rail can be reported. Count that label once, even across many terminals or paths.

If $`R(y^J)=0`$, a rejecting proof there is still a rejecting proof at $y$. Every input literal false at the more generous word is false at $y$. Following that proof jointly with $P$ therefore reaches a position in $`S(P,y)\setminus J`$. Thus erasing all positions in $S(P,y)$ suffices for acceptance. With $`t=|S(P,y)|`$ we get

```math
\epsilon_b(y)\ge\frac{\binom bt}{\binom mt},
\qquad
\left[\forall J,\ |J|\le b,\ R(y^J)=0\right]\ \Longrightarrow\ t\ge b+1 .
\qquad (22)
```

For the first inequality count masks containing the whole set, interpreting the numerator as zero if $`t\gt b`$. For an already accepted word take $t=0$. This used neither the projection law nor a circuit size bound.

At exponentially small **adaptive** acceptance on singletons, outside that same exceptional set the second inequality holds simultaneously for every row and every proof. At exponentially small **average** acceptance at $j+b$ stars with $`b\ge\eta N`$ for fixed $`\eta\gt0`$, the same quantifiers give $`t=\Omega(N)`$ except on exponentially few base columns in probability. Indeed for $`t\le b/2`$ the first bound is at least $`(\eta/2)^t`$. Choose a sufficiently small linear threshold for $t$, take the minimum over $x,P$ before averaging, and apply Markov's inequality to $`\epsilon_b(y)`$. So single-path ambiguity as an assumption about **every possible** rejecting proof is already excluded. Choosing one particular path by a tie rule gives no such information.

## Distinct rejecting certificates

For each rejecting proof $Q$ at $y$ let $D(Q)$ be its set of known input positions, ignoring multiplicity and constants. This set has size at least $K+1$. Otherwise some support point agrees on those positions by uniform projection and would be rejected by the same proof. Only full projection support is used. Define

```math
r=\frac{\binom{m-K-1}{b}}{\binom mb}
\le \exp(-(K+1)b/m)
```

when $`m\ge K+1`$. If $`m\lt K+1`$ there is no rejecting proof. A proof survives further stars exactly when none of its known positions is newly starred, so its survival probability is at most $r$. Conversely every rejecting proof after further erasures was already available at $y$. Writing $T(y)$ for the number of **distinct sets** $D(Q)$ gives

```math
1-\epsilon_b(y)\le T(y)\,r .
\qquad (23)
```

This union bound counts each set only once, even if exponentially many proof histories have the same set. In particular for linear $K,b$ and constant conditional rejection one needs exponentially many distinct rejecting certificates for this one word. If $r=0$ no additional mask can reject. All assertions here apply at a fixed base column, without any randomness in a proof.

There is also a count of physical branching choices **inside** proofs. At the base word, call a reached AND gate ambiguous when both its children are false. Traverse a rejecting proof in a fixed order, recording one bit at each such gate the first time reached. Revisit a shared gate with the same choice. All other steps are determined by the word, the circuit and earlier choices. The bit strings are prefix free because decoding stops as soon as the proof is complete. Thus at most $`2^u`$ proofs have at most $u$ such gates. For a uniform further mask,

```math
\Pr_J[\exists\text{ rejecting proof at } y^J
\text{ with at most }u\text{ ambiguous gates at }y]\le 2^u r .
\qquad (24)
```

Consequently, for linear $K,b$ all but an exponentially small mass of additional masks either accept or force **every** surviving rejecting proof to contain linearly many distinct physical AND gates where a choice had been available **before** the additional erasures. This does not assert that the alternatives stay available afterwards. A formula can have many different rejecting certificates, and a circuit can keep their physical cost small by reusing gates. In particular (22)–(24) do not replace the assignment test for one pair of fixed proofs.
