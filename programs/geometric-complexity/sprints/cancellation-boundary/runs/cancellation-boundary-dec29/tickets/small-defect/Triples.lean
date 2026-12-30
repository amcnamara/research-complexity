import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PriceTriples

/-- The four values at a fixed choice of the other coordinates cannot
    coincide with one level when the cross coefficient is nonzero. -/
theorem fourCorners (a b c d t : ℤ) (hd : d ≠ 0) :
    a ≠ t ∨ a+b ≠ t ∨ a+c ≠ t ∨ a+b+c+d ≠ t := by
  by_contra! h
  apply hd
  obtain ⟨h1,h2,h3,h4⟩ := h
  omega

/-- Hit at least a quarter of a population if every orbit under the
    four flips hits. Repeated flips are allowed in the one-bit case. -/
theorem quarter {α : Type} [Fintype α] (hit : α → ℕ)
    (b c d : Equiv.Perm α) (cover : ∀ i, 1 ≤ hit i + hit (b i) + hit (c i) + hit (d i)) :
    Fintype.card α ≤ 4 * ∑ i, hit i := by
  have s := Finset.sum_le_sum (s := Finset.univ) (fun i _ => cover i)
  simp only [Finset.sum_add_distrib, Equiv.sum_comp b hit, Equiv.sum_comp c hit,
    Equiv.sum_comp d hit, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Nat.cast_id, mul_one] at s
  omega

/-- Given the two successive quarter bounds, ordered triples with
    nonzero determinant occupy at least one sixteenth of the cube. -/
theorem triples {α : Type} [Fintype α] (differ : α → α → ℕ) (good : α → α → α → ℕ)
    (first : ∀ i, Fintype.card α ≤ 4 * ∑ j, differ i j)
    (second : ∀ i j, Fintype.card α * differ i j ≤ 4 * ∑ k, good i j k) :
    Fintype.card α ^ 3 ≤ 16 * ∑ i, ∑ j, ∑ k, good i j k := by
  have per (i : α) : Fintype.card α ^ 2 ≤ 16 * ∑ j, ∑ k, good i j k := by
    have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => second i j)
    rw [← Finset.mul_sum, ← Finset.mul_sum] at h
    have h' := Nat.mul_le_mul_left (Fintype.card α) (first i)
    linarith
  have q := Finset.sum_le_sum (s := Finset.univ) (fun i _ => per i)
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum] at q
  linarith

#print axioms fourCorners
#print axioms quarter
#print axioms triples

end PriceTriples
