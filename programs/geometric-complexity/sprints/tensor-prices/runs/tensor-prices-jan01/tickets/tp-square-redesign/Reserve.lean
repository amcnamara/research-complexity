import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Reserve
open Polynomial Finset
variable {ι κ : Type} [DecidableEq ι]

noncomputable def factor (y c : ℝ) : ℝ[X] := C y + C c * X

omit [DecidableEq ι] in
theorem degree_bound (s : Finset ι) (y c : ι → ℝ) :
    (∏ i ∈ s, factor (y i) (c i)).natDegree ≤ s.card := by
  apply (natDegree_prod_le s (fun i => factor (y i) (c i))).trans
  calc
    _ ≤ ∑ _i ∈ s, (1 : ℕ) := by
      refine sum_le_sum (fun i _ => ?_)
      unfold factor
      apply (natDegree_add_le _ _).trans
      apply max_le
      · simp
      · apply (natDegree_mul_le (p := C (c i)) (q := X)).trans
        simp
    _ = _ := by simp

theorem one_exception (s : Finset ι) (y c : ι → ℝ) (u : ℝ) :
    eval u (derivative (∏ i ∈ s, factor (y i) (c i))) =
    ∑ i ∈ s, (∏ j ∈ s.erase i, (y j + c j * u)) * c i := by
  let f := fun i => factor (y i) (c i)
  have h : derivative (∏ i ∈ s, f i) =
      ∑ i ∈ s, (∏ j ∈ s.erase i, f j) * derivative (f i) :=
    derivative_prod (s := s.val) (f := f)
  change eval u (derivative (∏ i ∈ s, f i)) = _
  rw [h, eval_finset_sum]
  simp [f, factor, eval_prod, derivative_mul]

/-- A common quadrature exact on derivatives up to the stated product
degree implies the positive compiler identity at the target argument. -/
theorem expansion (s : Finset ι) (nodes : Finset κ) (u w : κ → ℝ) (x : ℝ)
    (rule : ∀ p : ℝ[X], p.natDegree ≤ s.card →
       p.eval x = p.eval 0 + ∑ l ∈ nodes, w l * (derivative p).eval (u l))
    (y c : ι → ℝ) :
    (∏ i ∈ s, (y i + c i * x)) = (∏ i ∈ s, y i) +
      ∑ l ∈ nodes, w l *
        ∑ i ∈ s, (∏ j ∈ s.erase i, (y j + c j * u l)) * c i := by
  have h := rule _ (degree_bound s y c)
  simp only [one_exception] at h
  simpa [eval_prod, factor] using h

theorem target (a b r x : ℝ) (hx : x * (r-1) = r) :
    r*b + x*(a-r*b) = x*(a-b) := by
  linear_combination -b * hx

/-- The last quadrature node alone makes the separating integral negative. -/
theorem obstruction (s : Finset ι) (j : ι) (hj : j ∈ s) (t : ι → ℝ)
    (v : ∀ i ∈ s.erase j, t i = 0) (neg : t j < 0) :
    ∑ i ∈ s, t i < 0 := by
  rw [← add_sum_erase s t hj, sum_eq_zero v, add_zero]
  exact neg

#print axioms degree_bound
#print axioms one_exception
#print axioms expansion
#print axioms target
#print axioms obstruction
end Reserve
