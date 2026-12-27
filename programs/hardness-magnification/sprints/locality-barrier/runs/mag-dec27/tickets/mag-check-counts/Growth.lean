import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Numerical core of the directed ball ordering argument. These lemmas have
no hypothesis about expansion surviving the deletion of a cycle. -/

namespace Counts
open Real

private lemma log_half {y : ℝ} (hy : 0 ≤ y) (hy' : y ≤ 1) :
    y / 2 ≤ log (1 + y) := by
  have hp : 0 < 1 + y := by linarith
  apply le_trans _ (one_sub_inv_le_log_of_pos hp)
  rw [le_sub_comm, inv_le_iff_one_le_mul₀ hp]
  nlinarith [mul_nonneg hy (sub_nonneg.mpr hy')]

private lemma step {b c p a : ℝ} (hb : 0 < b) (hp : 0 < p)
    (h : 0 ≤ log (p / b)) (ha : 0 ≤ a) (hs : a * log (p / b) ≤ 1)
    (grow : a * b * log (p / b) < c - b) :
    log (p / c) ≤ exp (-a / 2) * log (p / b) := by
  have hy := mul_nonneg ha h
  have hb' : 0 < b * (1 + a * log (p / b)) := mul_pos hb (by linarith)
  have hc' : b * (1 + a * log (p / b)) ≤ c := by nlinarith
  have hc := lt_of_lt_of_le hb' hc'
  have hm := log_le_log hb' hc'
  rw [log_mul hb.ne' (by linarith)] at hm
  have hl := log_half hy hs
  have he := mul_le_mul_of_nonneg_right (add_one_le_exp (-a / 2)) h
  rw [log_div hp.ne' hb.ne'] at hm hl he ⊢
  rw [log_div hp.ne' hc.ne']
  linarith

/-- A small ball at the final radius implies a thin next layer at an earlier
radius. Only the displayed bounds on ball sizes are needed. -/
theorem thin (b : ℕ → ℝ) (r : ℕ) (p v a : ℝ)
    (hp : 0 < p) (hpv : p ≤ v) (ha : 0 ≤ a) (ha' : a * log v ≤ 1)
    (hb : ∀ i ≤ r, 1 ≤ b i ∧ b i ≤ 3 * p / 4)
    (deep : exp ((r : ℝ) * (-a / 2)) * log v < log (4 / 3)) :
    ∃ i < r, b (i + 1) - b i ≤ a * b i * log (p / b i) := by
  by_contra bad
  have blo (i : ℕ) (hi : i ≤ r) : 0 < b i := lt_of_lt_of_le zero_lt_one (hb i hi).1
  have high (i : ℕ) (hi : i ≤ r) : log (p / b i) ≤ log v := by
    apply log_le_log (div_pos hp (blo i hi))
    exact le_trans (div_le_self hp.le (hb i hi).1) hpv
  have low (i : ℕ) (hi : i ≤ r) : 4 / 3 ≤ p / b i := by
    apply (le_div_iff₀ (blo i hi)).mpr
    linarith [(hb i hi).2]
  have decay (i : ℕ) (hi : i ≤ r) :
      log (p / b i) ≤ exp ((i : ℝ) * (-a / 2)) * log v := by
    induction i with
    | zero => simpa using high 0 hi
    | succ i ih =>
      have hi' : i < r := hi
      have hir := hi'.le
      have hnon := log_nonneg (show 1 ≤ p / b i by linarith [low i hir])
      have hs := le_trans (mul_le_mul_of_nonneg_left (high i hir) ha) ha'
      have hg : a * b i * log (p / b i) < b (i+1) - b i :=
        lt_of_not_ge fun hn => bad ⟨i, hi', hn⟩
      apply le_trans (step (blo i hir) hp hnon ha hs hg)
      rw [Nat.cast_succ, add_mul, one_mul, exp_add]
      exact (mul_le_mul_of_nonneg_left (ih hir) (exp_pos _).le).trans_eq (by ring)
  exact (not_le.mpr deep) ((log_le_log (by norm_num) (low r le_rfl)).trans (decay r le_rfl))

/-- A sufficient radius criterion. The radius in the reviewed claim uses
a factor four in place of two, with log v greater than one. -/
theorem deep_enough (r : ℕ) (a v : ℝ) (hv : 0 < log v)
    (hr : 2 * log (8 * log v) ≤ (r : ℝ) * a) :
    exp ((r : ℝ) * (-a / 2)) * log v < log (4 / 3) := by
  have hp : 0 < 8 * log v := by positivity
  have hl := one_sub_inv_le_log_of_pos (show (0 : ℝ) < 4 / 3 by norm_num)
  calc
    _ ≤ exp (-log (8 * log v)) * log v := by
      apply mul_le_mul_of_nonneg_right _ hv.le
      apply exp_le_exp.mpr
      linarith
    _ = 1 / 8 := by
      rw [exp_neg, exp_log hp]
      field_simp
      exact mul_comm _ _
    _ < _ := by linarith

/-- Each recursive call records the size and the number of backward edges.
The split hypothesis charges only crossing edges. -/
inductive Charges (B a : ℝ) : ℝ → ℝ → Prop
  | single : Charges B a 1 0
  | split {p b x y z : ℝ} (hb : 0 < b) (hlt : b < p)
      (cross : z ≤ B * (a * b * log (p / b)))
      (left : Charges B a b x) (right : Charges B a (p - b) y) :
      Charges B a p (x + y + z)

theorem budget {B a p e : ℝ} (hB : 0 ≤ B) (ha : 0 ≤ a) (cert : Charges B a p e) :
    e ≤ B * a * (p * log p) := by
  induction cert with
  | single => simp
  | @split p b x y z hb hlt cross _ _ hl hr =>
    have hp := hb.trans hlt
    have hr' : 0 < p - b := sub_pos.mpr hlt
    have bound := log_le_log hr' (show p - b ≤ p by linarith)
    have diff := mul_le_mul_of_nonneg_left bound
      (show 0 ≤ B * a * (p - b) by positivity)
    rw [log_div hp.ne' hb.ne'] at cross
    linarith

/-- One order on the remainder lifts to the original vertex set. At most
two times r edges per packed cycle can have been removed. -/
theorem packed (N r m remaining original removed : ℝ)
    (all_orders : N / 3 ≤ original)
    (small : remaining ≤ N / 12)
    (same_order : original ≤ remaining + removed)
    (lengths : removed ≤ 2 * r * m) :
    N ≤ 8 * r * m := by
  linarith

#print axioms Counts.thin
#print axioms Counts.deep_enough
#print axioms Counts.budget
#print axioms Counts.packed
end Counts
