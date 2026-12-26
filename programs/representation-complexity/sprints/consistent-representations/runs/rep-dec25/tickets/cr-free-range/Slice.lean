import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Comparing the largest feasible marked product to the total mass.
The bounds include the case where no path survives. -/
namespace Exceptional
open Finset
variable {I : Type} [Fintype I]

theorem estimate (mark reg : I → ℝ) (a q : ℝ)
    (hm : ∀ i, 0 ≤ mark i) (ha : 0 ≤ a)
    (hq : 0 ≤ q) (h : ∀ i, reg i = 0 ∨ (a ≤ reg i ∧ reg i ≤ 1 ∧ mark i ≤ q))
    (attain : q = 0 ∨ ∃ i, mark i = q ∧ a ≤ reg i) :
    a*q ≤ (∑ i, mark i * reg i) ∧ (∑ i, mark i * reg i) ≤ Fintype.card I * q := by
  have nonneg (i : I) : 0 ≤ mark i * reg i := by
    apply mul_nonneg (hm i)
    rcases h i with hz|hp
    · exact le_of_eq hz.symm
    · exact ha.trans hp.1
  constructor
  · rcases attain with hz|⟨i, hi, hri⟩
    · rw [hz, mul_zero]
      exact sum_nonneg (fun j _ => nonneg j)
    · calc
        a*q = mark i*a := by rw [hi, mul_comm]
        _ ≤ mark i*reg i := mul_le_mul_of_nonneg_left hri (hm i)
        _ ≤ _ := single_le_sum (fun j _ => nonneg j) (mem_univ i)
  · calc
      _ ≤ ∑ _i : I, q := by
        apply sum_le_sum
        intro i _
        rcases h i with hz|hp
        · rw [hz, mul_zero]; exact hq
        · exact (mul_le_of_le_one_right (hm i) hp.2.1).trans hp.2.2
      _ = _ := by simp

/-- A binary contraction uses at most b-1 two-marked-child joins
when there are b positive marks below it. -/
theorem merge {u v i j : ℕ} (hu : i+1 ≤ u) (hv : j+1 ≤ v) :
    (i+j+1)+1 ≤ u+v := by omega

theorem secondCut {cost b L c : ℕ} (hb : 0 < b)
    (hm : cost ≤ 2*(b*L)) (hc : c*(2*b) ≤ cost) : c ≤ L := by
  have h : (2*b)*c ≤ (2*b)*L := by
    rw [mul_comm _ c, mul_assoc]
    exact hc.trans hm
  exact le_of_mul_le_mul_left h (by omega)

#print axioms estimate
#print axioms merge
#print axioms secondCut
end Exceptional
