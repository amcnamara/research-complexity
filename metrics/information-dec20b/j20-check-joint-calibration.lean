import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CalibrationCheck

/-- Ratios of the dilation factors for distinct shifts decrease
strictly between rows k and n. -/
theorem ratioCross (i j k n : ℝ) (hi : i < j) (hk : k < n) :
    (n-i)*(k-j) < (k-i)*(n-j) := by
  nlinarith [mul_pos (sub_pos.mpr hi) (sub_pos.mpr hk)]

/-- The rightmost minimizing index at one row cannot exceed the leftmost
minimizer in a later row. -/
theorem forward {G : Type*} [LinearOrder G] (u : ℕ → ℕ → G)
    (cross : ∀ i j k n, i < j → k < n → u k j ≤ u k i → u n j < u n i)
    (k n j i : ℕ) (h : k < n)
    (hj : ∀ l, u k j ≤ u k l) (hi : ∀ l, u n i ≤ u n l) :
    j ≤ i := by
  exact le_of_not_gt fun hji => (not_lt_of_ge (hi j)) (cross i j k n hji h (hj i))

/-- If H blocks of rows have ordered ranges in 0,...,H-1, some range
is a singleton. This includes ties within an individual row. -/
theorem constantBlock (H : ℕ) (pos : 0 < H) (lo hi : ℕ → ℕ)
    (ord : ∀ i, i < H → lo i ≤ hi i)
    (bound : ∀ i, i < H → hi i < H)
    (link : ∀ i, i+1 < H → hi i ≤ lo (i+1)) :
    ∃ i < H, lo i = hi i := by
  by_contra hn
  have wide : ∀ i, i < H → lo i < hi i :=
    fun i hi' => lt_of_le_of_ne (ord i hi') fun h => hn ⟨i, hi', h⟩
  have grow : ∀ i, i < H → i < hi i := by
    intro i
    induction i with
    | zero => intro h; exact lt_of_le_of_lt (Nat.zero_le _) (wide 0 h)
    | succ i ih =>
      intro h
      have u := link i h
      have v := wide (i+1) h
      have w := ih (by omega)
      omega
  have x := grow (H-1) (by omega)
  have y := bound (H-1) (by omega)
  omega

#print axioms ratioCross
#print axioms forward
#print axioms constantBlock
end CalibrationCheck
