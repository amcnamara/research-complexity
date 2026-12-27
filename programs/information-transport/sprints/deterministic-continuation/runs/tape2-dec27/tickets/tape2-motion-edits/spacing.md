# How far apart can retention and editing be?

**A control for [the common edit theorem](edits.md).** Let $`K(m)\ge1`$ be any fixed total computable integer function, and put $`k=K(\log_2 B)`$ on the lengths in that theorem. There is one deterministic full-domain decider in its model with the following behavior on every $Fy$ with $y$ nonzero, regardless of verdict.

* The read from the real cut through marker arrival takes exactly $`2kB`$ work moves.
* The marker differences from the tape at that cut are precisely the sites holding ones in the suffix copy.
* Every real post-marker edit is at distance at least $k$ from **every** such site.

Thus the same separation holds for both verdicts of any pairing on this marginal off original mass $`2^{-\Omega(H)}`$. The all-zero suffix has probability at most $`2^{-H/2}`$, since the first $`H/Q`$ chunks alone use at least $`H-d(H/Q)^2/2\ge H/2`$ independent seed bits. The all-zero table is YES at large lengths, so no genuine NO suffix can be zero.

### Charge all preparation before the cut

While still seeing only zeros, on the step sequence handling leading zero number $`T=1,2,4,\ldots`$, **hold that zero before advancing off it**. Prepare enough frames for the next $T$ letters. This requires knowing when zero number $T$ is present. Handle the first separately. In the frames prepared at the preceding power mark the final frame, so a finite control seeing zero there with no one yet encountered knows when to prepare the next array. This tests a prefix property and needs no input length.

In coordinates relative to the new array's left endpoint, put data sites at $`2k_T j`$, scratch sites at $`2k_T j+k_T`$ for $`0\le j\lt T`$, and an end sentinel at $`2k_T T`$, where $`k_T=K(\log_2 T)`$. Give a permanent tag to each data and scratch position. Initialize the data fields to zero. Also mark the site just before the next frame or end sentinel, allowing tags to coexist for $`k_T=1`$. Use a fixed product alphabet. Mark the first frame and the last. Have a blank right extension starting just beyond the sentinel.

All this can be done with one work head from blank. Count the previous frames in an ordinary binary register, double their number, evaluate $K$ with ordinary tape workspace, and lay out the finite template with counters and repeated walks. The previous frames can be erased at this point since the prefix consists of zeros. Clear temporary work and return to the first data site. A final stationary transition advances off the held zero. The preparation cost includes every one of these steps and all previous epochs. It is unrestricted, can be much larger than the read cost and is independent of the suffix on the target inputs. There is no free placement of tags or head reset.

### Read without touching scratch

Normally start each letter at the next data site. Remember in control whether any one has appeared. Change the data bit there just for a one, move right across the frame leaving all other fields fixed, and advance off the letter on the move from the last marked position onto the next data site or sentinel. The only override is the next preparation on an all-zero power boundary. On $Fy$ with nonzero $y$ and $`T=B`$ that override is impossible, even when the first one occurs in the last position. Thus the advance onto the marker lands at the sentinel. All scratch tags, spacing marks and zero data fields have the same values they had immediately after $F$.

### Decide using only the prepared scratch sites and distant space

On reaching the marker at that sentinel, use the scratch sites as consecutive virtual tape cells. A uniform finite control can find neighbors in either direction by passing over the fixed tags, and can fetch the associated bit by walking left to its data tag and back with that bit in control. None of these fetches needs a write along the way. A scratch track can simulate one ordinary tape, extending beyond the sentinel into fresh space. The first frame identifies the left end, and a semi-infinite tape suffices. Read the $T$ frames in order, recovering the word as $T$ zeros followed by those $T$ bits. For example count the frames first, then copy the fixed data fields, flagging progress only at scratch sites. The exact decision on that recovered word uses unrestricted time with writes confined to scratch and the right extension. All those actual positions are at least $`k_T`$ from every data site. The two tracks of one **physical** symbol never mix a data write and a scratch write here.

For inputs outside this case, the same finite control handles a first one before any preparation, premature end, or extra input past a sentinel by ordinary unrestricted exact decision. At an early marker the next unused frame is identifiable by the head, so the count of consumed frames and their contents are available. Before any array there are no missing leading letters. In an overflow the completed frames and prefix count are available while the next letter is held. An all-zero boundary rebuild represents the correct new number of zeros even on an immediate marker. In each case the entire word is recoverable, including on malformed lengths. No promise or extra signal is used. Only existence of the usual exact finite decision on a stored word is needed.

### Scope

For constant $K$ this prevents a conclusion requiring coincidence even under a linear cap. For any unbounded increasing $`K(\log_2 B)=o(t)`$, for instance $`K(m)=m+1`$, the cheap branch of edits.md still applies eventually for this fixed machine. Here $`a=2k+1`$. A block containing both kinds of site must have at least $`k+1`$ cells. This makes the $`O_{\mathcal M}(a)`$ spatial scale sharp in general. The control supplies no upper bound on post-marker time or on the minimum number of later edits, and makes essential use of the allowance for costly common preparation.
