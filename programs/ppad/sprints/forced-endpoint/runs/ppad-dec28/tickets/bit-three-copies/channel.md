# Restoring a changing read with one printed name

For one argument of a binary gate consider a bank of $`s=2^k`$ data bits $Q$, a mask bit $a$ and a source name $j$ of $k$ bits. We want the read $`a\land Q[j]`$ available on **both ends** of most mutual edges, with a specified change at one edge. The description should use each bit of $j$ just once across both proposals. With no change one might write the read in one direction and copy it back. That fails as soon as the two ends require different values.

This note gives a local construction and the precise inputs needed from the rest of the graph. It works in either orientation. Call the direction actually reading $j$ forward in this note, even if that is the predecessor map of the graph. All updates use the old vertex.

## 1. Three data bits and two consistency checks

Store $(r,l,h)$ at each vertex. The intended code for read $r$ and mark $m$ is

```math
 E(r,m)=(r,\neg r\land\neg m,r\land\neg m).
```

Forbid $`l\land r`$ and $`h\land\neg r`$. Each is a two-bit event. Use a separate three-bit register per event and update it in both directions by $`(y,u,v)\mapsto(B,y\land\neg v,u)`$ for event $B$. As in [Lee, Lemma 3.1](https://zenodo.org/records/25293698/files/Main.pdf#page=9), restoring the register after two moves forces both events in time to vanish and the register at both ends to be zero. Indeed a first event of one would require $`u=\neg u`$, and we can exchange the ends. When both events vanish all three bits must be zero by substitution.

On an oriented edge $`X\to Y`$, take the following three controls as given. At $X$ let $b$ predict the mark of $Y$. At $Y$ let $`a_0`$ predict the mark of $X$, and let $c$ be a correction bit. Use the following updates.

```math
\begin{aligned}
 (r,l,h)_Y&=(a_X\land Q_X[j],\ \neg r_X\land\neg b,\ r_X\land\neg b),\\[0pt]
 (r,l,h)_X&=(h_Y\lor c,\ \neg r_Y\land\neg a_0,\ r_Y\land\neg a_0).
\end{aligned}
```

Here $`a_X`$ is the bank's mask. The sole variable name addresses an aligned $s$-bit interval. Its high bits are fixed and its low bits are exactly $j$, once, independently of the controls. Every other name and every truth table in these updates is fixed.

**Arbitrary mutual pairs.** Even with arbitrary control bits a pair passing the events satisfies

```math
\begin{aligned}
 r_Y&=a_X\land Q_X[j],&
 r_X\ne r_Y&\ \Longrightarrow\ a_0=b=1,\\[0pt]
 b=1&\ \Longrightarrow\ r_X=c,&
 (r,l,h)_X&=E(r_X,a_0),\quad (r,l,h)_Y=E(r_Y,b).
\end{aligned}
```

Indeed if $b=0$ the indicators written at $Y$ force $`r_X=r_Y`$ by the two vetoes there. If $`a_0=0`$ use the vetoes at $X$. When $b=1$ the bit $`h_Y`$ is zero. The codes follow in every case. Conversely given these equations and $c=0$ when $b=0$, the two prescribed codes form a mutual pair. The zero-correction requirement can be relaxed when $`r_X=1`$.

## 2. Timing the change

Use positions $i$ along the oriented path with central step $`0\to1`$. Suppose the two bank descriptions are $`(Q^-,a^-)`$ and $`(Q^+,a^+)`$. Write $`r^-,r^+`$ for their masked reads. A known bit $u$ permits a change, so $u=0$ requires equal reads. When $u=1$ we need $`r^-`$ explicitly from fixed positions in the surrounding computation. The new read may be completely unknown.

* Use the old **bank and mask** for $`i\lt0`$, the new ones from $i=0$. Each physical bit of the bank or mask changes by XOR with the corresponding old-new difference at the single step $`-1\to0`$, and copies at every other step. The inverse makes the same XOR. This needs an individual difference bit at position $-1$ for the forward move and at $0$ for the reverse move, zero elsewhere.
* Use the old **read** through $i=0$ and the new read from $i=1$. Put $`m_i=u[i\in\{0,1\}]`$. Supply the forward control $`b_i=m_{i+1}`$ and the reverse controls $`a_{0,i}=m_{i-1}`$ and $`c_i=m_i r^-`$. The only positions where a nonzero correction can be needed are $0,1$. Both predecessors of these positions carry the old read.
* Use $`E(r_i,m_i)`$ throughout. For any step $`i\to i+1`$ the forward addressed value is exactly $`r_{i+1}`$. When $`i\ne0`$ at least one of $`m_i,m_{i+1}`$ is zero. At the central step either both marks are zero with equal reads, or both are one and the correction restores the old read. Section 1 proves that each step admits **exactly** these codes.

This handles two useful situations. Activating a new read after a zero mask requires the fixed correction zero. Replacing or retiring an active read needs the old bit from somewhere else. We will use a stored duplicate in a bank that is still being checked. Just supplying zero for the correction would accept a wrong old zero when retiring a one.

## 3. Charging the controls

Here is a sufficient slot interface, with the actual slot construction to be specified in the application. Only one slot at a time is active and inactive data are zero. In a fixed neighbourhood of the central step suppose each active slot contains the bits $`u,u r^-`$ and the bank differences, at individual positions, as part of its data. These bits are the same in the window for the particular transition. The required nonzero supports for the three controls are respectively

```math
 b:\{-1,0\},\qquad a_0:\{1,2\},\qquad c:\{0,1\}.
```

For a control supported on $`\{i,i+1\}`$ the forward update ORs the corresponding data bits of slots $i-1,i$. The backward update ORs those of slots $i+1,i+2$. These are two-input records and realize the specified value at each position. The single-slot differences for the XOR updates are read straight from their sending slots. It is enough that positions $-2$ through $3$ contain the indicated data. Forbid by pairwise tests a control of one at any active slot outside its support. Within the window also check its value against the corresponding data wire for that slot using indicators for the two possible data bits. An indicator equal to one forbids the opposite control value. Both indicators must be zero outside their own slot. Check bank and mask copies in the same way. The number of slots is a constant in the application.

Consequently before trusting the stored data we already know that the two predictions of a mark can be simultaneously one on a mutual step only at $`0\to1`$, provided the slots follow their required order. At that step we may forbid a positive mark prediction together with any use of this read by the ordinary trace checks for either state. This order of reasoning avoids assuming a correct read in the proof that validates it.

## 4. Verification and comparison

From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-copies/Channel.lean` with Lean 4.19.0. [Channel.lean](Channel.lean) proves `change` for arbitrary codes, `exact` for the precise conditions on intended codes, and `restore` for the veto. The first and last have no axioms, and `exact` reports only `propext`. These results are per pair. Slot order, placement and the consistency of the chosen controls are separate obligations.

Run `python3 -B channel_check.py` here. [The check](channel_check.py) tests 2,288 oriented steps including changes of a two-position bank and both masks. For each step it enumerates all 64 proposed pairs of data triples. Each has exactly one extension of the specified tapes and controls. It also checks the unrestricted control implication. Without the vetoes the unmarked raw read one and correction zero allow the false pair $`(0,0,1)\to(1,1,0)`$. Omitting a needed correction at a marked change to zero restores a zero instead of the old one. These are author checks.

The [one-copy circuit-value construction](../bit-map-cost/projection.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` uses a monotone clock and a masked copy back. Here a register can also change when the old read was needed. The indicators, two adjacent marks and correction account for the additional obligation. The veto is prior work. I checked Lee's 16 December 2026 version, pages 9–10, in the cached primary text. Priority for the changing-read construction is open.
