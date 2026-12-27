import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

/- A binary prefix tree with empty branches removed. At every split,
   put the smaller child on the left and charge its entire mass. -/
namespace DistinctLists
open Real

/-- Total mass, number of occupied leaves, sum of smaller child masses. -/
inductive Splits : ℝ → ℝ → ℝ → Prop
  | leaf {m : ℝ} (hm : 0 < m) : Splits m 1 0
  | join {a b l r x y : ℝ} (left : Splits a l x) (right : Splits b r y)
      (small : a ≤ b) : Splits (a + b) (l + r) (x + y + a)

private theorem potential {m l c : ℝ} (tree : Splits m l c) (s : ℝ) (hs : 0 < s) :
    0 < m ∧ 0 < l ∧
      c * log 2 ≤ m * (log m - log s) - m + l * s := by
  induction tree with
  | @leaf m hm =>
    refine ⟨hm, one_pos, ?_⟩
    have h := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos hs hm)) hm.le
    rw [log_div hs.ne' hm.ne', sub_mul (s / m) 1 m, div_mul_cancel₀ _ hm.ne'] at h
    linarith only [h]
  | @join a b l r x y _ _ small ihl ihr =>
    obtain ⟨ha, hl, hx⟩ := ihl
    obtain ⟨hb, hr, hy⟩ := ihr
    refine ⟨add_pos ha hb, add_pos hl hr, ?_⟩
    have h := log_le_log (mul_pos (by norm_num : (0:ℝ) < 2) ha)
      (show 2 * a ≤ a + b by linarith only [small])
    rw [log_mul (by norm_num) ha.ne'] at h
    have k := log_le_log hb (le_add_of_nonneg_left ha.le)
    linarith only [hx, hy, mul_le_mul_of_nonneg_left h ha.le,
      mul_le_mul_of_nonneg_left k hb.le]

/-- Each crossing pair in a disjoint matching uses one point on the
    smaller side. Apply this bound after summing those capacities. -/
theorem smaller_child_bound {m l c : ℝ} (tree : Splits m l c) :
    c * log 2 ≤ m * log l := by
  obtain ⟨hm, hl, _⟩ := potential tree 1 one_pos
  have h := (potential tree (m / l) (div_pos hm hl)).2.2
  rw [log_div hm.ne' hl.ne', mul_div_cancel₀ _ hl.ne'] at h
  linarith only [h]

#print axioms smaller_child_bound
end DistinctLists
