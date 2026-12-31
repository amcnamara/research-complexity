import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Load certificates for the law of one term in a fixed exact list. -/
namespace TermLoad

variable {I E : Type} [Fintype I] [Fintype E]

/-- Every covered cell has a paying term of weight at least one. -/
theorem heavy (z c : I → ℝ)
    (hz : ∀ i, 0 ≤ z i) (unit : ∑ i, z i = 1)
    (test : 1 ≤ ∑ i, c i * z i) :
    ∃ i, 0 < z i ∧ 1 ≤ c i := by
  by_contra bad
  have term (i : I) : c i * z i ≤ z i := by
    rcases (hz i).eq_or_lt with h|h
    · simp [← h]
    · have hlt : c i < 1 := lt_of_not_ge fun hci => bad ⟨i, h, hci⟩
      exact (mul_lt_of_lt_one_left h hlt).le
  have pos : ∃ i, 0 < z i := by
    by_contra no
    have zero : ∀ i, z i = 0 :=
      fun i => le_antisymm (le_of_not_gt fun hi => no ⟨i, hi⟩) (hz i)
    simp [zero] at unit
  obtain ⟨j,hj⟩ := pos
  have hlt : c j < 1 := lt_of_not_ge fun hc => bad ⟨j,hj,hc⟩
  have h : ∑ i, c i * z i < ∑ i, z i :=
    Finset.sum_lt_sum (fun i _ => term i)
      ⟨j, Finset.mem_univ _, mul_lt_of_lt_one_left hj hlt⟩
  exact (not_lt.mpr test) (h.trans_eq unit)

/-- A bound on the largest load gives a lower bound on every dual cost. -/
theorem charge (z : E → I → ℝ) (p : E → ℝ) (c : I → ℝ) (m : ℝ)
    (hp : ∀ e, 0 ≤ p e) (prob : ∑ e, p e = 1)
    (hc : ∀ i, 0 ≤ c i) (test : ∀ e, 1 ≤ ∑ i, c i * z e i)
    (cap : ∀ i, ∑ e, p e * z e i ≤ m) :
    1 ≤ (∑ i, c i) * m := by
  calc
    1 = ∑ e, p e * 1 := by simp [prob]
    _ ≤ ∑ e, p e * ∑ i, c i * z e i := Finset.sum_le_sum fun e _ =>
      mul_le_mul_of_nonneg_left (test e) (hp e)
    _ = ∑ i, c i * ∑ e, p e * z e i := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun i _ =>
        Finset.sum_congr rfl fun e _ => mul_left_comm _ _ _
    _ ≤ (∑ i, c i) * m := by
      rw [Finset.sum_mul]
      exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cap i) (hc i)

/-- A common row and column expansion cannot increase the fraction coming
    only from the second list. The expansion weights need only be nonnegative. -/
theorem rare (a b w : E → ℝ) (s : ℝ) (lo : 0 ≤ s) (hi : s ≤ 1)
    (dom : ∀ e, b e ≤ a e) (hw : ∀ e, 0 ≤ w e) :
    (∑ e, w e * (s * b e)) ≤ s * ∑ e, w e * ((1-s) * a e + s * b e) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro e _
  rw [mul_left_comm s (w e)]
  apply mul_le_mul_of_nonneg_left _ (hw e)
  apply mul_le_mul_of_nonneg_left _ lo
  linarith only [mul_le_mul_of_nonneg_left (dom e) (sub_nonneg.mpr hi)]

/-- The old dual weights work on every mixture after a single rescaling.
    The new labels outside this mixture can all be assigned weight zero. -/
theorem transfer (z : E → I → ℝ) (q : E → ℝ) (c : I → ℝ)
    (s : ℝ) (hs : s < 1) (hq : ∀ e, 0 ≤ q e)
    (mass : 1-s ≤ ∑ e, q e)
    (test : ∀ e, 1 ≤ ∑ i, c i * z e i) :
    1 ≤ ∑ i, c i / (1-s) * ∑ e, q e * z e i := by
  have a : 1-s ≤ ∑ e, q e * ∑ i, c i * z e i := by
    apply mass.trans
    exact Finset.sum_le_sum fun e _ =>
      le_mul_of_one_le_right (hq e) (test e)
  have b : (∑ e, q e * ∑ i, c i * z e i) = ∑ i, c i * ∑ e, q e * z e i := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ =>
      Finset.sum_congr rfl fun e _ => mul_left_comm _ _ _
  simp only [div_mul_eq_mul_div]
  simp only [div_eq_mul_inv, ← Finset.sum_mul]
  rw [← div_eq_mul_inv, le_div_iff₀ (sub_pos.mpr hs), one_mul]
  exact a.trans_eq b

end TermLoad

#print axioms TermLoad.heavy
#print axioms TermLoad.charge
#print axioms TermLoad.rare
#print axioms TermLoad.transfer
