import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local identities for slack sums and the dimension charge. -/
namespace FaceInheritance

/-- A signed reading that ignores the transfer between two copies
has the same coefficient at those copies. -/
theorem transfer (a b : ℝ) (h : ∀ δ : ℝ, a * δ + b * (-δ) = 0) :
    a = b := by
  have h1 := h 1
  linarith

/-- Cancellation respects the projected reading in a group. -/
theorem complete (a x y z : ℝ) (h : z = x + y) :
    a*x + a*y = a*z := by rw [h]; ring

/-- A new rank increment uses room left by the two children
in the terminal coefficient space. -/
theorem join (n m r k d p q : ℕ) (h₁ : n ≤ r) (h₂ : m ≤ k)
    (h : r+k+(d-p) ≤ q) : n+m+(d-p) ≤ q := by omega

/-- Rank paid on surviving coordinates is disjoint from tight rows
and from the rank of their restrictions to the hidden directions. -/
theorem terminal (c j hidden charged : ℕ) (h : j + hidden ≤ c)
    (k : charged ≤ c - j - hidden) : charged + j + hidden ≤ c := by omega

/-- Projecting a packing across a split adds the capacities. -/
theorem project (L load : ℝ) (h : 0 < L) (h₁ : load ≤ L) :
    load / L ≤ 1 := (div_le_iff₀ h).2 (by linarith)

/-- Cost implication with an arbitrary constant replacement overhead. -/
theorem cost (s C q target : ℝ) (hC : 0 < C) (h : q ≤ C*s)
    (h₁ : target ≤ q) : target / C ≤ s := by
  apply (div_le_iff₀ hC).2
  rw [mul_comm]
  exact h₁.trans h

end FaceInheritance
#print axioms FaceInheritance.transfer
#print axioms FaceInheritance.complete
#print axioms FaceInheritance.join
#print axioms FaceInheritance.terminal
#print axioms FaceInheritance.project
#print axioms FaceInheritance.cost
