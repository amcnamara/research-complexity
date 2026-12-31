import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StarCut

/-- Local estimate for an edge larger than the error threshold. The two
    summands in the error estimate can have opposite signs. -/
theorem leafBound {w a b c d : ℝ} (ha : |a| ≤ d) (hb : |b| ≤ d)
    (hw : c < w) (hd : 2*d ≤ c) : 0 < w - c ∧ w - c ≤ w + (a - b) := by
  obtain ⟨ha1, _⟩ := abs_le.mp ha
  obtain ⟨_, hb2⟩ := abs_le.mp hb
  constructor <;> linarith

/-- x and y are signs relative to the two preferred fields. -/
theorem adjustment (x y r : ℝ) :
    r - r * (x + y - x*y) = r * (1 - x) * (1 - y) := by ring

/-- Flipping the center recovers the original score on the flipped word.
    Here j is the remaining edge magnitude, h is the original oriented
    field, p the original incident mass and r the total removed mass.
    The term b covers all other contributions to the new local field. -/
theorem repair {j h p r b d v v' w : ℝ}
    (hd : 0 ≤ d) (hj : 2*d ≤ j) (hh : h ≥ p - d)
    (hb : b ≥ -(p-r-j))
    (hflip : v' - v = 2*((h-r) + j + b)) (he : v' = w) :
    v ≤ w := by linarith

/-- Combine one possible repair per word into the two support inequalities.
    No common choice of a maximizing word over different prices is needed. -/
theorem sameValue {α : Type*} (old new : α → ℝ) (f : α → α)
    (inc : ∀ x, old x ≤ new x) (bound : ∀ x, new x ≤ old (f x))
    (x y : α) (ho : ∀ z, old z ≤ old x) (hn : ∀ z, new z ≤ new y) :
    old x = new y :=
  le_antisymm ((inc x).trans (hn x)) ((bound y).trans (ho (f y)))

/-- If both excesses vanish in every direction the sign choice is irrelevant.
    Otherwise their aggregate U is charged against the available field. -/
theorem reduceField {h u t : ℝ} (ht : 1 ≤ t) (hu : 0 ≤ u) (he : u ≤ |h|) :
    h + u - 2 * min u (max (t*h) 0) = if 0 ≤ h then h-u else h+u := by
  split
  next hp =>
    rw [abs_of_nonneg hp] at he
    have htu : u ≤ t*h := he.trans (by nlinarith)
    rw [min_eq_left (htu.trans (le_max_left _ _))]
    ring
  next hn =>
    have hneg : t*h ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)
    rw [max_eq_right hneg, min_eq_right hu]
    ring

/-- The coefficient of a selected edge excess cannot vanish at all
    four endpoint sign choices with one pair of transfer coefficients. -/
theorem edgeObstruction (a b c : ℝ) :
    ¬ ∀ x y : ℝ, (x = 1 ∨ x = -1) → (y = 1 ∨ y = -1) →
      1 - c*x*y + a*x + b*y = 0 := by
  intro h
  linarith [h 1 1 (.inl rfl) (.inl rfl), h 1 (-1) (.inl rfl) (.inr rfl),
    h (-1) 1 (.inr rfl) (.inl rfl), h (-1) (-1) (.inr rfl) (.inr rfl)]

#print axioms leafBound
#print axioms adjustment
#print axioms repair
#print axioms sameValue
#print axioms reduceField
#print axioms edgeObstruction
end StarCut
