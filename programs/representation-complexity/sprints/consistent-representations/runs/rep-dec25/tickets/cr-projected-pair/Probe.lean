import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Interpolation without ever using an activated segment twice. -/
namespace Probe
open Finset Polynomial
variable {F : Type*} [Field F] {ι : Type*} [DecidableEq ι]
variable {W : Type*}

/-- A linear identity on simultaneous settings of distinct segments
    implies the corresponding identity on products of coefficients.
    The same weights must work on every one of those settings. -/
theorem distinct
    (T : Finset ι) (z : ι → F) (hz : Set.InjOn z T)
    (U : Finset W) (P : W → F[X]) (D : ℕ)
    (degree : ∀ w ∈ U, (P w).natDegree ≤ D)
    (c : W → F) (j : List ℕ)
    (room : D + j.length ≤ T.card)
    (eqn : ∀ S : Finset ι, S ⊆ T → S.card = j.length →
      ∑ w ∈ U, c w * ∏ i ∈ S, (P w).eval (z i) = 0) :
    ∑ w ∈ U, c w * (j.map fun k => (P w).coeff k).prod = 0 := by
  induction j generalizing c T with
  | nil =>
    simpa using eqn ∅ (empty_subset _) rfl
  | cons a j ih =>
    have row (S : Finset ι) (sub : S ⊆ T) (cardS : S.card = j.length) :
        ∑ w ∈ U, (c w * (P w).coeff a) * ∏ i ∈ S, (P w).eval (z i) = 0 := by
      let A (w : W) := c w * ∏ i ∈ S, (P w).eval (z i)
      let R : F[X] := ∑ w ∈ U, C (A w) * P w
      have degR : R.natDegree ≤ D := by
        refine natDegree_sum_le_of_forall_le U _ ?_
        intro w hw
        exact (natDegree_C_mul_le _ _).trans (degree w hw)
      have size : D < (T \ S).card := by
        rw [card_sdiff sub, cardS]
        simp only [List.length_cons] at room
        omega
      have ev (i : ι) (hi : i ∈ T \ S) : R.eval (z i) = 0 := by
        obtain ⟨it, is⟩ := mem_sdiff.mp hi
        have test := eqn (insert i S) (insert_subset it sub)
          (by rw [card_insert_of_not_mem is, cardS, List.length_cons])
        simp only [R, eval_finset_sum, eval_mul, eval_C, A]
        simp_rw [prod_insert is] at test
        convert test using 1
        apply sum_congr rfl
        intro w _
        ring
      have rz : R = 0 := Polynomial.eq_zero_of_degree_lt_of_eval_index_eq_zero (T \ S)
        (hz.mono (show (↑(T \ S) : Set ι) ⊆ ↑T from fun _ h => (mem_sdiff.mp h).1))
        (degree_le_natDegree.trans_lt (WithBot.coe_lt_coe.mpr (degR.trans_lt size))) ev
      have zero := congrArg (fun f : F[X] => f.coeff a) rz
      simp only [R, finset_sum_coeff, coeff_C_mul, A, coeff_zero] at zero
      convert zero using 1
      apply sum_congr rfl
      intro w _
      ring
    have smaller := ih T hz (fun w => c w * (P w).coeff a)
      (by simp only [List.length_cons] at room; omega) row
    simpa only [List.map_cons, List.prod_cons, mul_assoc] using smaller

#print axioms distinct
end Probe
