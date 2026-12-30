import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Local certification of the pooled lower envelope, per-label upper
    budgets and the incidence bound. All sums are finite. -/

namespace Paired
open Finset

/-- Coordinates are already scaled by the label weight.
    The first coordinate is chosen from the fixed bank. -/
theorem tightCell (w u v : ℝ) (b : Bool) (hv : 0 ≤ v) (hv' : v ≤ w)
    (hu : u = if b then w else 0) :
    max 0 (u + v - w) = if b then v else 0 := by
  cases b <;> simp at hu ⊢ <;> subst u
  · simpa using hv'
  · rw [add_sub_cancel_left, max_eq_right hv]

/-- The two upper bounds for one row (or one column after transposing).
    B is the free bank total. -/
theorem lineCap (m w u B r : ℝ) (b : Bool)
    (hu : u = if b then w else 0) (hr : r ≤ m * u) (hr' : r ≤ B) :
    r ≤ if b then B else 0 := by
  cases b
  · simpa [hu] using hr
  · exact hr'

/-- All subset inequalities supply the sum of the positive parts. -/
theorem allSubsets {J : Type*} [Fintype J] (l : J → ℝ) (z : ℝ)
    (h : ∀ s : Finset J, ∑ j ∈ s, l j ≤ z) :
    ∑ j, max 0 (l j) ≤ z := by
  specialize h (univ.filter (fun j => 0 ≤ l j))
  rw [sum_filter] at h
  convert h using 1
  refine sum_congr rfl fun j _ => ?_
  split
  · exact max_eq_right (by assumption)
  · exact max_eq_left (by linarith)

/-- The private upper budgets and one pooled total force all entries,
    even if the owners use different orientations. -/
theorem force {J A : Type*} [Fintype J] [Fintype A]
    (c : J → A → ℝ) (z : A → ℝ) (t : J → ℝ)
    (lower : ∀ a, ∑ j, c j a ≤ z a)
    (upper : ∀ j, t j ≤ ∑ a, c j a)
    (total : ∑ a, z a = ∑ j, t j) :
    ∀ a, z a = ∑ j, c j a := by
  intro a
  by_contra h
  have lt : ∑ a, ∑ j, c j a < ∑ a, z a :=
    sum_lt_sum (fun i _ => lower i) ⟨a, mem_univ _, lt_of_le_of_ne (lower a) (Ne.symm h)⟩
  rw [sum_comm, total] at lt
  exact (not_lt_of_ge (sum_le_sum (fun j _ => upper j))) lt

theorem incidence (r : ℕ) : 2 * r ≤ 2 ^ r := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ]
    by_cases h : r = 0
    · simp [h]
    · omega

#print axioms tightCell
#print axioms lineCap
#print axioms allSubsets
#print axioms force
#print axioms incidence
end Paired
