# A locality-two path whose proposals expose only cuts

[Finite checks](check_prefix.py) · [Prefix equations](Prefix.lean) · [Related projection](../bit-map-cost/transfer.md)

This is a structural control for predicting an accepting name. It forces the *only* answer to contain a gate trace while restricting how much a whole pair of proposals can reveal, even at malformed labels. It always reports red. The two-colour requirement remains separate.

## Gate access

Take $s\ge1$ gates in order. Gate one copies a supplied activity bit $a$. Every later gate has at most two earlier pins and gives zero on all-zero arguments. The first gate can supply a one on active inputs. Denote by $`G_a(x)`$ the vector of all gate outputs evaluated **in parallel on the old word** $x$ of length $s$. Write $`c=G_1(c)`$ for the trace obtained by evaluation in order. It exists and is unique by induction.

Use fixed pin names. Allow unknown table bits $`b_{ij}`$ only in gates of the form
```math
b_{ij}\land (x_{\pi(i)}\oplus x_{\pi(j)}),
```
where vertices $i,j$ have designated earlier colour pins. The same pin $`\pi(i)`$ is used across all comparisons involving $i$. A cut returns the bits of all edges with differently coloured ends for one chosen binary colouring. For disjoint blocks it can specify a different colouring in each. One evaluation of $`G_a(x)`$ needs just one cut. Splitting the two rows of a truth table onto separate input copies could lose this property.

**Claim.** In the [mutual edge convention](../../../../../../CONTROL.md), a width $O(s)$ target of locality two has exactly one nonzero endpoint, red, exposing $c$. Every whole successor needs at most two cuts and every whole predecessor at most one. All other data in the two proposals are fixed functions of the supplied label and known gates. These are bounds on observations, with arbitrary internal computation.

This uses the forbidden-predicate triple of [Lee, 16 December 2026, Lemma 3.1](https://zenodo.org/records/25293698) and the active re-evaluation idea of Lemmas 3.3–3.4 and Theorem 4.1 there. Compare [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) for local verification and the [ordered projection](../bit-map-cost/transfer.md#2-a-shallow-circuit-whose-normalization-costs-no-input-reads) at `487445313c539bb2e769e060594e1c6f533e2ac6` for locality two with linear width. Here a three-stage advance keeps the shared colour pins intact and limits all off-path disclosures. The general projection provides a different guarantee on individual printed bits.

## Proposals

Use four activities $`a_U,a_A,a_B,a_C`$. Stage $U$ has no other data. Stages $A,B,C$ respectively store the following fields.
```math
(m_A,x_A,r_A,\tau),\quad (m_B,x_B,r_B),\quad (m_C,x_C,y_C).
```
The tag $\tau$ is one bit. All other fields have length $s$. At stage $D$ write $`m_D^+=(a_D,m_{D,1},\ldots,m_{D,s-1})`$ and $`m_D^-=(m_{D,2},\ldots,m_{D,s},0)`$. AND between vectors acts coordinatewise.

The successor $S$ assigns the following new values using only old data.
```math
\begin{aligned}
a_U' &=0,\\[0pt]
(a_A',m_A',x_A',r_A',\tau')&=
 (a_U\lor a_C,m_C^+,y_C,G_{a_U\lor a_C}(y_C),a_U),\\[0pt]
(a_B',m_B',x_B',r_B')&=(a_A,m_A,x_A,G_{a_A}(x_A)),\\[0pt]
(a_C',m_C',x_C',y_C')&=(a_B,m_B,x_B,m_B^+\land r_B).
\end{aligned}
```
The predecessor $P$ uses
```math
\begin{aligned}
a_U' &=a_U\lor\tau,\\[0pt]
(a_A',m_A',x_A',r_A',\tau')&=
 (a_B,m_B,m_B\land r_B,r_B,a_B\land\neg m_{B,1}),\\[0pt]
(a_B',m_B',x_B',r_B')&=(a_C,m_C,m_C\land y_C,G_{a_C}(x_C)),\\[0pt]
(a_C',m_C',x_C',y_C')&=(m_{A,1},m_A^-,m_A^-\land x_A,m_A\land r_A).
\end{aligned}
```
Only the first output of $`G_{a_U\lor a_C}`$ uses that activity expression. Hence every output has at most two old pins. The three arguments $`y_C,x_A,x_C`$ account for every cut on every label.

Forbid each of the following separately.

* Two activities set.
* A nonzero field bit, including the tag, without its own activity.
* An adjacent rise in any mask.
* A final one in the mask of $B$ or $C$.

There are $O(s)$ such predicates, each using at most two bits. For each forbidden predicate $f$ attach three fresh bits $u,v,w$. Both proposals update them to $`(f,u\land\neg w,v)`$. On a mutual edge the two updates give $`v=f\land\neg v`$ at either end. Thus $f=v=0$ there and the remaining two bits vanish as well. Conversely zero triples impose no further restriction between clean cores.

## All mutual pairs

Write $`m_j=1^j0^{s-j}`$, $`x_j=m_j\land c`$ and $`r_j=G_1(x_j)`$. For any $`0\le j\le s`$, the equation $`x=m_j\land G_1(x)`$ forces $`x=x_j`$ by induction on the gate index. When $j\lt s$, $`m_{j+1}\land r_j=x_{j+1}`$ since the first $j+1$ gates use only the first $j$ pins.

A stage name below means that its activity alone is set, all other stages empty and triples zero. The only path is
```math
U\to A_0\to B_0\to C_0\to A_1\to\cdots\to B_{s-1}\to C_{s-1}\to A_s ,
```
where the data at $`A_j,B_j,C_j`$ are respectively
```math
(m_j,x_j,r_j,[j=0]),\quad(m_j,x_j,r_j),\quad(m_j,x_j,x_{j+1}).
```
The last two stages use $j\lt s$. Here is exhaustiveness.

* The all-empty core loops. On a clean core with one activity, the successor determines the next stage. From $U$ it gives exactly $`A_0`$, with inverse $P$ returning $U$. Also $P(U)=U$.
* For $A\to B$ the common mask is $`m_j`$ with $j\lt s$. Both words must equal $`x=m_j\land r_B`$, both gate vectors equal $`G_1(x)`$, and the tag equals $[j=0]$. This forces the listed data.
* For $B\to C$ the common word must satisfy $`x=m_j\land y_C`$, $`y_C=m_{j+1}\land r_B`$ and $`r_B=G_1(x)`$. Masking again gives the same prefix equation, and extension gives the longer prefix.
* For $C\to A$ the new mask is $`m_{j+1}`$, the tag is zero and $`x_A=y_C=m_{j+1}\land G_1(x_A)`$. The inverse also forces $`x_C=m_j\land x_A`$. This determines both stages.

Substitution using the prefix identities verifies all the listed edges. No clean $B$ can follow $`A_s`$. Conjugate both proposals by complementing the $U$ activity and permuting coordinates to put $`m_{A,1}`$ first. The physical source is zero, its predecessor equals itself and its successor has inverse zero. The empty-core loop remains a loop. The sole nonzero endpoint $`A_s`$ has first bit one and contains $c$. Neither relabelling increases locality or reveals another cut.

## Coverage

[Prefix.lean](Prefix.lean) proves extension, determination and all three prefix implications given the displayed mask and copy equations and an ordered map with a fixed trace. It also proves the mutual triple equivalence. The pinned Lean check with `--trust=0 -DwarningAsError=true` reports only `propext` and `Quot.sound` for the prefix facts and no axioms for the triple. The reduction to the equations, path, cost and relabelling are hand proofs.

[check_prefix.py](check_prefix.py) separately tests all 256 triple cases and enumerates every clean core, including arbitrary data, for 64 gate choices with repetitions at lengths one through four. It checks pin counts, source and colour and compares the full mutual relation with the path plus loop. There were 91,136 states and 608 mutual pairs over these trials.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_prefix.py
```
