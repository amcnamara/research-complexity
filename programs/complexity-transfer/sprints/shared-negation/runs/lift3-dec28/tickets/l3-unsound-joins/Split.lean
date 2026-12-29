import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Rat
import Mathlib.Tactic.Linarith

namespace SplitMass
open Finset

variable {X I : Type}

def mass (w : X → ℚ) (s : Finset X) : ℚ := ∑ x ∈ s, w x

/-- A bound on the close pairs controls every child, even when children overlap. -/
theorem child (w : X → ℚ) (hw : ∀ x, 0 ≤ w x) (s : Finset X) (pairs : Finset (X × X))
    (sub : ∀ x ∈ s, ∀ y ∈ s, (x, y) ∈ pairs) :
    mass w s ^ 2 ≤ ∑ p ∈ pairs, w p.1 * w p.2 := by
  have incl : s ×ˢ s ⊆ pairs := by
    intro p hp
    obtain ⟨a,b⟩ := mem_product.mp hp
    exact sub _ a _ b
  unfold mass
  rw [sq, sum_mul_sum]
  rw [← sum_product' (f := fun x y => w x * w y)]
  exact sum_le_sum_of_subset_of_nonneg incl
    (fun p _ _ => mul_nonneg (hw p.1) (hw p.2))

/-- Weighted multiplicity counts all reached nodes, without a disjointness premise. -/
theorem total [DecidableEq X] (w : X → ℚ) (hw : ∀ x, 0 ≤ w x)
    (s : Finset X) (nodes : Finset I) (event : I → Finset X)
    (sub : ∀ i ∈ nodes, event i ⊆ s) (B : ℕ)
    (overlap : ∀ x ∈ s, (nodes.filter (fun i => x ∈ event i)).card ≤ B) :
    ∑ i ∈ nodes, mass w (event i) ≤ (B : ℚ) * mass w s := by
  have eq (i) (hi : i ∈ nodes) :
      mass w (event i) = ∑ x ∈ s, if x ∈ event i then w x else 0 := by
    rw [← sum_filter, show s.filter (fun x => x ∈ event i) = event i by
      ext x
      simp only [mem_filter, and_iff_right_iff_imp]
      exact fun h => sub i hi h]
    rfl
  rw [sum_congr rfl eq, sum_comm, mass, mul_sum]
  apply sum_le_sum
  intro x hx
  rw [← sum_filter, sum_const, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast overlap x hx) (hw x)

theorem slack (t a r l T w v mismatch : ℤ)
    (top : T = a + w - 1) (bot : a ≤ l+r) (right : r ≤ T-t)
    (rounded : v = l+mismatch) (keep : v ≤ t) :
    t-w+1 ≤ l ∧ mismatch ≤ w-1 := by constructor <;> linarith

#print axioms child
#print axioms total
#print axioms slack
end SplitMass
