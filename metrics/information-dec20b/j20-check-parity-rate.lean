import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace EvenCheck

/-- A bounded trajectory of squared-weight ratios cannot
start above the proposed fixed point. -/
theorem squareIterates (f : ℕ → ℝ) (t bound : ℝ)
    (ht : 1 ≤ t) (hu : ∀ k, f k ≤ bound)
    (h : ∀ k, f k ^ 2 ≤ f (k+1) + t^2 - t) :
    f 0 ≤ t := by
  by_contra! hp
  have hd : 0 < f 0 - t := sub_pos.mpr hp
  have grow : ∀ k : ℕ, ((k:ℝ)+1)*(f 0-t) ≤ f k - t := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have hn : 0 ≤ (k:ℝ) := Nat.cast_nonneg k
      have hg : f 0-t ≤ f k - t := by nlinarith [mul_nonneg hn hd.le]
      have hs : 2 * (f k - t) ≤ f (k+1) - t := by
        nlinarith [h k, mul_nonneg (show 0 ≤ f k - t by linarith)
          (show 0 ≤ f k + t - 2 by linarith)]
      rw [Nat.cast_succ]
      linarith
  obtain ⟨k, hk⟩ := exists_nat_gt ((bound-t)/(f 0-t))
  have hk' := (div_lt_iff₀ hd).mp hk
  linarith [grow k, hu k]

/-- Unnormalized mask charges, after clearing the two denominators. -/
theorem clearMass (a b c d : ℝ) (hb : 0 < b) (hd : 0 < d) :
    (a / b)^2 ≤ c / d ↔ a^2*d ≤ c*b^2 := by
  rw [div_pow, div_le_div_iff₀ (pow_pos hb 2) hd]

#print axioms squareIterates
#print axioms clearMass
end EvenCheck
