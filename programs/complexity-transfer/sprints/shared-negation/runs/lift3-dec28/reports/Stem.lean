import Mathlib.Tactic

namespace LiftThree.Stem

/-- A region shorter than the path cannot support the fixed source. -/
theorem propagation (w : ℕ → Bool) (n : ℕ) (source : w 0 = true)
    (agree : ∀ i, i < n → w (i + 1) = w i) : w n = true := by
  induction n with
  | zero => exact source
  | succ n ih =>
    rw [agree n (by omega)]
    exact ih (fun i hi => agree i (by omega))

/-- With one internal equality omitted, both end requirements can hold. -/
theorem localBreak (n t : ℕ) (ht : t < n) :
    ∃ w : ℕ → Bool, w 0 = true ∧ w n = false ∧
      ∀ i, i < n → i ≠ t → w (i + 1) = w i := by
  refine ⟨fun i => decide (i ≤ t), by simp, by simp [Nat.not_le_of_gt ht], ?_⟩
  intro i _ hne
  by_cases h : i < t
  · simp [show i+1 ≤ t by omega, h.le]
  · simp [show ¬i+1 ≤ t by omega, show ¬i ≤ t by omega]

/-- Set external ports once for the entire unrestricted permission face. -/
theorem pad (v z b a r W : ℕ) (hz : z ≤ v) (base : b ≤ 15*z)
    (left : v + 15*z ≤ a) (right : a + 15*z ≤ 16*v) (room : r ≤ W) :
    ∃ p : ℕ, p ≤ 15*(v-z) ∧ ∀ j ≤ r, v+b+p+j = a+j ∧ a+j ≤ a+W := by
  exact ⟨a-(v+b), by omega, fun j hj => by omega⟩

#print axioms propagation
#print axioms localBreak
#print axioms pad

end LiftThree.Stem
