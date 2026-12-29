import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Cost conversion for passing leaves and the oracle truncation.
Mass and error here are exact rational finite averages. -/
namespace ThreeCost

-- c bounds the number of pairs charged to a leaf, m is its slice mass.
theorem pay (q m c : ℚ) (hq : 1 ≤ q) (hm : 0 ≤ m)
    (cases : (c ≤ q^2 ∧ 1 ≤ 2*m) ∨ (c ≤ q ∧ 1 ≤ 8*q*m) ∨
      (c ≤ 1 ∧ 1 ≤ 32*q^2*m)) : c ≤ 32*q^2*m := by
  have hq' : 0 ≤ q := by linarith
  rcases cases with ⟨hc, h⟩ | ⟨hc, h⟩ | ⟨hc, h⟩
  · calc
      c ≤ q^2 := hc
      _ ≤ q^2 * (32*m) := le_mul_of_one_le_right (sq_nonneg _) (by linarith)
      _ = _ := by ring
  · have hqm := mul_nonneg hq' hm
    calc
      c ≤ q := hc
      _ ≤ q * (32*q*m) := le_mul_of_one_le_right hq' (by linarith)
      _ = _ := by ring
  · exact hc.trans h

theorem budget {L : Type} (s : Finset L) (q : ℚ) (m c : L → ℚ)
    (h : ∀ l ∈ s, c l ≤ 32*q^2*m l) :
    ∑ l ∈ s, c l ≤ 32*q^2 * ∑ l ∈ s, m l := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum h

-- A is the mean accepted count across the three anchors in total,
-- H the part that reads a pivot, and delta the probability of any such read.
theorem lost (M q A H delta p : ℚ) (hm : q ≤ M) (hq : 0 ≤ q)
    (hit : M * H ≤ q * A) (survive : A - H ≤ 96*q^2*p) (any : delta ≤ H) :
    (M - q) * delta ≤ 96*q^3*p := by
  have h₁ := mul_le_mul_of_nonneg_left any (sub_nonneg.mpr hm)
  have h₂ := mul_le_mul_of_nonneg_left survive hq
  linarith only [h₁, h₂, hit]

-- d = (N-1)(N-2). The first inequality is the averaged five-point bound.
theorem combined (M q p delta d : ℚ) (hq : 0 < q) (hd : 0 ≤ delta)
    (five : d ≤ 10 * delta * d + 1920*q^2*p)
    (loss : (M-q)*delta ≤ 96*q^3*p) (wide : 24*q*d ≤ M-q) :
    d ≤ 1960*q^2*p := by
  have small := (mul_le_mul_of_nonneg_right wide hd).trans loss
  have aux : delta * d ≤ 4*q^2*p := by
    apply le_of_mul_le_mul_left _ (show 0 < 24*q by linarith)
    linarith only [small]
  linarith only [five, aux]

#print axioms pay
#print axioms budget
#print axioms lost
#print axioms combined
end ThreeCost
