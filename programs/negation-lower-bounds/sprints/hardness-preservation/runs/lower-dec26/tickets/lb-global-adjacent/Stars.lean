import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace AdjacentStars
open Finset

/-- Three edge types of any triangle already rule out integral counts. -/
theorem triangle (m x y z : ℕ) (odd : m % 2 = 1)
    (xy : x+y = m) (xz : x+z = m) (yz : y+z = m) : False := by omega

/-- Count the two unspent half-star contributions at either endpoint,
    in units of one half. This works after any choice of touched stars. -/
theorem residual (m i j k : ℕ) (room : 2*k < m) (used : i+j ≤ k) :
    0 < m-2*i ∧ 0 < m-2*j ∧ (m-2*i)+(m-2*j) = 2*(m-i-j) := by omega

/-- The number of target positions for stars agrees with the
    total half-star weight after the reservations. -/
theorem remaining (m a b c d e f : ℕ) (room : 2*(a+b+c+d+e+f) < m) :
    (m-2*a)+(m-2*b)+(m-2*c)+(m-2*d)+(m-2*e)+(m-2*f) =
      2*(3*m-(a+b+c+d+e+f)) := by omega

/-- Denominators cleared. A nonnegative matrix with both margins
    equal to the same positive constant gives Hall's inequality on its
    support. Only a superset of the neighbourhood is required. -/
theorem mass {X Y : Type} [Fintype X] [Fintype Y]
    (w : X → Y → ℕ) (q : ℕ) (pos : 0 < q)
    (row : ∀ x, ∑ y, w x y = q)
    (col : ∀ y, ∑ x, w x y = q)
    (S : Finset X) (T : Finset Y)
    (covers : ∀ x ∈ S, ∀ y, w x y ≠ 0 → y ∈ T) :
    S.card ≤ T.card := by
  classical
  have bound : S.card*q ≤ T.card*q := by
    calc
      S.card*q = ∑ x ∈ S, ∑ y, w x y := by simp [row]
      _ = ∑ x ∈ S, ∑ y ∈ T, w x y := by
        apply sum_congr rfl
        intro x hx
        symm
        apply sum_subset (subset_univ T)
        intro y _ hy
        exact Classical.byContradiction fun hne => hy (covers x hx y hne)
      _ = ∑ y ∈ T, ∑ x ∈ S, w x y := sum_comm
      _ ≤ ∑ y ∈ T, ∑ x, w x y := by
        exact sum_le_sum fun _ _ => sum_le_sum_of_subset (subset_univ S)
      _ = T.card*q := by simp [col]
  exact Nat.le_of_mul_le_mul_right bound pos

#print axioms triangle
#print axioms residual
#print axioms remaining
#print axioms mass
end AdjacentStars
