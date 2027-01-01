import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Pointwise and averaged information charges for a block of labels. -/
namespace GroupSelector
open Real Finset
noncomputable section

/-- After moving one position to the column, its binary divergence pays
    the quadratic term. Here b and c are the means with the bit off/on. -/
theorem move (f F b c : ℝ) (hf : 0 < f) (hF : f ≤ F)
    (hb : 0 < b) (hc : 0 ≤ c) (hcb : c ≤ b) :
    f*b*((1-f/F)*(1-c/b)^2/(8*(f/F))) ≤
    (F-f)*((b+c)/2)*(2*(b/(b+c)-1/2)^2) := by
  have hF' : 0 < F := by linarith
  have hbc : 0 < b+c := by linarith
  calc
    _ = (F-f)*(b-c)^2/(8*b) := by field_simp; ring
    _ ≤ (F-f)*(b-c)^2/(4*(b+c)) := by
      exact div_le_div_of_nonneg_left (mul_nonneg (sub_nonneg.mpr hF) (sq_nonneg _))
        (by positivity) (by linarith)
    _ = _ := by field_simp; ring

/-- Combine row information and the moved column's payment. -/
theorem price (r u a t : ℝ) (hr : 0 < r) (hu : 0 < u) (ha : 0 ≤ a)
    (ha' : a ≤ 1) (ht : 0 < t) :
    1 - 1/(r*u) + a*(log t+7/8) - 8*t/r ≤ log (r*u) + (1-u)*a^2/(8*u) := by
  have hru : 0 < r*u := by positivity
  have base : 1-1/(r*u) ≤ log (r*u) := by
    have k := Real.log_le_sub_one_of_pos (inv_pos.mpr hru)
    rw [Real.log_inv] at k
    rw [one_div]
    linarith
  have h0 : (1-a)-1/(r*u) ≤ (1-a)*log (r*u) := by
    nlinarith [mul_le_mul_of_nonneg_left base (sub_nonneg.mpr ha'),
      mul_nonneg ha (show 0 ≤ 1/(r*u) by positivity)]
  rcases ha.eq_or_lt with e | pos
  · rw [← e]
    simp only [zero_mul, zero_pow (by decide : 2 ≠ 0), mul_zero, zero_div, add_zero]
    exact le_trans (sub_le_self _ (by positivity)) base
  have first := Real.log_le_sub_one_of_pos (show 0 < a/(8*u) by positivity)
  have second := Real.log_le_sub_one_of_pos (show 0 < 8*t/(r*a) by positivity)
  have eq : log (a/(8*u)) + log (8*t/(r*a)) = log t - log (r*u) := by
    rw [← Real.log_mul (by positivity) (by positivity), ← Real.log_div ht.ne' hru.ne']
    congr 1
    field_simp
    ring
  have h1 := mul_le_mul_of_nonneg_left (add_le_add first second) ha
  rw [eq] at h1
  have e1 : a * (a/(8*u) - 1 + (8*t/(r*a) - 1)) =
      (1-u)*a^2/(8*u) + a^2/8 + 8*t/r - 2*a := by field_simp; ring
  rw [e1] at h1
  nlinarith [mul_le_mul_of_nonneg_left ha' ha]

/-- The two inverse-size estimates and the mean gap yield the sparse rate. -/
theorem average {I : Type*} [Fintype I]
    (w r u a : I → ℝ) (q ε : ℝ) (hq : 0 < q) (he : 0 < ε) (large : 1 ≤ q*ε/16)
    (hw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1)
    (hr : ∀ i, 0 < r i) (hu : ∀ i, 0 < u i) (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    (invRow : ∑ i, w i * (1/(r i*u i)) ≤ 1)
    (invSize : ∑ i, w i * (1/r i) ≤ 2/q)
    (gap : ε ≤ ∑ i, w i * a i) :
    ε * (log (q*ε/16)-1/8) ≤
    ∑ i, w i * (log (r i*u i) + (1-u i)*(a i)^2/(8*u i)) := by
  let t := q*ε/16
  have ht : 0 < t := by dsimp [t]; positivity
  have h := Finset.sum_le_sum (s := univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (price (r i) (u i) (a i) t (hr i) (hu i)
      (ha i).1 (ha i).2 ht) (hw i))
  apply le_trans _ h
  have id (i : I) :
      w i * (1-1/(r i*u i) + a i * (log t+7/8) - 8*t/r i) =
      w i - w i * (1/(r i*u i)) + w i*a i*(log t+7/8) - w i*(1/r i)*(8*t) := by ring
  simp_rw [id]
  rw [sum_sub_distrib, sum_add_distrib, sum_sub_distrib, mass, ← Finset.sum_mul, ← Finset.sum_mul]
  have h1 := mul_le_mul_of_nonneg_right gap
    (show 0 ≤ log t+7/8 by linarith [Real.log_nonneg (show 1 ≤ t from large)])
  have h2 := mul_le_mul_of_nonneg_right invSize (show 0 ≤ 8*t by positivity)
  have eq : 2/q*(8*t) = ε := by dsimp [t]; field_simp; ring
  rw [eq] at h2
  change ε * (log t-1/8) ≤ _
  linarith

#print axioms move
#print axioms price
#print axioms average
end
end GroupSelector
