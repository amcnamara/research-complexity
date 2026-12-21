import Mathlib.Probability.Distributions.Gaussian
import Mathlib.MeasureTheory.Integral.Prod

open MeasureTheory ProbabilityTheory
open scoped NNReal

namespace BiasedProfile

noncomputable def noise (μ : Measure ℝ) (v : ℝ≥0) : Measure ℝ :=
  (μ.prod (gaussianReal 0 v)).map (fun p => p.1 + p.2)

instance (μ : Measure ℝ) [IsFiniteMeasure μ] (v : ℝ≥0) :
    IsFiniteMeasure (noise μ v) := by
  unfold noise
  infer_instance

theorem noise_char (μ : Measure ℝ) [IsFiniteMeasure μ] (v : ℝ≥0) (t : ℝ) :
    charFun (noise μ v) t = charFun μ t * Complex.exp (-(v : ℂ) * t^2 / 2) := by
  have prod : charFun (noise μ v) t = charFun μ t * charFun (gaussianReal 0 v) t := by
    simp only [noise, charFun_apply_real]
    rw [integral_map (by fun_prop) (Continuous.aestronglyMeasurable (by fun_prop)), ← integral_prod_mul]
    congr 1
    funext z
    simp only [Complex.ofReal_add, mul_add, add_mul, Complex.exp_add]
  rw [prod, charFun_gaussianReal]
  simp [neg_div]

-- Finite interior parts are sufficient. No probability or tightness hypothesis.
theorem recover (μ ν : Measure ℝ) [IsFiniteMeasure μ] [IsFiniteMeasure ν]
    (h : noise μ 3 = noise ν 4) : μ = noise ν 1 := by
  apply Measure.ext_of_charFun
  funext t
  have ht := congrArg (fun m => charFun m t) h
  change charFun (noise μ 3) t = charFun (noise ν 4) t at ht
  rw [noise_char, noise_char] at ht
  rw [noise_char]
  apply mul_right_cancel₀ (Complex.exp_ne_zero (-(↑(3 : ℝ≥0) : ℂ) * t^2 / 2))
  rw [ht, mul_assoc, ← Complex.exp_add]
  push_cast
  ring_nf

theorem difference (x y u v : ℝ) :
    (x-y)*(u-v) = x*u + y*v - (x*v + y*u) := by ring

#print axioms noise_char
#print axioms recover
#print axioms difference
end BiasedProfile
