import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Loss
open Finset

/-- Twice the remaining incidence surplus above q per vertex.
    This covers every subset size except one, handled by missing stars. -/
theorem incidence {n q t : ℤ} (hq : 1 ≤ q) (hn : 2*q+3 ≤ n) (ht : 2 ≤ t) (hv : t ≤ n) :
    2*(n-q) ≤ t*(2*n-t-1-2*q) := by
  by_cases ht2 : t = 2
  · subst t
    linarith
  have h : 1 ≤ 2*n-t-2-2*q := by omega
  nlinarith [mul_le_mul_of_nonneg_left h (show 0 ≤ t-1 by omega)]

variable {E : Type*} [DecidableEq E]

/-- The assignment has true bits x together with a fixed outside part y. -/
noncomputable def mon (y t x : Finset E) : ℝ := if t ⊆ x ∪ y then 1 else 0

noncomputable def alt (r : Finset E) (f : Finset E → ℝ) : ℝ :=
  ∑ x ∈ r.powerset, (-1 : ℝ)^(#r - #x) * f x

lemma miss {r t : Finset E} (y : Finset E) (h : ¬ r ⊆ t) : alt r (mon y t) = 0 := by
  obtain ⟨a, ar, at'⟩ := not_subset.mp h
  set b := r.erase a with hb
  have ab : a ∉ b := by simp [hb]
  have e : r = insert a b := (insert_erase ar).symm
  rw [e]
  unfold alt
  rw [sum_powerset_insert ab, ← sum_add_distrib]
  refine sum_eq_zero fun x hx => ?_
  have hx' := mem_powerset.mp hx
  have ax : a ∉ x := not_mem_mono hx' ab
  have same : mon y t (insert a x) = mon y t x := by
    have sub : t ⊆ insert a x ∪ y ↔ t ⊆ x ∪ y := by
      refine ⟨fun h' v hv => ?_, fun h' v hv => ?_⟩
      · have va : v ≠ a := by rintro rfl; contradiction
        simpa [va] using h' hv
      · exact (union_subset_union (subset_insert _ _) Subset.rfl) (h' hv)
    simp only [mon, sub]
  have le := card_le_card hx'
  rw [same, card_insert_of_not_mem ax, card_insert_of_not_mem ab,
    Nat.add_sub_add_right, show #b+1-#x = #b-#x+1 by omega, pow_succ]
  ring

lemma hit {y r : Finset E} (h : Disjoint r y) : alt r (mon y r) = 1 := by
  unfold alt
  rw [sum_eq_single r]
  · simp [mon]
  · intro x hx ne
    have notsub : ¬r ⊆ x ∪ y := by
      intro sub
      apply ne
      apply Subset.antisymm (mem_powerset.mp hx)
      exact fun a ar => (mem_union.mp (sub ar)).resolve_right (disjoint_left.mp h ar)
    simp [mon, notsub]
  · simp

/-- A maximal nonzero monomial cannot have a whole zero cube on its bits. -/
theorem freeCube {r y : Finset E} (outside : Disjoint r y)
    (support : Finset (Finset E)) (c : Finset E → ℝ) (mem : r ∈ support)
    (maximal : ∀ t ∈ support, r ⊆ t → t = r)
    (zero : ∀ x ∈ r.powerset, ∑ t ∈ support, c t * mon y t x = 0) : c r = 0 := by
  have score : (∑ t ∈ support, c t * alt r (mon y t)) = 0 := by
    unfold alt
    simp_rw [mul_sum, mul_left_comm (c _) ((-1 : ℝ)^_)]
    rw [sum_comm]
    refine sum_eq_zero fun x hx => ?_
    rw [← mul_sum, zero x hx, mul_zero]
  rw [sum_eq_single_of_mem r mem] at score
  · simpa [hit outside] using score
  · intro t ht htr
    rw [miss y (fun sub => htr (maximal t ht sub)), mul_zero]

#print axioms incidence
#print axioms freeCube
end Loss
