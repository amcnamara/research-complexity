# Information from completed pairs

[Model, marking experiment and identities (1)–(5)](pilots.md)

The following test applies to arbitrary interleaving. Its numerical consequence for simultaneous choices also allows an unbounded number of reads of $c$, including before the pilot, and a single global choice of report after the pilot.

Use natural entropy $h$ for a bit. Write $`\mathcal H`$ for entropy in nats and set

```math
\kappa=\ln 2-h(13/27),\qquad \lambda=1/81+1/100 .
```

Keep the initial data $H$ from the marking experiment. This includes all pilot signs and the inputs outside $S$, but no marked truths. Write $C$ for the marked third inputs and $`F_S`$ for the vector of actual order signs in index order. After the real experiment draw $Z$ on $S$ by taking the reconstruction, adding **fresh independent** answer errors of probability $1/3$ and inverting. This draw is independent of everything else given $`B,W,S`$. The observer and reader never see it.

Then

```math
\boxed{\lambda A^2\ \le\ \kappa+
\frac{I(Z;F_S\mid H,C)}{nr}+o(1)
\ \le\ \kappa+\frac{\mathcal H(F_S\mid H,C)}{nr}+o(1).}
\qquad (6)
```

In fact the first left side can be strengthened to

```math
\frac12\left[\ln 2-h(1/2+A/9)+\ln 2-h(1/2-A/10)\right].
\qquad (7)
```

Only one choice of report is allowed. The second term on the right measures what the schedule can convey about a new sample from that report once the pilot experiment and third inputs are given. It does not count as an extra report charge.

## Consequences

* If every label can be selected together using just the pilots, coins and third inputs, $`F_S`$ is already known given $`H,C`$. The same conclusion of the bound holds for conditional entropy $`o(nr)`$. By (2) and (6) these protocols require
```math
\rho\ge \frac{46}{27}-\frac13\sqrt{\kappa/\lambda}-o(1)
\quad\text{with leading constant about }1.645298.
```
* Even if the signs are chosen sequentially from earlier completed pairs, at $`\rho=128/81+o(1)`$ they must have at least $`\lambda(10/27)^2-\kappa`$ nats of conditional mutual information per expected mark with $Z$, up to vanishing errors. This exceeds $0.002379$. Indeed (2) forces $`A\ge10/27-o(1)`$. This test still works after giving the analyst the complete truth in **all but** the rare marked groups. One can thin the marks to any smaller probability $r$ with $`\gamma/r=o(1)`$.
* Conditional lists of size $`\exp(o(nr))`$ containing the signs with probability tending to one suffice for the first conclusion. To see this, encode the success flag, the list index on success and the whole marked sign vector on failure. The expected cost of the last part is $`o(nr)`$ by Cauchy–Schwarz and $`\mathbb E|S|^2=(nr)^2+nr(1-r)`$. Vanishing marked fraction of mismatches to a given predictor also suffices, by coding the mismatch vector using conditional subadditivity and concavity.

The first conclusion rules out the local target $128/81$ even for growing pilots in this simultaneous regime. It leaves room for a strict saving below $46/27$. The unrestricted information term in (6) may be positive.

## Entropy of the fresh sample

We first claim

```math
\mathcal H(Z\mid H)\ge nr\ln 8-o(nr),\qquad
I(Z;C\mid H)\le nr\kappa+o(nr).
\qquad (8)
```

For the first inequality couple a copy of the actual marked triples and a copy of the fresh triples conditionally on $`H,B`$. The coupling is only to compare entropies. Use index order. Given the past, couple the next actual conditional distribution on eight symbols to its product backward marginal with the minimum probability of mismatch, namely their total variation distance. This is achieved by matching the common masses first. For the next actual conditional use only the previous actual triples, so the marginal law is right. The other marginal is the prescribed product since its next distribution is fixed given $`H,B`$.

Under $`P^\circ`$ given $`H,B`$, the marked triples have exactly that product backward law. By (1), conditional chain rule, Pinsker and Cauchy–Schwarz, the expected number of mismatches in the coupling is at most $`nr\sqrt{\gamma/(2r)}`$. Given the fresh vector and $H$, describing the actual vector takes at most $`nr[h(e)+e\ln7]`$ nats of conditional entropy for mean mismatch fraction $e$ normalized by $`nr`$. Encode the indicators and which of the seven other atoms occurs at each mismatch, using concavity over contexts and positions. Since $`e=o(1)`$ and the actual marked triples are uniform given $H$, this proves the first claim about the marginal distribution of the fresh vector. Return now to the independently drawn $Z$.

For the second inequality use $`I(Z;C\mid H)\le I(B;C\mid H)`$. Given $`H,B`$ under $`P^\circ`$, the errors in the marked third inputs are independent with probability $13/27$ because they are parities of three answer errors. By (1) the expected divergence of the actual conditional third inputs from this law is at most $`n\gamma`$. The expected cross entropy differs from $`nr h(13/27)`$ by at most $`nr\sqrt{\gamma/(2r)}\ln(14/13)`$, using the same chain rule bound on mean variation. Subtracting divergence gives $`\mathcal H(C\mid H,B)\ge nr h(13/27)-o(nr)`$, proving (8).

## Two independent sign tests under the uniform comparison

Let $`v_Z,w_Z`$ denote $`v,w`$ from (5) with the reconstruction replaced by $Z$ and with the original $`o,c`$ kept fixed. Put

```math
U=F\tau(v_Z),\qquad V=F\chi_{w_Z}\tau(v_Z).
```

In answer coordinates, both components of $D$ are parities of two answers. Multiplying their characters by $`\chi_{\widehat c}`$ leaves single answer characters. Thus the fresh sample attenuates the two tests in (5) by $1/9$ and $1/3$ respectively. It follows that

```math
\mathbb E_* U=A/9+o(1),\qquad \mathbb E_* V=-A/10+o(1).
\qquad (9)
```

The mean fraction $b$ of marked indices with $`\tau(v_Z)\ne0`$ is $`1/2+o(1)`$. Indeed in the reference law the marked pilot signs $o$ are independent uniform pairs even given $`S,B,W`$, the entire word and the fresh sample. The additional sampling kernel for $Z$ costs nothing in (1). Conditional chain rule and Pinsker on these sign pairs show a deviation at most $`\sqrt{\gamma/(2r)}`$. This claim averages over $F$, which cannot affect the indicator.

By (8) and the entropy chain rule the expected divergence of $Z$ given $`H,C,F_S`$ from independent uniform triples is at most

```math
nr\kappa+I(Z;F_S\mid H,C)+o(nr).
```

Lower bound that divergence by the sum of the marginal divergences in these contexts. For each fixed context, under the uniform comparison $`(v_Z,w_Z)`$ is uniform on eight atoms by invertibility. Conditional on a nonzero test, $`U,V`$ are independent fair signs. For the actual conditional law, keep only divergence on the nonzero branch and use subadditivity there. Averaging with weights equal to the actual nonzero probabilities and applying convexity, the normalized lower bound is

```math
b\left[\ln 2-h\left(\tfrac12+\frac{\mathbb E_*U}{2b}\right)
+\ln 2-h\left(\tfrac12+\frac{\mathbb E_*V}{2b}\right)\right].
```

By (9) this yields (7) up to $`o(1)`$. Binary Pinsker gives (6). Conditioning on the nonzero branch matters because $U$ and $V$ have a common zero event.
