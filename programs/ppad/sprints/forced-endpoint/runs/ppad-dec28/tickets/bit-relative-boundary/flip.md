# One diagonal changes the possible answers

A single interior edge flip adds two legal endpoints, one of each sign, even with **all vertex labels fixed**. This defeats reading a relative signed count from a triangle's side and orientation on the strength of boundary invariance alone. It also supplies a common answer to instances with opposite decisions.

## Faces and directed edges

Take the unit grid on $`[0,8]\times[0,H]`$ with $H=3M+3$ and integer $M\ge 1$. The seam $x=4$ separates left and right cells. The exterior vertices have label $2$ except for $`(3,0)`$ and $`(4,0)`$, labelled $0$ and $1$ respectively. The one exterior edge with both these labels runs from $0$ to $1$ counterclockwise. Attach a distinguished source there.

Write $A,B,C,D$ for the southwest, southeast, northeast and northwest corners of each cell. Use counterclockwise triangles $ABC,ACD$ in that order except for the specified flip. An answer is **any triangle with all three labels**. Its sign is positive for the cyclic orders of $012$ and negative for the other three orders. Its side $r$ is $0$ on the left and $1$ on the right. Test the bit $`v=r\mathbin{\oplus}[\text{negative}]`$ against $`b=[d\gt 0]`$, where $d$ is the signed sum of right answers.

A face receives an arc across a counterclockwise $01$ edge and sends one across a $10$ edge. Interior incidences agree as they have opposite traversals. The exterior arc comes from the source. A full triangle has one such edge, a sink for positive sign and a source for negative sign. Other triangles have either no such edge or one of each kind. For the [exact endpoint convention](../../../../../../CONTROL.md), set each absent proposal to self. A vertex missing both proposals becomes a loop, and a vertex missing just one cannot acquire a mutual loop. Thus the legal answers are precisely the full triangles, including the negative ones away from the distinguished source.

The sum of incoming minus outgoing incidences over a half cancels its internal edges. Only its oriented boundary remains. In particular the two sums add to $1$, and keeping the seam and exterior fixed preserves both sums.

## Two triangulations on the same vertices

The interior test cell has southwest corner $`(6,2)`$. Give $A,B,C,D$ the respective labels $0,2,1,2$. Keep all immediately surrounding vertices at $2$. Before the flip this one cell uses diagonal $BD$. Afterward it uses $AC$.

| Diagonal | Faces | Counterclockwise labels | Full answers | Values of $v$ |
|---|---|---|---|---|
| $BD$ | $ABD,BCD$ | $022,212$ | none | none |
| $AC$ | $ABC,ACD$ | $021,012$ | right source, right sink | $0,1$ |

The cell has no $01$ perimeter edge in either direction. Only one new directed arc appears, from $ABC$ to $ACD$. Neither endpoint lies on the distinguished path. The whole relative count $d$ and the decision $b$ stay fixed. Exactly one new answer reports $v\ne b$. Both new answers have the same side, so the side alone also fails for $b=0$.

## All other answers, on both sides of the decision

Choose $`a\in\{0,1\}`$. Put label $0$ at $`(4,1)`$ when $a=1$, and $2$ there otherwise. At heights $3j,3j+1$ for $1\le j\le M$, independently place one of the following pairs on the seam, in ascending order. All unspecified vertices have label $2$.

| Seam pair | Additional arc | Signed contribution to $d$ | Values of $v$ |
|---|---|---|---|
| $20$ | none | $0$ | none |
| $01$ | right source to left sink | $-1$ | $0,0$ |
| $10$ | left source to right sink | $1$ | $1,1$ |

At the bottom the first face of cell $`(3,0)`$ is a left sink for $a=0$. For $a=1$ this face sends the arc across the seam to the second face of cell $`(4,0)`$, a right sink. Either way the bottom yields one answer with $v=a$. The intervening rows of label $2$ and the isolation of the test cell exhaust all possible edges between labels $0$ and $1$.

If $`k_{01},k_{10}`$ count the two active pair types, then $`d=a+k_{10}-k_{01}`$. Before the flip, using only inactive pairs and active pairs with vote $a$ gives $b=a$ at every answer, with $2k+1$ answers for $k$ active pairs. Already for $k=1$ these include both signs and both sides. After the flip, the two new faces with fixed addresses occur for both values of $a$. Even their entire directed component is identical. No function of that component alone can always report $b$. This does not exclude looking elsewhere in the input.

## Replay and scope

Run `python3 -B flip.py` here. The [audit](flip.py) checks all $1\le M\le5$, choices of $a$ and assignments of the three pair types. It builds both incidences of each shared edge, checks the perimeter, pads unused codes with loops, and compares the entire mutual arc set and every answer with the tables. There are 726 pairs of grids and 11,656 answers across the grids. In 62 pairs per bit the initial answers agree. In every pair the flip adds the stated two answers. The script also checks the vote difference and the one-vertex changes from an inactive pair to $10$. These are finite checks. The construction above works for arbitrary $M$.

The signed cancellation used here is classical. See [Friedl, Ivanyos, Santha and Verhoeven, `4, Definition 8, Theorems 1–2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=5). This example concerns extraction from an arbitrary endpoint, including disconnected components. No priority or unrestricted lower bound is claimed.
