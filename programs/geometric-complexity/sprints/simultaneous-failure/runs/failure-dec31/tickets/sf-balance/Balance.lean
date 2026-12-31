import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Prefix deletion and the row constraints of the signed allocation. -/
namespace Balance

open Finset
noncomputable section

def pref (p : ℕ → ℝ) (n : ℕ) : ℝ := ∑ i ∈ range n, p i

/-- The deletion fills the first cells in the given order. -/
def cut (p : ℕ → ℝ) (δ : ℝ) (i : ℕ) : ℝ :=
  min δ (pref p (i+1)) - min δ (pref p i)

theorem cut_bounds {p : ℕ → ℝ} {δ : ℝ} (hp : ∀ i, 0 ≤ p i) (i : ℕ) :
    0 ≤ cut p δ i ∧ cut p δ i ≤ p i := by
  have hi := hp i
  have hs : pref p (i+1) = pref p i + p i := sum_range_succ _ _
  unfold cut
  constructor
  · exact sub_nonneg.mpr (min_le_min le_rfl (by linarith))
  · rcases le_total δ (pref p i) with h | h
    · rw [min_eq_left h]
      linarith [min_le_left δ (pref p (i+1))]
    · rw [min_eq_right h]
      linarith [min_le_right δ (pref p (i+1))]

theorem cut_pref (p : ℕ → ℝ) {δ : ℝ} (hd : 0 ≤ δ) (n : ℕ) :
    pref (cut p δ) n = min δ (pref p n) := by
  induction n with
  | zero => simp [pref, min_eq_right hd]
  | succ n ih =>
    rw [show pref (cut p δ) (n+1) = pref (cut p δ) n + cut p δ n from
      sum_range_succ _ _, ih, cut]
    ring

/-- A union of deletions retains the bound on every prefix of this order.
The hit measure q already includes the comparison factor. -/
theorem prefix_bound (p q d : ℕ → ℝ) (δ : ℝ) (n : ℕ)
    (hd : 0 ≤ δ) (hq : 0 ≤ pref q n)
    (hgap : pref p n - pref q n ≤ δ)
    (hu : ∀ i < n, cut p δ i ≤ d i) :
    pref (fun i => p i - d i) n ≤ pref q n := by
  have h : pref (cut p δ) n ≤ pref d n :=
    sum_le_sum fun i hi => hu i (mem_range.mp hi)
  rw [cut_pref p hd] at h
  have e : pref (fun i => p i - d i) n = pref p n - pref d n := by
    simp only [pref, sum_sub_distrib]
  rw [e]
  have hmin : pref p n - pref q n ≤ min δ (pref p n) :=
    le_min hgap (by linarith)
  linarith

/-- The fixed point equation is in the fractional deletion mass of the row. -/
theorem row_account (a w : ℝ) (h : w * (1 + 6/5*a) = 1) :
    (11/5:ℝ)*w - 6/5*w*(1-a) = 1 ∧
    6/5*w*(1-a) = 6/5 * (1 - 11/5*(w*a)) ∧
    11/5*(1-w) + 6/5*(1-w*(1-a)) = 2*(6/5)*(11/5)*(w*a) := by
  constructor
  · linarith
  constructor <;> linarith

/-- The order comparison has slack for a relative moment correction. -/
theorem reserve {p q p' q' ε : ℝ} (hq : 0 ≤ q) (hp : p ≤ 7/4*q)
    (hε : 0 ≤ ε) (he : ε ≤ 1/43) (hm : p' ≤ (1+ε)*p)
    (hl : (1-ε)*q ≤ q') :
    6/5*p' ≤ 11/5*q' := by
  have hi := mul_le_mul_of_nonneg_left hp (show 0 ≤ 1+ε by linarith)
  linarith [mul_le_mul_of_nonneg_right he hq]

theorem budget {p q p' q' ε : ℝ} (hp : p ≤ 1) (hq : q ≤ 1)
    (he : 0 ≤ ε) (hw : 11/5*q - 6/5*p = 1)
    (hl : (1-ε)*p ≤ p') (hm : q' ≤ (1+ε)*q) :
    11/5*q' - 6/5*p' ≤ 1 + 17/5*ε := by
  linarith [mul_le_mul_of_nonneg_left hp he, mul_le_mul_of_nonneg_left hq he]

end

#print axioms cut_bounds
#print axioms cut_pref
#print axioms prefix_bound
#print axioms row_account
#print axioms reserve
#print axioms budget
end Balance
