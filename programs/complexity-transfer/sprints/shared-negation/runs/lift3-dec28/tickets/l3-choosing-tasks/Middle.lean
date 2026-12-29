import Mathlib.Data.Nat.Basic

namespace Middle

/-- A chain of light moves fitting into a heavy move gives a price
for that move, even if the minimum chooses a different setting. -/
theorem fit {α : Type} [Preorder α] (zL zH : α) (order : zH ≤ zL)
    (p pL pH pmin q B : ℕ)
    (sorted : zH ≤ zL → pH ≤ pL+B)
    (light : pL+q ≤ p) (best : pmin ≤ pH) :
    pmin+q ≤ p+B := by
  have u := sorted order
  omega

/-- After the minimizing step, B+1 further steps must have passed
the score of every possible first move. -/
theorem progress {α : Type} [LinearOrder α] (endScore altScore : α)
    (pmin pend palt B : ℕ)
    (sorted : altScore ≤ endScore → palt ≤ pend+B)
    (later : pend+B+1 ≤ pmin) (best : pmin ≤ palt) :
    endScore < altScore := by
  apply lt_of_not_ge
  intro no
  have := sorted no
  omega

/-- Skipping a bin travelling down would force one move to span all
the interior reference points, including both comparison margins. -/
theorem bracket {α : Type} [LinearOrder α] (a b c d : α)
    (up lo x y w v B : ℕ)
    (above : w < up) (below : lo < v) (margin : x+B ≤ w) (margin' : v+B ≤ y)
    (sort : a ≤ b → up ≤ x+B) (sort' : c ≤ d → y ≤ lo+B) :
    b < a ∧ d < c := by
  constructor
  · apply lt_of_not_ge
    intro no
    have := sort no
    omega
  · apply lt_of_not_ge
    intro no
    have := sort' no
    omega

theorem impossible (a b c d step : ℕ) (first : b < a) (last : d < c)
    (long : c+step ≤ b) (short : a ≤ d+step) : False := by omega

theorem cover (n total kept missing M W : ℕ) (size : n ≤ total)
    (part : total ≤ kept+missing) (small : 2*missing ≤ n)
    (bins : kept ≤ M*W) : n ≤ 2*(M*W) := by omega

#print axioms fit
#print axioms progress
#print axioms bracket
#print axioms impossible
#print axioms cover
end Middle
