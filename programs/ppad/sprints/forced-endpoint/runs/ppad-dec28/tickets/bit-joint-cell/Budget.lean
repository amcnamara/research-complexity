import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Support costs in rank.md (8)-(9). The vectors in s are the binary q_y.
The argument works over any field. -/
namespace JointBudget
open Finset Submodule Module
variable {I F : Type*} [Field F]

theorem hit (B : Finset (I → F)) (q : I → F)
    (inSpan : q ∈ span F (B : Set (I → F))) (i : I) (nonzero : q i ≠ 0) :
    ∃ b ∈ B, b i ≠ 0 := by
  classical
  by_contra! miss
  apply nonzero
  clear nonzero
  induction inSpan using Submodule.span_induction with
  | mem x h => exact miss x h
  | zero => rfl
  | add x y _ _ hx hy => simp only [Pi.add_apply, hx, hy, add_zero]
  | smul a x _ hx => simp only [Pi.smul_apply, hx, smul_zero]

variable [Fintype I] [DecidableEq F]

def charge (w : I → ℕ) (q : I → F) : ℕ :=
  ∑ i, if q i ≠ 0 then w i else 0

theorem pay (s : Set (I → F)) [Module.Finite F (span F s)]
    (seen : ∀ i, ∃ q ∈ s, q i ≠ 0) (w : I → ℕ) (budget : ℕ)
    (cost : ∀ q ∈ s, charge w q ≤ budget) :
    (∑ i, w i) ≤ budget * finrank F (span F s) := by
  classical
  obtain ⟨B, sub, card, eq, _⟩ := exists_finset_span_eq_linearIndepOn F s
  calc
    (∑ i, w i) ≤ ∑ i, ∑ b ∈ B, if b i ≠ 0 then w i else 0 := by
      refine sum_le_sum fun i _ => ?_
      obtain ⟨q, hq, nz⟩ := seen i
      have mem : q ∈ span F (B : Set (I → F)) := by
        rw [eq]
        exact subset_span hq
      obtain ⟨b, hb, hbi⟩ := hit B q mem i nz
      exact le_trans (le_of_eq (if_pos hbi).symm)
        (single_le_sum (f := fun v => if v i ≠ 0 then w i else 0)
          (fun _ _ => Nat.zero_le _) hb)
    _ = ∑ b ∈ B, charge w b := sum_comm
    _ ≤ ∑ _b ∈ B, budget := sum_le_sum fun b hb => cost b (sub hb)
    _ = _ := by simp [card, Nat.mul_comm]

theorem both (s : Set (I → F)) [Module.Finite F (span F s)]
    (r K : ℕ) (t : I → ℕ)
    (dim : finrank F (span F s) ≤ r+1)
    (seen : ∀ i, ∃ q ∈ s, q i ≠ 0)
    (small : ∀ q ∈ s, charge (fun _ => 1) q ≤ K ∧ charge t q ≤ 4*K) :
    Fintype.card I ≤ K*(r+1) ∧ (∑ i, t i) ≤ 4*K*(r+1) := by
  constructor
  · have h := pay s seen (fun _ => 1) K (fun q hq => (small q hq).1)
    simpa using le_trans h (Nat.mul_le_mul_left K dim)
  · exact le_trans (pay s seen t (4*K) (fun q hq => (small q hq).2))
      (Nat.mul_le_mul_left _ dim)

#print axioms hit
#print axioms pay
#print axioms both
end JointBudget
