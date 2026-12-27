import Choice

/-! Restrict the total query to a diagonal distribution after fixing the
public tape. See verify.sh for the exact source of TableChoice. -/

open Finset Real TableChoice
open scoped BigOperators

noncomputable section
namespace TotalQuery

variable {U I M W : Type} [Fintype U] [Fintype I] [Fintype M] [Fintype W]
  [DecidableEq U] [DecidableEq I] [Nonempty U] [Nonempty I] [Nonempty M] [Nonempty W]

def answer (x : U → I) (u : U) (v : I × Unit → Bool) (i : I) : Bool :=
  if x u = i then v (i, ()) else false

/-- Only the observer sees the row. The reader sees the queried index. -/
theorem diagonal (A : (U → I) → M) (B : M → U → (I × Unit → Bool) → W)
    (D : W → I → Bool)
    (good : (Fintype.card U : ℝ) / 3 ≤
      𝔼 x, ∑ u, 𝔼 v, agree (answer x u v (x u)) (D (B (A x) u v) (x u))) :
    (Fintype.card I : ℝ) ≤
      54 * log (Fintype.card W) * exp (3 * (log (Fintype.card M) / Fintype.card U)) := by
  have h := TableChoice.table A B (fun w _ ij => D w ij.1)
    (by simpa [score, answer] using good)
  simpa using h

omit [Nonempty I] [Nonempty M] in
/-- For a single row we pay the number of first messages just once. -/
theorem singleRow (A : I → M) (B : M → (I → Bool) → W) (D : W → I → Bool)
    (good : (1 : ℝ) / 3 ≤ 𝔼 i, 𝔼 v, agree (v i) (D (B (A i) v) i)) :
    (Fintype.card I : ℝ) ≤ 18 * (Fintype.card M : ℝ) * log (Fintype.card W) := by
  let g (m : M) := score (B m) D
  change (1 : ℝ) / 3 ≤ 𝔼 i, g (A i) i at good
  have av := mul_le_mul_of_nonneg_left good (Nat.cast_nonneg (α := ℝ) (Fintype.card I))
  rw [Fintype.card_mul_expect] at av
  have low : (∑ i, (6 * g (A i) i - 1)) ≤ 9 * ∑ i, g (A i) i ^ 2 := by
    rw [Finset.mul_sum]
    refine sum_le_sum fun i _ => ?_
    linarith only [sq_nonneg (3 * g (A i) i - 1)]
  rw [sum_sub_distrib, ← Finset.mul_sum, sum_const, card_univ, nsmul_eq_mul] at low
  have high : ∑ i, g (A i) i ^ 2 ≤ (Fintype.card M : ℝ) * (2 * log (Fintype.card W)) := by
    calc
      _ ≤ ∑ i, ∑ m, g m i ^ 2 := sum_le_sum fun i _ =>
        single_le_sum (f := fun m => g m i ^ 2) (fun _ _ => sq_nonneg _) (mem_univ (A i))
      _ = ∑ m, ∑ i, g m i ^ 2 := sum_comm
      _ ≤ ∑ _m : M, 2 * log (Fintype.card W) := sum_le_sum fun m _ => energy (B m) D
      _ = _ := by simp
  linarith only [low, high, av]

#print axioms diagonal
#print axioms singleRow
end TotalQuery
