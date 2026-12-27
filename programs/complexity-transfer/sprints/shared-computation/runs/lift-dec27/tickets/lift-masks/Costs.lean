import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Union/intersection accounting for a single letter. Use unnormalized
section masses, so either mixed section or both can be empty. -/
namespace Masks

def s (q : ℚ) := 1 - q^2

lemma sPos {q : ℚ} (lo : 0 < q) (hi : q < 1) : 0 < s q := by
  unfold s
  nlinarith

lemma sLe (q : ℚ) : s q ≤ 1 := sub_le_self _ (sq_nonneg _)

/-- α is the row density; u and i are row union and intersection masses.
y and z are Bob's mixed and constant averages. v,j are the mixed union
and intersection masses. M bounds each rectangle after its prefix cost. -/
theorem combine {q α u i y z v j M : ℚ}
    (lo : 0 < q) (hi : q < 1) (ha : 0 ≤ α) (hu : α ≤ u) (hi' : 0 ≤ i)
    (hy : 0 ≤ y) (hm : 0 ≤ M)
    (row : u+i = 2*α) (mix : v+j = 2*y)
    (const : s q*u*z ≤ M) (both : s q*α*y ≤ M)
    (freeU : u*j ≤ M) (freeI : i*v ≤ M) :
    α*((1-q)*y + q*s q*z) ≤ M := by
  rcases ha.eq_or_lt with h|h
  · rw [← h, zero_mul]
    exact hm
  have up := lt_of_lt_of_le h hu
  have hp : 0 ≤ u-q*α := by nlinarith
  have bound : (1-q)*α*u*y ≤ (u-q*α)*M := by
    rcases le_total u ((1+q)*α) with hs|hs
    · have avg : i*u*y ≤ α*M := by
        linarith only [mul_le_mul_of_nonneg_left freeU hi',
          mul_le_mul_of_nonneg_left freeI up.le,
          congrArg (fun x => i*u*x) mix, congrArg (fun x => x*M) row]
      have cut : (1-q)*α^2 ≤ (u-q*α)*i := by
        rw [show i = 2*α-u by linarith only [row]]
        linarith only [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hs)]
      apply le_of_mul_le_mul_left _ h
      linarith only [mul_le_mul_of_nonneg_right cut (mul_nonneg up.le hy),
        mul_le_mul_of_nonneg_left avg hp]
    · have cut : (1-q)*u ≤ (u-q*α)*s q := by
        unfold s
        linarith only [mul_nonneg (mul_nonneg lo.le (sub_nonneg.mpr hi.le))
          (sub_nonneg.mpr hs)]
      linarith only [mul_le_mul_of_nonneg_right cut (mul_nonneg ha hy),
        mul_le_mul_of_nonneg_left both hp]
  apply le_of_mul_le_mul_left _ up
  linarith only [bound, mul_le_mul_of_nonneg_left const (mul_nonneg lo.le ha)]

end Masks
