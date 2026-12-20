import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Analysis.SpecialFunctions.Exp

namespace CycleStein
open Finset

/-- A local score cancels the exponential tilt at every letter.
The right side is suitable for an expansion under fixed probabilities. -/
theorem unweight {ι : Type} (s : Finset ι) (p d f g : ι → ℝ) (c Z : ℝ)
    (h : ∑ i ∈ s, p i * f i = 0) :
    ∑ i ∈ s, p i * Real.exp (d i) / Z * (Real.exp (-d i) * f i) * g i =
      (∑ i ∈ s, p i * f i * (g i - c)) / Z := by
  calc
    _ = ∑ i ∈ s, (p i * f i * g i)/Z := by
      apply sum_congr rfl
      intro i _
      have h1 := Real.exp_add (d i) (-d i)
      rw [add_neg_cancel, Real.exp_zero] at h1
      calc
        _ = Real.exp (d i) * Real.exp (-d i) * ((p i * f i * g i)/Z) := by ring
        _ = _ := by rw [← h1, one_mul]
    _ = _ := by
      simp_rw [mul_sub]
      rw [sum_sub_distrib, ← sum_mul, h, zero_mul, sub_zero, sum_div]

/-- Two conditional isolation events share only their mutual closed edge.
Its opening probability controls their covariance even with arbitrary neighbors. -/
theorem isolation (u v p : ℝ) (hu : u ∈ Set.Icc (0:ℝ) 1)
    (hv : v ∈ Set.Icc (0:ℝ) 1) (hp : p ∈ Set.Icc (0:ℝ) 1) :
    u*v*(1-p) - (u*(1-p))*(v*(1-p)) ≤ p := by
  have h : u*v ≤ 1 := by nlinarith [hu.1, hu.2, hv.1, hv.2]
  calc
    _ = u*v*(1-p)*p := by ring
    _ ≤ 1 * 1 * p := by
      apply mul_le_mul_of_nonneg_right _ hp.1
      exact mul_le_mul h (sub_le_self _ hp.1) (sub_nonneg.mpr hp.2) zero_le_one
    _ = _ := by ring

/-- First derivative correction when estimating a sum with random free membership. -/
theorem mask (p x y e : ℝ) :
    p*((1-p)*x)^2 + (1-p)*((1-p)*y-e)^2 =
      (1-p)^2*(p*(x-e)^2+(1-p)*(y-e)^2)
      + p*(1-p)*e^2 + 2*p*(1-p)^2*e*(x-y) := by ring

#print axioms unweight
#print axioms isolation
#print axioms mask
end CycleStein
