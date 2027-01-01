import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Expanding a basis about its mean, then subtracting a shared tail. -/
namespace LocalSimplex
open Finset

variable {I : Type*} [Fintype I]

theorem expanded (a z t : I → ℝ) (r M S mean L : ℝ)
    (hr : 0 < r) (hM : 0 < M)
    (card : (Fintype.card I : ℝ) = r)
    (ha : ∑ i, a i = S) (hz : ∑ i, z i = r*mean)
    (ht : ∀ i, t i = a i/M + ((M-1)*S/(M*r))) :
    ∑ i, t i = S ∧
    ∑ i, t i * (M*z i - (M-1)*mean - L) = (∑ i, a i*z i) - S*L := by
  have hsum : ∑ i, t i = S := by
    simp only [ht, div_eq_mul_inv, sum_add_distrib, ← sum_mul, ha, sum_const,
      nsmul_eq_mul, card_univ, card]
    field_simp
    ring
  refine ⟨hsum, ?_⟩
  have per (i : I) : t i*(M*z i) = a i*z i + (M-1)*S/r*z i := by
    rw [ht]
    field_simp
    ring
  simp only [mul_sub, sum_sub_distrib, per, sum_add_distrib, ← sum_mul, hsum, ← mul_sum, hz]
  field_simp
  ring

theorem positiveWeight (a r S : ℝ) (ha : -1 ≤ a) (hr : 1 ≤ r) (hs : 1/2 ≤ S) :
    0 ≤ a/(4*r) + (4*r-1)*S/(4*r*r) := by
  have h : 0 < r := by linarith
  have eq : a/(4*r) + (4*r-1)*S/(4*r*r) = (a*r+(4*r-1)*S)/(4*r*r) := by
    field_simp
    ring
  rw [eq]
  apply div_nonneg _ (mul_nonneg (mul_nonneg (by norm_num) h.le) h.le)
  nlinarith [mul_le_mul_of_nonneg_right ha h.le,
    mul_le_mul_of_nonneg_left hs (show 0 ≤ 4*r-1 by linarith)]

theorem positiveColumn (M s z mean L δ : ℝ)
    (hm : 1 ≤ M) (hs : 0 ≤ s) (hd : 0 ≤ δ)
    (small : M*δ ≤ 1/25)
    (lo : (1-δ)*s ≤ z) (hi : mean ≤ (1+3*δ)*s) (tail : L ≤ s/25) :
    0 ≤ M*z - (M-1)*mean - L := by
  have h := mul_le_mul_of_nonneg_right small hs
  have h1 := mul_le_mul_of_nonneg_left lo (show 0 ≤ M by linarith)
  have h2 := mul_le_mul_of_nonneg_left hi (sub_nonneg.mpr hm)
  linarith [mul_nonneg hd hs]

theorem positiveTail (b K S x : ℝ) (hb : -K ≤ b) (hk : 0 ≤ K)
    (hs : 1/2 ≤ S) (hx : 1 ≤ x) :
    0 ≤ b + 2*K*x*S := by
  have sum : 1/2 ≤ x*S := hs.trans (by nlinarith)
  linarith [mul_le_mul_of_nonneg_left sum hk]

#print axioms expanded
#print axioms positiveWeight
#print axioms positiveColumn
#print axioms positiveTail
end LocalSimplex
