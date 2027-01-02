import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleCascade

/-- A change in an input to a positive part perturbs its average
by at most the absolute change. The lower bounds on b are obtained
by averaging the individual inequalities for the positive part. -/
theorem change (b x r d : ℝ) (h : 0 ≤ b) (hl : x+r ≤ b)
    (hd : |r| ≤ d) :
    let u := b - max 0 x
    (-d) ≤ u ∧ |u| ≤ u + 2*d ∧
      max 0 (-u) + max 0 (r-u) ≤ 3*d := by
  dsimp
  rcases abs_le.mp hd with ⟨hr, hr'⟩
  have hn : 0 ≤ d := le_trans (abs_nonneg _) hd
  have hb : max 0 x ≤ b+d := max_le (by linarith) (by linarith)
  refine ⟨by linarith, abs_le.mpr ⟨by linarith, by linarith⟩, ?_⟩
  have ha : max 0 (-(b - max 0 x)) ≤ d := max_le hn (by linarith)
  have hc : max 0 (r-(b - max 0 x)) ≤ 2*d :=
    max_le (by linarith) (by linarith)
  linarith

/-- The two old slacks for an absolute value, sharing downstream slope z.
At a saturated endpoint exactly one coefficient is zero. -/
theorem dual (B v w : ℝ) (h : |v| ≤ B) :
    0 ≤ (B-v)/2 ∧ 0 ≤ (B+v)/2 ∧
    B*|w|-v*w = (B-v)/2*(|w|+w) + (B+v)/2*(|w|-w) := by
  obtain ⟨h1, h2⟩ := abs_le.mp h
  exact ⟨by linarith, by linarith, by ring⟩

/-- Sum of normalized increases versus total support drop.
S is weighted absolute change and E accounts for earlier signals. -/
theorem budget (T C K S E D R : ℝ)
    (ht : 0 < T) (h : 2*C ≤ T) (hc : 0 ≤ C) (hk : 0 ≤ K)
    (he : T*E ≤ C*S) (hd : S ≤ D + 2*E)
    (hr : T*R ≤ 6*(T*E) + K*S) :
    (T-2*C)*R ≤ (6*C+K)*D := by
  have h1 : (T-2*C)*S ≤ T*D := by
    linarith [mul_le_mul_of_nonneg_left hd ht.le]
  have h2 : T*R ≤ (6*C+K)*S := by linarith
  apply le_of_mul_le_mul_left _ ht
  linarith [mul_le_mul_of_nonneg_left h1 (show 0 ≤ 6*C+K by linarith),
      mul_le_mul_of_nonneg_left h2 (sub_nonneg.mpr h)]

#print axioms change
#print axioms dual
#print axioms budget
end TripleCascade
