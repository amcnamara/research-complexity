import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace DenseBackground

-- e^(2|a|) = t, unequal marks forbidden on an unsatisfied term.
theorem cancel (t : ℝ) (ht : 0 < t) :
    t*(1/t) = 1 ∧ t*(1-1/t) = t-1 := by
  constructor <;> field_simp

theorem pin_bound (p q u v : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hu : 0 ≤ u) (hv : 0 ≤ v) :
    min (p*u) (q*v) ≤ (p+q)*min u v := by
  rcases le_total u v with h|h
  · rw [min_eq_left h]
    exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_right (by linarith) hu)
  · rw [min_eq_right h]
    exact (min_le_right _ _).trans (mul_le_mul_of_nonneg_right (by linarith) hv)

-- Integrate one binary proposal in the read-two estimate.
theorem integrate (p a b c d : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1) :
    (p*a*c+(1-p)*b*d)^2 ≤
    (p*a^2+(1-p)*b^2)*(p*c^2+(1-p)*d^2) := by
  have h := mul_nonneg (mul_nonneg hp (sub_nonneg.mpr hp')) (sq_nonneg (a*d-b*c))
  linarith only [h]

-- Bayes balance removes all inverse pin probabilities in the list estimate.
theorem posterior (m q j p : ℝ) (hp : 0 < p) (hb : m*q = j*p) :
    m*q^2/p = q*j := by
  apply (div_eq_iff hp.ne').mpr
  linear_combination q * hb

theorem corner (x y z : ℝ) :
    -x*y*z - (1-x)*(1-y)*(1-z) = -1+x+y+z-x*y-x*z-y*z := by
  ring

#print axioms cancel
#print axioms pin_bound
#print axioms integrate
#print axioms posterior
#print axioms corner
end DenseBackground
