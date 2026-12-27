import Std

namespace CubicRecovery

def diamonds (q : Nat) := q + 9
def armVertices (k : Nat) := 4*k+6
def armDepth (k : Nat) := 3*k+1
def tailBlocks (k : Nat) := 8*k+18

theorem exactHalf (k : Nat) :
    3+8*armVertices k+4*tailBlocks k+5 = 64*k+128 ∧
    2*(4*(tailBlocks k-2)) = 64*k+128 := by
  unfold armVertices tailBlocks
  omega

theorem labelDepth {q j : Nat} (hj : j < q) :
    8+j ≤ diamonds q - 2 ∧ 3*(8+j)+4 < 3*diamonds q ∧
    3*diamonds q < armDepth (diamonds q) := by
  unfold armDepth diamonds
  omega

theorem codes {a b : Nat} (h : 3*a+4 = 3*b+4) : a = b := by omega

theorem nearer {k i : Nat} (hi : i ≤ armDepth k) (extra : Nat) :
    extra+i < extra+(2*armDepth k + 1 - i) := by omega

-- At the depths used in the test the tips are plain and the middle
-- pair is lateral. At the end of a chain, the first point beyond the
-- junction is plain in both directions. Only the hub side continues
-- for three more steps. 'endAt' is distance from the start to junction.
def plain (endAt depth : Nat) : Prop :=
  (depth ≤ endAt ∧ (endAt-depth)%3 ≠ 2) ∨ depth = endAt+1

def signal (endAt extra depth : Nat) : Prop :=
  plain endAt (depth-1) ∧ plain endAt depth ∧ plain endAt (depth+1) ∧
  depth+3 ≤ endAt+extra

theorem throughChain {d w : Nat} (hd : 7 ≤ d) (h : d < w) :
    ¬ signal w 3 d := by
  unfold signal plain
  omega

theorem terminalImitation {e : Nat} (h : 7 ≤ e) :
    plain e (e-1) ∧ plain e e ∧ plain e (e+1) ∧ ¬signal e 2 e := by
  unfold signal plain
  omega

theorem closedEnd (e d : Nat) (hd : 7 ≤ d) : ¬signal e 2 d := by
  by_cases h : d < e
  · exact fun s => throughChain hd h ⟨s.1, s.2.1, s.2.2.1, Nat.le_trans s.2.2.2 (Nat.le_succ _)⟩
  · unfold signal
    omega

-- Index a tail block from zero. The four positions have offsets
-- 1,2,2,3. Middle twins require no choice of orientation.
theorem recover {k i offset : Nat} (eligible : 2 ≤ i) (bound : i < tailBlocks k)
    (off : 1 ≤ offset ∧ offset ≤ 3) :
    let w := 3*i+offset
    let e := 3*tailBlocks k+1-w
    7 ≤ w ∧ w ≤ 3*tailBlocks k ∧
    ∀ d, 7 ≤ d → d ≤ w → ((signal w 3 d ↔ d = w) ∧ ¬signal e 2 d) := by
  dsimp only
  refine ⟨by omega, by omega, ?_⟩
  intro d hd le
  refine ⟨⟨fun s => ?_, fun eq => ?_⟩, closedEnd _ _ hd⟩
  · rcases Nat.eq_or_lt_of_le le with eq | lt
    · exact eq
    · exact False.elim (throughChain hd lt s)
  · unfold signal plain
    omega

#print axioms exactHalf
#print axioms labelDepth
#print axioms codes
#print axioms nearer
#print axioms terminalImitation
#print axioms closedEnd
#print axioms recover

end CubicRecovery
