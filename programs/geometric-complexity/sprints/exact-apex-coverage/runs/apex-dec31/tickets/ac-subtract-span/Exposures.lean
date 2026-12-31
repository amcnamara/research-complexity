import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexExposures

/-- At a mark for X, swap the index of i in X with each of two
    candidate indices outside X. The indicators are zero or one. -/
theorem exchange (i j l : ℝ)
    (hj : j = 0 ∨ j = 1) (hl : l = 0 ∨ l = 1) :
    (j-i)^2 - (l-i)^2 = (j-l)*(1-2*i) := by
  rcases hj with rfl|rfl <;> rcases hl with rfl|rfl <;> ring

/-- Second moment for one of the two independent halves at a mark. -/
theorem variance (r q : ℝ) (hr : 1 ≤ r) :
    2*(q/2 + q*(q-1)*(r-1)/(2*(2*r-1)) - (q/2)^2) =
    q*(2*r-q)/(2*(2*r-1)) := by
  have h : 2*r-1 ≠ 0 := by linarith
  field_simp
  ring

/-- An integer numerator d is zero, or has magnitude at least one.
    At a different balanced mean the residual b is strictly positive. -/
theorem separate (A d b : ℝ)
    (scale : b < A) (other : 0 < b)
    (discrete : d ≤ -1 ∨ 0 ≤ d) : A*d+b ≠ 0 := by
  have h : 0 < A := by linarith
  rcases discrete with hd|hd
  · nlinarith [mul_le_mul_of_nonneg_left hd h.le]
  · nlinarith [mul_nonneg h.le hd]

/-- H evaluated along e=(-1,-1,1) can pay at most the two projected
    widths. Compare the unshifted diagonal bound proved in Fan.lean. -/
theorem height (plus minus dp dn top bottom : ℝ)
    (diag : dp + dn ≤ 8*(plus+minus))
    (sub₁ : top ≤ dn + plus/2) (sub₂ : bottom ≤ dp + minus/2) :
    top+bottom ≤ 17/2 * (plus+minus) := by
  linarith

theorem loss (A p W ω J : ℝ) (amplify : 0 ≤ A)
    (mass : 1/4 ≤ p) (hw : 0 ≤ W)
    (width : W ≤ 17/2 * ω) (rows : p*(A/2)*ω ≤ J) :
    A*W/68 ≤ J := by
  have h : 0 ≤ ω := by linarith
  have h₁ := mul_le_mul_of_nonneg_left width amplify
  have h₂ := mul_le_mul_of_nonneg_right mass (mul_nonneg amplify h)
  linarith

/-- At a full-slice exposure every translated pyramid still ties.
    The two prices separating the first bit yield an opposite sign
    on the transverse arm. -/
theorem prices (A : ℝ) (ha : 1 < A) :
    A*(0 - 0) + 0 = 0 ∧ 0 < A*(1 - 0) + 0 ∧ A*(0-1) + 1 < 0 := by
  exact ⟨by ring, by linarith, by linarith⟩

#print axioms exchange
#print axioms variance
#print axioms separate
#print axioms height
#print axioms loss
#print axioms prices
end ApexExposures
