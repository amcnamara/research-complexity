import Semantic
import Choice

/-!
The score argument of sb-random-width/Random.lean at the new horizon.
Here the semantic report is derived without quotaness or a bound on
inconsistent paths.
Each seed may have its own program, success set and test order.
TableChoice.energy is imported from the pinned Choice.lean.
-/

namespace Reread
open Adaptive
open Finset Real FullRead TableChoice
open scoped BigOperators

noncomputable section

variable {n : ℕ} {S R : Type} [Fintype R]

def alphabetSize (n w : ℕ) := Fintype.card (Report n (slots (n^2) w))

def total (M : Machine n S) : ℝ :=
  ∑ a : Addr n, 𝔼 V : FullRead.Table n,
    agree (V a) (M.answer (M.run (diag a V) (Machine.length n)))

/-- The signed score sums over addresses and averages over tables.
The same seed weights are used on all inputs. -/
def average (M : R → Machine n S) (p : R → ℝ) : Prop :=
  (2:ℝ)^n / 3 ≤ ∑ r, p r * total (M r)

def pointwise (M : R → Machine n S) (p : R → ℝ) : Prop :=
  ∀ z : Input n, 2/3 ≤ ∑ r, p r *
    (if task z = (M r).answer ((M r).run z (Machine.length n)) then (1:ℝ) else 0)

theorem diagonal (a : Addr n) (V : FullRead.Table n) : task (diag a V) = V a := by
  unfold task
  rw [if_pos (show FullRead.row (FullRead.diag a V) false =
    FullRead.row (FullRead.diag a V) true from rfl)]
  rfl

theorem pointwise_average {M : R → Machine n S} {p : R → ℝ}
    (hp : ∑ r, p r = 1) (good : pointwise M p) : average M p := by
  have bias (a : Addr n) (V : FullRead.Table n) :
      (1 : ℝ) / 3 ≤ ∑ r, p r * agree (V a) ((M r).answer ((M r).run (diag a V) (Machine.length n))) := by
    have h := good (diag a V)
    rw [diagonal] at h
    have eq (b : Bool) (r : R) :
        p r * agree (V a) b = 2 * (p r * (if V a = b then (1:ℝ) else 0)) - p r := by
      unfold agree
      split <;> ring
    simp_rw [eq]
    rw [sum_sub_distrib, ← Finset.mul_sum, hp]
    linarith only [h]
  have atIndex (a : Addr n) : (1:ℝ)/3 ≤
      ∑ r, p r * 𝔼 V : FullRead.Table n,
        agree (V a) ((M r).answer ((M r).run (diag a V) (Machine.length n))) := by
    have h := expect_le_expect (s := univ) (fun V _ => bias a V)
    rw [Fintype.expect_const, expect_sum_comm] at h
    simpa only [← Finset.mul_expect] using h
  have h := sum_le_sum (s := univ) (fun i _ => atIndex i)
  rw [sum_const, card_univ, nsmul_eq_mul, sum_comm] at h
  simp_rw [← Finset.mul_sum] at h
  simpa only [average,total,Addr,Fintype.card_fun,Fintype.card_bool,Fintype.card_fin,
    Nat.cast_pow,Nat.cast_ofNat,mul_one_div] using h

variable [Fintype S]

theorem fixed_score (hn : 0 < n) (M : Machine n S) (quota : M.budget) :
    6 * total M - (2:ℝ)^n ≤ 18 * log (alphabetSize n (Fintype.card S)) := by
  classical
  letI : Nonempty (Fin n) := ⟨⟨0,hn⟩⟩
  choose B hB using M.record hn quota
  let g := score B (decode (n^2))
  have e := energy B (decode (n^2))
  change (∑ a, g a ^ 2) ≤ 2 * log (alphabetSize n (Fintype.card S)) at e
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
    (quota : ∀ r, (M r).budget) (good : average M p) :
    (2:ℝ)^n ≤ 18 * log (alphabetSize n (Fintype.card S)) := by
  have b := sum_le_sum (s := univ) (fun r _ =>
    mul_le_mul_of_nonneg_left (fixed_score hn (M r) (quota r)) (hp r))
  simp_rw [mul_sub, mul_left_comm (p _) (6:ℝ)] at b
  rw [sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, unit, one_mul,
    ← Finset.sum_mul, unit, one_mul] at b
  unfold average at good
  linarith only [good,b]

#print axioms pointwise_average
#print axioms average_bound
end
end Reread
