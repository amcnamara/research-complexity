import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Tactic.Linarith

namespace CycleIntervals
open MeasureTheory intervalIntegral

/-- A centered uniform interval already collects one third of the
    three-frequency loss, with no symmetry assumption on the loss. -/
theorem third (h : ℝ → ℝ) (a L : ℝ) (ha : 0 ≤ a)
    (hc : Continuous h)
    (hl : ∀ u v, L ≤ h u + h v + h (u+v)) :
    2*a*L/3 ≤ ∫ x in -a..a, h x := by
  have i : IntervalIntegrable h volume 0 a := hc.intervalIntegrable 0 a
  have j : IntervalIntegrable (fun x => h (x-a)) volume 0 a :=
    (hc.comp (continuous_id.sub continuous_const)).intervalIntegrable 0 a
  have k : IntervalIntegrable (fun x => h (2*x-a)) volume 0 a :=
    (hc.comp ((continuous_const.mul continuous_id).sub continuous_const)).intervalIntegrable 0 a
  have eq : ∀ x : ℝ, x+(x-a) = 2*x-a := fun x => by ring
  have hle : (∫ _ in (0:ℝ)..a, L) ≤ ∫ x in (0:ℝ)..a, h x + h (x-a) + h (2*x-a) :=
    integral_mono_on ha intervalIntegrable_const ((i.add j).add k) (by
      intro x _
      simpa only [eq x] using hl x (x-a))
  rw [intervalIntegral.integral_const, sub_zero, smul_eq_mul, intervalIntegral.integral_add (i.add j) k, intervalIntegral.integral_add i j,
    integral_comp_sub_right h, zero_sub, sub_self, integral_comp_mul_sub h (by norm_num : (2:ℝ) ≠ 0),
    mul_zero, zero_sub, show 2*a-a=a by ring, smul_eq_mul] at hle
  have hsum := integral_add_adjacent_intervals (hc.intervalIntegrable (-a) 0) i
  linarith

/-- Signs in the unequal-frequency product retain one test,
    cancel the common score and leave a single field term. -/
theorem scores (u v common test x y z : ℝ) :
    test + u*(common+x) + (test + v*(common+y)) -
    (test+(u+v)*(common+z)) = test + u*(x-z)+v*(y-z) := by ring

#print axioms third
#print axioms scores
end CycleIntervals
