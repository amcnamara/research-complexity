import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace MeanInteraction
open Real Finset

/-- A conditional log probability changing by at most w gives an
inverse-probability change at most w/s. -/
theorem reciprocal (s p q w : ℝ) (hs : 0 < s) (hp : s ≤ p) (hq : s ≤ q)
    (hw : 0 ≤ w) (h : log q - log p ≤ w) : 1/p - 1/q ≤ w/s := by
  have a := hs.trans_le hp
  have b := hs.trans_le hq
  have l := log_le_sub_one_of_pos (div_pos a b)
  rw [log_div a.ne' b.ne'] at l
  calc
    _ = (1 - p/q)/p := by field_simp; exact Or.inl (mul_comm _ _)
    _ ≤ w/p := div_le_div_of_nonneg_right (by linarith) a.le
    _ ≤ w/s := div_le_div_of_nonneg_left hw hs hp

/-- Opposite conditional orientations cost at least 2d in contrast
variation. Even adversarial sign flips are charged to the same w. -/
theorem signedChange (s d p q w u v : ℝ) (hs : 0 < s) (hd : 0 < d)
    (hp : s ≤ p) (hq : s ≤ q) (hw : 0 ≤ w)
    (hlog : |log q - log p| ≤ w)
    (hu : d ≤ |u|) (hv : d ≤ |v|) (gap : |u-v| ≤ 4*w) :
    let e := if 0 ≤ u then (1:ℝ) else -1
    let f := if 0 ≤ v then (1:ℝ) else -1
    |e/p - f/q| ≤ (1+4/d)*w/s := by
  have ha := reciprocal s p q w hs hp hq hw (abs_le.mp hlog).2
  have hb := reciprocal s q p w hs hq hp hw (by linarith [(abs_le.mp hlog).1])
  have a : 1/p ≤ 1/s := one_div_le_one_div_of_le hs hp
  have b : 1/q ≤ 1/s := one_div_le_one_div_of_le hs hq
  have ap := one_div_pos.mpr (hs.trans_le hp)
  have bp := one_div_pos.mpr (hs.trans_le hq)
  have large : w/s ≤ (1+4/d)*w/s := by
    apply div_le_div_of_nonneg_right _ hs.le
    exact le_mul_of_one_le_left hw (le_add_of_nonneg_right (by positivity))
  have flip (h : 2*d ≤ 4*w) : 1/s + 1/s ≤ (1+4/d)*w/s := by
    rw [← add_div]
    apply div_le_div_of_nonneg_right _ hs.le
    rw [add_mul, div_mul_eq_mul_div]
    linarith [(le_div_iff₀ hd).mpr (show 2*d ≤ 4*w from h)]
  dsimp only
  split <;> split <;> rename_i x y
  · exact abs_le.mpr ⟨by linarith, ha.trans large⟩
  · rw [abs_of_nonneg x] at hu
    rw [abs_of_neg (by linarith : v < 0)] at hv
    have hf := flip (by linarith [(abs_le.mp gap).2])
    rw [neg_div]
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  · rw [abs_of_neg (by linarith : u < 0)] at hu
    rw [abs_of_nonneg y] at hv
    have hf := flip (by linarith [(abs_le.mp gap).1])
    rw [neg_div]
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  · rw [neg_div, neg_div]
    exact abs_le.mpr ⟨by linarith, by linarith⟩
/-- The two likelihood signs, after centering at half log cost, contribute
the same exponential moment. This is the step specific to reverse cost. -/
theorem twoSides {I : Type} [Fintype I] (p f : I → ℝ) (L : ℝ)
    (pos : ∑ i, p i * exp (f i) = exp L)
    (neg : ∑ i, p i * exp (-(f i)) = 1) :
    ∑ i, p i * ((exp (f i - L/2) + exp (L/2 - f i))/2) = exp (L/2) := by
  have one (i : I) : p i * ((exp (f i - L/2) + exp (L/2 - f i))/2) =
      (p i * exp (f i)) * (exp (-(L/2))/2) +
      (p i * exp (-(f i))) * (exp (L/2)/2) := by
    rw [sub_eq_add_neg, sub_eq_add_neg, exp_add, exp_add]
    ring
  simp_rw [one]
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, pos, neg, ← mul_div_assoc,
    ← exp_add, show L + -(L/2) = L/2 by ring]
  ring

#print axioms signedChange
#print axioms twoSides
end MeanInteraction
