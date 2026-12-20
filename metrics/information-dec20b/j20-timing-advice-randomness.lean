import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace AdviceRandomness

/-- For a fixed device and preparation, p is the joint law of all blocks,
w is the late selection law, and success may include extra decoder coins.
Matching each single-block success marginal suffices. -/
theorem selectLate {A B : Type*} (headers : Finset A) (paths : Finset B)
    (p : B → ℝ) (w orig : A → ℝ) (success : A → B → ℝ)
    (marg : ∀ a ∈ headers, ∑ z ∈ paths, p z * success a z = orig a) :
    ∑ z ∈ paths, p z * (∑ a ∈ headers, w a * success a z) =
    ∑ a ∈ headers, w a * orig a := by
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro a ha
  rw [← marg a ha, mul_sum]
  exact sum_congr rfl (fun z _ => mul_left_comm _ _ _)

/-- At most K blocks of M shots, with K at most the ambient length. -/
theorem shots (K M n P : ℕ) (hk : K ≤ n) (hm : M ≤ n ^ P) :
    K * M ≤ n ^ (P+1) := by
  rw [pow_succ, Nat.mul_comm K M]
  exact Nat.mul_le_mul hm hk

/-- The histogram projection inequality has already been used to bound
expected TV by the two summands. Apply the one-eighth cutoff. -/
theorem failure (bias sampling prob : ℝ)
    (hb : bias ≤ 1/64) (hs : sampling ≤ 1/128)
    (hp : prob / 8 ≤ bias + sampling) :
    prob ≤ 3/16 ∧ prob < 1/3 := by
  constructor <;> linarith

#print axioms selectLate
#print axioms shots
#print axioms failure

end AdviceRandomness
