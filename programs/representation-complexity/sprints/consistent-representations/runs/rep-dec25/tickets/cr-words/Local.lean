import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The local allocation for normalized rounded messages.
    The row identity is proved separately in Variance.lean. -/

namespace LocalAllocation

/-- a is the elapsed fraction before a transition, h the step fraction.
    W is the transported mass and D,C are the two nonnegative deficits.
    Rounding either way with relative overhead at most h suffices. -/
theorem local_slack (W D C a h : ℝ)
    (lo : 0 ≤ a) (hi : a+h ≤ 1) (nn : 0 ≤ h) (wt : 0 ≤ W)
    (forward : D ≤ h*W) (backward : C ≤ h*W) :
    0 ≤ (a+h)*(W+D) - a*(W+C) - D := by
  have hd := mul_le_mul_of_nonneg_left forward (sub_nonneg.mpr hi)
  have hc := mul_le_mul_of_nonneg_left backward lo
  have hh := mul_nonneg nn (mul_nonneg nn wt)
  linarith only [hd, hc, hh]

/-- R is the whole local list after adding the local slack. The step
    hypothesis is the layer equation with a variable share of mass. -/
theorem telescope (n : ℕ) (P z : ℝ) (a M E R : ℕ → ℝ)
    (start : a 0 = 0) (stop : a n = 1)
    (initial : E 0 = 0) (terminal : E n = M n * (1-z)^2)
    (output : M n * z = P)
    (step : ∀ t < n, R t =
      (a (t+1) * M (t+1) - a t * M t) + E t - E (t+1)) :
    M n*z^2 + (∑ t ∈ Finset.range n, R t) = 2*P := by
  let U (t : ℕ) := a t * M t - E t
  have total : (∑ t ∈ Finset.range n, R t) = U n - U 0 := by
    rw [← Finset.sum_range_sub U]
    apply Finset.sum_congr rfl
    intro t ht
    rw [step t (Finset.mem_range.mp ht)]
    unfold U
    ring
  rw [total, ← output]
  unfold U
  rw [start, stop, initial, terminal]
  ring

/-- Each step needs just the unscaled transition and adjacent unit directions.
    F is the product of earlier forward scales, B of later backward scales.
    X and Y are the two norms removed in this transition. -/
theorem factor (F B X Y u v s t w a h : ℝ) :
    let old := (F*u) * ((B*Y)*v)
    let new := ((F*X)*s) * (B*t)
    let moved := (F*B)*w
    (a+h)*new - a*old - (new - moved) =
      (F*B) * ((a+h)*(X*s*t) - a*(u*(Y*v)) - (X*s*t-w)) := by
  dsimp
  ring

#print axioms local_slack
#print axioms telescope
#print axioms factor

end LocalAllocation
