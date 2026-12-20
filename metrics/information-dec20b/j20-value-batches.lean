import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CountBatches

/-- A one-sided estimate on a product inner product. -/
theorem tensorStep (x z a b : ℝ) (h1 : x-1 ≤ a) (h2 : z-1 ≤ b)
    (hz : 0 ≤ z) : x*z - 1 ≤ a*z+b := by
  nlinarith [mul_le_mul_of_nonneg_right h1 hz]

/-- Centered inner products of trimmed likelihoods, without normalization. -/
theorem centered (u v z a b : ℝ)
    (hu : 1-u ≤ b) (hv : 1-v ≤ b) (hz : z-1 ≤ a) :
    z-u-v+1 ≤ a+2*b := by
  linarith

/-- Trim loss and mean positive excess suffice even without a lower bound
on each cross term. -/
theorem absolute (c p e a : ℝ)
    (hp : a = 2 * p - c)
    (hm : -e ≤ c) : a ≤ 2*p+e := by
  linarith

/-- Error in the product after replacing two Fourier coefficients. -/
theorem coefficients (f g f' g' D e : ℝ)
    (h1 : |f-f'| ≤ e) (h2 : |g-g'| ≤ e)
    (h3 : |g| ≤ D) (h4 : |f'| ≤ D) : |f*g-f'*g'| ≤ 2*D*e := by
  rw [show f*g-f'*g'=(f-f')*g+f'*(g-g') by ring]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul]
  nlinarith [mul_le_mul h1 h3 (abs_nonneg _) ((abs_nonneg _).trans h1),
             mul_le_mul h4 h2 (abs_nonneg _) ((abs_nonneg _).trans h4)]

/-- The off-residue channel makes the centered pair test nonnegative. -/
theorem drift (n m q k : ℝ) (hn : 0 < n) (hm : 0 < m) :
    (n-k)/n * (k/m-q) * ((k-m*q)/(2*n)) =
    (n-k)*(k-m*q)^2/(2*n^2*m) := by
  field_simp
  ring

/-- A centered Hamming weight forces variance unless its drift
is already large. -/
theorem affine (q m t c : ℝ) :
    (1-q)*t*c*(m*t-1-m*q)-q*(1-t)*c*(m*t-m*q) =
    c*(m*(t-q)^2-(1-q)*t) := by ring

#print axioms affine
#print axioms tensorStep
#print axioms centered
#print axioms absolute
#print axioms coefficients
#print axioms drift
end CountBatches
