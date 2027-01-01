import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Scalar steps in pairs.md, ray.md, budget.md and sparse.md. -/
namespace Sharing

/-- Averaging cap tests after a mandatory pair. -/
theorem pairGuard (x l y p : ℝ) (small : 0 < 1-2*x)
    (h : x*(l*(1-p)+2*y) ≤ 1-p+y) :
    ((l*x-1)/(1-2*x))*(1-p) ≤ y := by
  rw [div_mul_eq_mul_div, div_le_iff₀ small]
  linarith

/-- Exact loss in the pair coefficient from taking the floor. -/
theorem roundGap (x u l : ℝ) (hu : 0 < 1-2*u) (hx : 0 < 1-2*x) :
    (l*u-1)/(1-2*u) - (l*x-1)/(1-2*x) =
      (l-2)*(u-x)/((1-2*u)*(1-2*x)) := by
  have a := hu.ne'
  have b := hx.ne'
  field_simp
  ring

/-- Triples give a singleton upper bound and pairs pay the quadratic term. -/
theorem safe (p t F : ℝ) (hp : p ≤ 1/48) (ht : 0 ≤ t)
    (paid : 1-135/100*t+48/100*(t^2-p*t) ≤ F) :
    0 < F := by
  have step : 1-136/100*t+48/100*t^2 ≤ F := by
    nlinarith [mul_le_mul_of_nonneg_right hp ht]
  nlinarith [sq_nonneg (12*t-17)]

/-- The row sum transfers the target tag bias. -/
theorem tag (p z w a : ℝ) (h : p < 1) (cross : w = p*z)
    (cond : z-w = (1-p)*a) : z = a := by
  apply mul_left_cancel₀ (show 1-p ≠ 0 by linarith)
  nlinarith

/-- The total and the high-hit part of the trace need different charges. -/
theorem excess (m q l s : ℝ) (bound : m ≤ q+l) (hs : 0 ≤ s) :
    max 0 (m-s) ≤ max 0 (l-s/2) + (if s/2 < q then q else 0) := by
  have h1 : 0 ≤ max 0 (l-s/2) := le_max_left _ _
  have h2 : l-s/2 ≤ max 0 (l-s/2) := le_max_right _ _
  split <;> apply max_le <;> linarith

theorem rejected (B T s G g E : ℝ) (hs : 0 ≤ s)
    (he : 0 ≤ E) (hg : g ≤ G)
    (reject : s*(G+E) < B+T) (budget : B ≤ s/2*(g+E)) :
    s/2*G < T := by
  nlinarith [mul_le_mul_of_nonneg_left hg hs, mul_nonneg hs he]

theorem largeHits (t : ℝ) (large : 4 ≤ t) :
    t^2/8 ≤ (t-1)*(t-2)/2 := by
  nlinarith [sq_nonneg (t-4)]

/-- Convert the dyadic packing estimate to the overflow budget. -/
theorem packed (C A M w n s : ℝ) (hc : 0 ≤ C) (hs : 0 ≤ s)
    (hm : 0 ≤ M) (defA : A = 1024*(1+M))
    (sum : w ≤ 16*C*M+64*C/A) (cost : A*n ≤ s*w) :
    n ≤ C*s/16 := by
  have ha : 1024 ≤ A := by linarith
  have pos : 0 < A := by linarith
  have small : 64*C/A ≤ C := by
    rw [div_le_iff₀ pos]
    nlinarith
  have aux : w ≤ A*C/16 := by nlinarith
  apply le_of_mul_le_mul_left _ pos
  nlinarith [mul_le_mul_of_nonneg_left aux hs]

#print axioms pairGuard
#print axioms roundGap
#print axioms safe
#print axioms tag
#print axioms excess
#print axioms rejected
#print axioms largeHits
#print axioms packed
end Sharing
