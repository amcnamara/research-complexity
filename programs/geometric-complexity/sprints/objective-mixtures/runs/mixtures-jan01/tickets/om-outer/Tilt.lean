import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! The residual box in join.md. -/
namespace OuterTilt

theorem nonbinary (x p d : ℝ) (hd : d ≠ 0) :
    x - p + (p - 1 / 2) / d * d = x - 1 / 2 := by
  rw [div_mul_cancel₀ _ hd]
  ring

def bit (b : Bool) : ℝ := if b then 1 else 0

theorem binary (a p : Bool) {e : ℝ} (he' : e ≤ 1 / 2) :
    let f := bit a - bit p + (2 * bit p - 1) * e
    if a then e ≤ f else f ≤ -e := by
  cases a <;> cases p <;> simp [bit] <;> linarith

/-- Residual after allocating k per mismatch, including the two signs. -/
theorem pay (a b : Bool) (f k : ℝ)
    (hf : if a then k ≤ f else f ≤ -k) :
    0 ≤ max 0 f - f * bit b - k * |bit a - bit b| := by
  cases a <;> cases b <;> simp [bit] at * <;>
    first | linarith [le_max_left (0:ℝ) f, le_max_right (0:ℝ) f] | exact Or.inr hf

/-- One unit pays either a mode term or one end of a pair. -/
theorem slot (x y w : ℝ) (hl : -1 ≤ w) (hu : w ≤ 1) :
    0 ≤ |x-y| + (x-y)*w := by
  rcases le_total y x with h|h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ w+1 by linarith)]
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hu)]

theorem pair (a b x y : ℝ) :
    a * x - b * y = (a - b) * x + (x - y) * b := by ring

theorem blend (a b p q θ : ℝ) :
    (1-θ)*a + θ*b + (θ*p-θ*q) = (1-θ)*a + θ*(b + (p-q)) := by ring

#print axioms nonbinary
#print axioms binary
#print axioms pay
#print axioms slot
#print axioms pair
#print axioms blend
end OuterTilt
