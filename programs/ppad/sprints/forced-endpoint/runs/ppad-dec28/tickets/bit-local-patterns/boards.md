# Two controls for the local tests

The [exact necessities](groups.md) distinguish arithmetic constraints on the scores from the occurrence of all three patterns. Here are two inexact pairs. Both pass even the reweighted three-mean and occurrence tests below, while failing on explicitly specified even inputs. The first also passes the [rare-region occurrence test](tails.md#exact-parity-forces-all-three-patterns-in-this-region) for a whole class of possible observations. The second shows the cost of retaining the wrong signs in just that region.

## Fixed signs, all placements

Use $`k=\lfloor n^{11/20}\rfloor`$ and the [first sample](sample.md). For the [second sample](tails.md) use $`l=\lceil 10^7 n\ln n/m\rceil`$ with the chosen repair window length $`m=\Theta(n^{29/40})`$. At the same input write

```math
 N,\ S,\ J=S^2,\ y=J/N=Z^2,\qquad
 N',\ S',\ J'=(S')^2,\ T=S'/\sqrt{N'} .
```

Fix the second sample first. Choose the first sample with the [additional law guarantee](sample.md#many-further-laws-with-limited-descriptions) specified below. Both sets of advice are fixed across all placements. Write $`D=2\lfloor n^{2/5}/2\rfloor+1`$, $`M=65536`$ and $`e\in\{0,1\}`$ for the variant. To keep the scale odd for every tag count, put $`B=2N'+1`$ and $`a=2N'/B`$. Use the signed integers

```math
 \begin{aligned}
 C&=1+8J-10N,\qquad G=1+14N-2J,\qquad W=1+2J,\\[0pt]
 f_0&=-DBC-2eMNJ',\\[0pt]
 g_0&=DBWCG-2eMN^3J'.
 \end{aligned}                                              \qquad (1)
```

For $`e=0`$, these are the central factors from the [earlier pair](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/boards.md#the-two-signs) up to a positive scale. Here $C$ is positive exactly when $`y\ge5/4`$ and $G$ exactly when $`y\le7`$. Thus if $C$ is negative then $`G,W`$ are positive and $`g_0`$ is negative. If $C$ is positive then $`f_0`$ is negative. Switching to $`e=1`$ can only decrease the scores. They never both accept, even after resolving ties, since $`f_0,g_0`$ are odd.

For $`e=1`$ both are strictly negative throughout $`|T|\gt n^{1/5}`$. Indeed the two scores divided respectively by $`8DBN`$ and $`32DBN^3`$ are

```math
 \begin{aligned}
 F_0 &= 5/4-y-1/(8N)-e a M T^2/(8D),\\[0pt]
 G_0 &= (y+1/(2N))(y-5/4+1/(8N))(7-y+1/(2N))-e a M T^2/(32D).
 \end{aligned}                                              \qquad (2)
```

The positive part of the product in the second line is at most $`8\cdot9\cdot8`$ since it vanishes above $`y=7.5`$. When $`|T|\gt n^{1/5}`$, we have $`T^2/D\gt1/2`$ for large $n$ and $`a\ge2/3`$. Even $`M/(3\cdot32)`$ exceeds the product bound, so the subtraction is sufficient in both lines.

Let $E$ be any set of at most $`\lfloor k/\lceil\log_2 n\rceil\rfloor`$ even sizes. For $r$ marks put

```math
 A(r)=\prod_{i\in E}(r-i)^2,\qquad P_1=A(r)f_0,\quad P_2=A(r)g_0 .
```

The two normalized board scores will be $`f=3(1+2P_1)`$, $`g=3(1+2P_2)`$. Use AND. Both signs are positive for $`r\in E`$. Otherwise they are the signs from (1). This makes the family correct for every odd input and exactly the even sizes in $E$. The boards are valid everywhere, including the erroneous layers. As in [the parent size test](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/boards.md#exceptional-even-sizes), take the even sizes within $`k/(2\lceil\log_2 n\rceil)`$ of $`n/2`$. On uniform subinputs of **every** top set the error is at most $`2\exp(-k^2/(2n\lceil\log_2 n\rceil^2))=o(1)`$. In a worst-case test each omitted even input fails.

## Printing and verification of both boards

Use positive membership words with signs determined by the address. A square uses ordered pairs of words, including repetitions. A product concatenates ordered choices. Each integer multiplicity has a separate copy number and each summand has a tag. Keep every cancellation. Set

```math
 \begin{aligned}
 C_*&=1+8N^2+10N,&G_*&=1+14N+2N^2,\\[0pt]
 W_*&=1+2N^2,&A_*&=\prod_{i\in E}(r+i)^2 .
 \end{aligned}
```

The $`r-i`$ expansion has one positive word per marked address and $i$ negative constants. The exact active counts of $`P_1,P_2`$ are

```math
 U_1=A_*(DBC_*+2eMN(N')^2),\qquad
 U_2=A_*(DBW_*C_*G_*+2eMN^3(N')^2).
```

Both $N$ and $`N'`$ count selected active tags. The positive factor $B$ uses two copies of the latter list and one constant. Only $S$ and $`S'`$ use signs. A word has at most $`48k+16l+2|E|`$ membership probes. Its address stores the mark names of width $`2n`$, sorted lists within each chosen subset, tags, copy numbers, selectors and unique padding. Both independent-advice tests and all other processing have polynomial-size circuits. Addressing all **possible** words needs only polynomial width even when many are inactive.

Use the [verified geometry](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/boards.md#geometry-and-verification) on each print. For word width $w$ take four by two boxes of side $`36\cdot 2^w`$ with southwest to northeast diagonals, the prescribed left bottom exterior face, and otherwise default label two. At the seam use three lists of pair slots for the possible words and two positive bias slots. At slot $i$ set heights $`4i+2,4i+3`$ to one then zero for a positive active unit and the reverse for a negative one. Inactive slots retain the default. The only adjacent zero and one labels are those in these slots and on the prescribed exterior edge. Hence each active slot gives one full right face of its sign and one opposite left face. The exterior contributes positive one on the left. Thus for $`a=1,2`$

```math
 d_a=3P_a+2,\qquad 2d_a-1=3(1+2P_a),\qquad H_a=6U_a+5 .
```

Both charges $`d_a,1-d_a`$ are nonzero with opposite signs. Only the two bottom boxes adjacent to the seam are occupied. This gives sign agreement and radius-zero coverage. Supply the fixed exterior face. The answer is independent of the particular valid supply. Checking a face verifies the address and reads three labels with a constant number of word tests, including half and orientation. Under [the joint observation protocol](groups.md#the-observations) both prints, headers, supplies and full address circuitry are charged. Setup and all four decoder branches use zero probes, and $`q_0=O(k+l+|E|)`$. No extra answers are used. Reuse of physical gates and advice is allowed across both questions.

Taking the larger actual cap gives $`\ln H=\Theta(k)=o(n^{3/5})`$, since $`\ln N=\Theta(k)`$, $`\ln N'=\Theta(l)`$, $`A_*\le(2n)^{2|E|}`$ and at size $n$ we have $`A_*\ge1`$. This bound also controls coefficient norms on every top cube since each surviving unit is active at the top. Neither size nor verification counts assume that signed cancellation reduces the face cap.
