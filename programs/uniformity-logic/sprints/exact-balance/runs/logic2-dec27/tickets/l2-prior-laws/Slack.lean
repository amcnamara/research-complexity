import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Defs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

/-!
Two uses of the second factorial moment. The additive functional evaluates
tests already multiplied by a fixed observation. Only the displayed evaluations
are used. Pair support, budgets and the identification of unary functions with
ball readings remain external. No positive extension is assumed.
-/
namespace LocalSlack

theorem split {R : Type*} [CommRing R] (h B : R) :
    (2*h-2*B)*(2*h+1-2*B) = 3*(B-h)*(B-h-1) + (B-h)*(B-h+1) := by
  ring

section Transfer

variable {R K I J : Type*} [CommRing R] [AddCommGroup K] [Fintype I] [Fintype J]

/-- Keep the two readings separate until testing each against one unary term.
The constant term can be one of the tests. -/
theorem transfer (L : R →+ K) (S D : R) (f g : I → R) (u : J → R)
    (readings : S-D = ∑ i, (f i - g i))
    (tests : S+D-1 = ∑ j, u j)
    (agree : ∀ i j, L (f i * u j) = L (g i * u j)) :
    L (S*(S-1)) = L (D*(D-1)) := by
  apply sub_eq_zero.mp
  rw [← map_sub, show S*(S-1)-D*(D-1) = (S-D)*(S+D-1) by ring, readings, tests]
  simp only [Finset.sum_mul, Finset.mul_sum, sub_mul, map_sum, map_sub, agree,
    sub_self, Finset.sum_const_zero]

end Transfer

/-- At the level of atoms the mass-times-penalty terms are nonnegative.
The index set contains both singleton and ordered distinct-pair terms. -/
theorem exclusion {K I : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    [Fintype I] (p w : I → K) (hp : ∀ i, 0 ≤ p i) (hw : ∀ i, 0 ≤ w i)
    (hs : (∑ i, p i * w i) ≤ 0) (i : I) (pos : 0 < p i) : w i = 0 := by
  have h : p i * w i ≤ 0 :=
    (Finset.single_le_sum (f := fun j ↦ p j * w j)
      (fun j _ ↦ mul_nonneg (hp j) (hw j)) (Finset.mem_univ i)).trans hs
  exact le_antisymm (le_of_not_gt (fun h' ↦ (not_lt_of_ge h) (mul_pos pos h'))) (hw i)

/-- The perturbation (1, -3, 3, -1) on the count leaves all degree-two
expectations unchanged and moves the ordered-triple count by minus six. -/
theorem perturb {K : Type*} [CommRing K] (a b c d : K) :
    let F := fun t : K ↦ a + b*t + c*t*(t-1) + d*t*(t-1)*(t-2)
    F 0 - 3*F 1 + 3*F 2 - F 3 = -6*d := by
  dsimp
  ring

#print axioms split
#print axioms transfer
#print axioms exclusion
#print axioms perturb

end LocalSlack
