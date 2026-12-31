import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local estimates in point.md. All logarithms are natural. -/
namespace ForcedPoint
open Finset Real

/-- Dividing the density by its second-moment bound gives an elementary
upper bound for relative entropy. This includes zero density. -/
theorem density {ι : Type*} [Fintype ι] (p f : ι → ℝ) (K : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hf : ∀ i, 0 ≤ f i) (hK : 0 < K)
    (mean : ∑ i, p i * f i = 1) (second : ∑ i, p i * f i ^ 2 ≤ K) :
    ∑ i, p i * f i * log (f i) ≤ log K := by
  have e (i : ι) : p i * f i * log (f i) ≤
      p i * f i * log K + p i * f i ^ 2 / K - p i * f i := by
    rcases (hf i).eq_or_lt with z | h
    · simp [← z]
    have l := log_le_sub_one_of_pos (div_pos h hK)
    rw [log_div h.ne' hK.ne'] at l
    have m := mul_le_mul_of_nonneg_left l (mul_nonneg (hp i) h.le)
    linarith only [show p i * f i * (log (f i) - log K) ≤
      p i * f i ^ 2 / K - p i * f i from m.trans_eq (by ring)]
  have q := sum_le_sum (s := univ) fun i _ => e i
  simp only [sum_sub_distrib, sum_add_distrib, div_eq_mul_inv, ← sum_mul, mean, one_mul] at q
  have v : (∑ i, p i * f i ^ 2) / K ≤ 1 :=
    (div_le_iff₀ hK).mpr (by simpa using second)
  rw [div_eq_mul_inv] at v
  linarith only [q,v]

/-- At u=0 the outside-bit logarithmic derivative uses value -1 at one
and value 1/2 at zero. b is the number of ones among d outside bits. -/
theorem outside (b d : ℝ) : -b + (d-b)/2 = -(3/2)*(b-d/3) := by ring

/-- A negative extrapolated slack forces a large entropy score. h is
the average single-hit slack after scaling the disjoint mean to one.
v is the centered first moment on the outside bits. -/
theorem separation {s h v t kl : ℝ} (ht : 0 < t)
    (neg : 1 + t * (s*(h-1) - (3/2)*v) < 0)
    (entropy : kl ≤ log 256) :
    1/(2*t) - log 256 < s/2*(1-h) + 3/4*v - kl := by
  have p : 1/(2*t) < s/2*(1-h) + 3/4*v := by
    rw [div_lt_iff₀ (by linarith : 0 < 2*t)]
    linarith only [neg]
  linarith only [p,entropy]

/-- Exceptional row mass given the finite entropy inequality. -/
theorem mass {ι : Type*} [Fintype ι] (p score : ι → ℝ) (t r : ℝ)
    (hp : ∀ i, 0 ≤ p i)
    (bound : ∑ i, p i * exp (score i) ≤ r)
    (large : ∀ i, t - log 256 ≤ score i) :
    ∑ i, p i ≤ 256 * r * exp (-t) := by
  have e := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_left (exp_le_exp.mpr (large i)) (hp i)
  rw [← sum_mul] at e
  have h := e.trans bound
  rw [exp_sub, exp_log (by norm_num : (0:ℝ) < 256), ← mul_div_assoc,
    div_le_iff₀ (by norm_num : (0:ℝ) < 256)] at h
  rw [exp_neg, ← div_eq_mul_inv, le_div_iff₀ (exp_pos t)]
  linarith only [h]

/-- The disjoint and single-hit levels alone fix the gain. -/
theorem contrast {s θ base : ℝ} (many : 2 < θ*s) :
    base + 2 < base + θ*(s*((base+1)-base) - (3/2)*0) := by
  linarith only [many]

#print axioms density
#print axioms outside
#print axioms separation
#print axioms mass
#print axioms contrast
end ForcedPoint
