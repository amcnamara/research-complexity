import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar steps used at the facets in deletion.md and in the full-grid reset.
    The preference test compares a proposed winner to any feasible vertex.
    The finite list of strictly positive losses and the bounds supply its
    two quantitative premises. -/

namespace SecondaryGrid

theorem fold {B p r q : ℝ} (lo : r ≤ p) (hi : r ≤ B - p) (prev : r^2 ≤ q) :
    p^2 ≤ q + B*(p-r) ∧
    (q + B*(p-r) = p^2 ↔ q = r^2 ∧ (p = r ∨ B-p = r)) := by
  have id : q + B*(p-r) - p^2 = (q-r^2) + (p-r)*(B-p-r) := by ring
  have nonneg := mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)
  constructor
  · linarith
  constructor
  · intro eq
    have prod : (p-r)*(B-p-r) = 0 := by linarith
    exact ⟨by linarith, (mul_eq_zero.mp prod).imp sub_eq_zero.mp sub_eq_zero.mp⟩
  · rintro ⟨h, h'|h'⟩
    · rw [h, ← h']
      ring
    · rw [h, ← h']
      ring

theorem branch {B p r c : ℝ} (lo : 0 ≤ c) (hi : c ≤ 1)
    (left : c ≤ p - r) (right : 1-c ≤ B - p - r)
    (eq : p = r ∨ B-p = r) :
    (p = r ∧ c = 0) ∨ (B-p = r ∧ c = 1) := by
  rcases eq with h | h
  · exact Or.inl ⟨h, by linarith⟩
  · exact Or.inr ⟨h, by linarith⟩

theorem select {a p q : ℝ} (ok : p^2 ≤ q) :
    2*a*p - q ≤ a^2 ∧ (2*a*p - q = a^2 ↔ p = a ∧ q = p^2) := by
  have sq := sq_nonneg (p-a)
  constructor
  · linarith
  constructor
  · intro h
    have he : (p-a)^2 = 0 := by linarith
    have hp := sub_eq_zero.mp (sq_eq_zero_iff.mp he)
    exact ⟨hp, by linarith⟩
  · rintro ⟨rfl, rfl⟩
    ring

/-- Each positive-unit-norm query gives the same first two preferences.
    The score difference inside the last tied face is exact. -/
theorem preference (m n r R c C v V bound outer : ℝ)
    (best : r ≤ R) (second : r = R → c ≤ C)
    (firstGap : r < R → 2*outer < m*(R-r))
    (secondGap : r = R → c < C → 2*bound < n*(C-c))
    (x : v ≤ bound) (y : -bound ≤ V)
    (z : n*c+v ≤ outer) (w : -outer ≤ n*C+V) :
    m*R + n*C + V ≤ m*r + n*c + v ↔ r = R ∧ c = C ∧ V ≤ v := by
  constructor
  · intro win
    have hr : r = R := best.eq_or_lt.resolve_right fun lt => by
      linarith only [firstGap lt, z, w, win]
    have hc : c = C := (second hr).eq_or_lt.resolve_right fun lt => by
      rw [hr] at win
      linarith only [secondGap hr lt, x, y, win]
    rw [hr, hc] at win
    exact ⟨hr, hc, by linarith⟩
  · rintro ⟨rfl, rfl, h⟩
    linarith

/-- The same opposite price signs force both halves in every
    simultaneous list. The certificate equalities are on one split
    direction, so no assumption on a common optimizer is needed. -/
theorem halves {a b c d : ℝ} (nb : 0 ≤ b) (nc : 0 ≤ c)
    (plus : 0 < a - b) (minus : c - d < 0) : 0 < a ∧ 0 < d := by
  constructor <;> linarith

#print axioms fold
#print axioms branch
#print axioms select
#print axioms preference
#print axioms halves
end SecondaryGrid
