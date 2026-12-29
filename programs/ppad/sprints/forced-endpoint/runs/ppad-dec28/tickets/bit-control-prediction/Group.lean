import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Finite counting and merge lemmas for a secret member of a group of deletions. -/
namespace ControlGroup
open Finset
open scoped Classical
noncomputable section
variable {J R G X : Type} [Fintype J] [Fintype R] [Fintype G] [Fintype X]

def flag (e : Prop) : ℝ := if e then 1 else 0

lemma mono {p q : Prop} (h : p → q) : flag p ≤ flag q := by
  unfold flag
  split_ifs <;> first | linarith | tauto

omit [Fintype R] in
/-- The terminal row on a fixed control is chosen independently of the secret.
The diagnostic events themselves may still depend on it. -/
theorem first (inSet : J → R → Prop) (pool : J → Prop)
    (row : R) (event : J → Prop) (Δ : ℝ)
    (inside : ∀ j, event j → pool j ∧ inSet j row)
    (inc : ∀ r, ∑ j, flag (inSet j r) ≤ Δ) :
    ∑ j, flag (event j) ≤ Δ := by
  refine le_trans ?_ (inc row)
  exact sum_le_sum fun j _ => mono (fun h => (inside j h).2)

/-- A successful promise fixes the set of marked rows before the other
group members are drawn. Count the chance they meet a marked row. -/
theorem others (inSet : J → R → Prop) (picked : G → J → Prop)
    (mark : R → Prop) (event : G → Prop) (Δ L B : ℝ)
    (inside : ∀ g, event g → ∃ r j, mark r ∧ inSet j r ∧ picked g j)
    (inc : ∀ r, ∑ j, flag (inSet j r) ≤ Δ)
    (marg : ∀ j, ∑ g, flag (picked g j) ≤ L)
    (budget : ∑ r, flag (mark r) ≤ B) (hL : 0 ≤ L) (hΔ : 0 ≤ Δ) :
    ∑ g, flag (event g) ≤ B * (Δ * L) := by
  have fpos (p : Prop) : 0 ≤ flag p := by unfold flag; split <;> simp
  let a (r : R) (j : J) (g : G) := flag (mark r) * (flag (inSet j r) * flag (picked g j))
  have apos (r : R) (j : J) (g : G) : 0 ≤ a r j g :=
    mul_nonneg (fpos _) (mul_nonneg (fpos _) (fpos _))
  have pt (g : G) : flag (event g) ≤ ∑ r, ∑ j, a r j g := by
    by_cases eg : event g
    · obtain ⟨r,j,hr,hj,hg⟩ := inside g eg
      have hs := single_le_sum (f := fun l => a r l g)
        (fun _ _ => apos _ _ _) (mem_univ j)
      have ht := single_le_sum (f := fun k => ∑ l, a k l g)
        (fun _ _ => sum_nonneg (fun _ _ => apos _ _ _)) (mem_univ r)
      simpa [a,flag,eg,hr,hj,hg] using hs.trans ht
    · simp only [flag, eg, if_false]
      exact sum_nonneg (fun _ _ => sum_nonneg (fun _ _ => apos _ _ _))
  calc
    _ ≤ ∑ g, ∑ r, ∑ j, a r j g := sum_le_sum fun g _ => pt g
    _ = ∑ r, ∑ j, ∑ g, a r j g := by
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_comm
    _ ≤ ∑ r, flag (mark r) * (Δ * L) := by
      refine sum_le_sum fun r _ => ?_
      simp only [a, ← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (fpos _)
      calc
        _ ≤ ∑ j, flag (inSet j r) * L :=
          sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (marg j) (fpos _)
        _ = (∑ j, flag (inSet j r)) * L := (sum_mul ..).symm
        _ ≤ Δ * L := mul_le_mul_of_nonneg_right (inc r) hL
    _ ≤ _ := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right budget (mul_nonneg hΔ hL)

/-- Merge losses on a *common* red experiment. S is success, F is the
retained red report. The two secret indices need not be independent. -/
theorem merge (A B C D S F : X → Prop)
    (same : ∀ x, S x → A x → B x → ¬C x → ¬D x → F x)
    (w : X → ℝ) (pos : ∀ x, 0 ≤ w x) (norm : ∑ x, w x = 1) :
    1 ≤ (∑ x, w x * flag (¬S x)) + (∑ x, w x * flag (F x)) +
      (∑ x, w x * flag (¬A x)) + (∑ x, w x * flag (¬B x)) +
      (∑ x, w x * flag (C x)) + (∑ x, w x * flag (D x)) := by
  rw [← norm, ← sum_add_distrib, ← sum_add_distrib, ← sum_add_distrib,
      ← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun x _ => ?_
  have p := pos x
  have m := same x
  unfold flag
  split_ifs <;> first | linarith | tauto

#print axioms first
#print axioms others
#print axioms merge
end
end ControlGroup
