import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace DenseCover.Exceptions

/-- Paying for positive entries after a normalized pattern comparison. -/
theorem paid (x y z : ℝ) (h : 1/3 ≤ x+y+z) :
    1/9 ≤ x ∨ 1/9 ≤ y ∨ 1/9 ≤ z := by
  by_contra! ha
  linarith

theorem charge {I : Type} [Fintype I] (a : I → ℝ) (f : I → ℝ)
    (M B : ℝ) (h : ∀ i, 0 ≤ a i) (le : ∀ i, a i ≤ M)
    (cost : ∑ i, max (f i) 0 ≤ B) :
    ∑ i, a i * f i ≤ (max M 0)*B := by
  have hm : 0 ≤ max M 0 := le_max_right ..
  calc
    _ ≤ ∑ i, max M 0 * max (f i) 0 := by
      apply Finset.sum_le_sum
      intro i _
      exact (mul_le_mul_of_nonneg_left (le_max_left _ (0:ℝ)) (h i)).trans
        (mul_le_mul_of_nonneg_right ((le i).trans (le_max_left ..)) (le_max_right ..))
    _ ≤ _ := by rw [← Finset.mul_sum]; exact mul_le_mul_of_nonneg_left cost hm

/-- If the aggregate coefficient of the paired bit cancels, its individual
    occurrences are still controlled by the size of either unpaired bit. -/
theorem cancellation (h m H A M t : ℝ) (hh : 0 ≤ h) (hm : 0 ≤ m)
    (hH : h ≤ H) (hA : m ≤ A) (ht : H ≤ t*M) (ha : |H-A| ≤ M) :
    |h-m| ≤ (1+t)*M := by
  rw [abs_le] at ha ⊢
  constructor <;> linarith

theorem minority (w H A m M t : ℝ)
    (hw : w ≤ A+m) (ht : H ≤ t*M) (ha : |H-A| ≤ M) (hm : m ≤ M) :
    w ≤ (2+t)*M := by linarith [abs_le.mp ha]

theorem extras (q x y : ℝ) (hq : q ≤ 1)
    (hx : x ≤ 1/8) (hy : y ≤ 1/8) :
    q ≤ max (q+x+y) 0 - x-y ∧ max (q+x+y) 0 ≤ 5/4 := by
  exact ⟨by linarith [le_max_left (q+x+y) (0:ℝ)], max_le (by linarith) (by linarith)⟩

/-- A whole tight simplex with a common point already spends one pure
    contact per triple after relabeling. -/
theorem saturation {I J : Type} [Fintype I] [Fintype J] (a : I → J → ℝ) (n : ℝ)
    (hp : ∀ i, ∑ j, a i j = n-2) (ht : ∀ j, ∑ i, a i j ≤ 2) :
    (Fintype.card I : ℝ) * (n-2) ≤ 2 * Fintype.card J := by
  have h := Finset.sum_le_sum (s := Finset.univ) fun j _ => ht j
  rw [Finset.sum_comm] at h
  simp only [hp, Finset.sum_const, nsmul_eq_mul, Finset.card_univ] at h
  linarith

#print axioms paid
#print axioms charge
#print axioms cancellation
#print axioms minority
#print axioms extras
#print axioms saturation
end DenseCover.Exceptions
