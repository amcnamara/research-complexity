import Tail

namespace OrderingSupport

open Finset

/-- For each term, f is its conditional frequency of surviving with high cover,
averaged over tail orders after fixing B. The hypotheses depend on the
comparisons and the restricted proof, but never on coefficient magnitudes. -/
theorem count {V W : Type*} [DecidableEq V] (U : Finset V) (terms : Finset W)
    (P : W → Finset V) (q : W → ℕ) (f : W → Finset V → ℝ)
    {m r : ℕ} (hm : 0 < m) (large : 8*m ≤ U.card)
    (sets : ∀ j ∈ terms, P j ⊆ U) (pairs : ∀ j ∈ terms, (P j).card = 2*q j)
    (small : ∀ j ∈ terms, ∀ B ∈ U.powersetCard m, (P j ∩ B).card < r → f j B = 0)
    (tail : ∀ j ∈ terms, ∀ B ∈ U.powersetCard m,
       2^(q j) * |f j B| ≤ 2^(P j ∩ B).card)
    (cover : ∀ B ∈ U.powersetCard m, 1 ≤ ∑ j ∈ terms, f j B) :
    1 ≤ (terms.card : ℝ) * (8 * ((m : ℝ)/U.card))^r := by
  let w := (U.card.choose m : ℝ)⁻¹
  have pos : (U.card.choose m : ℝ) ≠ 0 := by
    exact_mod_cast (Nat.choose_pos (show m ≤ U.card by omega)).ne'
  have wt : 0 ≤ w := by unfold w; positivity
  calc
    (1:ℝ) = ∑ _ ∈ U.powersetCard m, w := by
      rw [sum_const, card_powersetCard, nsmul_eq_mul]
      exact (mul_inv_cancel₀ pos).symm
    _ ≤ ∑ B ∈ U.powersetCard m, w * ∑ j ∈ terms, f j B := by
      exact sum_le_sum fun B hB => le_mul_of_one_le_right wt (cover B hB)
    _ = ∑ j ∈ terms, ∑ B ∈ U.powersetCard m, w * f j B := by
      simp_rw [mul_sum]
      rw [sum_comm]
    _ ≤ ∑ _ ∈ terms, (8 * ((m : ℝ)/U.card))^r := by
      refine sum_le_sum ?_
      intro j hj
      have est := FixedComparisons.uniform U (P j) (f j)
        (sets j hj) (pairs j hj) hm large (show (0:ℝ) ≤ 1 by norm_num)
        (small j hj) (by simpa only [one_mul] using tail j hj)
      rw [one_mul] at est
      apply (le_abs_self _).trans (est.trans _)
      exact mul_le_of_le_one_right (by positivity)
        (pow_le_one₀ (by norm_num) (by norm_num))
    _ = _ := by rw [sum_const, nsmul_eq_mul]

/-- Identity for two independently named literals per comparison. This is the
local calculation for one crossing pair in the balanced recursive expansion. -/
theorem complementary_pair (a b x y : ℤ) :
    a * (b * (1 - y)) - b * (a * x) + a * b * (x + y - 1) = 0 := by
  ring

theorem triple (a b c A B C : ℤ) :
    1 - (a*C + A*b + c*B) =
      a*b*c + A*B*C - (a+A-1)*(b+B*C) - (b+B-1)*(c+(1-a)*C)
        - (c+C-1)*(a+(1-a)*(1-b)) := by
  ring

#print axioms count
#print axioms complementary_pair
#print axioms triple

end OrderingSupport
