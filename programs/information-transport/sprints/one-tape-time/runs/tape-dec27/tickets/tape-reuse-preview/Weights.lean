import Sign

namespace Preview
open Finset

/-- For each fixing of all other bits, the directed cut leaves
    one source density times a local sign on the left and one
    target density times a local sign on the right. -/
theorem clipped {X Y : Type} [DecidableEq Y]
    (R : Finset X) (S : Finset Y) (H : X → Y → ℝ)
    (a : X → ℝ) (b : Y → ℝ) (N U : ℝ)
    (n0 : 0 ≤ N) (u0 : 0 < U)
    (sizeR : (R.card : ℝ) = N) (sizeS : (S.card : ℝ) = N)
    (ortho : ∀ y ∈ S, ∀ z ∈ S, (∑ x ∈ R, H x y * H x z) = if y = z then N else 0)
    (ha : ∀ x ∈ R, |a x| ≤ U) (hb : ∀ y ∈ S, |b y| ≤ U) :
    (∑ x ∈ R, a x * ∑ y ∈ S, H x y * b y)^2 ≤ N^3 * U^4 := by
  have bounded {ι : Type} (s : Finset ι) (f : ι → ℝ)
      (size : (s.card : ℝ) = N) (h : ∀ i ∈ s, |f i| ≤ U) :
      (∑ i ∈ s, (f i / U)^2) ≤ N := by
    have each (i : ι) (hi : i ∈ s) : (f i / U)^2 ≤ 1 := by
      have t := (div_le_one u0).mpr (h i hi)
      have q : |f i / U| ≤ 1 := by rwa [abs_div, abs_of_pos u0]
      simpa using (sq_le_sq.mpr (show |f i / U| ≤ |(1:ℝ)| by simpa using q))
    simpa [size] using sum_le_sum (s := s) (fun i hi => each i hi)
  have rect := GridForecast.rectangle R S H (fun x => a x/U) (fun y => b y/U)
    N n0 ortho (bounded R a sizeR ha) (bounded S b sizeS hb)
  have eq : (∑ x ∈ R, a x * ∑ y ∈ S, H x y * b y) =
      (∑ x ∈ R, a x/U * ∑ y ∈ S, H x y * (b y/U)) * U^2 := by
    rw [sum_mul]
    apply sum_congr rfl
    intro x _
    rw [mul_sum, mul_sum, sum_mul]
    apply sum_congr rfl
    intro y _
    rw [← mul_div_assoc, div_mul_div_comm, sq, div_mul_cancel₀ _ (mul_ne_zero u0.ne' u0.ne')]
  rw [eq, mul_pow]
  have h := mul_le_mul_of_nonneg_right rect (sq_nonneg (U^2))
  rw [← pow_mul] at h ⊢
  exact h

#print axioms clipped
end Preview
