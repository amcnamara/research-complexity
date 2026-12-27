# Physical tests and the missing local equality

[Forward construction](prefix.md) · [Delayed construction](deferred.md)

## The first conflicting write

For each integer $`W\ge2`$, take the words

```math
b\,0^{W-1}\,z\,0^{W^2}\,b,\qquad
b\in\{0,1\},\qquad z\in\{0,1\}^{W-2}.
```

There are $`2^{W-1}`$ accepted words, so the prescribed bank width is exactly $W$. Choose the two with $`z=0^{W-2}`$. Their first blocks differ only in their first bit. With lexicographic ranks starting at zero as binary labels, the first two labels are $`0^W`$ and $`0^{W-1}1`$. They must allow incompatible continuations since the last bit must copy the first.

In the forward experiment the first write of the proposal occurs at the rightmost frame cell, time $`L+d+1`$ counting from zero. The head coordinates, input symbol zero, scanned work zero, phase and time all agree. The actions write different bits. The only differing work bit is at distance $`2W-1`$. Thus even inspecting both positions and the clock with a neighborhood of radius $`2W-2`$ would fail to reproduce **these** traces. Other implementations of this particular language can be easy. This is a test of action agreement, independent of the complexity of recognizing these words.

For an ordinary deterministic machine, equality of

```math
(\text{control},\ \text{scanned input symbol},\ \text{scanned work bit})
```

must imply equality of the next state, written bit and both commanded motions for **all occurrences**, including repetitions on the same run, distinct times and other lengths. With clipping, compare commands before clipping or choose a common command compatible with every observed move. If equal triples have equal actions, assigning the specified actions to the observed triples and extending arbitrarily gives one finite table reproducing the supplied runs by induction. With all inputs supplied and correct, this yields a deterministic decider on that domain. On accepting examples alone the extension need not reject the other inputs. The prefix property imposes much less than this local equality.

## Why neighboring agreement alone can fail

At length five take even parity of the first four bits and leave the last bit free. Use the forward construction with width five, a single block, two bits per full chunk and the final label $`10000`$ on accepted words. The odd word `00010` has a legal accepting trace formed from observed steps if only adjacent ports and actual tape uses must match. During collection a step observes at most a pair of successive symbols through its two ports. It is possible to extend that pair to even parity. During the measured sweeps a donor has to give the timed chunk and the bit at the read position. This fixes at most three of the four parity bits. It can also agree on the held fifth symbol. All other phases have the same freedom or fewer requirements. Hence for every step one may take a donor matching that step in the trace with the accepting label on `00010`. These choices fit because they reproduce the individual reads, writes and both ports of a single legal trace. No one reference permits these switches by the frame argument.

## Finite checks

Run `python3 -B checks.py` and `python3 -B deferred.py` here. [paths.py](paths.py) emits each elementary step. [checks.py](checks.py) compares the actions and full tape at prefix arrivals, omitting only the newly exposed symbol from the final port. It checks equality of actions at equal complete configurations. Its splice enumeration maintains the last donor, the actual binary work tape and the node of the trie of complete step histories so far. A prefix differing from all observed histories is kept in a special state. It can still finish. The current port follows from the last donor and the absolute step. At an eligible switch the ordinary ports must match each other, with the reference head required in the forward test, and the reference head and phase in [the delayed test](deferred.py). No reference equality on cell transfers is required in either test. Prefixes with identical data for all future choices can be merged and their counts added. At the end the set of surviving trie nodes must equal the original set of leaves exactly. Equality gives closure for all finite iterations in each checked case.

* The forward test checks 58 references, including all words for three catalogues and accepting words only for two others. It includes three blocks, a short final block, merged labels, alternating banks and both outcomes. An additional test compares 16 positive and 12 negative examples sharing their first 50 bits. Among the completions, distinct choices of four further bits require distinct reversed tails. The action conflict test uses widths two, three, five and eight.
* The unanchored example reconstructs the full illegal acceptance in 669 steps. The test checks the actual work reads, all adjacent ports and the existence of a supplying path for each step at its assigned time.
* The delayed test checks 21 references at lengths one, two, three, five and seven. It compares 44,782 distinct configuration keys and 36 distinct prefixes across the cases. The single-step splice enumeration is length-local. The induction for arbitrary lengths and numbers of passes is the hand argument above.

These checks measure consistency of supplied paths. The programs constructing them use the prescribed free label maps. Their execution time on the host is unrelated to the number of local transitions in the traces.
