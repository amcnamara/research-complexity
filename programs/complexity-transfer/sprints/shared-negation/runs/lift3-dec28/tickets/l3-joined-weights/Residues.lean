import Mathlib.Data.Nat.Basic

namespace JoinedWeights

/-- 'x' and 'y' are the real counts in the prefix and suffix. -/
def live (a x y w : ℕ) := w ≤ a ∧ w ≤ x ∧ a-w ≤ y

theorem rangeOfCounts {a x y w g : ℕ} (top : x+y < a+g)
    (on : live a x y w) : w ≤ x ∧ x < w+g := by
  unfold live at on
  omega

theorem lowerExact {a x y w : ℕ} (on : live a x y w) (hit : x + y = a) :
    w = x := by unfold live at on; omega

theorem residueUnique {a x y w v g : ℕ}
    (top : x+y < a+g) (one : live a x y w) (two : live a x y v)
    (sameResidue : w % g = v % g) : w = v := by
  obtain ⟨wu,wl⟩ := rangeOfCounts top one
  obtain ⟨vu,vl⟩ := rangeOfCounts top two
  have h₁ := Nat.mod_add_div w g
  have h₂ := Nat.mod_add_div v g
  rcases lt_trichotomy (w/g) (v/g) with h | h | h
  · have t := Nat.mul_le_mul_left g (Nat.succ_le_of_lt h)
    rw [Nat.mul_succ] at t
    omega
  · rw [h] at h₁
    omega
  · have t := Nat.mul_le_mul_left g (Nat.succ_le_of_lt h)
    rw [Nat.mul_succ] at t
    omega

/-- One proof covers the two arcs, with drop 0 or 1.
    The true predecessor count can have a residue larger than the current one. -/
theorem guardedArc {a x y x' y' w v g drop : ℕ}
    (top : x+y < a+g) (previous : x'+y' < a+g)
    (dst : live a x y w) (src : live a x' y' v)
    (residue : v % g = (w-drop) % g)
    (enable : ∃ j, drop ≤ j ∧ j % g = w % g ∧ live a x y j ∧ live a x' y' (j-drop)) :
    drop ≤ w ∧ v+drop = w := by
  obtain ⟨j,bound,div,here,there⟩ := enable
  have eq := residueUnique top here dst div
  subst j
  have last := residueUnique previous src there residue
  omega

theorem kernelBudget (a s d b g rank : ℕ) (room : a ≤ rank + b) (count : s < a+g) :
    s+d-rank ≤ g-1+d+b := by omega

theorem exponent (g r b d q : ℕ) (hb : b = 7*g+r)
    (hd : d = b+6) (hq : q = g+b+d+6) : d+2*q = 37*g+5*r+30 := by omega

#print axioms rangeOfCounts
#print axioms lowerExact
#print axioms residueUnique
#print axioms guardedArc
#print axioms kernelBudget
#print axioms exponent
end JoinedWeights
