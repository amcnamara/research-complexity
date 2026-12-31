import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar steps of the bit restriction and the physical slot count. -/
namespace ContactCuts

/-- Evaluate both complementary settings without a sign assumption on u. -/
theorem margins (t₀ t₁ u : ℤ) (lo : t₀ + u < 0) (hi : 0 < t₁ + u) :
    (t₀ + u) - 0 < 0 ∧ (-u) - t₁ < 0 := by omega

/-- First order contact equality after removing the two equal center values. -/
theorem project {K : Type*} [CommRing K] [IsDomain K]
    (s e u v : K) (he : e ≠ 0) (eq : s+e*u=s+e*v) : u=v :=
  mul_left_cancel₀ he (add_left_cancel eq)

/-- The two projections of an apex normal at a word with bit b and free bit z. -/
theorem normals (b z t u : ℤ) :
    (0 - b*t - b*z*u = -b*(t+z*u)) ∧
    (t - b*t - z*(-u) - b*z*u = (1-b)*(t+z*u)) := by
  constructor <;> ring

/-- An odd multiple of each of (1,0) and (1,e_j) in a binary span
    separates the jth coordinate in the annihilator test. -/
theorem separate (a b m n : ℤ) (hm : m%2=1) (hn : n%2=1)
    (z : (m*a)%2=0) (e : (n*(a+b))%2=0) : a%2=0 ∧ b%2=0 := by
  rw [Int.mul_emod, hm, one_mul] at z
  rw [Int.mul_emod, hn, one_mul] at e
  omega

/-- At the upper price a pure term wins. At the lower price any term
    with a strictly positive loss is excluded, even in case of ties. -/
theorem pureAtLower {K : Type*} [LinearOrder K] (pure : K)
    {T : Type*} (hi lo : T → K) (mixed : T → Prop)
    (upper : ∀ t, hi t ≤ pure) (loss : ∀ t, mixed t → lo t < hi t)
    (t : T) (wins : pure ≤ lo t) : ¬ mixed t :=
  fun ht => (not_lt_of_ge wins) (lt_of_lt_of_le (loss t ht) (upper t))

/-- Every relevant pure wire feeds at least one slot on a path to
    the first mixed sums. Slots have only one source, even with fan-out. -/
theorem deletedAdds {X A M B : Type*}
    [Fintype X] [Fintype A] [Fintype M] [Fintype B]
    (nextSlot : X ⊕ A ⊕ M → A ⊕ A ⊕ M ⊕ B)
    (distinct : Function.Injective nextSlot) :
    Fintype.card X ≤ Fintype.card A + Fintype.card B := by
  have h := Fintype.card_le_of_injective nextSlot distinct
  simp only [Fintype.card_sum] at h
  omega

theorem payBoth (d g s t a j : ℕ) (maxima : d ≤ t) (adds : d ≤ a)
    (cost : s+t+a ≤ g) (residual : j ≤ s) :
    j + 2*d ≤ g := by omega

#print axioms margins
#print axioms project
#print axioms normals
#print axioms separate
#print axioms pureAtLower
#print axioms deletedAdds
#print axioms payBoth
end ContactCuts
