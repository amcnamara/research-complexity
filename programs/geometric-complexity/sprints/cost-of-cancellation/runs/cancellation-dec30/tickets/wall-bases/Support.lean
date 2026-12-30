import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

namespace WallBases

open Module Finset
variable {ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V]

/-- A feasible local representation with strict reduced costs outside its basis
    determines every minimizer, even when some basis coefficients are zero.
    The coordinate maps are the dual basis on the projected block. -/
theorem strictBasis (a : ι → V) (c : ι → ℝ) (p : V →ₗ[ℝ] ℝ)
    (b : Set ι) (coord : ι → V →ₗ[ℝ] ℝ)
    (unit : ∀ i ∈ b, ∀ j ∈ b, i ≠ j → coord i (a j) = 0)
    (diag : ∀ i ∈ b, coord i (a i) = 1)
    (tight : ∀ i ∈ b, p (a i) = c i)
    (strict : ∀ i ∉ b, p (a i) < c i)
    (x y : ι → ℝ) (hx : ∀ i ∉ b, x i = 0) (hy : ∀ i, 0 ≤ y i)
    (eq : ∑ i, y i • a i = ∑ i, x i • a i)
    (opt : ∑ i, y i * c i ≤ ∑ i, x i * c i) :
    y = x := by
  classical
  have dot : ∑ i, y i * p (a i) = ∑ i, x i * p (a i) := by
    simpa only [map_sum, map_smul, smul_eq_mul] using congrArg p eq
  have cs : ∑ i, x i * p (a i) = ∑ i, x i * c i := by
    refine sum_congr rfl ?_
    intro i _
    by_cases h : i ∈ b
    · rw [tight i h]
    · simp [hx i h]
  have off : ∀ i ∉ b, y i = 0 := by
    intro i hi
    by_contra h
    have lt : ∑ j, y j * p (a j) < ∑ j, y j * c j := by
      refine sum_lt_sum ?_ ⟨i, mem_univ i, mul_lt_mul_of_pos_left (strict i hi)
        ((hy i).lt_of_ne (Ne.symm h))⟩
      intro j _
      apply mul_le_mul_of_nonneg_left _ (hy j)
      by_cases hj : j ∈ b
      · exact (tight j hj).le
      · exact (strict j hj).le
    exact (not_lt_of_ge opt) ((dot.trans cs) ▸ lt)
  funext i
  by_cases hi : i ∈ b
  · have read (z : ι → ℝ) (hz : ∀ j ∉ b, z j = 0) :
        coord i (∑ j, z j • a j) = z i := by
      rw [map_sum, sum_eq_single i]
      · rw [map_smul, smul_eq_mul, diag i hi, mul_one]
      · intro j _ hji
        by_cases hj : j ∈ b
        · rw [map_smul, unit i hi j hj (Ne.symm hji), smul_zero]
        · rw [hz j hj, zero_smul, map_zero]
      · simp
    exact (read y off).symm.trans ((congrArg (coord i) eq).trans (read x hx))
  · rw [off i hi, hx i hi]

#print axioms strictBasis


/-- Local changes invisible after quotient can be distinguished by the common
    coordinates once the full active columns used in the record are independent. -/
theorem ambiguity {X H : Type*}
    [AddCommGroup X] [Module ℝ X] [AddCommGroup H] [Module ℝ H]
    [FiniteDimensional ℝ H] (localMap : X →ₗ[ℝ] V) (common : X →ₗ[ℝ] H)
    (ind : Function.Injective (localMap.prod common)) :
    finrank ℝ (LinearMap.ker localMap) ≤ finrank ℝ H := by
  have hi : Function.Injective (common.comp (LinearMap.ker localMap).subtype) := by
    intro x y h
    apply Subtype.ext
    apply ind
    exact Prod.ext ((LinearMap.mem_ker.mp x.property).trans
      (LinearMap.mem_ker.mp y.property).symm) h
  exact LinearMap.finrank_le_finrank_of_injective hi

/-- Every column usable with positive weight is tight at any optimal dual
    certificate. In particular the certificate can belong to another optimum. -/
theorem tightOnUnion (a : ι → V) (c : ι → ℝ) (p : V →ₗ[ℝ] ℝ)
    (dual : ∀ i, p (a i) ≤ c i) (rhs : V) (i : ι)
    (usable : ∃ z : ι → ℝ, (∀ j, 0 ≤ z j) ∧ 0 < z i ∧
      (∑ j, z j • a j) = rhs ∧ (∑ j, z j * c j) = p rhs) :
    p (a i) = c i := by
  obtain ⟨z,hz,hi,eq,opt⟩ := usable
  apply le_antisymm (dual i)
  by_contra! h
  have lt : ∑ j, z j * p (a j) < ∑ j, z j * c j :=
    sum_lt_sum (fun j _ => mul_le_mul_of_nonneg_left (dual j) (hz j))
      ⟨i, mem_univ i, mul_lt_mul_of_pos_left h hi⟩
  have dot : ∑ j, z j * p (a j) = p rhs := by
    simpa only [map_sum, map_smul, smul_eq_mul] using congrArg p eq
  exact (ne_of_lt lt) (dot.trans opt.symm)

#print axioms tightOnUnion
#print axioms ambiguity
end WallBases
