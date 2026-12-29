import Mathlib.Data.Set.Basic
import Mathlib.Data.Nat.Basic

namespace Shared

/-- For a constrained core star all annihilators avoid the
independent position. They also see the common flip evenly. -/
theorem light (a b c d : Bool) (unit : ¬ (a ∧ b ∧ c ∧ d))
    (flip : (a ^^ b ^^ c ^^ d) = false) :
    a.toNat + b.toNat + c.toNat + d.toNat ≤ 2 := by
  revert a b c d
  decide

/-- Deleting a larger subspace of homogeneous changes can never
create more good tests by hiding an annihilating check. -/
theorem more {X : Type} (A B : Set X) (le : A ⊆ B)
    (high : (X → Bool) → Prop)
    (safe : ∀ f, high f → ∃ x ∈ A, f x = true) :
    ∀ f, high f → ∃ x ∈ B, f x = true := by
  intro f hf
  obtain ⟨x,hx,h⟩ := safe f hf
  exact ⟨x,le hx,h⟩

/-- At a binary tree on the coarse core clusters the balanced
side has many crossing edges even after deleting the tree edges. -/
theorem cuts (scale n crossed clusters lost : ℕ)
    (expansion : n ≤ scale * crossed)
    (bounded : 2 * (scale * clusters) ≤ n) (tree : lost ≤ clusters) :
    n ≤ 2 * (scale * (crossed - lost)) := by
  have le : scale * lost ≤ scale * clusters := Nat.mul_le_mul_left _ tree
  rw [Nat.mul_sub]
  omega

/-- With either orientation available in all passive factors,
just the two active tests can force the common orientation. -/
theorem conflict (a b g : Bool) (low : a = false) (high : b = false)
    (copy : a = g) (opposite : b = !g) : False := by
  cases g <;> simp_all

#print axioms light
#print axioms more
#print axioms cuts
#print axioms conflict
end Shared
