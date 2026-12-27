import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Field.ZMod

/-! Rank and density accounting for the restrictions in proof.md.
The old space V is projected by the surviving coordinate readouts q. -/
namespace DenseRounds

open Module Submodule
local notation "K" => ZMod 2

section
variable {V I : Type*} [AddCommGroup V] [Module K V] [FiniteDimensional K V]

theorem kept (q : I → Dual K V) :
    finrank K (span K (Set.range q)) + finrank K (LinearMap.ker (LinearMap.pi q)) =
      finrank K V := by
  have same : (span K (Set.range q)).dualCoannihilator = LinearMap.ker (LinearMap.pi q) := by
    apply SetLike.coe_injective
    rw [Submodule.coe_dualCoannihilator_span]
    ext v
    simp [LinearMap.mem_ker, funext_iff]
  rw [← same, Subspace.finrank_add_finrank_dualCoannihilator_eq]

/-- A deficient partition of selector rank r loses at least r+1 dimensions. -/
theorem drop (q : I → Dual K V) (r : ℕ)
    (gap : r + finrank K (span K (Set.range q)) < finrank K V) :
    r + 1 ≤ finrank K (LinearMap.ker (LinearMap.pi q)) := by
  have h := kept q
  omega

open scoped Classical in
/-- q reads all surviving edges at the end of a round. The failed attempt
indicator is computed after all further projections in this round. -/
theorem adjoin [Fintype I] (q : I → Dual K V) (z : I → K) :
    let U := LinearMap.range (LinearMap.pi q)
    finrank K (U ⊔ span K {z} : Subspace K (I → K)) +
      finrank K (LinearMap.ker (LinearMap.pi q)) +
        (if z ∈ U then 1 else 0) = finrank K V + 1 := by
  intro U
  have h : finrank K U + finrank K (LinearMap.ker (LinearMap.pi q)) = finrank K V :=
    LinearMap.finrank_range_add_finrank_ker _
  by_cases hz : z ∈ U
  · rw [if_pos hz, sup_eq_left.mpr ((span_singleton_le_iff_mem z U).mpr hz), h]
  · have nz : z ≠ 0 := fun e => hz (e.symm ▸ U.zero_mem)
    have sum := Submodule.finrank_sup_add_finrank_inf_eq U (span K {z})
    rw [(disjoint_span_singleton_of_not_mem hz).eq_bot, finrank_bot,
      add_zero, finrank_span_singleton nz] at sum
    rw [sum, if_neg hz]
    omega

end

/-- The seven entries are old and new dimension, old and new floored
fourfold deficiency, all addresses fixed, old dimensions lost and
failed attempts. A round uses r bits in selector fixings and fixes
a further addresses during the density repairs. -/
inductive Run : ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → Prop where
  | stop (l D : ℕ) : Run l l D D 0 0 0
  | step {l m n D E F r a d f A B C : ℕ}
      (rank : m + d + f = l + 1)
      (cost : r + m ≤ l + 1)
      (density : E + a ≤ D + 4 + 4*r)
      (tail : Run m n E F A B C) :
      Run l n D F (1+a+A) (d+B) (f+C)

theorem account {l n D F A B C : ℕ} (run : Run l n D F A B C) :
    A + F + 5*l ≤ D + 5*n + 9*(B+C) := by
  induction run with
  | stop => omega
  | step => omega

theorem total {n F A B C b t : ℕ} (run : Run 0 n 0 F A B C)
    (marks : n + B ≤ b) (failed : C ≤ t) : A ≤ 9*(b+t) := by
  have h := account run
  omega

#print axioms kept
#print axioms drop
#print axioms adjoin
#print axioms total

end DenseRounds
