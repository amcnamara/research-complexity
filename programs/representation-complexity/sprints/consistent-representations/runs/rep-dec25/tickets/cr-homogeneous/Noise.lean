import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Uniform binary replacement noise. Scale the letter matrices by 52. -/
namespace StationaryTrees

def minor (a b c : ℝ) := a*c-b*b

theorem signs (t : ℝ) (ht : 0 < t) (hu : t ≤ 1) :
    minor (13+11*t) (13-t) (13-5*t) = 8*t*(13-7*t) ∧
    minor (13-11*t) (13+t) (13+5*t) = -8*t*(13+7*t) ∧
    0 < (13-7*t)/(13+7*t) ∧ (13-7*t)/(13+7*t) < 1 := by
  unfold minor
  refine ⟨by ring, by ring, div_pos (by linarith) (by positivity), ?_⟩
  rw [div_lt_one (by positivity : 0 < 13 + 7*t)]
  linarith

/-- Lower bound on the determinant of the two image columns. The column
    weights before the update are (p,1-p). -/
theorem polarize (t p : ℝ) (ht : 0 < t) (hp : 0 ≤ p) :
    26 * (4*t) ≤
      ((13+11*t)*p+(13-t)*(1-p))*((13+t)*p+(13+5*t)*(1-p))
      - ((13-11*t)*p+(13+t)*(1-p))*((13-t)*p+(13-5*t)*(1-p)) := by
  nlinarith [mul_nonneg ht.le hp]

/-- Entries of the nonnegative completion table follow the characteristic
    recurrence for eigenvalues -1 and r. They cannot have a -1 component. -/
theorem contract (r : ℝ) (hr : 0 < r) (hu : r < 1) (a : ℕ → ℝ)
    (pos : ∀ i, 0 ≤ a i)
    (rec : ∀ i, a (i+2) + a (i+1) = r*(a (i+1) + a i)) :
    a 1 = r * a 0 := by
  have sum (n : ℕ) : a (n+1) + a n = r^n * (a 1 + a 0) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [rec n, ih, pow_succ]
      ring
  have inv (n : ℕ) : |a (n+1) - r*a n| = |a 1 - r*a 0| := by
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [show a (n+2) - r*a (n+1) = -(a (n+1) - r*a n) by linarith [rec n],
        abs_neg, ih]
  by_contra ne
  have h : 0 < |a 1 - r*a 0| := abs_pos.mpr (sub_ne_zero.mpr ne)
  have hs : 0 < a 1 + a 0 := by
    by_contra! hz
    have z : a 0 = 0 := by linarith [pos 0, pos 1]
    apply ne
    rw [z, mul_zero]
    linarith [pos 1]
  obtain ⟨n,hn⟩ := exists_pow_lt_of_lt_one (div_pos h hs) hu
  rw [lt_div_iff₀ hs, ← sum n, ← inv n] at hn
  have bound : |a (n+1) - r*a n| ≤ a (n+1) + a n := by
    rw [abs_le]
    constructor <;> nlinarith [pos (n+1), pos n, mul_nonneg hr.le (pos n)]
  exact not_le_of_gt hn bound

#print axioms signs
#print axioms polarize
#print axioms contract

end StationaryTrees
