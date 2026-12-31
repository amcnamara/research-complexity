import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith

namespace StrictLinks
open Finset
variable {I : Type*} [Fintype I]

/-- At a zero price any strict supplier is absent. -/
theorem absent (c r : I → ℝ) (hc : ∀ i, 0 ≤ c i) (hr : ∀ i, 0 ≤ r i)
    (hid : ∑ i, c i * r i = 0) (i : I) (hi : 0 < r i) : ¬0 < c i := by
  intro h
  have hp : 0 < ∑ j, c j * r j :=
    sum_pos' (fun j _ => mul_nonneg (hc j) (hr j)) ⟨i, mem_univ i, mul_pos h hi⟩
  linarith

theorem supplier (c r : I → ℝ) (hc : ∀ i, 0 ≤ c i) (hr : ∀ i, 0 ≤ r i)
    (hp : 0 < ∑ i, c i * r i) : ∃ i, 0 < c i ∧ 0 < r i := by
  by_contra h
  have hz : ∑ i, c i * r i = 0 := by
    apply sum_eq_zero
    intro i _
    rcases (hc i).eq_or_lt with hi|hi
    · rw [← hi, zero_mul]
    · have hri := le_of_not_gt fun hri => h ⟨i,hi,hri⟩
      rw [le_antisymm hri (hr i), mul_zero]
  linarith

/-- A different zero endpoint may be used for every helper. Only equality
    of the positive support of that one comparison is used on that path. -/
theorem forced (m : I) (c r : I → ℝ) (hc : ∀ i, 0 ≤ c i) (hr : ∀ i, 0 ≤ r i)
    (hm : r m = 1) (exit : ∀ i, i ≠ m → 0 < r i →
      ∃ d e : I → ℝ, (∀ j, 0 ≤ d j) ∧ (∀ j, 0 ≤ e j) ∧
       (∑ j, d j * e j) = 0 ∧ 0 < e i ∧ (0 < c i ↔ 0 < d i)) :
    ∑ i, c i * r i = c m := by
  rw [sum_eq_single m]
  · rw [hm, mul_one]
  · intro i _ hi
    rcases (hr i).eq_or_lt with hz|hp
    · rw [← hz, mul_zero]
    obtain ⟨d,e,hd,he,hid,hei,eq⟩ := exit i hi hp
    have hn := absent d e hd he hid i hei
    have hci := le_of_not_gt fun h => hn (eq.mp h)
    rw [le_antisymm hci (hc i), zero_mul]
  · simp

/-- Restrict to the tested words consisting of one free bit and a fixed
    spare bit. Even this projection separates all choices on the free bits. -/
theorem many {n : ℕ} {B : Type*} [DecidableEq B] (sets : (Fin n → Bool) → B)
    (has : B → Fin n → Prop)
    (test : ∀ A j, has (sets A) j ↔ A j = false) :
    Function.Injective sets ∧ (univ.image sets).card = 2 ^ n := by
  have hi : Function.Injective sets := by
    intro A A' h
    funext j
    have he : A j = false ↔ A' j = false := by
      rw [← test, ← test, h]
    cases h1 : A j <;> cases h2 : A' j <;> simp_all
  refine ⟨hi, ?_⟩
  rw [card_image_of_injective _ hi, card_univ]
  simp [Fintype.card_fun]

#print axioms absent
#print axioms supplier
#print axioms forced
#print axioms many
end StrictLinks
