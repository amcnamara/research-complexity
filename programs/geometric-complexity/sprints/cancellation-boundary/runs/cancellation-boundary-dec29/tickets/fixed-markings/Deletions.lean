import Mathlib.Data.ZMod.Basic
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Tactic.Ring

/-! Isometries for charts missing a column over Z/121. -/
namespace FixedMarks

abbrev R := ZMod 121
variable {V : Type} [AddCommGroup V] [Module R V]

theorem squareZero : (11 : R) * 11 = 0 := by decide

/-- A change of a parameter on one slot acts by the same translation on
all its alternative columns. The parameter 1 + 11x has inverse 1 - 11x. -/
theorem units (x y : R) :
    (1 + 11*x) * (1 - 11*x) = 1 ∧
    (1 + 11*x) * (1 - 11*y) = 1 + 11*(x-y) := by
  have h (a b : R) : (1 + 11*a) * (1 - 11*b) = 1 + 11*(a-b) := by
    calc
      _ = 1 + 11*(a-b) - (11 * 11) * (a*b) := by ring
      _ = _ := by rw [squareZero, zero_mul, sub_zero]
  exact ⟨by rw [h, sub_self, mul_zero, add_zero], h x y⟩

def step (f : V →ₗ[R] V) (x : V) := x + (11 : R) • f x

theorem stepInverse (f : V →ₗ[R] V) (x : V) :
    step (-f) (step f x) = x ∧ step f (step (-f) x) = x := by
  have h (g : V →ₗ[R] V) : step (-g) (step g x) = x := by
    simp only [step, LinearMap.neg_apply, map_add, map_smul, smul_neg, smul_add,
      smul_smul, squareZero, zero_smul, neg_zero, add_zero, add_neg_cancel_right]
  exact ⟨h f, by simpa only [neg_neg] using h (-f)⟩

theorem stepFixes (f : V →ₗ[R] V) (x : V) :
    step f ((11 : R) • x) = (11 : R) • x := by
  rw [step, map_smul, smul_smul, squareZero, zero_smul, add_zero]

variable (b : V →ₗ[R] V →ₗ[R] R)

theorem stepIsometry (f : V →ₗ[R] V)
    (h : ∀ x y, b (f x) y = -b x (f y)) (x y : V) :
    b (step f x) (step f y) = b x y := by
  simp only [step, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply,
    smul_eq_mul, mul_add, ← mul_assoc (11 : R) 11, squareZero, zero_mul, add_zero]
  rw [h x y]
  ring

theorem skew (symm : ∀ x y, b x y = b y x) (a t : V →ₗ[R] V)
    (adj : ∀ x y, b (a x) y = b x (t y)) (x y : V) :
    b ((a-t) x) y = -b x ((a-t) y) := by
  simp only [LinearMap.sub_apply, map_sub]
  rw [adj, symm (t x) y, ← adj y x, symm (a y) x]
  ring

theorem acts (a t : V →ₗ[R] V) (x : V) (ht : t x = 0) :
    step (a-t) x = x + (11 : R) • a x := by
  rw [step, LinearMap.sub_apply, ht, sub_zero]

/-- Mappings of shared columns may agree even when the full spans
intersect in additional elements. The discrepancy at the omitted label
is determined by the relation in the source and the target tuple. -/
theorem omitted {I : Type} [Fintype I] (x y : I → V) (c : I → R) (p : I)
    (rel : ∑ i, c i • x i = 0)
    (f : V →ₗ[R] V) (hf : ∀ i, i ≠ p → f (x i) = y i) :
    c p • (f (x p) - y p) = -(∑ i, c i • y i) := by
  classical
  calc
    _ = ∑ i, c i • (f (x i) - y i) := by
      symm
      refine Finset.sum_eq_single p ?_ ?_
      · intro i _ hi
        simp [hf i hi]
      · simp
    _ = _ := by
      simp only [smul_sub, Finset.sum_sub_distrib, ← map_smul, ← map_sum,
        rel, map_zero, zero_sub]

#print axioms squareZero
#print axioms units
#print axioms stepInverse
#print axioms stepFixes
#print axioms stepIsometry
#print axioms skew
#print axioms acts
#print axioms omitted
end FixedMarks
