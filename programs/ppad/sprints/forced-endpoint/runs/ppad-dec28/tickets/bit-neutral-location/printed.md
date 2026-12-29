# Reading individual bits of the circuit

At infinitely many printed lengths $N$ the [named-candidate problem](result.md#model-and-result) obeys

```math
u+(e+1)q+r=\Omega(N)
```

when a probe returns **one individual bit**, including a bit of a gate or wire address. The one-time setup costs $u$, the raw source or answer test costs $q$ after setup, and one proposed correction costs $r$ after setup and the raw answer. The proof allows arbitrary computations on the bits read. These instances have polynomial side in $N$. A full read is compatible with the result.

The difficulty is that a raw test may see part of **every** entry of the shared inner pool. Choosing literally unread rows would lose a logarithmic factor. We instead allow a row to change when the observed coordinates leave equally many encodings for each possible value. This must work after fixing two successive transcripts, with a third still to be compared.

## Ordinary circuits and their variable bits

Take $n=2^k$ for $k$ a positive multiple of $96$. Let $b=k/48$ and $w=3b=k/16$. Use the [grid gate convention](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) and the [fixed placement with free inner indices](pool.md#fixed-positions-and-input-records). Take the same capacities and slot numbering on all boards at a size, with $L$ a power of two in the router.

The six arrays consist of three partial injections and their inverses. They are $F,P$ for ordinary outer edges, $G,H$ for ordinary inner edges, and $L(i),R(j)$ for the sole possible connector, writing $L(i)$ for a connector value as distinct from tile side $L$. Set the unused inverse at column zero of the outer array to absent. Store for each index of each array an ordinary-image flag, a special-exit flag and the four chunks of a $k$-bit ordinary value. Use four chunks of length $k/4$, and encode each flag in its own zero-padded chunk. On nonordinary entries the low value is fixed to zero. Absent and special entries differ by the exit flag. Only $F,G$ use special exits.

As in [the earlier address construction](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/printed.md#fixed-bits-and-variable-indices), choose a binary matrix $D$ with $k/4$ rows of length $k$ such that every nonzero combination has weight at least $w$. Greedily exclude balls of radius $w-1$ about the span at each step. Each ball has size bounded by $`4^w(1+1/4)^k\lt2^{k/2}`$, with fewer than $`2^{k/4}`$ centers. This gives a deterministic construction polynomial in $n$. Every chunk value $v$ is represented by any $k$-bit address $x$ with $Dx=v$. Allow all such choices independently, reusing the same address on repeated taps of one field.

After fixing $a\lt w$ address coordinates and their bits, **every** value still has exactly $`2^{k-k/4-a}`$ extensions. Otherwise the restricted matrix would lack full row rank, giving a nonzero combination supported entirely on the fixed coordinates. This is the [standard independence property](https://www.cs.cmu.edu/~venkatg/teaching/au18-coding-theory/pset1.pdf#page=2) in the form needed here. In particular a whole record with fewer than $w$ bits observed across its fields can change freely with equal multiplicities. Count $F(i)$ and $L(i)$ as one record. Different records use disjoint variable bits.

### Gate cost

For a lookup at index $z$ form equality indicators by a binary prefix tree. Form analogous indicators for each possible chunk of $z$. In an aligned block of $n$ wires put, at offset $x$, the indicator that the desired chunk equals $Dx$. For a flag one can similarly put a fixed indicator that $Dx$ is the required constant. A copy gate uses this earlier block with the stored address as its offset. The block starts at a multiple of $n$, so all variable bits are exactly the $k$ low bits of a parent name. Padding costs $O(n)$ gates per block.

For a partial injection and its inverse, compute the forward image of $z$ by comparing the inverse entries to $z$, requiring ordinary status. Compute the inverse by the symmetric comparison. The successful index, if any, is unique. The [binary combination tree](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/printed.md#wiring-the-two-lookups) returns the presence and index in $`O(\sum_{j=1}^k jn/2^j)=O(n)`$ gates. Gate the direct exit flags by the index indicators and OR to give special status. This works even when an ordinary index is zero and for an empty connector. It avoids paying $k$ gates at every row of a general word multiplexer.

For the switch and each of the two supply directions use an independent block of Boolean taps, adapting [the aligned one-bit test](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/minority.md#individual-bits-of-the-printed-circuit). A row taps an aligned block containing the **parity of the offset** at each position. Gate its value by equality with $z$ and OR over rows. At baseline all offsets are zero. There are $nk$ individual low bits per table, identifying repeated copies. A single bit activates one row. Any three distinct bits in one direction activate one or three rows, since two changes in a row cancel. Thus the [one-or-three argument](result.md#removing-the-supply-during-replay) applies to **bit positions** even when different positions can activate the same slot.

The number of lookups for one label is bounded by a constant. Topology, count of gates, padding, geometry, supplied fields, and all other printed bits are fixed at a given size. Remaining arithmetic uses polynomially many gates in $k$. Thus a uniform printer can use $`\Theta(n)`$ gates and $`N=\Theta(nk)`$ bits including fixed-width wiring, header and supply. With no supplied face omit the upper insertion and its variable offsets.

## Three stages of observation

Define

```math
U=\lfloor u/b\rfloor,\qquad Q=\lfloor q/b\rfloor,\qquad V=\lfloor r/b\rfloor.
```

A record is heavy for **one stage** if at least $b$ distinct address bits of it are inspected at that stage. There are at most $U,Q,V$ heavy records respectively. Count all copies of any one latent bit as one distinct bit, even when the procedure reads multiple printed copies. For a record light at all three stages, their combined constraints fix fewer than $w$ bits. The stages are common setup, raw answer test, and correction test. Slot bits for switches and the supply are handled directly.

Suppose for a contradiction

```math
n\ge U+8(e+1)Q+2V+4 . \qquad (2)
```

**Setup.** Run on empty top, zero switch offsets, and the identity cycles. On new outer records initially answer uncommitted address bits by zero, remembering all replies. When an unpaired outer row or positive inverse column is about to become heavy, match it to a still-free ordinary partner as in [the setup argument](result.md#fixing-the-setup-just-once). Both records previously had fewer than $b$ observations. Fix consistent encodings of both before answering the threshold query. Every already paired record retains its chosen encoding. Other fixed-valued arrays may use any consistent baseline encodings. Fewer than $n-1$ pairs are committed. Thus $`m\ge n-U`$ rows remain, and all permutations of the free rows onto the free ordinary columns plus the missing symbol are still possible. Each has the same number of encodings consistent with the setup transcript. In fact each light field has equal extension counts and all fixed data can stay fixed. We use all consistent encodings of the free outer records in counting.

The setup can be completed to a promised input. The top-slot and switch arguments of [the table proof](result.md#removing-the-supply-during-replay) still work. Indeed $`u+q+2r\lt b(U+Q+2V+4)\le bn`$ leaves more than two spare positions in each relevant block of $nk$ bits. A singleton or triple in these positions preserves the earlier replies. In particular all raw answers on the unswitched controls and deletions are blue.

**Raw answer.** For a fixed free control and encoding choose one raw answer. Its missing forward record must be heavy for this raw test. Otherwise change that record to exit and connector while preserving the setup and raw bits. For placement discard every inner index where any of $G,H,R$ is heavy at either stage. At least $`n-U-Q`$ indices remain. Use this entire set as the pool, fixing its start once. By (2) its size minus one exceeds $2V$. All changes at these indices can preserve both observed masks. The [support calculation](pool.md#what-survives-an-arbitrary-transcript) leaves all other records fixed. Every inner permutation, deletion and return has extensions preserving both transcripts. Write $`D_{\rm pool}`$ for this fixed set of inner indices. The free inner forward and inverse fields on this pool have equal counts of such extensions for all their values. Keep the new outer and connector encodings fixed from this point through the inner exchange.

**Correction test.** Each such inner control and each deletion therefore requires a unique accepting correction word. A return permits none. On a control its chosen accepting transcript must make the missing inner forward record heavy at the correction stage. If light, that record could change to return while preserving **all three** stages of observations. No inverse value changes then. This would preserve the forbidden acceptance.

Apply the next counting argument to the inner experiment with one deletion and at most $V$ heavy records per correction. It gives $`\lvert D_{\rm pool}\rvert-1\le2V`$, impossible. This proves the claimed heavy outer row. In particular if $Q=0$ the contradiction is already obtained, independently of how large $e$ is.

## Counting under frozen bit assignments

Use the [earlier encoding transport](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/printed.md#transport-of-an-accepting-run), once with two frozen transcripts and once with one. Here are the needed details about conditioning. In a given exchange the earlier frozen runs are common to the entire family being counted. For the inner exchange they are the setup and the chosen outer raw run. For the outer exchange they are only the setup. There are equally many encodings for each underlying permutation and each deletion after imposing those earlier replies. Bits at unchanged fixed records can be fixed identically throughout.

Choose a successful name on each control encoding. Avoid deleting any ordinary column touched via a **heavy record of the current test**, forward or inverse. The current test is the flip test in the inner comparison and the raw test in the outer one. A deletion now changes only records light at the current stage and every earlier stage. On changed records fix the union of the earlier observed bits and the current transcript bits. The equal extension counts give a bijection between all consistent control and deletion encodings, for example in lexicographic order for each field. Unchanged fields stay fixed. Use this bijection also on the subset where this name was chosen. It may have been chosen differently on other encodings.

The acceptance replays. Conversely on a given deletion encoding a surviving name determines its current transcript and its heavy records. Among the distinguished forward rows exactly the originating missing row was heavy. Hence the swap is determined. The control, name, and transcript now determine the bijection, so its inverse identifies the originating encoding. There is at most one survivor per accepting name on this deletion encoding in each comparison group. Thus the encoding multiplicity cancels, giving precisely the earlier exchange inequality with the heavy-record budget. In particular the inner one-deletion use above is valid even with partially observed fields at every pool index.

For the outer use assume $`Q\ge1`$. Every empty-top deletion has at most $e$ raw answers, since

```math
u+(e+1)q\lt b\big(U+1+2(e+1)Q\big)\lt nk .
```

So $e+1$ frozen blue answers would survive one unseen switch bit and one unseen red supply bit. The [final exchange](result.md#forcing-many-answers-to-change-together) with $h=2e+1$ now gives

```math
(h+1)(m-1)\le e(m-1)+(h+1)h Q ,
```

contradicting $`m-1\ge8(e+1)Q`$. Hence (2) fails and $`u+8(e+1)q+2r\gt b(n-4)`$, as desired. This argument handles the rounding even for very large $e$.

## Finite checks

Run `python3 -B taps.py` here. [The check](taps.py) uses a four-bit offset and the one-row all-ones matrix for single-bit chunks. It checks $65$ choices of fewer than four fixed coordinates with assigned values. All $41728$ singleton and triple changes among $64$ supply bits give either one or three active rows, respectively $5888$ and $35840$ cases by outcome. With $1565$ acyclic binary gates and $624$ taps it checks all six lookups and the three switch or direction bits at each of $288$ queried indices across the cases. It verifies $444$ changes of arguments with three fixed address coordinates retained per field. This tests the variable lookup blocks, including zero as a real inner index, empty and live connectors, and both kinds of exits. The large matrix, general printer, transport and combination with the geometric router are hand arguments.
