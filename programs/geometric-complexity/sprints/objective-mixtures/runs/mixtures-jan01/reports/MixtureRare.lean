import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureRare

-- The loss on a subword, including the mandatory labels, is zero at the center.
theorem blend (t v support baseSupport score baseScore loss : ℝ)
    (hs : baseSupport = baseScore) :
    (1-t)*0 + t*loss +
      (((1-t)*baseSupport+t*support) - ((1-t)*baseScore+t*score)) + v =
      t*(loss+support-score) + v := by
  rw [hs]
  ring

theorem margin (p t q : ℝ) (hp : 19/60 ≤ p) (ht : 0 ≤ t)
    (hc : t ≤ 1/40) (hq : 0 ≤ q) :
    3/10 < (1-t)*p + t*q := by
  have ha : 1-t ≥ 0 := by linarith
  have h := mul_le_mul_of_nonneg_left hp ha
  linarith [mul_nonneg ht hq]

-- At least seven unlisted positions cannot be required.
theorem seven (mass : ℝ) (h : 7 * (7/24) ≤ mass) : 2 < mass := by
  linarith

theorem strictBand (l x u z : ℝ) (hl : l < u)
    (hz : z * (u-l) = u-x) (h0 : 0 < z) (h1 : z < 1) :
    l < x ∧ x < u := by
  constructor
  · nlinarith [mul_pos (sub_pos.mpr h1) (sub_pos.mpr hl)]
  · nlinarith [mul_pos h0 (sub_pos.mpr hl)]

-- A fractional flag can be rounded at one endpoint with its full error allowance.
theorem endpoint (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) :
    (x ≤ min x (1-x) ∧ 0 ≤ x) ∨ (1-x ≤ min x (1-x) ∧ x ≤ 1) := by
  rcases le_total x (1-x) with h | h
  · exact Or.inl ⟨le_min (le_refl _) h,lo⟩
  · exact Or.inr ⟨le_min h (le_refl _),hi⟩

-- One step of summing over deletions.
theorem deletion (n mass pairs : ℝ) :
    n-(n-1)*mass+(n-2)*pairs = (n-2)*(1-mass+pairs)+2-mass := by ring

theorem recover (n mass loss : ℝ) (hn : 2 < n) (hm : 2 ≤ mass)
    (h : 0 ≤ (n-2)*loss+2-mass) : 0 ≤ loss := by
  apply nonneg_of_mul_nonneg_right _ (sub_pos.mpr hn)
  linarith

-- One coefficient in the backward projection, with the signed contribution c.
theorem dominate (a b c e : ℝ) (ha : 1 ≤ a+c) (he : 0 ≤ e) :
    b + e ≤ b + a*e + c*e := by
  linarith [mul_le_mul_of_nonneg_right ha he]

theorem graph (pay t top atVertex : ℝ) (hp : 0 ≤ pay+t-atVertex)
    (ht : t = top) (hv : atVertex = top) : 0 ≤ pay := by linarith

end MixtureRare
