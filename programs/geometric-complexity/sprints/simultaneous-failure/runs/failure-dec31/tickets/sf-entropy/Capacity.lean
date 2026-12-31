import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Convert an information certificate (in natural units) to a signed
    linear functional on the ratios of dominated products to the table. -/
namespace TermCapacity

open Real
noncomputable section

variable {E K : Type} [Fintype E] [Fintype K]

def value (a : ℝ) (p w z : E → ℝ) : ℝ :=
  exp a * ((∑ i, w i * z i) + (1-a) * (∑ i, p i * z i))

/-- The affine correction is sharp at mean mass exp(-a). -/
lemma correction (a m : ℝ) (hm : 0 ≤ m) :
    exp a * (-m * log m + (1-a) * m) ≤ 1 := by
  rcases hm.eq_or_lt with h|h
  · simp [← h]
  have ht := add_one_le_exp (-(a + log m))
  have ha := mul_le_mul_of_nonneg_left ht (mul_pos (exp_pos a) h).le
  have eq : exp a * m * exp (-(a + log m)) = 1 := by
    conv => lhs; arg 1; arg 2; rw [← exp_log h]
    rw [← exp_add, ← exp_add, add_neg_cancel, exp_zero]
  rw [eq] at ha
  linarith only [ha]

/-- A single factor. Ratio zeros and a law with a smaller support are permitted. -/
theorem dominated (a : ℝ) (p w z : E → ℝ) (hp : ∀ i, 0 ≤ p i)
    (hz : ∀ i, 0 ≤ z i) (hu : ∀ i, z i ≤ 1)
    (dual : (∑ i, w i * z i) ≤ (∑ i, p i * z i * log (z i)) -
      (∑ i, p i * z i) * log (∑ i, p i * z i)) :
    value a p w z ≤ 1 := by
  have hmean : 0 ≤ ∑ i, p i * z i :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (hz i)
  have hs : ∑ i, p i * z i * log (z i) ≤ 0 :=
    Finset.sum_nonpos fun i _ =>
      mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (hp i) (hz i))
        (log_nonpos (hz i) (hu i))
  unfold value
  apply le_trans _ (correction a _ hmean)
  exact mul_le_mul_of_nonneg_left (by linarith only [dual, hs]) (exp_pos a).le

/-- Each physical factor is counted just once across all observations. -/
theorem count (a : ℝ) (p w : E → ℝ) (z : K → E → ℝ)
    (hp : ∑ i, p i = 1) (hw : ∑ i, w i = a) (part : ∀ i, ∑ k, z k i = 1)
    (test : ∀ k, value a p w (z k) ≤ 1) : exp a ≤ (Fintype.card K : ℝ) := by
  have aux (v : E → ℝ) : ∑ k, ∑ i, v i * z k i = ∑ i, v i := by
    rw [Finset.sum_comm]
    simp only [← Finset.mul_sum, part, mul_one]
  have h := Finset.sum_le_sum (s := Finset.univ) fun k _ => test k
  simp only [value, ← Finset.mul_sum, Finset.sum_add_distrib, aux, hp, hw,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at h
  linarith only [h]

end
end TermCapacity

#print axioms TermCapacity.correction
#print axioms TermCapacity.dominated
#print axioms TermCapacity.count
