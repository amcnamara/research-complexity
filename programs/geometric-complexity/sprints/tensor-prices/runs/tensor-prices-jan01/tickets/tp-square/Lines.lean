import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebraic steps for the real tag construction. -/
namespace RowLines
open Finset

theorem node_norm (a b p : ℝ) :
    let e := (1 - a^2) + a^2*(1 - b^2) + (a*b-p)*(a*b+p)
    (p^2 + e = 1) ∧ (p + (1-p)^2 / 2 + e / 2 = 1) := by
  constructor <;> ring

theorem anchor {I : Type} [Fintype I] (v : I → ℝ) (o : I) (d : ℝ)
    (hn : (∑ i, v i ^ 2) = d * v o ^ 2) (hz : v o = 0) (i : I) :
    v i = 0 := by
  have h : v i ^ 2 ≤ ∑ j, v j ^ 2 :=
    single_le_sum (f := fun j => v j ^ 2) (fun j _ => sq_nonneg _) (mem_univ i)
  rw [hn, hz] at h
  nlinarith

/-- The same bit labels must be used in every nonzero exterior block. -/
theorem labels {I B : Type} (a : I → ℝ) (bit : I → B → ℝ)
    (h : ∀ i j b, (a i * bit i b) * a j = (a j * bit j b) * a i)
    {i j : I} (hi : a i ≠ 0) (hj : a j ≠ 0) : bit i = bit j := by
  funext b
  apply mul_left_cancel₀ (mul_ne_zero hi hj)
  calc
    _ = (a i * bit i b) * a j := by ring
    _ = (a j * bit j b) * a i := h i j b
    _ = _ := by ring

/-- Once the bits are known, the homogeneous multiplication equation
    forces the value of a new component with nonzero reference a. -/
theorem product (a x y z : ℝ) (ha : a ≠ 0) (h : a*z = (a*x)*(a*y)) :
    z = a * (x*y) := by
  apply mul_left_cancel₀ ha
  rw [h]
  ring

/-- Every directed edge compares two scaled coordinates with the one
    row at the recovered word. Connectedness propagates the same scalar. -/
theorem connected {I : Type} (E : I → I → Prop) (o : I)
    (reach : ∀ i, Relation.ReflTransGen E o i)
    (a z : I → ℝ) (hn : ∀ i, z i ≠ 0)
    (h : ∀ i j, E i j → (a i * z j) * a i = (a i * z i) * a j)
    (ho : a o ≠ 0) :
    ∃ c : ℝ, c ≠ 0 ∧ ∀ j, a j = c * z j := by
  refine ⟨a o / z o, div_ne_zero ho (hn o), ?_⟩
  intro j
  induction reach j with
  | refl => exact (div_mul_cancel₀ _ (hn o)).symm
  | @tail i j _ edge ih =>
    have hi : a i ≠ 0 := ih.symm ▸ mul_ne_zero (div_ne_zero ho (hn o)) (hn i)
    apply mul_left_cancel₀ (mul_ne_zero hi (hn i))
    calc
      _ = (a i * z j) * a i := (h i j edge).symm
      _ = (a i * z j) * (a o / z o * z i) :=
        congrArg (fun x => a i * z j * x) ih
      _ = _ := by ring

#print axioms node_norm
#print axioms anchor
#print axioms labels
#print axioms product
#print axioms connected
end RowLines
