import Mathlib.Tactic

namespace Live

def enabled (a p tail w : ℕ) : Prop := w ≤ p ∧ a ≤ w + tail

theorem between {a g p tail w : ℕ} (endpoints : p + tail < a + g)
    (live : enabled a p tail w) : w ≤ p ∧ p < w + g := by
  unfold enabled at live
  omega

theorem uniq {g x y : ℕ} (small : x ≤ y + g) (other : y ≤ x + g)
    (same : x % (g + 1) = y % (g + 1)) : x = y := by
  have ex := Nat.mod_add_div x (g+1)
  have ey := Nat.mod_add_div y (g+1)
  rcases lt_trichotomy (x / (g+1)) (y / (g+1)) with h | h | h
  · have hh := Nat.mul_le_mul_left (g+1) h
    rw [Nat.mul_succ] at hh
    omega
  · rw [h, same] at ex
    omega
  · have hh := Nat.mul_le_mul_left (g+1) h
    rw [Nat.mul_succ] at hh
    omega

/-- At a live new destination, neither skip nor inclusion can pull in a
    different older count from the same residue slot. -/
theorem route {a g p tail bit w u step : ℕ} (b : bit ≤ 1)
    (endpoints : p + bit + tail < a + g)
    (new : enabled a (p+bit) tail w) (old : enabled a p (bit+tail) u)
    (legal : step ≤ bit) (pos : step ≤ w)
    (key : u % (g+1) = (w-step) % (g+1)) : u + step = w := by
  have h := between endpoints new
  have j := between (show p + (bit+tail) < a + g by omega) old
  have := uniq (g := g) (x := u) (y := w-step) (by omega) (by omega) key
  omega

theorem true_path {a p tail bit : ℕ} (lower : a ≤ p + bit + tail) :
    enabled a p (bit+tail) p ∧ enabled a (p+bit) tail (p+bit) := by
  unfold enabled
  omega

/-- Modulus g loses a whole row block in the skip branch. -/
theorem wrap {g : ℕ} (pos : 0 < g) :
    enabled 1 (g-1) 1 0 ∧ enabled 1 g 0 g ∧ 0 % g = g % g ∧ g ≠ 0 := by
  simp [enabled, pos.ne']
  omega

theorem row {w k : ℕ} : w - k = w - 1 - k ∨ w - k = w - 1 - k + 1 := by omega

#print axioms between
#print axioms uniq
#print axioms route
#print axioms true_path
#print axioms wrap
#print axioms row
end Live
