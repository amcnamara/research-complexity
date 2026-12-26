import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Exact strong differences for a narrow interval, and distribution of
a distinguished correction through arbitrary nonnegative multilinear joins. -/
namespace ScalarLift
open Finset

theorem difference (t z : ℝ) :
    (1+t*z/2)^2-(t*z/2)^2 = 1+t*z := by ring

theorem reserve (t z R : ℝ) :
    (1+t*z/2)^2-R*(t*z/2)^2 =
    1-t-(R-1)*t^2/4 + t/2*(1+z)^2 + (t/2+(R-1)*t^2/4)*(1-z^2) := by ring

theorem signs {t R : ℝ} (ht : 0 ≤ t) (hb : t ≤ 1/2) (hr : 1 ≤ R)
    (hs : R*t^2 ≤ 1) :
    0 ≤ 1-t-(R-1)*t^2/4 ∧ 0 ≤ t/2 ∧ 0 ≤ t/2+(R-1)*t^2/4 := by
  have h := mul_nonneg (sub_nonneg.mpr hr) (sq_nonneg t)
  constructor
  · nlinarith [sq_nonneg t]
  · constructor <;> linarith

theorem resolution {f h x s : ℝ} (hs : 1 ≤ s) (hx : 0 ≤ x)
    (lo : 64*s*f ≥ (64*s-5)*x) (hi : 64*s*h ≤ (64*s+9)*x) :
    2*s*(h-f) ≤ f := by
  have hp : 0 < s := by linarith
  have hf : 59/64*x ≤ f := by
    apply le_of_mul_le_mul_left _ hp
    nlinarith [mul_nonneg (sub_nonneg.mpr hs) hx]
  linarith

variable {I A : Type} [Fintype I] [Fintype A] [DecidableEq A]
theorem distribute (lift : (A → ℝ) → ℝ) (b : A → ℝ)
    (lin : ∀ u, lift u = ∑ a, b a * u a)
    (c : A → I → ℝ) :
    lift (fun a => ∑ j, (c a j)^2) =
      ∑ a, ∑ j, lift (fun h => if h = a then (c a j)^2 else 0) := by
  rw [lin]
  apply sum_congr rfl
  intro a _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  rw [lin]
  simp

#print axioms difference
#print axioms reserve
#print axioms signs
#print axioms resolution
#print axioms distribute
end ScalarLift
