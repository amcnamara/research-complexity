import Restore
import Mixture

/-!
Adapt the finite-seed argument of sb-reread/Mixture.lean at
c3d5a28b33a7af5513a99d3e753a6229c2467d1d to the new row count.
-/

namespace CappedReread
open Finset Real FullRead Adaptive TableChoice Reread

noncomputable def size (n k w : ℕ) := Fintype.card (Report n (rows (n^2) k w))
variable {n k : ℕ} {S R : Type} [Fintype S] [Fintype R]

theorem fixed_score (hn : 0 < n) (M : Machine n S) (quota : M.budget) (cap : M.limited k) :
    6 * total M - (2:ℝ)^n ≤ 18 * log (size n k (Fintype.card S)) := by
  classical
  letI : Nonempty (Fin n) := ⟨⟨0,hn⟩⟩
  choose B hB using M.encode_runs hn quota cap
  let g := score B (decode (n^2))
  have e := energy B (decode (n^2))
  change (∑ a, g a ^ 2) ≤ 2 * log (size n k (Fintype.card S)) at e
  have identity : total M = ∑ a, g a := by
    unfold total
    simp only [g, score, hB]
  have h : (∑ a, (6 * g a - 1)) ≤ 9 * ∑ a, g a ^ 2 := by
    rw [Finset.mul_sum]
    refine sum_le_sum fun a _ => ?_
    linarith only [sq_nonneg (3 * g a - 1)]
  rw [sum_sub_distrib, ← Finset.mul_sum, sum_const, card_univ, nsmul_eq_mul,
    mul_one, ← identity] at h
  simp only [Addr,Fintype.card_fun,Fintype.card_bool,Fintype.card_fin,
    Nat.cast_pow,Nat.cast_ofNat] at h
  linarith only [h,e]

/-- Uniform diagonal success at least two thirds suffices. -/
theorem average_bound (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (quota : ∀ r, (M r).budget)
    (cap : ∀ r, (M r).limited k) (good : average M p) :
    (2:ℝ)^n ≤ 18 * log (size n k (Fintype.card S)) := by
  have b := sum_le_sum (s := univ) (fun r _ =>
    mul_le_mul_of_nonneg_left (fixed_score hn (M r) (quota r) (cap r)) (hp r))
  simp_rw [mul_sub, mul_left_comm (p _) (6:ℝ)] at b
  rw [sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, unit, one_mul,
    ← Finset.sum_mul, unit, one_mul] at b
  unfold average at good
  linarith only [good,b]

#print axioms average_bound
end CappedReread
