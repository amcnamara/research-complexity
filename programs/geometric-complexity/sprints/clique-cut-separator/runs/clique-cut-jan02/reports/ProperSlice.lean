import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProperSlice
open Finset

/-- Each atom has active indicator b and unsigned number of data changes t.
    The total pair coefficient leaves no room for variance or inactive pairs. -/
theorem rigidity {I : Type*} [Fintype I] (w b t : I → ℝ) (r m : ℝ)
    (hw : ∀ i, 0 < w i) (hb : ∀ i, b i = 0 ∨ b i = 1)
    (ht : ∀ i, 0 ≤ t i * (t i - 1))
    (mass : ∑ i, w i * b i = m)
    (first : ∑ i, w i * (b i * t i) = r * m)
    (second : ∑ i, w i * (t i * (t i - 1)) = r * (r - 1) * m)
    (i : I) :
    (b i = 1 → t i = r) ∧ (b i = 0 → t i * (t i - 1) = 0) := by
  let p (j : I) := t j * (t j - 1) + (1 - 2*r)*(b j*t j) + r^2*b j
  have hsum : ∑ j, w j * p j = 0 := by
    calc
      _ = (∑ j, w j * (t j * (t j - 1))) +
          (1 - 2*r)*(∑ j, w j * (b j*t j)) + r^2*(∑ j, w j * b j) := by
        rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib]
        exact sum_congr rfl fun j _ => by unfold p; ring
      _ = 0 := by rw [mass, first, second]; ring
  have sq (j : I) (h : b j = 1) : p j = (t j - r)^2 := by
    unfold p
    rw [h]
    ring
  have off (j : I) (h : b j = 0) : p j = t j * (t j - 1) := by
    simp [p, h]
  have hpos : ∀ j ∈ (univ : Finset I), 0 ≤ w j * p j := by
    intro j _
    apply mul_nonneg (hw j).le
    rcases hb j with h | h
    · rw [off j h]; exact ht j
    · rw [sq j h]; exact sq_nonneg _
  have hp := (mul_eq_zero.mp ((sum_eq_zero_iff_of_nonneg hpos).mp hsum i
    (mem_univ i))).resolve_left (hw i).ne'
  constructor
  · intro h
    rw [sq i h] at hp
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp hp)
  · intro h
    rwa [off i h] at hp

#print axioms rigidity
end ProperSlice
