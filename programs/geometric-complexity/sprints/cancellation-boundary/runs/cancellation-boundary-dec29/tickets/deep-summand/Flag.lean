import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/- Local quadratic tests used in the copy and flag restrictions. -/
namespace DeepFlag

variable {V : Type*} [AddCommGroup V] (B : V →+ V →+ ℝ)

theorem orthogonal (symm : ∀ x y, B x y = B y x) (u v : V)
    (hu : B u u = 0) (hv : B v v = 0)
    (hp : 0 ≤ B (u+v) (u+v)) (hm : 0 ≤ B (u-v) (u-v)) :
    B u v = 0 := by
  simp only [map_add, map_sub, AddMonoidHom.add_apply, AddMonoidHom.sub_apply] at hp hm
  linarith [symm u v]

theorem nullSum {ι : Type*} (symm : ∀ x y, B x y = B y x)
    (r : ι → V) (s : Finset ι)
    (zero : ∀ i ∈ s, B (r i) (r i) = 0)
    (hp : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → 0 ≤ B (r i+r j) (r i+r j))
    (hm : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → 0 ≤ B (r i-r j) (r i-r j)) :
    B (∑ i ∈ s, r i) (∑ i ∈ s, r i) = 0 := by
  have entries : ∀ i ∈ s, ∀ j ∈ s, B (r i) (r j) = 0 := by
    intro i hi j hj
    by_cases eq : i = j
    · subst j
      exact zero i hi
    · exact orthogonal B symm _ _ (zero i hi) (zero j hj)
        (hp i hi j hj eq) (hm i hi j hj eq)
  rw [map_sum]
  apply Finset.sum_eq_zero
  intro i hi
  rw [symm, map_sum]
  exact Finset.sum_eq_zero (entries i hi)

/-- A doubled residual gives a strict gap using only integer tests. -/
theorem disjoint (s h : V) (hs : B s s = 0) (hh : 0 < B h h)
    (hd : 0 ≤ B (s+s-h) (s+s-h)) :
    0 < B (s-h) (s-h) := by
  simp only [map_sub, map_add, AddMonoidHom.sub_apply, AddMonoidHom.add_apply] at hd ⊢
  linarith

theorem transfer (u w : V) (hu : B u u = 0)
    (hp : 0 ≤ B (u+w) (u+w)) (hm : 0 ≤ B (u-w) (u-w)) :
    0 ≤ B w w := by
  simp only [map_sub, map_add, AddMonoidHom.sub_apply, AddMonoidHom.add_apply] at hp hm
  linarith

/-- The flag dominates all terminal diagonals on its exposing face. -/
theorem dominant (symm : ∀ x y, B x y = B y x) (x h : V)
    (hxh : B x x = B x h) (hs : 0 ≤ B (x-h) (x-h)) :
    B x x ≤ B h h := by
  simp only [map_sub, AddMonoidHom.sub_apply] at hs
  linarith [symm x h]

#print axioms orthogonal
#print axioms nullSum
#print axioms disjoint
#print axioms transfer
#print axioms dominant

end DeepFlag
