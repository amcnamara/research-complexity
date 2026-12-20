import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LinkedMoments

theorem gate (p a b : ℝ) :
    (p+a)*(p+b)-p^2 = p*(a+b)+a*b := by ring

theorem derivative (a b c : ℝ) :
    -3*a+4*(a+b/2+c/4)-(a+b+c)=b := by ring

theorem cancellation (p q r : ℝ)
    (h : p+q+r=0) : (p+q+r)/3=0 := by rw [h, zero_div]

theorem tensorStep (u b a s : ℝ) (h : |u - 1| ≤ a)
    (hg : |1+b| ≤ s) :
    |u*(1+b)-1| ≤ a*s + |b| := by
  rw [show u*(1+b)-1=(u-1)*(1+b)+b by ring]
  apply le_trans (abs_add_le _ _)
  rw [abs_mul]
  exact add_le_add_right (mul_le_mul h hg (abs_nonneg _) (le_trans (abs_nonneg _) h)) _

theorem score (g a δ : ℝ) :
    (δ*g^2-2*(δ*a)*g)-(δ*a^2-2*(δ*a)*a)=δ*(g-a)^2 := by ring

#print axioms gate
#print axioms derivative
#print axioms cancellation
#print axioms tensorStep
#print axioms score
end LinkedMoments
