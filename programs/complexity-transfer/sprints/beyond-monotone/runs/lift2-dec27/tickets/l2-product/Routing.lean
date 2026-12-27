import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local implications used in girth.md. Directed relations represent
both orientations of the physical edges in the undirected application. -/
namespace ProductRouting
open Finset Relation

/-- Components away from the reserve are fixed before sampling. R is the
graph after removing the whole subdivision, U is the graph of unused edges.
Every restored edge has its starting vertex connected to the reserve. -/
theorem fixed_component {V : Type} {R U : V → V → Prop} {z x : V}
    (sub : ∀ v w, R v w → U v w)
    (restored : ∀ v w, U v w → ¬ R v w → ReflTransGen U v z)
    (outside : ¬ ReflTransGen U x z) (y : V) :
    ReflTransGen U x y ↔ ReflTransGen R x y := by
  classical
  constructor
  · intro path
    induction path with
    | refl => exact .refl
    | @tail v w path edge ih =>
      have keep : R v w := by
        by_contra absent
        exact outside (path.trans (restored v w edge absent))
      exact ih.tail keep
  · intro path
    induction path with
    | refl => exact .refl
    | @tail v w _ edge ih => exact ih.tail (sub v w edge)

/-- Count the surplus in C with the first-to-last spans adjoined. Each
segment hit t times contributes t-1. Use addition on both sides to avoid
truncated subtraction at tree components. -/
theorem span_surplus {I : Type} (s : Finset I)
    (hits edges fresh : I → ℕ) (a b c m : ℕ)
    (degrees : 2*m = a + 2*b + 4*c)
    (total : ∑ i ∈ s, hits i = b)
    (span : ∀ i ∈ s, edges i + 1 = hits i + fresh i) :
    2*(m + ∑ i ∈ s, edges i) + 3*a + 2*s.card =
    2*(a+b+c + ∑ i ∈ s, fresh i) + 2*(a+b+c) := by
  have f : ∑ i ∈ s, (edges i + 1) = ∑ i ∈ s, (hits i + fresh i) := sum_congr rfl span
  simp only [sum_add_distrib, sum_const, nsmul_eq_mul, Nat.cast_id, mul_one, total] at f
  omega

/-- Rare events for fixed components can be added without independence
between components. Rates and the deletion budget use arbitrary units. -/
theorem select_routes {A J : Type} (choices : Finset A) (components : Finset J)
    (nonempty : choices.Nonempty)
    (lost : A → ℚ) (event : A → J → ℚ) (rate : J → ℚ) (base budget : ℚ)
    (bound : ∀ i ∈ choices, lost i ≤ base + ∑ j ∈ components, event i j)
    (rare : ∀ j ∈ components, ∑ i ∈ choices, event i j ≤
      (choices.card : ℚ)*rate j)
    (pay : base + ∑ j ∈ components, rate j ≤ budget) :
    ∃ i ∈ choices, lost i ≤ budget := by
  have avg : ∑ i ∈ choices, lost i ≤ (choices.card : ℚ)*budget := by
    calc
      _ ≤ ∑ i ∈ choices, (base + ∑ j ∈ components, event i j) := sum_le_sum bound
      _ = (choices.card : ℚ)*base + ∑ j ∈ components, ∑ i ∈ choices, event i j := by
        rw [sum_add_distrib, sum_const, nsmul_eq_mul, sum_comm]
      _ ≤ (choices.card : ℚ)*base + ∑ j ∈ components, (choices.card : ℚ)*rate j :=
        add_le_add le_rfl (sum_le_sum rare)
      _ = (choices.card : ℚ)*(base + ∑ j ∈ components, rate j) := by
        rw [mul_add, mul_sum]
      _ ≤ _ := mul_le_mul_of_nonneg_left pay (Nat.cast_nonneg _)
  by_contra h
  have more : ∑ _i ∈ choices, budget < ∑ i ∈ choices, lost i := by
    apply sum_lt_sum_of_nonempty nonempty
    intro i hi
    exact lt_of_not_ge fun hl => h ⟨i, hi, hl⟩
  rw [sum_const, nsmul_eq_mul] at more
  exact not_lt_of_ge avg more

/-- The charged middle-cut estimate after deleting the damaged source
edges and one more for the feed tree. -/
theorem surviving_cut (t n w h lost cut : ℚ)
    (hpos : 0 ≤ h) (big : t/2 ≤ n) (shore : n/3 ≤ w)
    (damage : lost ≤ h*t/32) (size : 32 ≤ h*t)
    (expand : h*w ≤ cut + lost + 1) :
    h*t/12 ≤ cut := by
  have a := mul_le_mul_of_nonneg_left (show t/6 ≤ w by linarith) hpos
  linarith

#print axioms fixed_component
#print axioms span_surplus
#print axioms select_routes
#print axioms surviving_cut
end ProductRouting
