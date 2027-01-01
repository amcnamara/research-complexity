import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace MixtureParity

open Finset

/-- The four-term trade forces every one of the four other
    readings to be optimal, including in the equality case. -/
theorem parity (s t x y z a b c d : ℝ)
    (atPoint : s = x + y + z + t)
    (favorable : a + b + c + d ≤ s)
    (hx : x ≤ a) (hy : y ≤ b) (hz : z ≤ c) (ht : t ≤ d) :
    x = a ∧ y = b ∧ z = c ∧ t = d := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- Use scores multiplied by three. Each single replacement scores
    at most one. Zero on a far row determines all six neighbor scores. -/
theorem far_zero (a b c x y z : ℝ)
    (ha : a ≤ 1) (hb : b ≤ 1) (hc : c ≤ 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    0 ≤ 3 + x + y + z - a - b - c ∧
    (3 + x + y + z - a - b - c = 0 ↔
      a = 1 ∧ b = 1 ∧ c = 1 ∧ x = 0 ∧ y = 0 ∧ z = 0) := by
  refine ⟨by linarith, ?_⟩
  constructor
  · intro h
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩
    norm_num

/-- A hitting set of pure winners kills the entire negative deficit
    of the center at the same preimage. -/
theorem hit {I R : Type*} [Fintype I]
    (u : R → I → ℝ) (v : I → ℝ)
    (hu : ∀ r i, 0 ≤ u r i) (hv : ∀ i, 0 ≤ v i) (e : R)
    (cover : ∀ i, 0 < u e i → ∃ r, 0 < u r i ∧ ∑ j, u r j * v j = 0) :
    ∑ i, u e i * v i = 0 := by
  apply sum_eq_zero
  intro i _
  by_cases h : 0 < u e i
  · obtain ⟨r, hr, hz⟩ := cover i h
    have h₁ := single_le_sum (f := fun j => u r j * v j)
      (fun j _ => mul_nonneg (hu r j) (hv j)) (mem_univ i)
    rw [hz] at h₁
    have h₂ : v i = 0 := le_antisymm
      (le_of_not_gt fun hpos => not_lt_of_ge h₁ (mul_pos hr hpos)) (hv i)
    rw [h₂, mul_zero]
  · rw [le_antisymm (not_lt.mp h) (hu e i), zero_mul]

/-- The prefix of supports through the current one has size at most
    its reciprocal sum times the current size. -/
theorem support_order {I : Type*} (s : Finset I) (sizes : I → ℝ)
    (u L : ℝ) (hL : 0 < L) (hp : ∀ j ∈ s, 0 < sizes j)
    (hl : ∀ j ∈ s, sizes j ≤ u) (hu : 0 ≤ u)
    (small : ∑ j ∈ s, 1 / sizes j ≤ 1 / L) :
    (s.card : ℝ) * L ≤ u := by
  have h₁ : (s.card : ℝ) ≤ u * ∑ j ∈ s, 1 / sizes j := by
    rw [mul_sum]
    calc
      _ = ∑ _j ∈ s, (1:ℝ) := by simp
      _ ≤ _ := by
        apply sum_le_sum
        intro j hj
        rw [← mul_div_assoc, mul_one]
        exact (one_le_div (hp j hj)).mpr (hl j hj)
  have h₂ := h₁.trans (mul_le_mul_of_nonneg_left small hu)
  rw [← mul_div_assoc, mul_one] at h₂
  exact (le_div_iff₀ hL).mp h₂

#print axioms parity
#print axioms far_zero
#print axioms hit
#print axioms support_order

end MixtureParity
