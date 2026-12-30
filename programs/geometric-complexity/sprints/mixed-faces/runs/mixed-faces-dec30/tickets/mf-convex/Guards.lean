import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedPrice

/-- A cap can suppress an arbitrary answer when its sign test is weak. -/
theorem cap {u h b f z : ℝ} (lower : b-h ≤ f) (upper : f ≤ b+h)
    (accurate : h < u → z = f) :
    min z (b-h+max (u-h) 0) ≤ f ∧
    (3*h < u → min z (b-h+max (u-h) 0) = f) := by
  constructor
  · rcases le_or_gt u h with hu | hu
    · refine le_trans (min_le_right _ _) ?_
      rw [max_eq_right (sub_nonpos.mpr hu), add_zero]
      exact lower
    · exact le_trans (min_le_left _ _) (accurate hu).le
  · intro hu
    have h0 : 0 ≤ h := by linarith
    rw [accurate (by linarith)]
    exact min_eq_left (by linarith [le_max_left (u-h) 0])

/-- The region in which neither bank necessarily reaches the full value. -/
theorem guard {u v h b f : ℝ} (upper : f ≤ b+h) (hu : u ≤ 3*h) (hv : v ≤ 3*h) :
    f ≤ b - (u+v)/2 + 4*h := by
  linarith

/-- Assemble both capped answers against the convex guard. -/
theorem assemble {u v h b f x y : ℝ} (lower : b-h ≤ f) (upper : f ≤ b+h)
    (hx : h < u → x = f) (hy : h < v → y = f) :
    let a := b - (u+v)/2 + 4*h
    max a (max (min x (b-h+max (u-h) 0)) (min y (b-h+max (v-h) 0))) = max a f := by
  dsimp only
  obtain ⟨xle,xeq⟩ := cap lower upper hx
  obtain ⟨yle,yeq⟩ := cap lower upper hy
  refine le_antisymm (max_le_max le_rfl (max_le xle yle)) ?_
  refine max_le (le_max_left _ _) ?_
  rcases le_or_gt u (3*h) with hu | hu
  · rcases le_or_gt v (3*h) with hv | hv
    · exact le_trans (guard upper hu hv) (le_max_left _ _)
    · rw [yeq hv]
      exact le_trans (le_max_right _ _) (le_max_right _ _)
  · rw [xeq hu]
    exact le_trans (le_max_left _ _) (le_max_right _ _)

/-- For a fixed subset the selector pair allowance is a convex combination
    up to the common total multiplier k. -/
theorem selector {r k t : ℝ} (bound : r/2 ≤ k) :
    k * max t 0 + r * (min t 0 / 2) = (r/2) * t + (k-r/2) * max t 0 ∧
    0 ≤ k-r/2 := by
  refine ⟨?_, sub_nonneg.mpr bound⟩
  rcases le_total t 0 with ht | ht
  · rw [min_eq_left ht, max_eq_right ht]
    ring
  · rw [min_eq_right ht, max_eq_left ht]
    ring

#print axioms cap
#print axioms guard
#print axioms assemble
#print axioms selector
end MixedPrice
