import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace RBMCheck

variable {ι : Type*} [Fintype ι]

def scaled (active : Bool) (k : ℕ) (v t : ℝ) : ℝ :=
  if active then t^(k + 1) + v else 1 + t^(k + 1)*v

/-- At zero noise only the assigned active factor contributes its mass. -/
theorem assigned (j : ι) (active : ι → Bool) (k : ι → ℕ) (v : ι → ℝ)
    (hj : active j = true) (hv : ∀ i, i ≠ j → active i = true → v i = 1) :
    (∏ i, scaled (active i) (k i) (v i) 0) = v j := by
  rw [Finset.prod_eq_single j]
  · simp [scaled, hj]
  · intro i _ hi
    cases he : active i with
    | false => simp [scaled]
    | true => simp [scaled, hv i hi he]
  · simp

/-- Strict activation for the centered star construction. -/
theorem star (a b : ℝ) (d : ℕ) (ha : 1 ≤ a) (hb : 0 ≤ b) (hc : b ≤ a - 1) :
    (d = 0 → 1 ≤ a*(1-2*(d : ℝ))-b) ∧
    (1 ≤ d → a*(1-2*(d : ℝ))-b ≤ -1) := by
  constructor
  · rintro rfl
    simp
    linarith
  · intro hd
    have hr : 1 ≤ (d : ℝ) := by exact_mod_cast hd
    nlinarith

#print axioms assigned
#print axioms star

end RBMCheck
