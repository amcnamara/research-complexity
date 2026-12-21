import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace SeedOrder

-- Compare complete normalizers after cancelling degree-two Taylor terms.
theorem adjacent {P Q B e : ℝ} (hP : 0 < P) (he : 0 ≤ e)
    (hb : B ≤ 2*P) (h : |Q-P| ≤ e*B) :
    |Q/P-1| ≤ 2*e := by
  rw [div_sub_one hP.ne', abs_div, abs_of_pos hP, div_le_iff₀ hP]
  nlinarith [mul_le_mul_of_nonneg_left hb he]

-- Absorb a sum of local relative errors when all intermediates
-- are controlled by their maximum.
theorem absorb {M P e : ℝ} (hP : 0 < P) (he : 0 ≤ e)
    (small : e ≤ 1/2) (h : M ≤ P+e*M) :
    M ≤ 2*P ∧ e*M ≤ 2*e*P := by
  have aux : M ≤ 2*P := by
    apply le_of_not_gt
    intro hh
    nlinarith [mul_le_mul_of_nonneg_right small (show 0 ≤ M by linarith)]
  exact ⟨aux, by nlinarith [mul_le_mul_of_nonneg_left aux he]⟩

-- When normalizing compared Gaussian derivatives, error in
-- a denominator is multiplied by the normalized derivative bound.
theorem compare {X Y P Q a c : ℝ} (hp : 0 < P) (hq : 0 < Q)
    (h₁ : |X-Y| ≤ a*P) (h₂ : |Q-P| ≤ a*P) (hc : |Y/Q| ≤ c) :
    |X/P-Y/Q| ≤ a+c*a := by
  have id : X/P-Y/Q = (X-Y)/P + (Y/Q)*((Q-P)/P) := by
    field_simp
    ring
  have u : |(X-Y)/P| ≤ a := by
    rw [abs_div, abs_of_pos hp, div_le_iff₀ hp]
    exact h₁
  have v : |(Q-P)/P| ≤ a := by
    rw [abs_div, abs_of_pos hp, div_le_iff₀ hp]
    exact h₂
  rw [id]
  refine (abs_add_le _ _).trans (add_le_add u ?_)
  rw [abs_mul]
  exact mul_le_mul hc v (abs_nonneg _) (le_trans (abs_nonneg _) hc)

#print axioms adjacent
#print axioms absorb
#print axioms compare
end SeedOrder
