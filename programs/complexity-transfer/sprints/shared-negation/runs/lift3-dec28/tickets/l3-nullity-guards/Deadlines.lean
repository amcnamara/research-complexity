import Mathlib.Tactic

namespace NullityDeadlines

theorem slopes (b g : ℕ) (lo : 4 ≤ b) (hi : 4*b ≤ g) :
    let L := (g-b)/2
    let W := g-1-L
    L+W+1 = g ∧ L+b ≤ W+1 ∧ W ≤ L+b ∧ b ≤ W ∧ W < g := by
  dsimp
  omega

/-- Choose the first grid point weakly above the positive dimension. -/
theorem accept (b W L d u a R i : ℕ)
    (near : W ≤ L+b) (rounded : L+b ≤ W+1)
    (grid : d ≤ i) (endGrid : i < d+b) (dimU : u+a ≤ d+R) :
    d ≤ i+L ∧ i+L ≤ d+W ∧ d+W ≤ i+L+b ∧
    (∀ j : ℕ, i ≤ j → u+a ≤ j+R) := by
  refine ⟨by omega, by omega, by omega, ?_⟩
  intro j hj
  omega

/-- For a negative hitting the late region, the final allowed grid point
    still covers the true dual dimension. No signed flag is used. -/
theorem veto (b g W L d u a R i j : ℕ)
    (params : L + W + 1 = g) (enough : b ≤ W+1)
    (late : i+L < d) (dimU : d+R ≤ u+a+g)
    (low : j+R ≤ u+a+W) (high : u+a+W < j+R+b)
    (sameGrid : i ≤ j ∨ j+b ≤ i) :
    i ≤ j ∧ u+a ≤ j+R ∧ j+R ≤ u+a+W ∧ u+a+W ≤ j+R+b := by
  omega

theorem grid (x b : ℕ) (hb : 0 < b) :
    (x / b) * b ≤ x ∧ x < (x / b) * b + b := by
  have hm := Nat.mod_lt x hb
  have hs := Nat.mod_add_div x b
  rw [Nat.mul_comm b] at hs
  omega

/-- Number of new rows and the two admissible residual dimensions. -/
theorem rows (h W c z b : ℕ) (hz : z ≤ W+2*c) (hb : b ≤ W) :
    let low := h-(W+c)
    let last := (h+z)-(W+c)
    low ≤ last ∧ last-low ≤ z ∧
    h+c ≤ last+(W+2*c-z) ∧
    h+b+c ≤ last+W+(b+2*c-z) ∧
    (low = 0 ∨ low+W+c ≤ h) ∧
    b+2*c-z ≤ W+2*c-z := by
  dsimp
  omega

/-- A single common projection can protect all the right sides at once. -/
theorem room (a g W c h : ℕ) (step : 4*c ≤ g) (width : W < g)
    (mask : h < a+g) :
    h + (W+2*c) + 1 + 2*c ≤ a+3*g := by
  omega

#print axioms slopes
#print axioms accept
#print axioms veto
#print axioms grid
#print axioms rows
#print axioms room
end NullityDeadlines
