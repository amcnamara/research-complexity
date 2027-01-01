import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith

/- The visible interval identities hold on the support of the whole
   column list even for an enlarged linear space of directions. -/
namespace SplitIntervals
open Finset
variable {ι : Type*} [Fintype ι]

/-- A strictly positive relation (here the constant one) lets us test
    every signed linear relation by nonnegative tests alone. -/
theorem relations (K : Submodule ℝ (ι → ℝ)) (one : (1 : ι → ℝ) ∈ K)
    (r : (ι → ℝ) →ₗ[ℝ] ℝ)
    (positive : ∀ a ∈ K, (∀ i, 0 ≤ a i) → r a = 0) :
    ∀ a ∈ K, r a = 0 := by
  intro a ha
  let M := ∑ i, |a i|
  have lift : ∀ i, 0 ≤ (a + M • (1 : ι → ℝ)) i := by
    intro i
    have le : |a i| ≤ M :=
      single_le_sum (f := fun j => |a j|) (fun j _ => abs_nonneg _) (mem_univ i)
    simp only [Pi.add_apply, Pi.smul_apply, Pi.one_apply, smul_eq_mul, mul_one]
    linarith [neg_le_abs (a i)]
  have hz := positive _ (K.add_mem ha (K.smul_mem M one)) lift
  have h1 := positive _ one (fun _ => zero_le_one)
  rwa [map_add, map_smul, h1, smul_zero, add_zero] at hz

/-- Consecutive nodes can be made zero as a pair without losing
    positivity at any other integer node. -/
theorem paired (t a : ℤ) (h : t ≠ a) (h' : t ≠ a + 1) :
    0 < (t-a)*(t-(a+1)) := by
  rcases lt_or_gt_of_ne h with hlt | hgt
  · exact mul_pos_of_neg_of_neg (by omega) (by omega)
  · exact mul_pos (by omega) (by omega)

/-- If two endpoint choices have the same kernel record, take any
    common nonzero solution. Only its zero evaluations leave a choice. -/
theorem ambiguity (x y : ι → ℝ) (s t : ι → Bool)
    (a : ∀ i, y i = if s i then x i else 0)
    (b : ∀ i, y i = if t i then x i else 0) (d : ℕ)
    (roots : #{i | x i = 0} ≤ d) :
    #{i | s i ≠ t i} ≤ d := by
  refine le_trans (card_le_card ?_) roots
  intro i hi
  simp only [mem_filter, mem_univ, true_and] at hi ⊢
  have e := (a i).symm.trans (b i)
  cases hs : s i <;> cases ht : t i <;> simp_all only [Bool.false_eq_true,
    ↓reduceIte, ne_eq, not_true_eq_false, hs, ht]

#print axioms relations
#print axioms paired
#print axioms ambiguity
end SplitIntervals
