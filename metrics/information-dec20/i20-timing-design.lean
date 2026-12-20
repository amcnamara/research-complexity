import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace QueryDesign

/-- Weighted square estimate in the thinning argument of Fang and Wang,
including subprobability parents. The filter weights contain the
containment indicator and the squared Walsh multiplier. -/
theorem thinning {J I : Type} [Fintype J] [Fintype I]
    (mass retained : J → ℝ) (weight : J → I → ℝ) (coeff : I → ℝ)
    (hm : ∀ j, 0 ≤ mass j)
    (square : ∀ j, retained j ≤ ∑ i, weight j i * (coeff i)^2)
    (spread : ∀ i, ∑ j, mass j * weight j i ≤ 1) :
    ∑ j, mass j * retained j ≤ ∑ i, (coeff i)^2 := by
  calc
    _ ≤ ∑ j, mass j * ∑ i, weight j i * (coeff i)^2 :=
      Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (square j) (hm j)
    _ = ∑ i, (∑ j, mass j * weight j i) * (coeff i)^2 := by
      simp_rw [Finset.mul_sum, Finset.sum_mul, mul_assoc]
      exact Finset.sum_comm
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      simpa only [one_mul] using mul_le_mul_of_nonneg_right (spread i) (sq_nonneg (coeff i))

/-- Lower bound for the mass of low prices from a deficit in the full mean. -/
theorem dense (R gap d : ℝ) (hR : 0 < R) (hd : 0 ≤ d) (hg : 0 ≤ gap)
    (h : (1-d)*(R-gap) ≤ R-2*gap) : gap / R ≤ d := by
  rw [div_le_iff₀ hR]
  nlinarith only [h, mul_nonneg hd hg]

/-- One-coordinate reverse correlation with crossover probability 1/4. -/
theorem noisy (a b c d : ℝ) :
    a^2*c^2 ≤ (3*(a+b)^2*(c+d)^2 + (a+b)^2*(c-d)^2 +
      (a-b)^2*(c+d)^2 + 3*(a-b)^2*(c-d)^2)/8 := by
  apply sub_nonneg.mp
  convert add_nonneg (sq_nonneg (a*d+b*c)) (sq_nonneg (b*d)) using 1
  ring

#print axioms thinning
#print axioms dense
#print axioms noisy
end QueryDesign
