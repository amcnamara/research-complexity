# Biasing many printed names at once

**Intermediate lemma for lift.** Let $`s=2^k`$, $m=O(s)$, $`w=\lceil\log_2 m\rceil`$. Consider $O(s)$ fields of $w$ bits. Each slot is fixed or a signed copy of one of a set of independently assignable source positions. Each position occurs in at most three slots altogether, allowing repetitions in a field and either sign. Fields can also come from a larger layout if we hold other inputs temporarily fixed.

Fix $`0\lt\theta\lt1`$. Designate any fields with at least $`\theta k`$ nonfixed slots each. There is a simultaneous assignment, a set $`Q\subseteq[m]`$ of size $o(s)$ and a list of $o(s)$ exceptional designated fields such that **every other designated field names an element of $Q$ whenever its name is legal, even after arbitrary changes of at most $`\theta k/24`$ slots in that field**. The slots allowed to change may have been fixed or variable, and need not be decided in advance. No assumption that the temporary assignment gives legal names is needed.

## Proof

Join two designated fields when they share a variable. The maximum degree is at most $2w$ since a slot has at most two other copies. Greedily colour the graph in at most $2w+1$ colours. Give each colour an independent uniform template of $w$ bits. For every variable with at least one occurrence here, independently choose an owner slot uniformly from its occurrences in the designated fields. Assign the variable so its signed copy at that slot agrees with the template of the owner field in that column. Fix any unused variables arbitrarily.

Consider one designated field. Let $H$ count its owner slots. This is a sum of independent indicators, one per distinct variable, that its owner is in this field. Its mean is at least $`\theta k/3`$ by counting occurrences and its variance is at most $w$.

Let $Z$ count agreements with its own template. Condition on all owners and all templates except its own. An owner slot agrees for sure. In any other column the printed bit is either fixed under this conditioning or a possibly complemented copy from a **different column** of its own template. Indeed another field owning this variable would have a different colour. Consequently

```math
\mathbb E[Z\mid\text{conditioning}]=(w+H)/2,
\qquad \mathop{\mathrm{Var}}\nolimits(Z\mid\text{conditioning})\le 8w .
```

For the variance, each agreement indicator depends on at most two independent template bits. Each such bit participates in at most four indicators, its own comparison and at most three occurrences of a variable assigned from its column. Thus at most $8w$ ordered pairs can have nonzero covariance, including self-pairs. This argument allows several neighbours to use the very same template.

Averaging, the mean is at least $`w/2+\theta k/6`$, and total variance is at most $8w+w/4$. By Chebyshev the probability of fewer than $`w/2+\theta k/8`$ agreements is $`O_\theta(1/k)`$. Some outcome therefore has only $o(s)$ exceptional designated fields. Even after the indicated changes, all remaining fields have at least $`w/2+\theta k/12`$ agreements.

Take $Q$ to be the legal indices whose binary names have that many agreements with **some** chosen template. For $`w\gt0`$ its size is at most

```math
(2w+1)2^w \exp\left(-2(\theta k/12)^2/w\right)=o(s)
```

by the fair binomial tail bound, since $`2^w\le 2m`$ and $`w\le 2k`$ eventually. With no designations take the empty set. This proves the lemma. The randomness serves only to select a fixed restriction after the layout is given.

## Stress test

Assigning a single common template to all fields would fail on two fields with the same variables in the same order and opposite signs. Their distances to every template sum to $w$. Run `python3 -B bias_check.py` here to check this through width eight. The [same script](bias_check.py) exhausts 7,712 conditional trials on four fields of width five. It tests repeated variables, mixed signs, constants and three neighbours with a shared template, including collisions of their owner columns. It checks the conditional moments and averages over owners with equal weight even when the number of outside template bits changes. The means for the four fields are $41/12$, $19/6$, $17/6$ and $37/12$. This finite calculation tests the ownership argument. The simultaneous restriction and asymptotics are handwritten.
