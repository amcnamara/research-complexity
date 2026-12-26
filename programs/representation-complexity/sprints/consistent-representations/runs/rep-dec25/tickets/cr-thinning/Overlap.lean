import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SparseOverlap

variable {X J : Type*} [Fintype X] [Fintype J]

/-- A single exceptional set in the target can be paid once. Individual
    alarms are paid for each component. The proposal is charged at its
    original weight on the remaining part. -/
theorem commonCharge (P : X → ℝ) (Q : J → X → ℝ) (w : J → ℝ)
    (E : X → Prop) (F : J → X → Prop) [DecidablePred E]
    [∀ j, DecidablePred (F j)]
    (hp : ∀ x, 0 ≤ P x) (hq : ∀ j x, 0 ≤ Q j x) (hw : ∀ j, 0 ≤ w j) :
    (∑ x, min (P x) (∑ j, w j * Q j x)) ≤
     (∑ x, if E x then 0 else P x) +
     (∑ j, ∑ x, if F j x then P x else 0) +
     ∑ j, w j * ∑ x, if E x ∧ ¬ F j x then Q j x else 0 := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm (f := fun j x => if F j x then P x else 0),
      Finset.sum_comm (f := fun j x => w j * (if E x ∧ ¬ F j x then Q j x else 0)),
      ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro x _
  have ha : ∀ j, 0 ≤ (if F j x then P x else 0) := by
    intro j
    split
    · exact hp x
    · exact le_rfl
  have hb : 0 ≤ ∑ j, w j * (if E x ∧ ¬ F j x then Q j x else 0) := by
    apply Finset.sum_nonneg
    intro j _
    apply mul_nonneg (hw j)
    split
    · exact hq j x
    · exact le_rfl
  by_cases he : E x
  · rw [if_pos he, zero_add]
    by_cases hex : ∃ j, F j x
    · obtain ⟨j, hj⟩ := hex
      have h := Finset.single_le_sum (f := fun i => if F i x then P x else 0)
        (fun i _ => ha i) (Finset.mem_univ j)
      simp only [if_pos hj] at h
      exact (min_le_left _ _).trans (h.trans (le_add_of_nonneg_right hb))
    · push_neg at hex
      simp [he, hex]
  · rw [if_neg he]
    exact (min_le_left _ _).trans
      ((le_add_of_nonneg_right (Finset.sum_nonneg fun i _ => ha i)).trans
        (le_add_of_nonneg_right hb))

/-- At a high step, conditional independence multiplies the two lower
    bounds. The high steps cover at least the specified share of pairs. -/
theorem highTest (a b u p q v : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hu : 0 < u)
    (hp : u*a ≤ p) (hq : u*b ≤ q) (hv : v < u^3*a*b) : v < u*(p*q) := by
  have h := mul_le_mul hp hq (mul_nonneg hu.le hb) ((mul_nonneg hu.le ha).trans hp)
  linarith only [hv, mul_le_mul_of_nonneg_left h hu.le]

#print axioms commonCharge
#print axioms highTest
end SparseOverlap
