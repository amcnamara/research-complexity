import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
One joint price for every nuisance term. A maximizer for a good request
recovers its bits up to Hamming error. This estimate is pointwise and
uses no independence of the nuisance terms.
-/
namespace Decode
open Finset

noncomputable def score (request actual : Bool) (z : ℝ) : ℝ :=
  (if actual then (if request then (1 + z) else -(1 + z)) else 0) - 8 * z^2

noncomputable def miss (a b : Bool) : ℝ := if a = b then 0 else 1

theorem perBit (r b : Bool) (u v : ℝ) :
    score r b v + miss r b ≤ score r r u + (|u| + 8 * u^2) + 1 / 32 := by
  have pos := sq_nonneg (16 * v + 1)
  have neg := sq_nonneg (16 * v - 1)
  cases r <;> cases b <;> simp [score, miss] <;>
    nlinarith [abs_nonneg u, neg_le_abs u, sq_nonneg v]

variable {I : Type*} (S : Finset I)

noncomputable def value (r b : I → Bool) (z : I → ℝ) : ℝ :=
  ∑ i ∈ S, score (r i) (b i) (z i)

noncomputable def dist (a b : I → Bool) : ℝ := ∑ i ∈ S, miss (a i) (b i)

theorem recover (r b : I → Bool) (u v : I → ℝ)
    (good : ∑ i ∈ S, (|u i| + 8 * (u i)^2) ≤ 5 / 64 * (S.card : ℝ))
    (wins : value S r r u ≤ value S r b v) :
    dist S r b ≤ 7 / 64 * (S.card : ℝ) := by
  have h := sum_le_sum (s := S) (fun i _ => perBit (r i) (b i) (u i) (v i))
  simp only [sum_add_distrib, sum_const, nsmul_eq_mul] at h
  rw [sum_add_distrib] at good
  unfold value at wins
  unfold dist
  linarith

theorem separate (r s b : I → Bool)
    (far : (S.card : ℝ) / 4 < dist S r s)
    (a : dist S r b ≤ 7 / 64 * (S.card : ℝ))
    (c : dist S s b ≤ 7 / 64 * (S.card : ℝ)) : False := by
  have t : dist S r s ≤ dist S r b + dist S s b := by
    unfold dist
    rw [← sum_add_distrib]
    apply sum_le_sum
    intro i _
    cases hr : r i <;> cases hs : s i <;> cases hb : b i <;>
      simp [miss]
  linarith [show (0 : ℝ) ≤ S.card by exact Nat.cast_nonneg _]

#print axioms recover
#print axioms separate
end Decode
