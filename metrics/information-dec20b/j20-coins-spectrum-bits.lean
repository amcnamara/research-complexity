import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpectrumBits

/-- A bracket from two different fresh shots, scaled to grid units. -/
theorem bracket (u q y z : ℝ) (yes : q ≤ y) (no : z ≤ q+1)
    (up : y ≤ u+1) (down : u-1 ≤ z) : |q-u| ≤ 2 := by
  rw [abs_le]
  constructor <;> linarith

/-- Price a scan against variation when both grid approximations are good. -/
theorem scan (q p u v b : ℝ) (hq : |q-u| ≤ 2) (hp : |p-v| ≤ 2)
    (bill : b ≤ 2+|q-p|) : b ≤ 6+|u-v| := by
  rw [abs_le] at hq hp
  rcases hq with ⟨hq₁, hq₂⟩
  rcases hp with ⟨hp₁, hp₂⟩
  have bound : |q-p| ≤ 4+|u-v| := by
    rw [abs_le]
    constructor
    · linarith [neg_le_abs (u-v)]
    · linarith [le_abs_self (u-v)]
  linarith

/-- Tail comparison budget after geometric discount, by telescoping. -/
theorem tail (k a b c r : ℝ) (ha : a*(r-1) = r)
    (hb : b*(r-1) = 2*a) (hc : c*(r-1) = a+b) :
    r*(a*k^2+b*k+c) - (a*(k+1)^2+b*(k+1)+c) = r*k^2 := by
  linarith [congrArg (fun x : ℝ => x*k^2) ha, congrArg (fun x : ℝ => x*k) hb]

/-- The fourth power of the Hamming ball estimate is strictly below 2^4. -/
theorem ball : (3:ℝ)*(4/3)^4 < 2^4 := by norm_num

#print axioms bracket
#print axioms scan
#print axioms tail
#print axioms ball
end SpectrumBits
