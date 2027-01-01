import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace MixtureLevels

open Finset

def Bit (x : ℝ) := x = 0 ∨ x = 1

variable {α β : Type}

/-- Closing both sides keeps the entire set of compatible columns. -/
theorem saturate (R : α → β → Prop) (S : Set α) :
    let B := {y | ∀ x ∈ S, R x y}
    let A := {x | ∀ y ∈ B, R x y}
    B = {y | ∀ x ∈ A, R x y} := by
  ext y
  exact ⟨fun h _ hx => hx y h, fun h x hx => h x fun _ hy => hy x hx⟩

/-- On the one-hot slice the two-level condition is the prefix comparison. -/
theorem compare_bit (x y d : ℝ) (hx : Bit x) (hy : Bit y) (hd : Bit d) :
    Bit (d+x-y) ↔ (d = 0 → y ≤ x) ∧ (d = 1 → x ≤ y) := by
  rcases hx with h | h <;> rcases hy with k | k <;> rcases hd with l | l <;>
    norm_num [Bit, h, k, l]

/-- Differences of subset sums of bits are integers. -/
theorem integral_value (C P Q : Finset α) (u : α → ℝ) (hP : P ⊆ C) (hQ : Q ⊆ C)
    (hu : ∀ c ∈ C, Bit (u c)) :
    ∃ z : ℤ, ∑ c ∈ P, u c - ∑ c ∈ Q, u c = (z : ℝ) := by
  classical
  let v (c : α) : ℤ := if u c = 0 then 0 else 1
  have hv (c : α) (hc : c ∈ C) : u c = (v c : ℝ) := by
    rcases hu c hc with h | h <;> simp [v, h]
  refine ⟨∑ c ∈ P, v c - ∑ c ∈ Q, v c, ?_⟩
  simp only [Int.cast_sub, Int.cast_sum]
  rw [sum_congr rfl (fun c hc => hv c (hP hc)), sum_congr rfl (fun c hc => hv c (hQ hc))]

def pen (x : ℝ) := x * (x-1)

theorem nonneg_integer (x : ℝ) (hx : ∃ z : ℤ, x = (z : ℝ)) : 0 ≤ pen x := by
  obtain ⟨z, rfl⟩ := hx
  rcases le_or_gt z 0 with h | h
  · have hz : (z : ℝ) ≤ 0 := by exact_mod_cast h
    exact mul_nonneg_of_nonpos_of_nonpos hz (by linarith)
  · have hz : (1 : ℝ) ≤ z := by exact_mod_cast Int.add_one_le_of_lt h
    exact mul_nonneg (by linarith) (by linarith)

/-- The first test is on C only. S is the set indexing the independent
lifted quadratics. Neither list needs to be the other list's subset. -/
theorem code_test (B C S : Finset α) (u : α → ℝ) (hC : C ⊆ B) (hS : S ⊆ B)
    (hspan : ∀ b ∈ B, ∃ P Q : Finset α, P ⊆ C ∧ Q ⊆ C ∧
      u b = ∑ c ∈ P, u c - ∑ c ∈ Q, u c)
    (hlift : ∀ b ∈ B, ∃ w : α → ℝ, pen (u b) = ∑ s ∈ S, w s * pen (u s)) :
    (∀ b ∈ B, Bit (u b)) ↔ (∀ c ∈ C, Bit (u c)) ∧ ∑ s ∈ S, pen (u s) = 0 := by
  constructor
  · intro h
    refine ⟨fun c hc => h c (hC hc), sum_eq_zero fun s hs => ?_⟩
    rcases h s (hS hs) with k | k <;> simp [k, pen]
  rintro ⟨hc, hz⟩ b hb
  have hpos (s) (hs : s ∈ S) : 0 ≤ pen (u s) := by
    obtain ⟨P, Q, hp, hq, he⟩ := hspan s (hS hs)
    rw [he]
    exact nonneg_integer _ (integral_value C P Q u hp hq hc)
  have hall := (sum_eq_zero_iff_of_nonneg hpos).mp hz
  obtain ⟨w, hw⟩ := hlift b hb
  have h : pen (u b) = 0 := hw.trans (sum_eq_zero fun s hs => by rw [hall s hs, mul_zero])
  exact (mul_eq_zero.mp h).imp_right sub_eq_zero.mp

#print axioms saturate
#print axioms compare_bit
#print axioms integral_value
#print axioms nonneg_integer
#print axioms code_test

end MixtureLevels
