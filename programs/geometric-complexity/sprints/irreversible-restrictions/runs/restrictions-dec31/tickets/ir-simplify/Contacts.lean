import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/-! Products on the Boolean cube. A point is the set of its nonzero coordinates.
Each input in the final theorem represents one minus a candidate directional slope. -/
namespace Contacts
open Finset
variable {I J : Type*} [DecidableEq I]

noncomputable def term (A : Finset I) (c : ℝ) (x : Finset I) : ℝ :=
  if A ⊆ x then c else 0

inductive Low (d : ℕ) : (Finset I → ℝ) → Prop
  | atom (A : Finset I) (c : ℝ) (h : A.card ≤ d) : Low d (term A c)
  | add {f g : Finset I → ℝ} (hf : Low d f) (hg : Low d g) : Low d (f + g)

theorem mul {d e : ℕ} {f g : Finset I → ℝ} (hf : Low d f) (hg : Low e g) :
    Low (d + e) (f * g) := by
  induction hf with
  | add _ _ a b => rw [add_mul]; exact .add a b
  | atom A c ha =>
    induction hg with
    | add _ _ a b => rw [mul_add]; exact .add a b
    | atom B v hb =>
      have h : term A c * term B v = term (A ∪ B) (c * v) := by
        funext x
        by_cases a : A ⊆ x <;> by_cases b : B ⊆ x <;> simp [term, union_subset_iff, a, b]
      rw [h]
      exact .atom _ _ ((card_union_le A B).trans (Nat.add_le_add ha hb))

theorem cancel {d : ℕ} {f : Finset I → ℝ} (hf : Low d f)
    (s : Finset I) (hs : d < s.card) :
    ∑ x ∈ s.powerset, (-1 : ℝ) ^ x.card * f x = 0 := by
  induction hf with
  | add _ _ a b => simp only [Pi.add_apply, mul_add, sum_add_distrib, a, b, add_zero]
  | atom A c ha =>
    obtain ⟨i, hi, hiA⟩ := not_subset.mp (show ¬s ⊆ A from
        fun h => (Nat.not_le_of_lt hs) ((card_le_card h).trans ha))
    have hin : i ∉ s.erase i := not_mem_erase _ _
    conv_lhs => arg 1; rw [← insert_erase hi]
    rw [sum_powerset_insert hin, ← sum_add_distrib]
    apply sum_eq_zero
    intro x hx
    have hiX : i ∉ x := fun h => hin (mem_powerset.mp hx h)
    by_cases h : A ⊆ x <;> simp [term, h, card_insert_of_not_mem hiX, pow_succ, subset_insert_iff_of_not_mem hiA]

theorem cover (s : Finset I) (t : Finset J) (d : ℕ) (g : J → Finset I → ℝ)
    (deg : ∀ j, Low d (g j)) (unit : ∀ j, g j ∅ = 1)
    (hit : ∀ x ⊆ s, x ≠ ∅ → ∃ j ∈ t, g j x = 0) :
    s.card ≤ t.card * d := by
  classical
  have bound (a : Finset J) : Low (a.card * d) (∏ j ∈ a, g j) := by
    induction a using Finset.induction_on with
    | empty =>
      have h : (1 : Finset I → ℝ) = term ∅ 1 := by ext; simp [term]
      rw [prod_empty, h]
      exact .atom _ _ (by simp)
    | @insert j a hj ih =>
      rw [prod_insert hj, card_insert_of_not_mem hj, Nat.succ_mul, Nat.add_comm]
      exact mul (deg j) ih
  apply le_of_not_gt
  intro h
  have e := cancel (bound t) s h
  rw [sum_eq_single (∅ : Finset I)] at e
  · simp [prod_apply, unit] at e
  · intro x hx hne
    obtain ⟨j, hj, eq⟩ := hit x (mem_powerset.mp hx) hne
    rw [prod_apply, prod_eq_zero hj eq, mul_zero]
  · simp

#print axioms cover
end Contacts
