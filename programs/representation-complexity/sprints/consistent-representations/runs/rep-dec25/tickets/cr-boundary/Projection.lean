import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/- Finite extraction in projections.md. The random tensor calculation
supplies a mean total mass and an expected unnormalized second moment. -/
namespace BoundaryProjection
open Finset Real
variable {I Ω : Type*} [Fintype I] [Fintype Ω]

/-- Even if some draws vanish, the bound on the second moment passes to a
single globally normalized draw with no extra factor for normalization. -/
theorem select (w z score : Ω → ℝ) (a : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 ≤ z i)
    (hs : ∀ i, 0 ≤ score i) (ha : 0 ≤ a)
    (prob : ∑ i, w i = 1) (mean : ∑ i, w i * z i = 1)
    (moment : ∑ i, w i * score i ≤ 1 + a) :
    ∃ i, 0 < z i ∧ score i ≤ (1 + a) * z i ^ 2 := by
  have lower : 1 ≤ ∑ i, w i * z i ^ 2 := by
    calc
      1 = 2 * (∑ i, w i * z i) - ∑ i, w i := by rw [mean, prob]; norm_num
      _ ≤ _ := by
        rw [mul_sum, ← sum_sub_distrib]
        apply sum_le_sum
        intro i _
        nlinarith only [mul_nonneg (hw i) (sq_nonneg (z i - 1))]
  obtain ⟨i, hi, hpos⟩ : ∃ i ∈ univ, 0 < w i * z i := by
    by_contra! h
    have := sum_nonpos h
    linarith
  have hwpos : 0 < w i := pos_of_mul_pos_left hpos (hz i)
  have hzpos : 0 < z i := pos_of_mul_pos_right hpos (hw i)
  by_contra! bad
  have strict : ∑ j, w j * ((1 + a) * z j ^ 2) < ∑ j, w j * score j := by
    apply sum_lt_sum
    · intro j _
      apply mul_le_mul_of_nonneg_left _ (hw j)
      rcases (hz j).eq_or_lt with h|h
      · simpa [← h] using hs j
      · exact (bad j h).le
    · exact ⟨i, hi, mul_lt_mul_of_pos_left (bad i hzpos) hwpos⟩
  have factor : (∑ j, w j * ((1 + a) * z j ^ 2)) =
      (1 + a) * ∑ j, w j * z j ^ 2 := by
    rw [mul_sum]
    exact sum_congr rfl (fun j _ => mul_left_comm _ _ _)
  rw [factor] at strict
  nlinarith

/-- Restrict the word set to the support of p. The raw weights q are zero
off it. The conclusion bounds four times squared TV. -/
theorem normalize (p q : I → ℝ) (z a : ℝ) (hp : ∀ x, 0 < p x)
    (hz : 0 < z) (p_sum : ∑ x, p x = 1) (q_sum : ∑ x, q x = z)
    (score : ∑ x, q x ^ 2 / p x ≤ (1 + a) * z ^ 2) :
    (∑ x, |q x / z - p x|)^2 ≤ a := by
  let v (x : I) := |q x / z - p x| / √(p x)
  have prod (x : I) : √(p x) * v x = |q x / z - p x| := by
    unfold v
    exact mul_div_cancel₀ _ (Real.sqrt_pos_of_pos (hp x)).ne'
  have var (x : I) : v x ^ 2 = q x ^ 2 / p x / z ^ 2 - 2 * q x / z + p x := by
    unfold v
    rw [div_pow, sq_abs, Real.sq_sqrt (hp x).le]
    have hx := hp x
    field_simp
    ring
  have c := sum_mul_sq_le_sq_mul_sq univ (fun x => √(p x)) v
  simp_rw [prod, fun x => Real.sq_sqrt (hp x).le, var] at c
  rw [p_sum, one_mul, sum_add_distrib, sum_sub_distrib, ← sum_div,
      ← sum_div, ← mul_sum, q_sum, p_sum] at c
  have h : (∑ x, q x ^ 2 / p x) / z ^ 2 ≤ 1 + a :=
    (div_le_iff₀ (by positivity : 0 < z ^ 2)).mpr score
  rw [mul_div_cancel_right₀ _ hz.ne'] at c
  linarith

#print axioms select
#print axioms normalize
end BoundaryProjection
