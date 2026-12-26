import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/- Deterministic steps from least-squares.md. Probability bounds are separate. -/
namespace ChannelEnergy
open Finset

/-- An energy bound on the true residual controls all winning competitors.
No assumption on how the list of competitors was generated is needed. -/
theorem simultaneous {I J : Type*} [Fintype I] (z : I → ℝ) (D : J → I → ℝ)
    (M : ℝ) (energy : ∑ i, (z i) ^ 2 ≤ M) :
    ∀ j, (∑ i, (z i - D j i) ^ 2 ≤ ∑ i, (z i) ^ 2) →
    ∑ i, (D j i) ^ 2 ≤ 4 * M := by
  intro j wins
  calc
    _ ≤ ∑ i, (2 * (z i - D j i) ^ 2 + 2 * (z i) ^ 2) := by
      refine sum_le_sum ?_
      intro i _
      nlinarith [sq_nonneg (2 * z i - D j i)]
    _ ≤ 4 * M := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum]
      linarith

/-- Uniform near-comparison denominator. The same estimate applies to
a single exchange, concentrated differences, and arbitrarily small detection. -/
theorem denominator (k t p θ v : ℝ) (hk : 0 < k) (ht : 0 < t)
    (hc : t ≤ k) (hp : 0 < p) (hd : 0 < θ) (hn : θ + p = 1)
    (hv : θ * v = θ + k * p) :
    1 / (11 * max v t) ≤ θ / (8 * k * p + (4/3) * t) := by
  have mv := le_max_left v t
  have mt := le_max_right v t
  have pos : 0 < max v t := lt_of_lt_of_le ht mt
  have hm := mul_le_mul_of_nonneg_left mv hd.le
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  rcases le_total (1/2 : ℝ) θ with h|h
  · have ht' := mul_le_mul_of_nonneg_right h (le_of_lt pos)
    nlinarith [mul_pos hk hp]
  · have hp' : (1/2 : ℝ) ≤ p := by linarith
    nlinarith [mul_le_mul_of_nonneg_left hp' hk.le, mul_pos hk hp]

#print axioms simultaneous
#print axioms denominator
end ChannelEnergy
