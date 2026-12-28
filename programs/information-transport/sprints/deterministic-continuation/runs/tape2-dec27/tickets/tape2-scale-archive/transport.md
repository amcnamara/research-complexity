# Delivery to an arbitrary interval at the current head

Use the [read and archive convention](local.md#convention-and-source). The suffix has one independent flip in each of $Z$ consecutive nearly equal windows relative to the planted $Y$, with $K=Zn$. Consider runs having a local record as stipulated. The observation can be anywhere on the work tape at any point from arrival through halt. This proof uses only the moves up to that point.

## Control with an ordered copy

First suppose that on arrival the only suffix-dependent tape data are an ordered raw copy, at a fixed location relative to the cut, on top of any common prepared tape. Allow a fixed number $p$ of input bits packed per site, plus any state and a head within the read cap. Take an interval of length at most $B/(16p)$ around the eventual record. Its copy sites contain at most $B/16$ letters from a single consecutive range. Given the seed one can describe their literal values by the flip offsets of the windows meeting that range, even if the same planted bit occurs many times. At most $`Z/8+2`$ windows meet it, since each has length at least $`B/(2Z)`$. State and head at arrival take $O(n)$ bits.

As shown below, if later motion is small, both boundaries can be chosen cheaply and the whole local record follows from this data and those crossings. This already forces order $BK$ moves for some genuine NO in the ordered-copy control. Counting the bits in the final record alone would have supplied no distance factor. For an arbitrary read, replace the assumption about the copy by a reconstruction from the **actual visits during the read**.

## Two boundaries chosen for this run

Take $`\rho=1/(2^{14}g)`$ as in [the localization lemma](local.md#localization-lemma). Suppose every interval of at most $`\rho B`$ sites accounts for fewer than $B/8$ advances during the read. This is a statement about departing transitions. It does not require those sites still to hold any of the consumed letters.

Let $h$ be the relative head coordinate at the designated observation. Put $`s=\lfloor\rho B/8\rfloor\ge\rho B/16`$. Choose a left boundary of index $h-j$ and a right boundary of index $h+j'$ for $`s\le j,j'\lt 2s`$. Index $e$ denotes the edge between $e-1$ and $e$. The enclosed interval has length at most $`4s\le\rho B`$ and contains the entire observed window since $`CK=o(B)`$.

Let $P$ be read moves and $T$ subsequent moves through the observation. Each of the two choices can be made with at most $4P/s$ read crossings and $4T/s$ subsequent crossings simultaneously. Across $s$ candidates, the sums of these two counts are at most $P,T$ respectively. At most a quarter can exceed each threshold, also when either total is zero. Thus for the two chosen boundaries together the counts $`c_0,c_1`$ satisfy

```math
 c_0\le 128A/\rho,\qquad c_1\le 128T/(\rho B). \qquad (5)
```

This works even if $h$ lies far outside the range used in reading. For the ordered-copy control use the smaller of $`\rho`$ and $`1/(16p)`$, and only the second crossing count is needed.

## A description of the observed configuration

Fix the seed for counting. Grant the description decoder the length, source rule, seed, machine and the entire common cut configuration. These are common data under this conditioning. There is no assumption the actual machine can recover the seed or generate a prepared track without paying for it. Let $`T\le cBK`$ with $c$ a fixed small constant. All positions relative to the cut head, all crossing counts, and the number of moves at the observation fit $O(n)$ bits, since $`AB+cBK=2^{O(n)}`$. An absolute position for the decoding relation is obtained by adding back the common cut coordinate.

Give the following data.

1. Give the two boundaries and the visits to their interval during the read, charging transitions to the side on which they start. There are at most $`c_0+1`$ visits. For each, send the entry and exit positions, control states, cursors, held letters or marker, and endpoint flags. Split at first arrival. A landing at a phase boundary may have no local departures. All these fields together cost $`O_{\mathcal M,A}(n)`$ bits by (5).
2. The cursor ranges specify a union $R$ of at most $`c_0+1`$ input intervals advanced inside. Their total length is less than $B/8$. Send the within-window flip offset for every window touching $R$, in increasing order, even if the flip itself is outside $R$. The number of offsets is at most
   $`|R|/\lfloor B/Z\rfloor+2(c_0+1)\le Z/4+2(c_0+1)\le Z/3`$
   for sufficiently large lengths. An interval has at most two partial windows. Each offset takes at most $n$ bits, giving at most $K/3$ bits. The seed and these offsets recover **every** consumed letter of each visit. A held letter inspected but advanced elsewhere is determined by the exit field.
3. For the portion from arrival to the observation, give whether it starts inside and, if so, the starting state and position. Give the chronological boundary crossings with side, direction and landing state, at some fixed $a$ bits per crossing. The entering position is determined by the boundary and direction. The input is always the marker. Give the count of crossings, the endpoint information including record width, and the number of transitions in the last unfinished inside visit. If arrival is already the observation, allow zero transitions. A configuration immediately after an entry also permits an empty last visit. The extra fields cost $O(n)$ bits. Indeed between unit work moves at the marker, the finite control and scanned work symbol cannot repeat before halt, since the input is fixed and deterministic repetition would loop. There are at most a machine constant times $T+1$ transitions in this phase.

Starting with the common interval contents at the cut, execute only its visits in order. A complete visit runs to its exit, to the final advance in the read in case of arrival inside, or to the given stopping point in the last marker visit. In particular the read does not stop merely upon seeing a cursor value at which it might pause. The held letters cover visits with no advances and letters spanning arbitrarily many visits. An entry crossing from outside never writes inside. Therefore local replay has the actual tape and control whenever it resumes and reproduces the observation. No synthetic input or alternative verdict is needed in this step.

Different suffixes must give different descriptions. If two descriptions were identical, they would yield the same control, absolute head, width and cells at the same length, contrary to lossless recovery. For the ordered-copy control begin instead at arrival, using the given initial copy interval, arrival head and state, and item 3.

## Price

With $`c=\rho/(4096a)`$, the log number of descriptions, including bounded headers or length fields, is at most

```math
 K/3 + a\,128cK/\rho+O_{\mathcal M,A,C}(n)
 \le K/3+K/32+O_{\mathcal M,A,C}(n)\lt K/2 . \qquad (6)
```

Variable length codes of this bounded length cost at most one more bit in the count. By [equation (1)](local.md#sparse-changes-with-room-for-a-whole-local-substitution), for **each seed** the probability of a dispersed read on a genuine NO with $`T\le cBK`$ is at most $`2^{-K/4}`$ for sufficiently large lengths. The same bound in the raw control needs only the copy hypothesis and its adjusted constant.

Combining with the [localization lemma](local.md#localization-lemma) is a joint estimate. The localization exception is controlled over both seed and positions. The cost of encoding the positions here is conditional on the seed alone. We do not assume that one fixed choice of the positions is hard for every seed or every machine. Both boundary counts refer to one path on the same input, with no summation over mutually exclusive continuations.
