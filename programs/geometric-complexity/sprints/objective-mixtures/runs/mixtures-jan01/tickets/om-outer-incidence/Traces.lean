import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Field

/-! Finite inequalities of traces.md. -/
namespace ContactTraces

/-- A chosen label has u potentially active neighbors in the selected word. -/
theorem rowCap {α : Type*} (s : Finset α) (p : ℝ) (e : α → ℝ)
    (hu : 0 < (s.card : ℝ))
    (he : ∀ j ∈ s, e j ≤ p / (10 * (s.card : ℝ))) :
    ∑ j ∈ s, e j ≤ p / 10 := by
  calc
    _ ≤ ∑ _j ∈ s, p / (10 * (s.card : ℝ)) := Finset.sum_le_sum he
    _ = p/10 := by
      rw [Finset.sum_const, nsmul_eq_mul, div_mul_eq_div_div, mul_div_cancel₀ _ hu.ne']

/-- The double count bounds the actual hit loss by a strictly negative number. -/
theorem word {α : Type*} (s : Finset α) (p d : α → ℝ) {m a j : ℝ}
    (ha : a ≤ m)
    (hS : 5 * (m-a) < 4 * ∑ i ∈ s, p i)
    (hd : ∀ i ∈ s, d i ≤ p i / 10) (hj : j ≤ ∑ i ∈ s, d i) :
    m-a-(∑ i ∈ s, p i)+j < 0 := by
  have h := Finset.sum_le_sum hd
  rw [← Finset.sum_div] at h
  linarith

/-- A fractional sign point on the tested face cannot pay the final threshold. -/
theorem forbidden {α : Type*} [DecidableEq α] (all low : Finset α)
    (hs : low ⊆ all) (D : α → ℝ)
    (hl : ∀ i ∈ low, D i = 0) (hu : ∀ i ∈ all, D i ≤ 1) :
    (∑ i ∈ all, D i) / ((↑(all \ low).card : ℝ)+1) < 1 := by
  have hp : 0 < (↑(all \ low).card : ℝ) + 1 :=
    add_pos_of_nonneg_of_pos (Nat.cast_nonneg _) zero_lt_one
  have h : ∑ i ∈ all \ low, D i ≤ ∑ _i ∈ all \ low, (1:ℝ) :=
    Finset.sum_le_sum (fun i hi => hu i (Finset.mem_sdiff.mp hi).1)
  rw [Finset.sum_const, nsmul_eq_mul, mul_one] at h
  have hz : ∑ i ∈ low, D i = 0 := Finset.sum_eq_zero hl
  rw [div_lt_iff₀ hp, ← Finset.sum_sdiff hs, hz, add_zero, one_mul]
  linarith

#print axioms rowCap
#print axioms word
#print axioms forbidden
end ContactTraces
