import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PairedReadings

/-- The single price on the target. Its error is measured on both
    single and product readings. -/
theorem trueBound (t p e δ : ℝ) (hh : t - p ≤ 1) (hp : 0 ≤ p)
    (hd : 0 ≤ δ) (hcap : 2*δ ≤ 1) (he : e ≤ δ*(1+t+p)) :
    t-2*p+e ≤ 1+2*δ := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hcap) hp,
    mul_nonneg hd (sub_nonneg.mpr hh)]

/-- Partial inequalities combine on one point of the tightened body. -/
theorem pieces {I : Type} [Fintype I] (loss hits : I → ℝ) (δ : ℝ)
    (h : ∀ i, -loss i ≤ δ*(1 + hits i)) :
    -(∑ i, loss i) ≤ δ*((Fintype.card I : ℝ) + ∑ i, hits i) := by
  have hx := Finset.sum_le_sum (s := Finset.univ) fun i _ => h i
  rw [Finset.sum_neg_distrib, ← Finset.mul_sum, Finset.sum_add_distrib,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at hx
  exact hx

/-- The hit expression on the tightened point need not itself
    be a genuine word count. -/
theorem transferred (t p e δ blocks pieces : ℝ)
    (hd : 0 ≤ δ) (hbig : t-p ≤ blocks)
    (htrue : t-2*p+e ≤ 1+2*δ) (hcover : -e ≤ δ*(pieces+t+p)) :
    (1+2*δ)*(t-2*p-1) ≤ δ*(pieces+3*blocks) := by
  nlinarith [mul_nonneg hd (sub_nonneg.mpr hbig)]

/-- Only one small net of block subsets is purchased per pair of blocks. -/
theorem price (δ s b : ℝ) (hd : 0 ≤ δ)
    (h : (1+2*δ)*(s-1) ≤ δ*b) (budget : δ*b ≤ 1) :
    s ≤ 2 := by
  by_contra hbad
  have hs : 2 < s := lt_of_not_ge hbad
  nlinarith [mul_nonneg hd (show 0 ≤ s-1 by linarith)]

#print axioms trueBound
#print axioms pieces
#print axioms transferred
#print axioms price
end PairedReadings
