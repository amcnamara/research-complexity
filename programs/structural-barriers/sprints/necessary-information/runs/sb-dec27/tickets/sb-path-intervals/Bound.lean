import Intervals
import Window
import Linear

/-!
The new slot budget combines the block count with the trivial binary
tree cap. Use the original restricted graph for replay. The score
and logarithm calculations adapt sb-random-width/Random.lean and
Linear.lean at 2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38.
-/

namespace PathIntervals
open Finset Real Adaptive FullRead TableChoice

def quota (n k w : ℕ) := (2*n) * min (2^(2*n)) ((w+(k+1)).choose (k+1))

variable {n k : ℕ} {S R : Type} [Fintype S] [Fintype R]

theorem encode (hn : 0 < n) (M : Machine n S) (fresh : M.Fresh)
    (cap : M.Capped k) (V : FullRead.Table n) :
    ∃ m : Report n (quota n k (Fintype.card S)),
      ∀ a, decode (2*n) m a = M.answer (M.run (diag a V) (len n)) := by
  classical
  let P := M.fixed V
  let A := P.tests (len n) M.initial
  have depth := M.depth_bound V fresh
  have small : A.card ≤ quota n k (Fintype.card S) := by
    unfold quota
    rw [mul_min_of_nonneg _ _ (Nat.zero_le _)]
    refine le_min ?_ ?_
    · exact (P.count depth).trans (Nat.mul_le_mul_left _ (total_le _ _))
    · exact (P.window_count depth (M.blocks_bound V fresh cap)).trans
        (Nat.mul_le_mul_left _ (Nat.sub_le _ _))
  obtain ⟨name,rows,ok⟩ := P.rows_exist M.answer A small ⟨0,hn⟩
  refine ⟨(P.skip M.answer name (len n) M.initial,rows),fun a => ?_⟩
  exact (P.replay M.answer name rows ⟨0,hn⟩ _ _ _ ok depth a).trans
    (M.same_output V a (len n) 0 (by simp))

theorem fixed_score (hn : 0 < n) (M : Machine n S) (fresh : M.Fresh)
    (cap : M.Capped k) :
    6 * total M - (2:ℝ)^n ≤ 18 * log (Fintype.card (Report n (quota n k (Fintype.card S)))) := by
  classical
  letI : Nonempty (Fin n) := ⟨⟨0,hn⟩⟩
  choose B hB using encode hn M fresh cap
  let g := score B (decode (2*n))
  have e := energy B (decode (2*n))
  change (∑ a, g a ^ 2) ≤ 2 * log (Fintype.card (Report n (quota n k (Fintype.card S)))) at e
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
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped k) (good : average M p) :
    (2:ℝ)^n ≤ 18 * log (Fintype.card (Report n (quota n k (Fintype.card S)))) := by
  have b := sum_le_sum (s := univ) (fun r _ =>
    mul_le_mul_of_nonneg_left (fixed_score hn (M r) (fresh r) (cap r)) (hp r))
  simp_rw [mul_sub, mul_left_comm (p _) (6:ℝ)] at b
  rw [sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, unit, one_mul,
    ← Finset.sum_mul, unit, one_mul] at b
  unfold average at good
  linarith only [good,b]

private theorem twice {n : ℕ} (hn : 0 < n) : 2*n ≤ 2^n := by
  change 1 ≤ n at hn
  induction n,hn using Nat.le_induction with
  | base => decide
  | succ n _ ih => rw [pow_succ]; omega

private theorem names {n : ℕ} (hn : 0 < n) (k w : ℕ) :
    quota n k w + 2 ≤ 2^(4*n) := by
  have h : quota n k w ≤ 2^(3*n) := by
    rw [show 3*n = n+2*n by omega, pow_add]
    exact Nat.mul_le_mul (twice hn) (min_le_left _ _)
  have ge : 2^1 ≤ 2^(3*n) := Nat.pow_le_pow_right (by decide) (by omega)
  have step : 2^(3*n+1) ≤ 2^(4*n) := Nat.pow_le_pow_right (by decide) (by omega)
  rw [pow_succ] at step
  omega

private theorem log_bound {x d : ℕ} (hx : 0 < x) (e : x ≤ 2^d) : log x ≤ (d:ℝ) := by
  have a := log_le_log (Nat.cast_pos.mpr hx) (Nat.cast_le (α := ℝ) |>.mpr e)
  rw [Nat.cast_pow,Nat.cast_ofNat,log_pow] at a
  have b : log 2 ≤ 1 := by
    have h := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)
    linarith
  exact a.trans (by simpa using mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) d))

private theorem report_cost {n k : ℕ} (hn : 0 < n) (hk : 1 ≤ k)
    (small : k+2 ≤ 2^(4*n)) :
    log (Fintype.card (Report n k)) ≤ 13 * (n:ℝ) * k := by
  have a := log_bound hn (Nat.lt_two_pow_self.le)
  have b := log_bound (by omega) small
  push_cast at b
  rw [alphabet]
  push_cast
  rw [log_mul (by positivity) (by positivity),log_pow,
    log_mul (by positivity) (by positivity),log_pow]
  have pos : (n:ℝ) ≤ (n:ℝ)*k := by
    simpa using mul_le_mul_of_nonneg_left (show (1:ℝ) ≤ k by exact_mod_cast hk)
      (Nat.cast_nonneg (α := ℝ) n)
  have c := mul_le_mul_of_nonneg_left a (Nat.cast_nonneg (α := ℝ) k)
  have e := mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) k)
  norm_num
  linarith only [b,c,e,pos]

theorem average_count (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped k) (good : average M p) :
    (2:ℝ)^n ≤ 468 * (n:ℝ)^2 * ((Fintype.card S + (k+1)).choose (k+1) : ℝ) := by
  let w := Fintype.card S
  have hk : 1 ≤ quota n k w :=
    Nat.mul_pos (by omega) (lt_min (by positivity) (Nat.choose_pos (by omega)))
  have a := average_bound hn M p hp unit fresh cap good
  have h := a.trans (mul_le_mul_of_nonneg_left
    (report_cost hn hk (names hn k w)) (by norm_num : (0:ℝ) ≤ 18))
  apply h.trans
  have m : (quota n k w : ℝ) ≤ 2 * (n:ℝ) * ((w+(k+1)).choose (k+1) : ℝ) := by
    exact_mod_cast Nat.mul_le_mul_left (2*n) (min_le_right (2^(2*n)) ((w+(k+1)).choose (k+1)))
  refine (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left m (by positivity : (0:ℝ) ≤ 13*n))
    (by norm_num : (0:ℝ) ≤ 18)).trans ?_
  unfold w
  exact le_of_eq (by ring)

theorem pointwise_count (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped k) (good : pointwise M p) :
    (2:ℝ)^n ≤ 468 * (n:ℝ)^2 * ((Fintype.card S + (k+1)).choose (k+1) : ℝ) :=
  average_count hn M p hp unit fresh cap (pointwise_average unit good)

#print axioms encode
#print axioms average_count
#print axioms pointwise_count
end PathIntervals
