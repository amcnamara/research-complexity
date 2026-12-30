import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Saturation

/-- v is the selector mass on the lower-mask subset, x and y the
    two pooled means, d the sum of the positive-side affine terms. -/
theorem nearMask (v x y d z e : ℝ)
    (hv : d ≤ v) (hs : x+y ≥ d+v) (h0 : 0 ≤ z)
    (h1 : x+y-1 ≤ z) (hh : 1/2-e ≤ d-z) :
    1/2-e ≤ v ∧ v ≤ 1/2+e ∧ x+y-2*d ≤ 2*e := by
  constructor
  · linarith
  constructor <;> linarith

/-- The three states X0, X1 and Y0.  The sign on the unused
    submatrix is negative during X1, giving the u*y term. -/
theorem schedule (C A B u x y : ℝ) (h : 0 < 2*(C-A)+u) :
    let P := (C-A)/(2*(C-A)+u)
    P*(C*x-B*x) + P*(C*(u-x)-B*(u-x)-u*y) +
      (1-2*P)*(C*y-A*y) = u*(C-B)*P := by
  dsimp
  field_simp
  ring

theorem probabilities (u z : ℝ) (hu : 0 < u) (hz : u ≤ z) :
    1/3 ≤ z/(2*z+u) ∧ z/(2*z+u) ≤ 1/2 := by
  have hp : 0 < 2*z+u := by linarith
  exact ⟨(le_div_iff₀ hp).mpr (by linarith), (div_le_iff₀ hp).mpr (by linarith)⟩

/-- The second-moment bound for the graph after pruning. -/
theorem core (N T l k edges : ℝ) (hk : 2*k ≤ T) (hl : 0 ≤ l)
    (he : edges ≤ (N-l/2)*T+k*l) :
    edges ≤ ((N+T)/2)^2 := by
  nlinarith only [he, mul_le_mul_of_nonneg_right hk hl, sq_nonneg (N-T)]

/-- Numerator in the derivative comparison along the diagonal. -/
theorem derivative (w u : ℝ) (h : u ≤ w) (hu : 0 ≤ u) :
    0 ≤ 2*w^3-u*w*(w+u) := by
  have hw : 0 ≤ w := hu.trans h
  have h1 : 0 ≤ (w-u)*(2*w+u) :=
    mul_nonneg (sub_nonneg.mpr h) (by linarith)
  nlinarith only [mul_nonneg hw h1]

/-- Unused bit zero and one give identical budgets in the example. -/
theorem sharp (w u : ℝ) (h : 0 < 2*w+u) :
    let t := w/(2*w+u)
    w*(1-t)-u*t = w*t := by
  dsimp
  field_simp
  ring

#print axioms nearMask
#print axioms schedule
#print axioms probabilities
#print axioms core
#print axioms derivative
#print axioms sharp

end Saturation
