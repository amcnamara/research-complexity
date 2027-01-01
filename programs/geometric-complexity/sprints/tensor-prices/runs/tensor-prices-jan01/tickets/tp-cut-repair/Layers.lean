import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace Layers

-- Every supported size is the same at a tangent contact, even with
-- arbitrary nonnegative weights. Inputs need not sum to one.
theorem knot {I : Type} [Fintype I] (a v : I → ℝ) (k : I)
    (h : ∀ i, 0 ≤ v i) (inj : Function.Injective a)
    (hit : ∑ i, v i * (a i)^2 =
        ∑ i, v i * (2*a k*a i-(a k)^2))
    (i : I) (hi : 0 < v i) : i = k := by
  classical
  have z : ∑ j, v j * (a j - a k)^2 = 0 := by
    calc
      _ = ∑ j, (v j * (a j)^2 - v j * (2*a k*a j-(a k)^2)) := by
        apply sum_congr rfl
        intro j _
        ring
      _ = 0 := by rw [sum_sub_distrib, hit, sub_self]
  have l := single_le_sum (f := fun j => v j * (a j - a k)^2)
    (fun j _ => mul_nonneg (h j) (sq_nonneg _)) (mem_univ i)
  rw [z] at l
  apply inj
  by_contra ne
  exact not_lt.mpr l (mul_pos hi (sq_pos_of_ne_zero (sub_ne_zero.mpr ne)))

-- Chord equality and the two lower bounds fix a homogeneous bit.
theorem bit (p a b t m δ : ℝ) (hδ : 0 < δ)
    (ht : 0 ≤ t) (ht' : t ≤ m) (hl : δ * (m-t) ≤ p-a) (hu : δ*t ≤ b-p)
    (hend : p = a ∨ p = b) : (p = a ∧ t = m) ∨ (p = b ∧ t = 0) := by
  rcases hend with h | h
  · refine Or.inl ⟨h, le_antisymm ht' ?_⟩
    by_contra! hlt
    linarith [mul_pos hδ (sub_pos.mpr hlt)]
  · refine Or.inr ⟨h, le_antisymm ?_ ht⟩
    by_contra! hlt
    linarith [mul_pos hδ hlt]

-- A common optimizer makes each exact positive part additive.
-- A strict sign in one argument then forces a weak sign in the other.
theorem signs (a b : ℝ) (eq : max 0 (a+b) = max 0 a + max 0 b) :
    (0 < a → 0 ≤ b) ∧ (a < 0 → b ≤ 0) := by
  constructor
  · intro h
    rcases max_choice (0:ℝ) (a+b) with e | e <;>
      linarith [le_max_right (0:ℝ) a, le_max_left (0:ℝ) b]
  · intro h
    rcases max_choice (0:ℝ) (a+b) with e | e <;>
      linarith [le_max_left (0:ℝ) a, le_max_right (0:ℝ) b]

-- The second contributor is strict against the first branch.
-- A maximizing point of the convex hull must be on the other branch.
theorem branch (u v t α : ℝ) (hu : u < t) (hv : v ≤ t)
    (lo : 0 ≤ α) (hi : α ≤ 1) (eq : α*u+(1-α)*v = t) :
    α = 0 ∧ v = t := by
  have z : α = 0 := by
    by_contra ne
    have h := mul_pos (lt_of_le_of_ne lo (Ne.symm ne)) (sub_pos.mpr hu)
    have g := mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hv)
    linarith
  exact ⟨z, by simpa [z] using eq⟩

#print axioms knot
#print axioms bit
#print axioms signs
#print axioms branch
end Layers
