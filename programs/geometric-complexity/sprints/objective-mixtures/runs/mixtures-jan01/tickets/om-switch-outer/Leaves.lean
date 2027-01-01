import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Capacity, padding and shifts in leaves.md. -/
namespace SwitchLeaves

theorem core (s z err : ℝ) (hs : 1 ≤ s) (he : err ≤ 1/2)
    (h : 15/16*z ≤ 9/8*s+err) : z ≤ 2*s := by linarith

theorem room (r b s t z : ℕ) (many : t ≤ 2*s) (bound : z ≤ 2*s)
    (outside : r ≤ b+t+z) : r ≤ b+4*s := by omega

/-- With at most two mandatory labels the only negative contribution
    to summed demand comes from double hits. Use integer rounding. -/
theorem short (r b s : ℕ) (p cost err : ℝ) (hp : 15/16 ≤ p)
    (hc : cost ≤ 1/2) (he : err ≤ 1/4)
    (bound : ((r : ℝ)-b)*p-cost ≤ s*p+err) : r ≤ b+s := by
  by_contra! h
  have hz : (b : ℝ)+s+1 ≤ (r : ℝ) := by exact_mod_cast h
  nlinarith

/-- The amount m-a can be drawn from D outside the test set, and
    the amount r-m from the b labels outside the interval. -/
theorem padding (r b s u a : ℕ) (ha : a ≤ s) (har : a ≤ r)
    (hu : u ≤ r) (hd : u+b+r ≤ 3*r)
    (gen : r ≤ b+4*s) (few : u ≤ 2 → r ≤ b+s) :
    let m := max a (r-b)
    a ≤ m ∧ m ≤ r ∧ r-m ≤ b ∧ m-a ≤ 3*r-u-b-r ∧
      (m ≤ s ∨ (3 ≤ u ∧ m ≤ 4*s)) := by
  dsimp
  omega

theorem fitsThreshold (m s : ℕ) (h : m ≤ 4*s) :
    (m : ℝ)/5 ≤ s*(4/5 : ℝ) := by
  have he : (m : ℝ) ≤ 4*s := by exact_mod_cast h
  linarith

/-- The extra mask has exactly three mandatory hits, independently
    of the optional word. The gap is uniform in the two choices. -/
theorem shift (g : ℕ → ℝ) (c : ℝ)
    (h : c = 0 ∨ c = 4) (z : g 0 = 1) (o : g 1 = 0) (t : g 3 = 1) :
    (g 0+c*g 3)/(1+c) = 1 ∧ (g 1+c*g 3)/(1+c) ≤ 4/5 := by
  rcases h with h|h <;> norm_num [h,z,o,t]

#print axioms core
#print axioms room
#print axioms short
#print axioms padding
#print axioms fitsThreshold
#print axioms shift
end SwitchLeaves
