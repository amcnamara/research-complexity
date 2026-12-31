import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RegisterRestriction
open Finset

/-- Increment in one block, with the positions numbered from zero. -/
theorem odds (t : ℕ) :
    ∑ j ∈ range t, (2 * (j : ℤ) + 1) = (t : ℤ) ^ 2 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    ring

/-- Positive parts of all coefficients at the specified counter value. -/
theorem sumAt (t b : ℕ) (ht : t ≤ b) :
    ∑ j ∈ range b, max (2 * (t : ℤ) - (2 * j + 1)) 0 = (t : ℤ) ^ 2 := by
  calc
    _ = ∑ j ∈ range t, (2 * (t : ℤ) - (2 * j + 1)) := by
      rw [← sum_subset (range_mono ht)
        (f := fun j : ℕ => max (2 * (t : ℤ) - (2 * j + 1)) 0)
        (by intro i _ hi; simp only [mem_range] at hi; exact max_eq_right (by omega))]
      exact sum_congr rfl fun _ h => max_eq_left (by simp only [mem_range] at h; omega)
    _ = _ := by
      rw [sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, odds]
      ring

variable {X Y J : Type*} [Fintype J]

/-- A test list containing any prescribed winning word can witness
a strict loss at the second price. The lists may depend on the word. -/
theorem aggregate (tests : Set (J → X × Y)) (through : ∀ p, ∃ f ∈ tests,
    ∃ j, f j = p)
    (complete : ∀ (f : J → X × Y), f ∈ tests → ∀ y : J → Y,
      (fun j => ((f j).1, y j)) ∈ tests)
    (a b : X × Y → ℝ) (hb : ∀ p, b p ≤ 0)
    (full : ∀ x, ∃ y, a (x,y) = 0)
    (same : ∀ f ∈ tests, (∑ j, a (f j)) = 0 → (∑ j, b (f j)) = 0) :
    ∀ p, a p = 0 → b p = 0 := by
  classical
  intro p hp
  obtain ⟨f, hf, i, hi⟩ := through p
  choose y hy using full
  let z (j : J) := if j = i then p.2 else y (f j).1
  let g (j : J) := ((f j).1, z j)
  have gi : g i = p := by simp [g, z, hi]
  have all : ∀ j, a (g j) = 0 := by
    intro j
    by_cases e : j = i
    · rwa [e, gi]
    · simpa [g, z, e] using hy (f j).1
  have s : (∑ j, b (g j)) = 0 :=
    same g (complete f hf z) (sum_eq_zero fun j _ => all j)
  have zero : b (g i) = 0 :=
    (sum_eq_zero_iff_of_nonpos (fun j _ => hb (g j))).mp s i (mem_univ i)
  rwa [gi] at zero

#print axioms odds
#print axioms sumAt
#print axioms aggregate

end RegisterRestriction
