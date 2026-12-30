import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Independent-copy probes for a finite conditional distribution.
Earlier coordinates are constant within each such bucket. -/
namespace WeakOrder.Probes
noncomputable section
open Real Finset
variable {I : Type*} [Fintype I]

def cmp (x y : ℝ) : ℝ := if x < y then -1 else if y < x then 1 else 0

theorem swap (x y : ℝ) : cmp x y = -cmp y x := by
  rcases lt_trichotomy x y with h | h | h
  · simp [cmp, h, not_lt.mpr h.le]
  · simp [cmp, h]
  · simp [cmp, h, not_lt.mpr h.le]

theorem distance (x y : ℝ) : cmp x y * (x-y) = |x-y| := by
  rcases lt_trichotomy x y with h | h | h
  · simp [cmp, h, abs_of_neg (sub_neg.mpr h)]
  · simp [h]
  · simp [cmp, h, not_lt.mpr h.le, abs_of_pos (sub_pos.mpr h)]

def probe (p x : I → ℝ) (i : I) := ∑ j, p j * cmp (x i) (x j)

theorem rangeBound (p x : I → ℝ) (prob : ∑ i, p i = 1) (pos : ∀ i, 0 ≤ p i) (i : I) :
    |probe p x i| ≤ 1 := by
  unfold probe
  refine (abs_sum_le_sum_abs _ _).trans ?_
  rw [← prob]
  apply sum_le_sum
  intro j _
  rw [abs_mul, abs_of_nonneg (pos j)]
  apply mul_le_of_le_one_right (pos j)
  unfold cmp
  split_ifs <;> norm_num

theorem centered (p x : I → ℝ) : ∑ i, p i * probe p x i = 0 := by
  let s := ∑ i, p i * probe p x i
  have anti : s = -s := by
    unfold s probe
    simp only [mul_sum, ← sum_neg_distrib]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [swap (x j) (x i)]
    ring
  change s = 0
  linarith

theorem diagonal (p x : I → ℝ) :
    2 * (∑ i, p i * probe p x i * x i) = ∑ i, ∑ j, p i * p j * |x i - x j| := by
  have exch : (∑ i, ∑ j, p i * p j * cmp (x i) (x j) * x j) =
      -(∑ i, p i * probe p x i * x i) := by
    unfold probe
    simp only [mul_sum, sum_mul, ← sum_neg_distrib]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [swap (x j) (x i)]
    ring
  have e : (∑ i, ∑ j, p i * p j * |x i - x j|) =
      (∑ i, p i * probe p x i * x i) - ∑ i, ∑ j, p i * p j * cmp (x i) (x j) * x j := by
    unfold probe
    simp only [mul_sum, sum_mul, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [← distance]
    ring
  rw [e, exch]
  ring

/-- Use the law on its support. A comparison distribution can have
additional mass outside that support, e.g. on all integers. -/
theorem entropy (p cost : I → ℝ) (Z : ℝ) (pos : ∀ i, 0 < p i) (prob : ∑ i, p i = 1)
    (zp : 0 < Z) (mass : (∑ i, exp (-cost i)) ≤ Z) :
    -(∑ i, p i * log (p i)) ≤ log Z + ∑ i, p i * cost i := by
  have entry (i : I) :
      p i * (-cost i - log Z - log (p i) + 1) ≤ exp (-cost i) * Z⁻¹ := by
    have h := mul_le_mul_of_nonneg_left
      (add_one_le_exp (-cost i - log Z - log (p i))) (pos i).le
    rw [exp_sub, exp_sub, exp_log zp, exp_log (pos i), mul_div_cancel₀ _ (pos i).ne'] at h
    simpa only [div_eq_mul_inv] using h
  have all := sum_le_sum (s := univ) fun i _ => entry i
  simp only [mul_add, mul_sub, mul_neg, mul_one, sum_add_distrib, sum_sub_distrib,
    sum_neg_distrib, ← sum_mul, prob, one_mul] at all
  have h := mul_le_mul_of_nonneg_right mass (inv_nonneg.mpr zp.le)
  rw [mul_inv_cancel₀ zp.ne'] at h
  linarith only [all, h]

/-- Apply to the projection along the tilted mean, with log moment
bound at most half its squared norm. Zero row values are allowed. -/
theorem tilt (p F Y : I → ℝ) (m b : ℝ)
    (pos : ∀ i, 0 ≤ p i) (lo : ∀ i, 0 ≤ F i) (hi : ∀ i, F i ≤ 1)
    (pm : 0 < m) (mean : ∑ i, p i * F i = m)
    (moment : ∑ i, p i * exp (Y i) ≤ exp b) :
    (∑ i, p i * F i * Y i) ≤ m * (b - log m) := by
  have entry (i : I) :
      p i * F i * (Y i - b + log m + 1) ≤ (p i * exp (Y i)) * (m / exp b) := by
    have h := mul_le_mul_of_nonneg_left (add_one_le_exp (Y i - b + log m))
      (mul_nonneg (pos i) (lo i))
    rw [exp_add, exp_sub, exp_log pm] at h
    have h' := mul_le_mul_of_nonneg_right (mul_le_of_le_one_right (pos i) (hi i))
      (show 0 ≤ exp (Y i) / exp b * m by positivity)
    exact h.trans (h'.trans_eq (by ring))
  have all := sum_le_sum (s := univ) fun i _ => entry i
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib,
    ← sum_mul, mean] at all
  have h := mul_le_mul_of_nonneg_right moment (show 0 ≤ m / exp b by positivity)
  rw [mul_div_cancel₀ _ (exp_pos b).ne'] at h
  linarith only [all, h]

#print axioms swap
#print axioms distance
#print axioms rangeBound
#print axioms centered
#print axioms diagonal
#print axioms entropy
#print axioms tilt

end
end WeakOrder.Probes
