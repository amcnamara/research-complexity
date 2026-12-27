import Mathlib.Data.Nat.Log

namespace CapReview

/-- The tree correction is twice the number of ordinary value trees.
    The reserved trees cancel the anchors' order contribution. -/
theorem original (N R T Z trees n : ℕ)
    (tuples : Z ≤ T)
    (room : 2 * trees + 4 * n ≤ T)
    (vertices : N + Z + 2 * trees = 4 * T)
    (requests : R = N + Z + 2 * n) :
    2 * R ≤ 3 * N := by omega

/-- An ordered crossing assigns an earlier row the larger of two labels.
    Adding any common fixed neighbors below the core cannot reverse the
    comparison at the first changed label. -/
theorem firstDifference (x y : ℕ) (xs ys pre : List ℕ) (h : x < y) :
    List.Lex (· < ·) (pre ++ x :: xs) (pre ++ y :: ys) := by
  induction pre with
  | nil => exact List.Lex.rel h
  | cons _ _ ih => exact List.Lex.cons ih

/-- The comparison holds for every integer input count, including powers of two. -/
theorem save (v blocks b : ℕ) (large : 2^b ≤ 16*v)
    (cap : blocks * 2^b ≤ 16*v) :
    Nat.clog 2 blocks + b ≤ Nat.clog 2 (16*v) := by
  have hb := Nat.clog_mono_right 2 large
  rw [Nat.clog_pow 2 b (by decide)] at hb
  have ht := cap.trans (Nat.le_pow_clog (b := 2) (by decide) (16*v))
  have split : 2 ^ Nat.clog 2 (16*v) =
      2 ^ (Nat.clog 2 (16*v) - b) * 2 ^ b := by
    rw [← Nat.pow_add, Nat.sub_add_cancel hb]
  rw [split] at ht
  have hle := Nat.le_of_mul_le_mul_right ht (Nat.pow_pos (by decide : 0 < 2))
  have := (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp hle
  omega

/-- D is twice the number of external edges. Isolates each keep
    at least one request internal under arbitrary matching. -/
theorem arbitrary (v N R z t r a c D : ℕ)
    (large : 10000 ≤ v) (ratio : 2*R ≤ 3*N)
    (total : v = N + 2*t + z + r) (fill : r = R + 6*t + 4*z)
    (few : t ≤ 4) (links : 80*a ≤ v) (core : 2000*c ≤ v)
    (cut : D + 2*z ≤ 2*(a + c + t + r)) :
    Nat.clog 2 ((D + 5) / 5) + 6 ≤ Nat.clog 2 (16*v) := by
  apply save
  · omega
  · omega

/-- p counts original requests on partial cycles. u bounds the
    filler requests spilling beyond their first partner's cycle. -/
theorem ordered (v a c t p u D : ℕ)
    (large : 10000 ≤ v) (few : t ≤ 4) (links : 80*a ≤ v) (core : 2000*c ≤ v)
    (partialCycles : 10000*p ≤ v) (spill : 1000*u ≤ v)
    (cut : D ≤ 2*(a + c + t + p + u)) :
    Nat.clog 2 ((D + 4) / 4) + 11 ≤ Nat.clog 2 (16*v) := by
  apply save
  · omega
  · omega

#print axioms original
#print axioms firstDifference
#print axioms save
#print axioms arbitrary
#print axioms ordered
end CapReview

namespace CapReview

/-- State is the tuple of lists. The positive inputs of the two-sign
    circuit are fixed by that state. Only the negative slots vary. -/
structure Tests (State Slot : Type) where
  live : State → Prop
  yes : State → Prop
  score : State → ℕ
  bit : State → Slot → Prop
  restrict : State → Slot → State
  body : State → (Slot → Prop) → Prop
  unchanged : ∀ z i, ¬ bit z i → restrict z i = z
  descends : ∀ z i, live z → bit z i → live (restrict z i) →
    score (restrict z i) < score z
  down : ∀ z i, live z → live (restrict z i) → yes (restrict z i) → yes z
  mono : ∀ z x y, (∀ i, x i → y i) → body z x → body z y
  signed : ∀ z, live z → (body z (fun i => ¬ bit z i) ↔ yes z)

namespace Tests
variable {State Slot : Type} (d : Tests State Slot) (a : ℕ)

def run : ℕ → State → Prop
  | 0, z => d.live z ∧ a ≤ d.score z
  | w+1, z => d.live z ∧ a ≤ d.score z ∧
    (a+w+1 ≤ d.score z ∨ d.body z (fun i => run w (d.restrict z i)))

/-- Same selected start in every descendant, including words falling
    strictly below it, emptied lists, and jumps by several ranks. -/
theorem window (w : ℕ) (z : State) :
    d.run a w z ↔ d.live z ∧ a ≤ d.score z ∧ (a+w ≤ d.score z ∨ d.yes z) := by
  induction w generalizing z with
  | zero =>
    simp only [run, Nat.add_zero]
    exact ⟨fun h => ⟨h.1, h.2, Or.inl h.2⟩, fun h => ⟨h.1, h.2.1⟩⟩
  | succ w ih =>
    rw [run, ← Nat.add_assoc]
    constructor
    · rintro ⟨live, lo, high | fire⟩
      · exact ⟨live, lo, Or.inl high⟩
      refine ⟨live, lo, ?_⟩
      by_cases hi : a+w+1 ≤ d.score z
      · exact Or.inl hi
      right
      by_contra no
      apply no
      apply (d.signed z live).mp
      refine d.mono z (fun i => d.run a w (d.restrict z i)) _ ?_ fire
      intro i accepted bit
      obtain ⟨child, _, above | solves⟩ := (ih _).mp accepted
      · have := d.descends z i live bit child
        omega
      · exact no (d.down z i live child solves)
    · rintro ⟨live, lo, high | yes⟩
      · exact ⟨live, lo, Or.inl high⟩
      refine ⟨live, lo, Or.inr ?_⟩
      refine d.mono z _ _ ?_ ((d.signed z live).mpr yes)
      intro i off
      rw [d.unchanged z i off]
      exact (ih z).mpr ⟨live, lo, Or.inr yes⟩

#print axioms window
end Tests
end CapReview
