import PairViews
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! One change of color in the expectation of a sampled score.
The signed function d is the difference of two diagonal probability
masses. The nonnegative weight w restricts the other columns.
The same aggregation rule a is used inside and outside the hypothesis. -/

noncomputable section
open Finset
open scoped BigOperators Classical
namespace PairViews

variable {U I X M : Type} [Fintype U] [Fintype I] [Fintype X]
    [DecidableEq I] [AddCommGroup X]

theorem colorStep (K : Type) [Field K] [Module K X]
    (j : I) (G : U → Set I) (miss : ∀ u, j ∉ G u)
    (w : ArrayOf U I X → ℝ) (pos : ∀ R, 0 ≤ w R)
    (away : ∀ R R', (∀ l, l ≠ j → R l = R' l) → w R = w R')
    (d : (U → X) → ℝ) (ε : ℝ)
    (a : (U → M → Bool) → ℝ)
    (bound : ∀ b : (u : U) → M → ({v : U // v ≠ u} → X) → Bool,
       |∑ x : U → X, d x * a (fun u m => b u m (fun v => x v.val))| ≤ ε)
    (test : (u : U) → M → (domain K u (G u) → I → X) → Bool) :
    |∑ R : ArrayOf U I X, w R * (d (diag j R) *
        a (fun u m => test u m (view u (G u) R)))| ≤
        (∑ R : {R : ArrayOf U I X // diag j R = 0}, w R.val) * ε := by
  let e := splitDiag (X := X) j G miss
  rw [← e.symm.sum_comp, Fintype.sum_prod_type, sum_mul]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun R _ => ?_)
  change |∑ x : U → X, w (change j G R.val x) *
      (d (diag j (change j G R.val x)) *
        a (fun u m => test u m (view u (G u) (change j G R.val x))))| ≤ w R.val * ε
  have same (x : U → X) : w (change j G R.val x) = w R.val :=
    away _ _ (other j G R.val x)
  simp only [same, newDiag j G miss]
  rw [← mul_sum, abs_mul, abs_of_nonneg (pos R.val)]
  apply mul_le_mul_of_nonneg_left _ (pos R.val)
  let b := fun u m => (factor K j G R.val u (test u m)).choose
  have eq (u : U) (m : M) (x : U → X) :
      test u m (view u (G u) (change j G R.val x)) = b u m (fun v => x v.val) :=
    (factor K j G R.val u (test u m)).choose_spec x
  simp only [eq]
  exact bound b

#print axioms colorStep
end PairViews
