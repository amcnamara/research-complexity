import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CommonCorrections

/-- Twice the portion of the middle half of [a,a+x] covered by T. -/
noncomputable def middle (a x T : ℝ) := 2 * min (x/2) (max 0 (T - (a + x/4)))

theorem covered {a x T δ : ℝ} (hx : 8*δ ≤ x) (hd : 0 ≤ δ)
    (ht : a+x-δ ≤ T) : middle a x T = x := by
  unfold middle
  rw [max_eq_right (by linarith), min_eq_left (by linarith)]
  linarith

theorem untouched {a x T δ : ℝ} (hx : 8*δ ≤ x) (hd : 0 ≤ δ)
    (ht : T ≤ a+δ) : middle a x T = 0 := by
  unfold middle
  rw [max_eq_left (by linarith), min_eq_right (by linarith)]
  linarith

def move (R : ℝ → ℝ) (x P T : ℝ) :=
  x + R (min T P - x) + R (max T P) - P

theorem move_left (R : ℝ → ℝ) (x P T : ℝ) (h : T ≤ P) (hp : R P = P) :
    move R x P T = x + R (T-x) := by
  rw [move, min_eq_left h, max_eq_right h, hp]
  linarith

theorem move_right (R : ℝ → ℝ) (x P T : ℝ) (h : P ≤ T) (hp : R (P-x) = P-x) :
    move R x P T = R T := by
  rw [move, min_eq_right h, max_eq_left h, hp]
  linarith

/-- The shifted formula remains constant on both sides of the join. -/
theorem join_plateau (R : ℝ → ℝ) (x P T δ : ℝ) (near : |T-P| ≤ δ)
    (prev : ∀ u, |u-(P-x)| ≤ δ → R u = P-x)
    (curr : ∀ u, |u-P| ≤ δ → R u = P) : move R x P T = P := by
  have hd := (abs_nonneg _).trans near
  rcases le_total T P with h | h
  · rw [move_left R x P T h (curr P (by simpa using hd)),
        prev (T-x) (by rwa [show T-x-(P-x) = T-P by linarith])]
    linarith
  · rw [move_right R x P T h (prev (P-x) (by simpa using hd))]
    exact curr _ near

/-- Splitting a prefix weight uses differences of capped sums. -/
theorem slice_telescopes (x r a : ℝ) (hx : 0 ≤ x) :
    min x (max 0 (r-a)) = min r (a+x) - min r a := by
  rcases le_total r a with h | h
  · rw [max_eq_left (by linarith), min_eq_right hx, min_eq_left (by linarith),
        min_eq_left h]
    linarith
  · rw [max_eq_right (by linarith), min_eq_right h]
    rcases le_total r (a+x) with h' | h'
    · rw [min_eq_left h', min_eq_right (by linarith)]
    · rw [min_eq_right h', min_eq_left (by linarith)]
      linarith

#print axioms covered
#print axioms untouched
#print axioms move_left
#print axioms move_right
#print axioms join_plateau
#print axioms slice_telescopes
end CommonCorrections
