# Keeping one copy across a masked repetition

**PREFIX · candidate for [update](../../../../../../OBLIGATIONS.md).** A blank-start deterministic transducer with a pausable forward input and one work head can reach the first cut on every guarded prefix in $O(N)$ steps. Given **any** continuation of the prescribed length, by the endmarker it has a lossless record in a contiguous span of $O(D)$ sites. Neither the length nor a success signal is supplied. The record admits a delayed comparison at cost $O(DB)$.

Use [the guarded source](../tape2-prefix-guards/guards.md#parameters-and-exact-core) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf`. The reading result needs only its repetitions. In particular it holds with arbitrary unmasked core tables of the given shape, before any choice of an adjustment order or test of circuit size. All asymptotic claims are for large enough dimensions.

## Two widths suffice

Write $`N=2^n`$, $`S=\lfloor 2^{\mu n}\rfloor`$, $`L=\lfloor\log_2 S\rfloor`$, $B=SL$, $`k=\lfloor L/16\rfloor`$, $`h=2^{4k}`$, $R=32h$, $D=N/R$, with fixed rational $`0\lt\mu\lt 1/8`$. Put $`P_0=2^a`$, the least power of two above or equal to $`m=\lfloor(1-\epsilon)B\rfloor`$, for fixed $`0\lt\epsilon\lt 1/2`$. Let

```math
p_*=\mathrm{pow}_2(\lfloor B/2\rfloor),\qquad
t=16p_*,\quad w=ht,\qquad
\tau=16P_0,\quad W=h\tau ,
```

where the power function rounds **up** to the next or equal power of two. Since $`\lfloor B/2\rfloor\le m\le B-1\le2\lfloor B/2\rfloor`$, $`P_0\in\{p_*,2p_*\}`$. Thus the true length $W$ at a fixed $`(z,Z,y)`$ is $w$ or $2w$. Call that interval a row. Its $h$ successive values of $X$ take $`\tau`$ letters each, with lower coordinates $`D_1,D_2,r_1,r_2,p`$. At $z=0$ these words coincide. At $z=1$ each is the same word or zero, apart from the terminal query and payload. Leave the final two true rows completely unrestricted. They contain the cut after $N-b$ advances, with $b=m+W$.

## What the head does before it knows the length

Subscript nominal parameters by the guess $j$. Take a fixed initial literal segment of length $`2^{j_0-1}`$. Thereafter split addresses, starting at zero, into successive intervals $`[2^{j-1},2^j)`$. Use the parameters for $j$ within this interval. There are whole frames of length $`w_j`$, since it is a nondecreasing power of two with $`w_j=o(2^j)`$. Take $`j_0`$ large enough that every such interval has more than four frames. Keep its **last four frames literally**, regardless of the guess. The machine only needs $`\mu`$ and a fixed start convention. All integer parameters and counts for this schedule take polynomial work in $j$ with binary arithmetic, using integer powering and root comparison.

At every other frame start a fresh dictionary with piece length $`s=t_j`$.

1. Keep zero as a distinguished code and room for two distinct nonzero words of length $s$. Read a whole piece, compare with both occupied entries and zero, and append its canonical code if found. A new nonzero word fills a free entry when possible. Enter its code as well.
2. On a third distinct nonzero word, finish that segment by retaining this piece **literally** after the coded run. Double $s$ and start a fresh segment at the next address, without realignment. Never extend past the frame. If fewer than $s$ letters remain, keep that remainder literally. The dictionary is discarded only from the active comparison. Its contents and codes remain on tape.
3. The first marker stops further consumption. Even a partial piece is retained. Test the marker at counted endpoints before starting the next frame or interval. The stored counts give the exact length, including when it is not a power of two.

Concatenating the codes expanded from their own entries and all exceptional literals recovers every bit on every input. No guess authorizes dropping a symbol. A code identifies a unique word within its segment, and equal words within the run always have equal codes.

### Implementation on the integer line

Use a constant number of tracks in each finite work symbol. In fresh space keep a short binary register at the left of a segment and mark a strip of $s$ sites. The two dictionary entries and a temporary copy fit on parallel tracks. In one advancing sweep put the input on the temporary track, testing zero and both entries with finite flags. Return across the strip with the input held, installing a new entry if necessary. On overflow the temporary track itself is the literal. Reserve up to $`h_j`$ code sites on a separate track of the strip, with a cursor for the next code. There are at most $`h_j`$ pieces and $`h_j\le t_j\le s`$. Finding the cursor and returning takes at most another constant number of sweeps. Binary subtraction for the remaining length and all local control per piece take $`\mathrm{poly}(j)=O(t_j)`$ additional steps **at the left edge**.

Charge $`O(s\,\mathrm{poly}(j))`$ once per segment for marking out the length and transporting registers to its far end. One may slide a binary counter along the strip, moving its digits explicitly. Registers and delimiters fit in $O(s)$ space. A literal remainder and the four always literal frames use the same sliding procedure, with polynomial time in $j$ per letter. Keep the next record immediately adjacent and leave delimiters traversable in both directions. No cursor on the work tape moves independently of the head. A marker in a partial strip can be handled by marking the stopping position. All holds, blank visits, counter work, reversals and copies are included.

## Why old guesses cost little

On a target of dimension $n$, every frame of an earlier interval $`j\lt n`$ is contained in a single **unmasked** row. Indeed $`w_j\mid W`$ and both grids start at zero. Within it the word has period $`\tau`$ even if a segment starts at an arbitrary phase. Once $`s=\tau`$ no overflow is possible. All sizes are powers of two, so the sum of used strip lengths for that frame, including a possible final short remainder, is at most $`2\tau`$. In interval $j=n$ a regular frame is aligned to $`\tau`$ for large $n$, since $`\tau\mid w_n`$. It consists of whole masked or unmasked words. At size $`t_n`$ there are at most two nonzero pieces, the two halves of one word in the larger-width case. Thus it never overflows. The four literal frames cover both exceptional rows.

For $`\lambda=5\mu/4\lt1`$ we have $`w_j=\Theta(j2^{\lambda j})`$. If $`f_j=2^{j-1}/w_j`$ counts frames, then

```math
\frac{f_j}{f_n}\le C\frac{n}{j}2^{-(1-\lambda)(n-j)}
\le C(1+n-j)2^{-(1-\lambda)(n-j)} .
\qquad (1)
```

In particular even weighting frames by any fixed polynomial in $`1+n-j`$ gives a sum $`O(f_n)=O(D/B)`$. The total literal length of the four-frame reserves is $`O(\sum_j w_j)=O(W)`$. The whole span through the marker is therefore $`O(B f_n+W)=O(D)`$, and the total steps to complete the record are

```math
O\big(N+(B f_n+W)\,\mathrm{poly}(n)\big)=O(N).
\qquad (2)
```

Here $`R=\Theta(S^{1/4})`$ dominates every polynomial in $n$. In fact from the first cut to the completed record the only remaining reading is in literal space, costing $`O(W\,\mathrm{poly}(n))`$. The estimate through the cut is independent of any continuation. Arbitrary inputs still have a finite, lossless parse. The fast bounds in (2) are for the stated histories, with no averaging or exclusion of exceptional seeds.
