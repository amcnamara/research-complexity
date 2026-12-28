import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith

/-! A rank bin on all ports and a finer width on projected cubes. -/
namespace Spread

/-- A global rank bin bounds the Hamming distance of comparable words. -/
theorem face (p q a b c u w : ℕ) (mono : a ≤ b)
    (lo : u ≤ p + c * a) (hi : q + c * b < u + w) :
    q < p + w := by
  have h := Nat.mul_le_mul_left c mono
  omega

/-- A score with slope c+1 on a cube. Q is a reconstructed word in
the same cube as P and need only lie below the tested negative. -/
theorem cube (p q c offset w : ℕ) (hc : 0 < c) (hw : 0 < w)
    (bound : offset + (c+1)*q < offset + (c+1)*p + w) :
    q ≤ p + (w-1) / c := by
  suffices q - p ≤ (w-1)/c by omega
  apply (Nat.le_div_iff_mul_le hc).mpr
  by_cases h : q ≤ p
  · simp [Nat.sub_eq_zero_of_le h]
  rw [Nat.sub_mul]
  have ht : q * c ≤ p * c + (w-1) := by
    have he : (w-1)+1 = w := by omega
    nlinarith
  omega

/-- Clip the total source weight to the interval obtained after guessing
a lower bound on a second monotone statistic of the entire input. -/
theorem refineWindow (w u t actual localWeight base c : ℤ)
    (hc : 0 < c) (hw : 0 < w)
    (live : actual + c * (base + localWeight) < u + w)
    (guess : t ≤ actual) :
    ((t = actual → u ≤ actual + c * (base + localWeight) → (u-t)/c - base ≤ localWeight) ∧
     localWeight ≤ (u+w-1-t)/c - base) ∧
    0 ≤ (u+w-1-t)/c - (u-t)/c ∧
    (u+w-1-t)/c - (u-t)/c ≤ 1 + (w-1)/c := by
  have hr := Int.emod_nonneg (u-t) (ne_of_gt hc)
  have hs := Int.emod_lt_of_pos (u-t) hc
  have hl := Int.emod_nonneg (u+w-1-t) (ne_of_gt hc)
  have eq := Int.emod_add_ediv (u-t) c
  have er := Int.emod_add_ediv (u+w-1-t) c
  constructor
  · constructor
    · intro h hlow
      apply le_of_mul_le_mul_left _ hc
      nlinarith only [h, hlow, hr, eq]
    · have h1 : base + localWeight ≤ (u+w-1-t)/c := by
        apply (Int.le_ediv_iff_mul_le hc).mpr
        nlinarith only [Int.add_one_le_of_lt live, guess]
      omega
  · constructor
    · have ord : (u-t)/c ≤ (u+w-1-t)/c := Int.ediv_le_ediv hc (by omega)
      omega
    · have h1 : (u+w-1-t)/c - (u-t)/c - 1 ≤ (w-1)/c := by
        apply (Int.le_ediv_iff_mul_le hc).mpr
        nlinarith only [hs, hl, eq, er]
      omega

#print axioms face
#print axioms cube
#print axioms refineWindow
end Spread
