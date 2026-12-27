import Std

/-! Local marker tests evaluated on a nonempty rectangle with rows 0..t
and columns 0..q. The top origin is p. All ranks are proof notation. -/

namespace BorderSignals

abbrev Mark := Nat → Nat → Prop

/-- L moves to the left and R to the right. Use only the positive bottom
corner tests. No existence or uniqueness of marks on later rows is assumed. -/
structure Rules (t q p : Nat) (L R : Mark) : Prop where
  origin : p ≤ q
  topL : ∀ x, x ≤ q → (L 0 x ↔ x = p)
  topR : ∀ x, x ≤ q → (R 0 x ↔ x = p)
  stepL : ∀ y x, y < t → x ≤ q → (L (y+1) x ↔ x < q ∧ L y (x+1))
  stepR : ∀ y x, y < t → x ≤ q → (R (y+1) x ↔ 0 < x ∧ R y (x-1))
  lastL : L t 0
  lastR : R t q

variable {t q p : Nat} {L R : Mark}

theorem trace (s : Rules t q p L R) (y x : Nat) (hy : y ≤ t) (hx : x ≤ q) :
    (L y x ↔ x + y = p) ∧ (R y x ↔ x = p + y) := by
  induction y generalizing x with
  | zero => exact ⟨s.topL x hx, s.topR x hx⟩
  | succ y ih =>
    have b := s.origin
    have prev := fun x' => ih x' (by omega)
    rw [s.stepL y x hy hx, s.stepR y x hy hx]
    constructor
    · by_cases e : x < q
      · rw [(prev (x+1) (by omega)).1]
        omega
      · omega
    · rw [(prev (x-1) (by omega)).2]
      omega

theorem determined (s : Rules t q p L R) :
    p = t ∧ q = 2*t ∧
    ∀ y x, y ≤ t → x ≤ q → (L y x ↔ x+y = t) ∧ (R y x ↔ x = t+y) := by
  have west := (trace s t 0 (by omega) (by omega)).1.mp s.lastL
  have east := (trace s t q (by omega) (by omega)).2.mp s.lastR
  have pt : p = t := by omega
  refine ⟨pt, by omega, ?_⟩
  simpa only [pt] using trace s

#print axioms trace
#print axioms determined

end BorderSignals
