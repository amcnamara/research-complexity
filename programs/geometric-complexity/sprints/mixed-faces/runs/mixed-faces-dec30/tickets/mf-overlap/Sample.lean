import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Overlap

/-- No independence between rows. The cost moment on each row's survival
    event can be summed before choosing the common sample. -/
theorem sample {Ω I : Type*} [Fintype Ω] [Fintype I] [Nonempty Ω]
    (p w : Ω → ℝ) (alive : I → Ω → ℝ)
    (hp : ∀ o, 0 < p o) (mass : ∑ o, p o = 1)
    (hw : ∀ o, 0 ≤ w o) (ha : ∀ i o, 0 ≤ alive i o)
    {q k : ℝ} (hq : 0 < q) (hk : 0 < k)
    (moment : ∀ i, ∑ o, w o * (p o * alive i o) ≤ 3*q * ∑ o, p o * alive i o)
    (expected : 2*k ≤ ∑ i, ∑ o, p o * alive i o) :
    ∃ o, w o ≤ 6*q ∧ k ≤ ∑ i, alive i o := by
  let m (o : Ω) := ∑ i, p o * alive i o
  have lower : 2*k ≤ ∑ o, m o := by
    unfold m
    rw [Finset.sum_comm]
    exact expected
  have upper : ∑ o, w o * m o ≤ 3*q * ∑ o, m o := by
    simp only [m, Finset.mul_sum]
    rw [Finset.sum_comm, Finset.sum_comm (f := fun o i => 3*q*(p o * alive i o))]
    apply Finset.sum_le_sum
    intro i _
    rw [← Finset.mul_sum]
    exact moment i
  by_contra! bad
  have strict : ∑ o, (6*q - w o) * m o < ∑ o, (6*q*k) * p o := by
    apply Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty
    intro o _
    have hm : 0 ≤ m o := Finset.sum_nonneg (fun i _ => mul_nonneg (hp o).le (ha i o))
    rcases le_or_gt (w o) (6*q) with h | h
    · have hmk : m o < p o * k := by
        unfold m
        rw [← Finset.mul_sum]
        exact mul_lt_mul_of_pos_left (bad o h) (hp o)
      have hlt := mul_lt_mul_of_pos_left hmk (by linarith : 0 < 6*q)
      linarith [mul_nonneg (hw o) hm]
    · exact lt_of_le_of_lt (mul_nonpos_of_nonpos_of_nonneg (by linarith) hm)
        (mul_pos (mul_pos (by linarith) hk) (hp o))
  simp only [sub_mul, Finset.sum_sub_distrib, ← Finset.mul_sum, mass] at strict
  linarith [mul_le_mul_of_nonneg_left lower hq.le]

#print axioms sample
end Overlap
