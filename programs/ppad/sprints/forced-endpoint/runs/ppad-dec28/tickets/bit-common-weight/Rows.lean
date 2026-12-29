import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Tactic

namespace Common.Rows
open Finset
open scoped Classical

/-- For a fixed column dictionary, at most dimension times L rows
    have a witness nonzero on their diagonal but on at most L columns.
    The rows need not be chosen by the same test. -/
theorem rare {K X V : Type} [Field K] [Fintype X]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (test : X → V →ₗ[K] K) (L : ℕ) (A : Finset X)
    (witness : ∀ x ∈ A, ∃ v, test x v ≠ 0 ∧
      (univ.filter fun y => test y v ≠ 0).card ≤ L) :
    A.card ≤ Module.finrank K V * L := by
  choose row nz small using (fun x : A => witness x x.property)
  obtain ⟨B,sel,inj,span,li⟩ := exists_linearIndependent' K row
  letI := Fintype.ofInjective sel inj
  let seen : B → Finset X := fun i => univ.filter (fun y => test y (row (sel i)) ≠ 0)
  have cover : A ⊆ univ.biUnion seen := by
    intro x hx
    by_contra miss
    have vanish : Submodule.span K (Set.range (row ∘ sel)) ≤ LinearMap.ker (test x) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨i,rfl⟩
      apply LinearMap.mem_ker.mpr
      by_contra h
      exact miss (mem_biUnion.mpr ⟨i,mem_univ _,mem_filter.mpr ⟨mem_univ _,h⟩⟩)
    rw [span] at vanish
    exact nz ⟨x,hx⟩ (LinearMap.mem_ker.mp
      (vanish (Submodule.subset_span (Set.mem_range_self (f := row) ⟨x,hx⟩))))
  calc
    A.card ≤ (univ.biUnion seen).card := card_le_card cover
    _ ≤ ∑ i, (seen i).card := card_biUnion_le
    _ ≤ ∑ _i : B, L := sum_le_sum fun i _ => small (sel i)
    _ ≤ Module.finrank K V * L := by
      rw [sum_const,card_univ,smul_eq_mul]
      exact Nat.mul_le_mul_right _ li.fintype_card_le_finrank

/-- An odd-integer lift on a diagonal and an even lift on an
    off-diagonal cannot agree as integers. If they agree modulo
    p, the magnitude of the difference is at least p. -/
theorem gap (d z : ℤ) (p : ℕ) (odd : d % 2 = 1) (even : z % 2 = 0)
    (same : (p : ℤ) ∣ z - d) : p ≤ (z - d).natAbs := by
  exact Nat.le_of_dvd (by omega) (by simpa using Int.natAbs_dvd_natAbs.mpr same)

#print axioms rare
#print axioms gap
end Common.Rows
