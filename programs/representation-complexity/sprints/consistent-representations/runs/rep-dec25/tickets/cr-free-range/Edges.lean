import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local steps of the recursion by cuts at single edges. The real
parameter t is the positive reciprocal of the golden ratio. -/
namespace BalancedEdges

/-- The largest branch is detached first. If it is too small,
detach the second at the next edge in the remainder. -/
theorem centroid {a x y z u t : ℝ}
    (ha : 6 < a) (hs : x+y+z+u = a) (hu : u ≤ 1)
    (hx : 2*x ≤ a) (hy : y ≤ x) (hz : z ≤ y)
    (ht : 1/2 ≤ t) (ht' : t ≤ 1) (eq : t^2 = 1-t) :
    0 < x ∧ x-2 ≤ t*(a-2) ∧
      (a-x-2 ≤ t*(a-2) ∨
        (0 < y ∧ y-2 ≤ t^2*(a-2) ∧ z+u-2 ≤ t^2*(a-2))) := by
  have h : (a-2)/2 ≤ t*(a-2) := by
    nlinarith [mul_nonneg (show 0 ≤ t-1/2 by linarith) (show 0 ≤ a-2 by linarith)]
  refine ⟨by linarith, by linarith, ?_⟩
  by_cases c : t^2*a ≤ x
  · left
    rw [eq] at c
    linarith
  · right
    have small : t^2 ≤ 1/2 := by linarith
    exact ⟨by linarith, by nlinarith, by nlinarith⟩

/-- On a path each spine site can carry up to three marks.
Cut next to a partial sum closest to half the total. -/
theorem spine {a l r : ℝ} (ha : 6 < a) (hl : 2*l ≤ a) (hr : a ≤ 2*r)
    (h : r-l ≤ 3) :
    ∃ s ∈ ({l, r} : Set ℝ), 0 < s ∧ s < a ∧
      2*(s-3) ≤ a-3 ∧ 2*(a-s-3) ≤ a-3 := by
  by_cases c : a-2*l ≤ 2*r-a
  · exact ⟨l, Or.inl rfl, by linarith, by linarith, by linarith, by linarith⟩
  · exact ⟨r, Or.inr rfl, by linarith, by linarith, by linarith, by linarith⟩

/-- Log order plus one adds at a sum and takes a maximum at a
product. Here products have already been bounded by child depth. -/
theorem budget {d r : ℕ} (m : Fin r → ℕ)
    (child : ∀ i, m i ≤ 2*r^d) :
    ∑ i, m i ≤ 2*r^(d+1) := by
  calc
    _ ≤ ∑ _i : Fin r, 2*r^d := Finset.sum_le_sum fun i _ => child i
    _ = 2*r^(d+1) := by simp [pow_succ]; ring

#print axioms centroid
#print axioms spine
#print axioms budget
end BalancedEdges
