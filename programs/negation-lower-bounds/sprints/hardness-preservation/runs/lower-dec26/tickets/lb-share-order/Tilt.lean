import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.MeanValue

namespace OrderedPins
open Finset

/-- A signed derivative has coefficients bounded in absolute value by the
sum of the two nonnegative pivotal coefficient vectors. -/
theorem bernstein (n : ℕ) (a : ℕ → ℂ) (c : ℕ → ℝ)
    (t : ℂ) (q M : ℝ) (hc : ∀ i ≤ n, ‖a i‖ ≤ c i)
    (h0 : ‖t‖ ≤ q * M) (h1 : ‖1-t‖ ≤ (1-q) * M) :
    ‖∑ i ∈ range (n+1), a i * t^i * (1-t)^(n-i)‖ ≤
      (∑ i ∈ range (n+1), c i * q^i * (1-q)^(n-i)) * M^n := by
  apply le_trans (norm_sum_le _ _)
  rw [sum_mul]
  refine sum_le_sum fun i hi => ?_
  have hi' : i ≤ n := Nat.le_of_lt_succ (mem_range.mp hi)
  rw [norm_mul, norm_mul, norm_pow, norm_pow]
  calc
    _ ≤ c i * (q * M)^i * ((1-q) * M)^(n-i) :=
      mul_le_mul (mul_le_mul (hc i hi') (pow_le_pow_left₀ (norm_nonneg _) h0 i)
        (by positivity) (le_trans (norm_nonneg _) (hc i hi')))
        (pow_le_pow_left₀ (norm_nonneg _) h1 (n-i)) (by positivity)
        (mul_nonneg (le_trans (norm_nonneg _) (hc i hi'))
          (pow_nonneg (le_trans (norm_nonneg _) h0) _))
    _ = _ := by
      rw [mul_pow, mul_pow, show M^n = M^i * M^(n-i) by rw [← pow_add, Nat.add_sub_of_le hi']]
      ac_rfl

/-- Use this with n = r - 1 and M = 1 / ‖d‖. -/
theorem movement (n : ℕ) (a : ℕ → ℂ) (c : ℕ → ℝ)
    (F : ℂ → ℂ) (z : ℂ) (q M : ℝ)
    (hc : ∀ i ≤ n, ‖a i‖ ≤ c i)
    (hf : ∀ t : ℂ, HasDerivAt F (∑ i ∈ range (n+1), a i * t^i * (1-t)^(n-i)) t)
    (h0 : ‖z‖ ≤ q * M) (h1 : ‖1-z‖ ≤ (1-q) * M)
    (h2 : ‖(q : ℂ)‖ ≤ q * M) (h3 : ‖1-(q : ℂ)‖ ≤ (1-q) * M) :
    ‖F q - F z‖ ≤
      (∑ i ∈ range (n+1), c i * q^i * (1-q)^(n-i)) * M^n * ‖(q : ℂ)-z‖ := by
  have hball (x u : ℂ) (R : ℝ) (h : ‖u-x‖ ≤ R) : x ∈ Metric.closedBall u R := by
    rwa [Metric.mem_closedBall, dist_eq_norm, norm_sub_rev]
  refine (convex_segment (𝕜 := ℝ) z (q : ℂ)).norm_image_sub_le_of_norm_deriv_le
    (fun t _ => (hf t).differentiableAt) ?_ (left_mem_segment ..) (right_mem_segment ..)
  intro t ht
  rw [(hf t).deriv]
  apply bernstein n a c t q M hc
  · have h := (convex_closedBall (0 : ℂ) (q*M)).segment_subset
      (hball z 0 _ (by simpa using h0)) (hball (q : ℂ) 0 _ (by simpa using h2)) ht
    simpa [Metric.mem_closedBall] using h
  · have h := (convex_closedBall (1 : ℂ) ((1-q)*M)).segment_subset
      (hball z 1 _ h1) (hball (q : ℂ) 1 _ h3) ht
    rwa [Metric.mem_closedBall, dist_eq_norm, norm_sub_rev] at h

/-- Cancel the diagonal sum at the tilted argument before taking norms.
The weights are the complex graph weights, with the phase included. -/
theorem diagonal {ι : Type*} (S : Finset ι) (w : ι → ℂ) (E : ι → ℂ → ℂ)
    (q z : ℂ) (g : ι → ℝ) (R : ℝ)
    (cancel : ∑ i ∈ S, w i * E i z = 0)
    (step : ∀ i ∈ S, ‖E i q - E i z‖ ≤ g i * R) :
    ‖∑ i ∈ S, w i * E i q‖ ≤ (∑ i ∈ S, ‖w i‖ * g i) * R := by
  conv_lhs => rw [← sub_zero (∑ i ∈ S, w i * E i q), ← cancel, ← sum_sub_distrib]
  apply le_trans (norm_sum_le _ _)
  rw [sum_mul]
  refine sum_le_sum fun i hi => ?_
  rw [← mul_sub, norm_mul, mul_assoc]
  exact mul_le_mul_of_nonneg_left (step i hi) (norm_nonneg _)

/-- Clipping and smoothing can be followed by a pointwise bound on the
variation in the central interval. The weights can be unnormalized. -/
theorem unsmooth (S I : Finset ℤ) (hI : I ⊆ S) (K U : ℤ → ℝ)
    (u h : ℤ) (hh : 0 ≤ h) (mono : Monotone U)
    (support : ∀ i ∈ I, -h ≤ i ∧ i ≤ h) (pos : ∀ i ∈ S, 0 ≤ K i) :
    (∑ i ∈ I, K i) * (U (u+h) - U (u-h)) ≤
      (∑ i ∈ S, K i * U (u+2*h+i)) - (∑ i ∈ S, K i * U (u-2*h+i)) := by
  rw [sum_mul, ← sum_sub_distrib]
  calc
    _ ≤ ∑ i ∈ I, (K i * U (u+2*h+i) - K i * U (u-2*h+i)) := by
      refine sum_le_sum fun i hi => ?_
      obtain ⟨lo, up⟩ := support i hi
      rw [← mul_sub]
      exact mul_le_mul_of_nonneg_left (sub_le_sub (mono (by omega)) (mono (by omega)))
        (pos i (hI hi))
    _ ≤ _ := by
      refine sum_le_sum_of_subset_of_nonneg hI fun i hi _ => ?_
      rw [← mul_sub]
      exact mul_nonneg (pos i hi) (sub_nonneg.mpr (mono (by omega)))

#print axioms bernstein
#print axioms movement
#print axioms diagonal
#print axioms unsmooth
end OrderedPins
