# Soundness from a list of sets fixed to one

**BAND · sim-band-separator · [family](../../../../../../OBLIGATIONS.md)**. Here is a sufficient extra property for the [fixed K3 endpoint question](packing.md#what-a-cover-buys) and a second obstruction. This time there is **no cap** on the number of inconsistent bits. The obstruction applies if the guarded pieces also retain certain rejecting words. The endpoint test does not require that extra behavior.

## One-sided use of the ordinary circuit

Use the [masks, complete pairs and guards](extraction.md#a-sufficient-source-property-with-its-costs) from (4). Take $q$ branches with positive preprocessing of size $S_0$ including an optional repair $R$. Each branch $i$ has a fixed nonempty list $`\mathcal A_i`$ of subsets of the active coordinates. Its conflict set at an input is $`K_i=P_i\cap N_i`$. Identify words with their supports. Require the following conditions.

* At every low yes, either $R$ fires or some enabled branch has $`f(P_i)=1`$.
* At every upper no, $R$ is off and **for each** enabled branch there is **some** $`A\in\mathcal A_i`$ with

```math
K_i\subseteq A,\qquad f(P_i\cup A)=0. \qquad (9)
```

Lists can depend on the target and length. The entry justifying rejection can change with the input. No selector for the entry is needed. Under the fixed eventual ordinary size hypothesis take $`s_i\le n^\alpha`$ for one fixed exponent $`\alpha`$ at every sufficiently large length. For each listed set, pin its positions to one by hardwiring their signal pairs to $`(1,0)`$. Compute

```math
R\ \lor\ \bigvee_i\left(
T_i\land\bigwedge_{A\in\mathcal A_i}
C_i^+(P_i\cup A,N_i\setminus A)
\right). \qquad (10)
```

At a low yes served by the branch, **every** copy supports the word $`P_i\cup A`$. This word is accepting by increasingness. The signal for its complement is present on every missing bit by completeness. At an upper no the copy witnessing (9) is fed exactly complementary pairs and rejects. No assumption about other copies on inconsistent signals is needed. For example, the proof still works with a circuit augmented by OR of all contradictions $`x_j\land\neg x_j`$. For this particular augmentation, (9) is even necessary for rejection by the enabled branch. An uncovered conflict forces that copy high. The augmentation costs at most $3r$ extra ordinary gates and can be used to test any claim robust to the supplied description.

Charge $`3r`$ gates per branch for masking, completeness and the guard, at most $`2s_i`$ per lifted copy and binary AND/OR assembly. With $`m_i=|\mathcal A_i|`$, an upper bound is

```math
S_0+\sum_i\left(3r+m_i(2s_i+1)+1\right).
```

Use the one common ordered ignored input, or add $`p(p-1)`$ gates once to sort arbitrary ignored inputs into the chain. Pinning uses constant wires, with at most $`r\sum_i m_i`$ bits to specify the sets. Under polynomial total list length and polynomial preprocessing size all costs have one polynomial bound. For a constant cap $b$ at enabled upper no, take all sets of size at most $b$. The actual clash set is one entry and is contained in $`P_i\subseteq x`$. This discharges the off-complement rejection condition of the [positive cap test](extraction.md#a-sufficient-source-property-with-its-costs) for supported low witnesses. In general (9) allows very large sets, even bits outside $x$ if the enlargement remains negative.

[Ikenmeyer et al., Lemma 5.2 and Theorem 5.3](https://arxiv.org/pdf/1711.01904#page=14) handle instability in prescribed positions with hazard-free multiplexing and combinations of sets. Here only an accepting completion must be preserved and one enlarged rejection found. Increasingness permits **one** fixed assignment per set irrespective of its cardinality. This gives no general hazard-free implementation. The [earlier template lower bound](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md#the-bound) requires a template fixed independently of the function. The next test allows arbitrary K3-dependent lists and preprocessing.

## Why preserving whole low layers fails for these lists

Use [the same root restriction](packing.md#a-family-of-incompatible-witnesses-inside-k3). With $`w=\lfloor\sqrt{n/8}\rfloor`$ and $`k=\lceil w/2\rceil`$, choose $`t=\lfloor w/8\rfloor`$ triples of vertices. In triple $j$ keep one edge fixed high and use the other two incident edges as a labelled pair, labels zero and one. Between triples put all edges. Split the remaining $`w-3t`$ vertices into $`k-1-2t`$ nonempty independent parts, possible at large $w$. Put all edges across parts and to triples.

Choose $`\sigma\in\{0,1\}^t`$. Set just edge $`\sigma_j`$ of pair $j$ high. The resulting active word $`Y_\sigma`$ is negative, since every triple contributes two vertices and the whole maximum is $`k-1`$. For $`D\subseteq[t]`$ with $`|D|=d`$, $`1\le d\le\min(t,\Delta)`$, delete the chosen edge at each position of $D$ to obtain $`X_{\sigma,D}`$. This is still negative. Each triple still contributes two vertices via its fixed edge. Turning **both** edges of any one pair high suffices to accept even starting from $`X_{\sigma,D}`$. As before $`L(X_{\sigma,D})\le U(Y_\sigma)`$.

**Extra requirement.** At every such low input at least one branch is enabled and retains the whole active word, $`P_i(L(X_{\sigma,D}))=X_{\sigma,D}`$. Different branches may do so at different inputs. This follows from retaining the active query throughout the low layer. No exactness of the zero signals is required, even there.

For each incidence $`(\sigma,D)`$ choose a retaining branch $i$. The branch is enabled at the corresponding upper no. Choose a listed set $A$ witnessing (9) there. We will charge at most $`2^{t+d}`$ incidences to a fixed $`(i,A)`$.

At that upper input define $I$ to be the positions where $`P_i`$ lacks the edge chosen by $`\sigma`$. For fixed $`i,\sigma`$ this is determined, independently of $D$. The following three facts encode the charge.

1. Propagation gives $`P_i\supseteq X_{\sigma,D}`$, so $`I\subseteq D`$. In particular the high recursive child, all intercomponent edges and every fixed triple edge are present.
2. $A$ cannot contain both edges of any pair, or $`P_i\cup A`$ would accept. Let $J$ be the positions it mentions and let $H$ be the positions in $J$ where it prescribes the edge opposite to $`\sigma`$. The same argument gives $`H\subseteq I`$.
3. On $`D\setminus I`$ the chosen edge was missing below, so its zero signal was present by completeness. Its one signal is now also present. By (9) the chosen edge belongs to $A$. Thus $`D\setminus I\subseteq J`$.

Record $`\sigma`$ outside $J$ and the characteristic vector on $J$ of $`H\cup(D\setminus I)`$. This uses $t$ bits. The marked set lies in $D$. Use at most $d$ more bits, in increasing position order and padded by zeros, to distinguish $H$ in that set. Recover $`\sigma`$ on $J$ by reversing exactly the entries of $A$ marked as $H$. Now $I$ is determined by the upper circuit. Unioning $I$ with the marked set recovers $D$. This injection counts incidences even when several have the same low word. Hence

```math
2^t\binom td\le2^{t+d}\sum_i m_i,\qquad
\sum_i m_i\ge 2^{-d}\binom td. \qquad (11)
```

At any putative total list bound $`n^C`$, fix $`d\gt2C`$. Eventually a diverging gap allows this $d$ and the right side grows as $`\Theta_d(n^{d/2})`$. So even allowing many possible calls per weight cannot preserve all these low negatives with polynomial lists. This extra requirement cannot be inferred from endpoint coverage. A separator used as a guard can disable all of them.

## Decision and checks

The first missing implication for (10) is a construction of the low coverage and upper no lists **together**, from ordinary size alone. No saving follows here. The [accepting pattern count](packing.md) instead constrains localization on upper yes, without preserving low no inputs. The [extraction argument](extraction.md) shows what the preprocessing would already have to compute at small upper no caps. These are different tests of the same proposed cover.

[Pins.lean](Pins.lean) checks acceptance after pinning, rejection given (9) and the pointwise set identity in decoding. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph, incidence count and asymptotics are by hand. [pins.py](pins.py) checks 4,320 complete signal and pin cases across the increasing three-bit functions. It finds 468 cases with all conflicts covered but a negative maximum changed to positive. For all 28 parameter pairs through seven slots it tests the encoding and maximizes the allowed incidence count per pin under the three combinatorial conditions, allowing arbitrary upper missing sets. At seven slots and three deletions, one fixed branch and set can account for at most 320 of 4,480 incidences by this finite test. The script checks the local triple and part counts separately. It does not test full K3 circuits. Priority and independent review remain open under [the search limits](extraction.md#scope-and-verification).

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-separator
python3 -B "$dir/pins.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Pins.lean")
node graph/github_math.cjs "$dir/pins.md"
```
