import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AllContinuations

/-- Two support evaluations, even if a positive level is absent
    and its threshold is clipped to the starting bound. -/
theorem strip (a b M : ℝ) (ha : a ≤ M) (hb : b ≤ M) :
    let D := fun t => max 0 (max (2*(t-a)) (4*(t-b)))
    let u := M - D M / 4
    u - D u / 2 = min a b := by
  dsimp
  rw [max_eq_right (show 0 ≤ max (2*(M-a)) (4*(M-b)) from
    le_trans (by linarith : 0 ≤ 4*(M-b)) (le_max_right _ _))]
  rcases le_total (2*(M-a)) (4*(M-b)) with h|h
  · rw [max_eq_right h, show M - 4*(M-b)/4 = b by ring]
    rcases le_total a b with h'|h'
    · rw [min_eq_left h', max_eq_left (by linarith : 4*(b-b) ≤ 2*(b-a)),
        max_eq_right (by linarith : 0 ≤ 2*(b-a))]
      ring
    · rw [min_eq_right h', max_eq_right (by linarith : 2*(b-a) ≤ 4*(b-b)),
        max_eq_left (by linarith : 4*(b-b) ≤ 0)]
      ring
  · rw [max_eq_left h, min_eq_left (by linarith : a ≤ b)]
    let u := M - 2*(M-a)/4
    change u - max 0 (max (2*(u-a)) (4*(u-b))) / 2 = a
    have h1 : 0 ≤ 2*(u-a) := by unfold u; linarith
    have h2 : 4*(u-b) ≤ 0 := by unfold u; linarith
    rw [max_eq_left (h2.trans h1), max_eq_right h1]
    ring

/-- A multiplier at the maximal step preserves each earlier winner,
    and makes this new vertex a winner. -/
theorem retain (f g h u v t : ℝ) (zero : f = 0) (tied : u = h)
    (hit : h-v = t*g) : u+t*(f-1) = h-t ∧ v+t*(g-1) = h-t := by
  rw [zero, tied]
  constructor
  · ring
  · linarith

/-- Flow residual times the first valid slack plus flow times the
    second gives the arc contribution after subtracting the potential. -/
theorem arc (c f d x y : ℝ) (capacity : f ≤ c) (flow : 0 ≤ f)
    (one : 0 ≤ d) (two : x-y ≤ d) :
    c*d - f*(x-y) = (c-f)*d + f*(d-(x-y)) ∧
    0 ≤ (c-f)*d ∧ 0 ≤ f*(d-(x-y)) := by
  exact ⟨by ring, mul_nonneg (sub_nonneg.mpr capacity) one,
    mul_nonneg flow (sub_nonneg.mpr two)⟩

/-- Equality information when two pair rows vanish. -/
theorem equalities (x y z : ℝ) (row : 1+x+y+z = 0) :
    (1+x-y-z = 0 ↔ x = -1) ∧ (1-x+y-z = 0 ↔ y = -1) ∧
    (1-x-y+z = 0 ↔ x = -y) := by
  constructor
  · constructor <;> intro h <;> linarith
  · constructor <;> constructor <;> intro h <;> linarith

#print axioms strip
#print axioms retain
#print axioms arc
#print axioms equalities
end AllContinuations
