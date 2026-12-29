import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Counting optimal successes across independent responses to fixed first moves.
The counts below can be *unnormalized*, eliminating null conditional histories. -/

namespace ControlCuts
open Finset

variable {I J U : Type} [Fintype I] [Fintype J] [Fintype U]

/-- Two-block Bellman step. Each continuation may depend on both first replies. -/
theorem round (wins : I → J → Nat) (u : I → Nat) (v : J → Nat) (a b : Nat)
    (cont : ∀ i j, wins i j ≤ u i * v j)
    (left : ∑ i, u i ≤ a) (right : ∑ j, v j ≤ b) :
    ∑ i, ∑ j, wins i j ≤ a*b := by
  calc
    _ ≤ ∑ i, ∑ j, u i * v j :=
      sum_le_sum fun i _ => sum_le_sum fun j _ => cont i j
    _ = (∑ i, u i) * ∑ j, v j := by
      simp_rw [← Finset.mul_sum, ← Finset.sum_mul]
    _ ≤ _ := Nat.mul_le_mul left right

/-- Charge each successful input to its actual direct-answer tape.
No uniformity or independence of the tape itself is needed. -/
theorem advice (wins : U → Nat) (tape : U → I) (guessed : I → U → Nat)
    (credit : ∀ x, wins x ≤ guessed (tape x) x)
    (cap : Nat) (each : ∀ i, ∑ x, guessed i x ≤ cap) :
    ∑ x, wins x ≤ Fintype.card I * cap := by
  calc
    _ ≤ ∑ x, ∑ i, guessed i x := by
      refine sum_le_sum fun x _ => (credit x).trans ?_
      exact single_le_sum (f := fun i => guessed i x)
        (fun _ _ => Nat.zero_le _) (mem_univ _)
    _ = ∑ i, ∑ x, guessed i x := sum_comm
    _ ≤ ∑ _i : I, cap := sum_le_sum fun i _ => each i
    _ = _ := by simp

theorem survivors (t h : Nat) (size : Nat → Nat)
    (init : size 0 = h) (keep : ∀ i, size i ≤ 2 * size (i+1))
    (large : 2^t < h) : 2 ≤ size t := by
  have aux : ∀ i, h ≤ 2^i * size i := by
    intro i
    induction i with
    | zero => simp [init]
    | succ j ih =>
      rw [pow_succ, Nat.mul_assoc]
      exact le_trans ih (Nat.mul_le_mul_left _ (keep j))
  by_contra wrong
  have hm := Nat.mul_le_mul_left (2^t) (show size t ≤ 1 by omega)
  rw [Nat.mul_one] at hm
  exact Nat.not_le.mpr large ((aux t).trans hm)

#print axioms round
#print axioms advice
#print axioms survivors
end ControlCuts
