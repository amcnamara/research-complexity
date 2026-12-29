import Mathlib.Tactic

namespace Ranks

/-- Count p, actual rank s, indices w,r and auxiliary budget d. -/
def Active (g d p s w r : ℕ) : Prop :=
  w ≤ p ∧ p < w+g ∧ s+w ≤ r+p ∧ r ≤ s+d

/-- A positive test of dependence authorizes the unchanged-rank branch.
    The coverage test is applied only after the branch update. -/
theorem advance {g d p s w r b used inc t : ℕ}
    (old : Active g d p s w r)
    (allowed : inc ≤ used) (enable : used ≤ b) (bit : b ≤ 1)
    (gain : t ≤ s+b)
    (hold : used = 1 → inc = 0 → t = s)
    (live : p+b < w+used+g) (hit : r+inc ≤ t+d) :
    Active g d (p+b) t (w+used) (r+inc) := by
  unfold Active at *
  omega

theorem candidate {g d p s w r b inc t : ℕ}
    (old : Active g d p s w r) (step : inc ≤ 1) (bit : b ≤ 1)
    (mon : s ≤ t) (gain : t ≤ s+b) :
    t ≤ r+inc+g ∧ r+inc ≤ t+d+1 := by
  unfold Active at *
  omega

/-- Separation needs the extra space before checking the new activations. -/
theorem separate {g d x y t : ℕ}
    (hx : t ≤ x+g ∧ x ≤ t+d+1)
    (hy : t ≤ y+g ∧ y ≤ t+d+1)
    (key : x % (g+d+2) = y % (g+d+2)) : x = y := by
  let m := g+d+2
  have ex := Nat.mod_add_div x m
  have ey := Nat.mod_add_div y m
  change x % m = y % m at key
  rcases lt_trichotomy (x / m) (y / m) with h | h | h
  · have hh := Nat.mul_le_mul_left m h
    rw [Nat.mul_succ] at hh
    omega
  · rw [h, key] at ex
    omega
  · have hh := Nat.mul_le_mul_left m h
    rw [Nat.mul_succ] at hh
    omega

/-- f is the allowed random loss and z is the rank on images and auxiliaries. -/
theorem small {g d p s w r f z : ℕ} (state : Active g d p s w r)
    (proj : min r s ≤ z + f) : s+d-z < g+d+f := by
  unfold Active at *
  omega

#print axioms advance
#print axioms candidate
#print axioms separate
#print axioms small
end Ranks
