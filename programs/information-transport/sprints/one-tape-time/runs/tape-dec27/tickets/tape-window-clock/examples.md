# Examples where the clock changes closure

[example.py](example.py) is a binary one-head machine and an occurrence checker. Run `python3 -B example.py` here. Both examples use a pool of size one and accept *every* length-three word. Steps start at time zero. Cut $t$ is just before step $t$.

## The common table

Copy three input bits to work cells zero through two and advance to the end marker. Reject other lengths. With the cursor held on that marker, use three more cells as unary progress indicators. Seek the first unmarked indicator starting at cell three and mark it. For index $i$, numbered from zero, go left to data cell $i$, take its value as a tag and return to zero. Scan the three data cells with that tag, moving right and starting the next seek at cell three. All scans use the same states indexed by the current position and tag. They do not reveal the selected index in control. When all indicators are marked, move left wiping the tape, then give one acceptance. The code's `delta` reads only the state, scanned bit and exposed input symbol. All moves are by one or zero.

The head trajectories coincide on all these words. The 41 steps include measured scans at steps 7–9, 16–18 and 27–29. The last data-cell wipe is step 39 and cut 40 is before the answer. The optional second initial state makes ten extra stays before copying.

## Exact times on steps alone

Take the unpadded table, supply `100`, `010`, `001` and use `100` as sole reference throughout. The actual run on `000` has the following exact-time supporting donor indices in the given order, indexed from zero.

```text
20121222212221222202222210110122222221222
```

Each step matches both ports, both reads and the action. Even two of the three donors cannot supply all these step records. Of the 19 control links and seven cell links needing witnesses for this selection, all except these three can use ordinary cuts within the respective time intervals.

| Link between steps | Witness cut on `100` | Reason |
|---|---:|---|
| Control 8 to 9 | 18 | The next zero-tagged scan has the required port at position two. |
| Cell 16 to 26 | 40 | Cell zero has been wiped and the cursor still shows the end marker. |
| Cell 27 to 39 | 40 | The same cut witnesses the second transfer of zero. |

Thus the step-only rule admits an outsider even with $`L=1`$ and both link tests. The certificate also works with no clock. Wiping before the final answer matters. No witness after halting is used.

Now require exact-time reference cuts for control, or a cut in the actual transfer interval for cell. Each rule **alone** gives closure. For any outsider the single reference at the end cursor differs at some digit $i$. With control links, throughout measured scan $i$ the reference tag differs. All its steps must have a single donor, which reads all three data bits. With cell links, throughout the scans the reference holds a different value in data cell $i$. All visits to this cell from its first measured read through its last must use the same donor, revealing all three tags. Either way the word must be supplied. The check independently excludes five outsiders times three possible final references under each rule and the conjunction, even dropping all earlier links.

## Width 19 versus width 20 on steps alone

Use ten initial stays, supply `001` and `100` and use `001` as reference. At width 19 the 51-step run on `000` uses the following donor indices including the stays.

```text
000000000001101000010001000010000011001100000001000
```

Use the same occurrence time as the replay except for these four substitutions.

| Replay step | Supporting occurrence |
|---:|---:|
| 19 | 28 |
| 29 | 20 |
| 36 | 25 |
| 37 | 26 |

All substitutions stay in bin one. The checker verifies both link rules with 26 links needing the reference, testing actual successor steps and visits even when the donor name is unchanged. At width 20 **all** outsiders fail already on step records. A word with middle bit one has no donor at step 10, which exposes that bit on advancing. The remaining outsiders `000` and `101` both fail at step 19. This is the last step in bin zero, reading position two with the first bit as tag. No later scan is in the bin, and the supplied first and last bits always differ. Consequently the same machine and start have exact closure at width 20.

## Width 26 versus width 27 when cuts have bins too

For this comparison label cut $t$ by $`\lfloor t/L\rfloor`$. Require equal cut bins for control and a bin between the two intervening endpoint cut bins, inclusive, for cell links. Keep the cursor conditions as well.

In the first example width 26 still admits `000`. Cut 18 and cut 9 share bin zero. Cut 40 shares bin one with cut 26 and cut 39. At width 27 the cell rule suffices for closure. Among the other outsiders, `011`, `110` and `111` expose adjacent ones on collection and `101` lacks step 27, which needs a tag and scanned bit both one at position zero in bin one.

For `000` and each possible terminal reference consider its unique one in the three data cells. These replay visits must be consecutive on one donor.

| Reference | Steps visiting that cell on the terminal plateau in bin zero | First terminal cut with zero there |
|---|---|---:|
| `100` | 6, 7, 15, 16, 26 | 40 |
| `010` | 5, 8, 14, 17, 25 | 39 |
| `001` | 4, 9, 13, 18, 24 | 38 |

Each first visit has a unique approach state. Therefore the supporting visits are fixed in order, even with arbitrary reuse elsewhere. In each row a donor would need zero at that cell and zero at the two other cells by the scan or return tags. No such donor exists. The script also checks feasibility by propagating actual occurrence choices through each component of links lacking witnesses. A first choice determines all others in its component because both successor maps are partial bijections.

These reversals concern individual machines on grids whose bin widths do not divide each other. Coarsening by an integer multiple preserves every old certificate under either bin convention, by applying integer division to the old labels. The universal asymptotic estimates need no monotonicity between unaligned grids.
