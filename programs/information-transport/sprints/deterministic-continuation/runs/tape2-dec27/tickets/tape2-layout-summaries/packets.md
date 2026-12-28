# Keep a dense measurement fixed during replacement

Use the [field planting](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pool.md#marginal-and-protected-work) and [paired cube](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.md#match-opposite-bits-across-the-halves) at the stated parent revision. Logs are binary. Fix rational $`0\lt\mu\lt1/8`$. For sufficiently large $n$ use

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log S\rceil,\quad Z=SL,\\[0pt]
Q&=2^{\lfloor(\log Z)/2\rfloor-8},\qquad w=Q/4096,\qquad
t=\lfloor Q/\sqrt n\rfloor,\quad H=Q\lfloor Q/t\rfloor .
\end{aligned}
```

At one seed fix the parent support of $M/Q$ rows of $Q$ mask bits, $`32Z\le M\le33Z`$. XOR with the planted table $P$ there and leave all other addresses unchanged. In the cube $C$ there are $F\lt Z/1024$ fixed bits and $R=(M-F)/2$ freely oriented pairs. Each pair has opposite bits at its endpoints in opposite halves of one row. All left halves together determine a member of $C$. All right halves do too.

Here is the local step. Start with **any** product $D$ of sets of allowed $w$-bit strings on the blocks of a common cyclic shift within rows. Fix $b\le H$ linear equations over the binary field, in all $M$ bits, with arbitrary right sides. We decompose the intersection into at most

```math
2^{66Z/4096+o(Z)}
```

products on larger sets of coordinates. Each is closed under taking the left halves from one member and the right halves from another. If every mask in the intersection gives a genuine NO, each such product $E$ satisfies

```math
|E|\le 2^{M-Z/5},\qquad |E\cap C|^2\le |E| . \qquad (1)
```

All rejecting replays in the application must work on the full comparison set, including masks outside $C$. Intersect with $C$ only for counting.

## Two partitions of the same positions

Let $`m=2^{\lceil\log n\rceil}`$. In the fixed order of the rows take successive groups of $m$ whole rows. A **packet** is the concatenation of their left halves or the concatenation of their right halves, in increasing row and column order. There are $`g=2\lceil M/(Qm)\rceil`$ packets. In the last group treat absent rows as fixed zeros, padding each packet to length $W=mQ/2$. The two kinds of partitions serve different purposes.

* Use the shifted small blocks for the machine visits. In every row fix all the bits of any block meeting both halves, including a possible wrap through column zero. There are at most two such blocks per row. In all this costs $`J\le 2wM/Q\le66Z/4096`$ bits. Discard choices violating their original allowed sets. Every remaining block is wholly inside one packet.
* For measurement matrix $A$, fix the $b$-bit vector of partial sums of each **packet**, using its columns of $A$ and the actual bits in natural coordinates. Keep just tuples with the prescribed total XOR. The log cost is bounded by

```math
gb\le 2\left(\frac{M}{Qm}+1\right)H=O(Z/\sqrt n+H)=o(Z).
```

Given these choices the remaining conditions are independent across packets, with arbitrary correlations inside each one. Every point in the original intersection is in one such product and every point in each product is in the intersection. This works also for inconsistent equations and rank loss. The argument charges no gate for evaluating $A$ because the positive completion below only needs to select **one member** of a specified product. Finding it efficiently is a different question.

For the second bound in (1), map an ordered pair of members of $E\cap C$ to the word of all left packets of the first and all right packets of the second. The image is in $E$ by independence across packets. Either half determines its donor in $C$, so this is injective. Imposing a parity on all the fine blocks and then splicing arbitrarily could fail even for one equation. Fixing packet contributions before mixing addresses that failure.

## A circuit selecting a member

For a nonempty product of packet sets put $`\Delta=M-\log |E|`$, $`\ell=\lceil\log L\rceil`$ and

```math
v=L-\log W-8\ell=(1/2-o(1))L .
```

The same [piece selection proof](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md#a-prefix-that-pays-for-its-selection) gives a full truth table in this product with at most

```math
S/4096+2\Delta/v+o_\mu(S)
```

gates. Here are the changes and costs.

1. Work on $g$ strings of length $W$. Zero padding adds $gW-M\lt 2W=o(Z)$ to total deficit. Local coordinates are the low column bits within a half preceded by the row's index within its group. For the actual input address, test its suffix row name against all $M/Q$ designated names. By fixed wiring OR the matching indicators to form the index bits and group indicators. The most significant bit of the low column selects the half. There is a separate test that some name matched. This costs $`O(nM/Q+g)=o_\mu(S)`$ gates including the suffix test. No input address requires a stored table of answers for arbitrary names.
2. In a packet use the parent's first prefix at which the remaining deficit drops by at least $v$, or a final whole piece when the deficit is less than $v$. The conditional count argument holds for **any** allowed packet set. Its dyadic range of prefix lengths of largest fair mass has probability at least $`2^{-v-1}/L`$. There are at most $L$ scales since $`1+\log W\le L`$ eventually. At each scale and aligned window of starts use a list of $`4L^2 2^v`$ fair templates, shared between packets. Within one packet, each successful choice leaves that window of starts for that scale. Thus failure probability per attempt is at most $`\exp(-2L)`$ over still fresh templates. Union bound separately analyzed packets using $`gW\exp(-2L)=o(1)`$. Any one successful family suffices.
3. Build the local coordinate indicators and suffix indicators in $O(W+n)$ gates. The [prepared template prefixes](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md#wire-count) cost at most $`12WL^3 2^v\le 12\cdot 2^L/L^5=o(S)`$. Truncate each chosen piece on the left and OR the resulting pieces within each packet. This takes at most two gates per nonfinal piece and one per packet. There are at most $`(\Delta+gW-M)/v`$ nonfinal pieces in total. Enable the selected packet by its group and half, OR the results and suppress unmatched names, in $O(g)$ further gates. Add the planted lookup, XOR and even two paid constants. All counts use binary AND and OR, unary NOT, free primary inputs, output selection and fan-out.

If $`\Delta\le Z/5`$, the coefficient of $S$ is at most $`1/4096+4/5+o_\mu(1)\lt1`$. This proves the first bound of (1) by exactness. The enlargement from $w$ to $W$ costs only $O(\log n)$ in the denominator $v$. It allows an entire group of halves to contribute its vector jointly.

## A protocol version

The same proof works whenever, for each shift, a summary fiber relative to the profile can be covered by $`2^{Z/256}`$ products on the packets, each sufficient for the summary there. Charge $Z/256$ instead of $gb$ in the count. In applications the fine product already fixes every block weight, so all combinations belong to the profile. A transcript from a deterministic communication procedure with one participant per packet and at most $`\lfloor Z/256\rfloor`$ public bits gives such a cover when its output determines the summary. Each next speaker and termination are fixed by the transcript and shared parameters. Each reply constrains one packet, and a transcript therefore cuts out a product relative to the profile. Public leaf transcripts are prefix-free.

The [old protocol test](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/limits.md) uses one participant per **small block**. Products for those participants become packet products after fixing the crossing blocks, so that test works too in the stated transcript budget. Sending all $b$ partial sums separately from each small block would use $bM/w$ bits. At $`b=\lfloor H/8\rfloor`$ this is $`\Theta_\mu(Z\sqrt n)`$, even before selecting any machine visits. This is a cost of that particular encoding. It proves no lower bound on all protocols. The packet proof moves the expensive part of enforcing a summary into the circuit existence argument. The physical head still crosses the original small blocks.

The number of protocols allowed to depend on the selected list needs a **separate** bound. Neither their description nor a transcript is provided to the decider.
