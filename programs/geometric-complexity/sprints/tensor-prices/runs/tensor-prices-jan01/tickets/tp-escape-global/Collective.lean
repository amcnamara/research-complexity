import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! How simultaneous scalar and square tests constrain one admitted input. -/
namespace Collective
open Finset

/-- The mass, singleton and pair budgets give a lower bound on the
actual loss. Test the high end of the only possible negative interval. -/
theorem high (m x sq p F : ℝ) (hm : 0 ≤ m) (top : m ≤ 1)
    (hp : 2 ≤ p) (dom : p ≤ x)
    (psd : x^2 ≤ m*sq) (realization : sq - 3*x + 2*m ≤ 2*F) :
    0 ≤ F := by
  have hpos : 0 < m := by
    rcases hm.eq_or_lt with e | pos
    · rw [← e, zero_mul] at psd
      nlinarith
    exact pos
  have root : 0 ≤ (x-m)*(x-2*m) := mul_nonneg (by linarith) (by linarith)
  apply nonneg_of_mul_nonneg_left _ hpos
  nlinarith [mul_le_mul_of_nonneg_left realization hm]

/-- Average the scalar tests on a tuple together with each window. -/
theorem windows {I : Type*} (S : Finset I) (w : I → ℝ)
    (u p t d n : ℝ) (hn : 0 < n) (card : (S.card : ℝ) = n)
    (each : ∀ i ∈ S, 1 ≤ u + w i)
    (total : ∑ i ∈ S, w i ≤ d*(n*p + 3))
    (rounding : d*p ≤ 1-12*t) (cost : 3*d ≤ n*t) :
    11*t ≤ u := by
  have sumLE : ∑ _i ∈ S, (1 : ℝ) ≤ ∑ i ∈ S, (u + w i) :=
    sum_le_sum each
  simp only [sum_const, nsmul_eq_mul, mul_one, card, sum_add_distrib] at sumLE
  apply le_of_mul_le_mul_left _ hn
  nlinarith [mul_le_mul_of_nonneg_left rounding hn.le]

/-- One step of arranging a cyclic group with bounded discrepancy. -/
theorem balance (x y t : ℝ) (hx : -t ≤ x ∧ x ≤ t) (hy : -t ≤ y ∧ y ≤ t)
    (side : (x ≤ 0 ∧ 0 ≤ y) ∨ (0 ≤ x ∧ y ≤ 0)) :
    -t ≤ x+y ∧ x+y ≤ t := by
  rcases side with h|h <;> constructor <;> linarith [hx.1, hx.2, hy.1, hy.2, h.1, h.2]

/-- Exact aggregate demand on both sides forces equality, even at a
vanishing residual mass. z is the row sum on the first side. -/
theorem transfer (r m u p z a b : ℝ) (hits : p = m)
    (read : a = p-z) (total : a+b = r*(1-u))
    (left : a ≤ m*(1-u)) (right : b ≤ (r-m)*(1-u)) :
    z = m*u ∧ a = m*(1-u) ∧ b = (r-m)*(1-u) := by
  refine ⟨?_, ?_, ?_⟩ <;> nlinarith

/-- On a transversal one representative pays the whole row. -/
theorem transversal {I : Type*} (S : Finset I) (y : I → ℝ)
    (i j : I) (hi : i ∈ S) (hj : j ∈ S) (ne : j ≠ i)
    (pos : ∀ a, 0 ≤ y a) (row : ∑ a ∈ S, y a = y i) :
    y j = 0 := by
  classical
  have rem : ∑ a ∈ S.erase i, y a = 0 := by
    rw [sum_erase_eq_sub hi, row, sub_self]
  have incl : j ∈ S.erase i := mem_erase.mpr ⟨ne, hj⟩
  have le : y j ≤ ∑ a ∈ S.erase i, y a :=
    single_le_sum (f := y) (fun a _ => pos a) incl
  rw [rem] at le
  exact le_antisymm le (pos j)

/-- Removing a duplicate can only lower the loss. -/
theorem remove (base p link rest : ℝ) (same : link = p) (positive : 0 ≤ rest) :
    base ≤ base - p + link + rest := by linarith

#print axioms high
#print axioms windows
#print axioms balance
#print axioms transfer
#print axioms transversal
#print axioms remove
end Collective
