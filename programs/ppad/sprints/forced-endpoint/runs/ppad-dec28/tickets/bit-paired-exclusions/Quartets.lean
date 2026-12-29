import Mathlib.Data.Bool.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace PairedExclusions
open Finset

theorem cross (v b d : Bool) :
    b = d ∧ d = (v && !b) ↔ v = false ∧ b = false ∧ d = false := by
  cases v <;> cases b <;> cases d <;> decide

variable {X I : Type}

/-- The tested equation of an unused quartet takes a false bit. Its
    b-coordinate can also simply be forced to false. -/
theorem onlyTail (f : X → X) (z : X) (test : I → X → Bool)
    (base : f z = z) (initial : ∀ i, test i z = false)
    (cover : ∀ x, f x = x → x ≠ z → ∃ i, test i x = true)
    (x : X) (a b c d : I → Bool) :
    (f x = x ∧ ∀ i, a i = false ∧ c i = false ∧
      b i = d i ∧ d i = (test i x && !b i)) ↔
    (x = z ∧ ∀ i, a i = false ∧ b i = false ∧ c i = false ∧ d i = false) := by
  simp only [cross]
  constructor
  · rintro ⟨hx, h⟩
    refine ⟨?_, fun i => ⟨(h i).1, (h i).2.2.2.1, (h i).2.1, (h i).2.2.2.2⟩⟩
    by_contra hn
    obtain ⟨i, hi⟩ := cover x hx hn
    exact Bool.noConfusion (hi.symm.trans (h i).2.2.1)
  · rintro ⟨rfl, h⟩
    exact ⟨base, fun i => ⟨(h i).1, (h i).2.2.1, initial i, (h i).2.1, (h i).2.2.2⟩⟩

/-- A single realized base literal can block several tests. -/
theorem repeatedBlocker (F : Finset I) (d : I → ℝ) (r : ℝ)
    (hd : ∀ i ∈ F, 0 ≤ d i) (hr : ∀ i ∈ F, d i ≤ r) (l : ℕ) :
    ∑ i ∈ F, d i ^ (l+1) ≤ r^l * ∑ i ∈ F, d i := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  rw [pow_succ]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (hd i hi) (hr i hi) _) (hd i hi)

end PairedExclusions
#print axioms PairedExclusions.cross
#print axioms PairedExclusions.onlyTail
#print axioms PairedExclusions.repeatedBlocker
