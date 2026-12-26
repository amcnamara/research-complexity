import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Alternating response on every subboard of a fixed injection. -/
noncomputable section
namespace InjectionTest
open Finset
variable {ι : Type*} [DecidableEq ι]

/-- The two tests evaluate a literal mask with that column present or absent. -/
def response (s : Finset ι) (present absent : ι → ℝ) :=
  ∑ t ∈ s.powerset, (∏ i ∈ t, present i) * ∏ i ∈ s \ t, -absent i

theorem product (s : Finset ι) (present absent : ι → ℝ) :
    response s present absent = ∏ i ∈ s, (present i - absent i) := by
  simp only [response, sub_eq_add_neg, Finset.prod_add]

theorem missed (s : Finset ι) (present absent : ι → ℝ)
    (i : ι) (hi : i ∈ s) (h : present i = absent i) :
    response s present absent = 0 := by
  rw [product]
  exact prod_eq_zero hi (sub_eq_zero.mpr h)

theorem exact (s : Finset ι) (present absent : ι → ℝ)
    (hp : ∀ i ∈ s, present i = 0 ∨ present i = 1)
    (ha : ∀ i ∈ s, absent i = 0 ∨ absent i = 1) :
    |response s present absent| =
      if ∀ i ∈ s, present i ≠ absent i then (1:ℝ) else 0 := by
  classical
  split
  · rename_i h
    rw [product, Finset.abs_prod]
    apply prod_eq_one
    intro i hi
    have hne := h i hi
    rcases hp i hi with p|p <;> rcases ha i hi with a|a <;> simp_all
  · rename_i h
    push_neg at h
    obtain ⟨i, hi, he⟩ := h
    rw [missed s present absent i hi he, abs_zero]

#print axioms product
#print axioms missed
#print axioms exact
end InjectionTest
