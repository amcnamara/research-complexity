import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SmoothTriples
open Real

noncomputable def curved (x : ℝ) := 1-x^2

/-- Four additive corner scores on the scale of the taper radius. -/
theorem determinant (x u v : ℝ) :
    curved x * curved (x+u+v) - curved (x+u) * curved (x+v)
      = -(u*v)*(2 + x*(x+u+v) + (x+u)*(x+v)) := by
  unfold curved
  ring

theorem detBound (x u v h : ℝ) (a : |x| ≤ 1) (b : |x+u| ≤ 1)
    (c : |x+v| ≤ 1) (d : |x+u+v| ≤ 1) (du : |u| ≤ 2*h) (dv : |v| ≤ 2*h) :
    |curved x * curved (x+u+v) - curved (x+u) * curved (x+v)| ≤ 16*h^2 := by
  have hh : 0 ≤ 2*h := (abs_nonneg u).trans du
  have k : |2 + x*(x+u+v) + (x+u)*(x+v)| ≤ 4 := by
    have i : |x*(x+u+v)| ≤ 1*1 := by
      rw [abs_mul]
      exact mul_le_mul a d (abs_nonneg _) zero_le_one
    have j : |(x+u)*(x+v)| ≤ 1*1 := by
      rw [abs_mul]
      exact mul_le_mul b c (abs_nonneg _) zero_le_one
    obtain ⟨il,ir⟩ := abs_le.mp i
    obtain ⟨jl,jr⟩ := abs_le.mp j
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  rw [determinant, abs_mul, abs_neg, abs_mul]
  calc
    _ ≤ (2*h * (2*h)) * 4 :=
      mul_le_mul (mul_le_mul du dv (abs_nonneg v) hh) k (abs_nonneg _) (mul_self_nonneg _)
    _ = _ := by ring

/-- T is the taper value at the actual configuration. A and B are
products of opposite corners, each at least T²/4 on an interior rectangle. -/
theorem weightedLog (A B T h : ℝ) (pa : 0 < A) (pb : 0 < B)
    (la : T^2/4 ≤ A) (lb : T^2/4 ≤ B) (gap : |A-B| ≤ 16*h^2) :
    T^2 * |2*(log A - log B)| ≤ 128*h^2 := by
  have side (a b : ℝ) (ha : 0 < a) (hb : 0 < b)
      (low : T^2/4 ≤ b) (g : a-b ≤ 16*h^2) :
      T^2 * (log a - log b) ≤ 64*h^2 := by
    have k := log_le_sub_one_of_pos (div_pos ha hb)
    rw [log_div ha.ne' hb.ne'] at k
    have l : log a - log b + 1 ≤ a / b := by linarith
    rw [le_div_iff₀ hb] at l
    by_cases hc : 0 ≤ log a - log b
    · nlinarith [mul_le_mul_of_nonneg_right low hc]
    · nlinarith [mul_nonpos_of_nonneg_of_nonpos (sq_nonneg T) (le_of_not_ge hc)]
  have ab := side A B pa pb lb (abs_le.mp gap).2
  have ba := side B A pb pa la (by linarith [(abs_le.mp gap).1])
  rw [← abs_of_nonneg (sq_nonneg T), ← abs_mul]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms detBound
#print axioms weightedLog
end SmoothTriples
