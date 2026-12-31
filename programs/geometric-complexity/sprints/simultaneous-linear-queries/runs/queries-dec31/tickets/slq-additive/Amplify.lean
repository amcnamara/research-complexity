import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Rank-profile arithmetic for the additive amplification.
The marginal rank count, existence of a nonzero minor and the choice of a real
basis are separate. No independence among neighborhoods is required. -/

namespace AdditiveQueries

private theorem oneColumn (u r n h : ℝ) (hr : 0 ≤ r) (hn : 0 ≤ n)
    (hru : r ≤ u) (hnu : n ≤ u) (hh : 0 ≤ h) :
    3 * r * n ≤ 4 * (u * h + (r-h)*(n-h)) := by
  rcases le_total r n with hrn | hnr
  · nlinarith [sq_nonneg (r - 2*h), mul_nonneg hr (sub_nonneg.mpr hrn),
      mul_nonneg hh (sub_nonneg.mpr hnu)]
  · nlinarith [sq_nonneg (n - 2*h), mul_nonneg hn (sub_nonneg.mpr hnr),
      mul_nonneg hh (sub_nonneg.mpr hru)]

/-- With k d ≥ 3 u², the miss exponent beats the rank-r census 2 u r
by at least u r / 4, uniformly in the profile. -/
theorem missGap {u : ℕ} (hu : 0 < (u : ℝ)) (r k m : ℝ) (n h : Fin u → ℝ)
    (hr : 0 ≤ r) (hru : r ≤ u) (hk : 0 ≤ k) (hn : ∀ j, 0 ≤ n j)
    (hnu : ∀ j, n j ≤ u) (hh : ∀ j, 0 ≤ h j)
    (hm : ∀ j, (r - h j) * (n j - h j) ≤ m)
    (hd : 3 * (u : ℝ)^2 ≤ k * ∑ j, n j) :
    2 * u * r + u * r / 4 ≤ k * ((∑ j, h j) + m) := by
  have H : 3 * r * (∑ j, n j) ≤ 4 * (u * (∑ j, h j) + u * m) := by
    have hsum := Finset.sum_le_sum (s := Finset.univ) fun j _ =>
      show 3 * r * n j ≤ 4 * (u * h j + m) from
        (oneColumn u r (n j) (h j) hr (hn j) hru (hnu j) (hh j)).trans
          (mul_le_mul_of_nonneg_left (add_le_add (le_refl _) (hm j)) (by norm_num))
    simpa only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] using hsum
  apply le_of_mul_le_mul_left _ hu
  nlinarith only [mul_le_mul_of_nonneg_left hd hr, mul_le_mul_of_nonneg_left H hk]

/-- Number of old queries for one transformed query segment. -/
theorem sixDigits (u k : ℕ) (hu : 2 ≤ u) (hk : k ≤ u^4) :
    u^3 * (k*u)^4 ≤ (u^4)^6 := by
  calc
    _ ≤ u^3 * (u^4*u)^4 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.mul_le_mul_right _ hk) _)
    _ = u^23 := by ring
    _ ≤ u^24 := Nat.pow_le_pow_right (by omega) (by decide)
    _ = _ := by ring

#print axioms missGap
#print axioms sixDigits
end AdditiveQueries
