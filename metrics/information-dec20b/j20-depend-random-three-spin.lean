import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

open Finset
namespace ThreeSpin

theorem box {α γ : Type} [Fintype α] [Fintype γ]
    (M : α → γ → ℝ) (f : α → ℝ) (g : γ → ℝ) :
    (∑ a, f a * ∑ b, M a b * g b)^4 ≤
    (∑ a, f a ^ 2)^2 * (∑ b, g b ^ 2)^2 *
    ∑ p : γ × γ, (∑ a, M a p.1 * M a p.2)^2 := by
  have h1 := sum_mul_sq_le_sq_mul_sq univ f (fun a => ∑ b, M a b * g b)
  have h2 := sum_mul_sq_le_sq_mul_sq univ (fun p : γ × γ => g p.1 * g p.2)
    (fun p => ∑ a, M a p.1 * M a p.2)
  have he : (∑ p : γ × γ, g p.1 * g p.2 * ∑ a, M a p.1 * M a p.2) =
      ∑ a, (∑ b, M a b * g b)^2 := by
    simp only [Finset.mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro a _
    rw [Fintype.sum_prod_type, sq, sum_mul]
    simp only [mul_sum]
    apply sum_congr rfl
    intro b _
    apply sum_congr rfl
    intro c _
    ring
  have hg : (∑ p : γ × γ, (g p.1 * g p.2)^2) = (∑ b, g b ^ 2)^2 := by
    rw [Fintype.sum_prod_type, sq (∑ b, g b ^ 2), sum_mul]
    simp only [mul_pow, mul_sum]
  rw [he, hg] at h2
  rw [show (4:ℕ) = 2*2 by decide, pow_mul, mul_assoc]
  apply le_trans (pow_le_pow_left₀ (sq_nonneg _) h1 2)
  rw [mul_pow]
  exact mul_le_mul_of_nonneg_left h2 (sq_nonneg _)

theorem cost (u v n : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1/256)
    (hn : 0 ≤ n) (hv : u*n/12 ≤ v) :
    5*v/4 + 2*u^2*n ≤ 11*v/8 := by
  nlinarith [mul_nonneg (mul_nonneg hu hn) (sub_nonneg.mpr hu')]

theorem affinity (a z b v m : ℝ) (ha : 2*a + z ≤ b/4)
    (hz : 7*v/16 ≤ z) (hb : b ≤ 3*v/2) (hm : m ≤ v/32) :
    a + m/2 ≤ -v/64 := by linarith

#print axioms box
#print axioms cost
#print axioms affinity
end ThreeSpin
