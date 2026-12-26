import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CellScores

-- w is the magnitude. d is +1 for a free position, -1 for an
-- unguessed crossing, 0 otherwise. c counts the running excess.
def ordered : ℝ → ℝ → List (ℝ × ℝ) → Prop
  | c, cap, [] => 0 ≤ c ∧ 0 ≤ cap
  | c, cap, (w,d) :: ws => 0 ≤ c ∧ w ≤ cap ∧ ordered (c+d) w ws

def balance : List (ℝ × ℝ) → ℝ
  | [] => 0
  | (w,d) :: ws => w*d + balance ws

theorem prefixBound (ws : List (ℝ × ℝ)) (c cap : ℝ) (ok : ordered c cap ws) :
    0 ≤ cap*c + balance ws := by
  induction ws generalizing c cap with
  | nil =>
      obtain ⟨a,b⟩ := ok
      simpa [balance] using mul_nonneg b a
  | cons pair ws ih =>
      obtain ⟨w,d⟩ := pair
      obtain ⟨a,b,h⟩ := ok
      have bound := ih _ _ h
      rw [balance]
      linarith only [bound, mul_le_mul_of_nonneg_right b a]

theorem span (ws : List (ℝ × ℝ)) (cap : ℝ) (ok : ordered 0 cap ws)
    (lo hi low high : ℝ) (eq : balance ws = (high-low) - (hi-lo)) :
    hi - lo ≤ high - low := by
  linarith [prefixBound ws 0 cap ok]

-- lo,hi bound the variable part of the score. low,high are attainable
-- scores on the free positions. k includes the guessed and fixed bits.
-- One setting of the free positions works for every remaining word.
theorem force (k lo hi low high t : ℝ) (h : hi - lo ≤ high - low) :
    (∀ x : ℝ, lo ≤ x → t ≤ k + x + high) ∨
    (∀ x : ℝ, x ≤ hi → k + x + low < t) := by
  by_cases hit : t ≤ k + lo + high
  · exact .inl (fun _ hx => by linarith)
  · exact .inr (fun _ hx => by linarith)

theorem signedRange (w : ℝ) :
    max w 0 - min w 0 = |w| := by
  rcases le_total w 0 with n | p
  · rw [max_eq_right n, min_eq_left n, abs_of_nonpos n, zero_sub]
  · rw [max_eq_left p, min_eq_right p, abs_of_nonneg p, sub_zero]

#print axioms prefixBound
#print axioms span
#print axioms force
#print axioms signedRange
end CellScores
