import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Realized with integer test counts g = 50 c - 33 T.
   The intersection audit for g' on the retained patterns is a hypothesis. -/
namespace TwoRows
open Finset
variable {α : Type*}

theorem strictTotal (s : Finset α) (f h : α → ℤ)
    (le : ∀ i ∈ s, f i ≤ h i)
    (total : ∑ i ∈ s, h i ≤ ∑ i ∈ s, f i) :
    ∀ i ∈ s, f i = h i := by
  intro i hi
  by_contra bad
  exact (not_lt_of_ge total) (sum_lt_sum le ⟨i, hi, lt_of_le_of_ne (le i hi) bad⟩)

theorem clipped (s : Finset α) (w g g' : α → ℤ) (L budget : ℤ)
    (nonneg : 0 ≤ L) (bound : ∀ i ∈ s, 0 ≤ w i ∧ w i ≤ L)
    (gain : ∀ i ∈ s, 0 < g i → g i ≤ g' i)
    (audit : ∑ i ∈ s.filter (fun i => 0 < g i), g' i ≤ budget) :
    ∑ i ∈ s, w i * g i ≤ L * budget ∧
      ((∑ i ∈ s, w i * g i) = L * budget → 0 < L →
        ∑ i ∈ s.filter (fun i => 0 < g i), g' i = budget ∧
        ∀ i ∈ s, 0 < g i → w i = L ∧ g i = g' i) := by
  let h (i : α) := if 0 < g i then L * g' i else 0
  have le : ∀ i ∈ s, w i * g i ≤ h i := by
    intro i hi
    dsimp [h]
    split
    · rename_i pos
      exact (mul_le_mul_of_nonneg_right (bound i hi).2 pos.le).trans
        (mul_le_mul_of_nonneg_left (gain i hi pos) nonneg)
    · rename_i neg
      exact mul_nonpos_of_nonneg_of_nonpos (bound i hi).1 (le_of_not_gt neg)
  have hh : ∑ i ∈ s, h i = L * ∑ i ∈ s.filter (fun i => 0 < g i), g' i := by
    rw [Finset.mul_sum, Finset.sum_filter]
  have chain := sum_le_sum le
  rw [hh] at chain
  have cap := mul_le_mul_of_nonneg_left audit nonneg
  refine ⟨chain.trans cap, ?_⟩
  intro full posL
  have eq := le_antisymm cap (full ▸ chain)
  refine ⟨mul_left_cancel₀ posL.ne' eq, ?_⟩
  intro i hi pos
  have hi' := strictTotal s _ _ le (by rw [hh, eq, full]) i hi
  simp only [h, if_pos pos] at hi'
  have step := mul_le_mul_of_nonneg_right (bound i hi).2 pos.le
  have back := mul_le_mul_of_nonneg_left (gain i hi pos) posL.le
  have same := le_antisymm step (hi'.symm ▸ back)
  exact ⟨mul_right_cancel₀ pos.ne' same, mul_left_cancel₀ posL.ne' (same.symm.trans hi')⟩

/-- The sum of the per-port upper bounds is T times the volume of the target. -/
theorem aggregate (s : Finset α) (mass credit : α → ℤ) (T M v V : ℤ)
    (ports : (s.card : ℤ) = 16*V)
    (one : ∑ i ∈ s, mass i = 16*M*V)
    (cap : ∀ i ∈ s, 50*credit i ≤ 33*T*mass i + 17*T*M)
    (coverage : T*(16*M)*v ≤ ∑ i ∈ s, credit i)
    (scale : 0 < T*M) :
    v ≤ V ∧ (V = v → ∀ i ∈ s, 50*credit i = 33*T*mass i + 17*T*M) := by
  have hs : (∑ i ∈ s, 50*credit i) ≤ ∑ i ∈ s, (33*T*mass i + 17*T*M) := sum_le_sum cap
  rw [← mul_sum, sum_add_distrib, ← mul_sum, one, sum_const, nsmul_eq_mul, ports] at hs
  constructor
  · apply le_of_mul_le_mul_left _ scale
    linarith
  intro heq
  subst V
  apply strictTotal _ _ _ cap
  rw [sum_add_distrib, ← mul_sum, one, sum_const, nsmul_eq_mul, ports, ← mul_sum]
  linarith

#print axioms strictTotal
#print axioms clipped
#print axioms aggregate
end TwoRows
