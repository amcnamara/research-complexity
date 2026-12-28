import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

/-! The averaging step from (11) to a single test in (10), and the use
of a successful test to settle every question of its chosen supplier.
The finite sets are explicit and the masses need not be positive on
every supplier. -/

namespace WeightedWitness
open Finset

variable {X I : Type}

theorem select_test (A : Finset X) (live : Finset I) (p : X → ℝ)
    (membership : X → I → Bool) (cost : I → ℝ) (budget : ℝ)
    (hp : ∀ x ∈ A, 0 ≤ p x) (ha : 0 < ∑ x ∈ A, p x)
    (bound : (∑ i ∈ live, (∑ x ∈ A, if membership x i then p x else 0) * cost i)
      ≤ (∑ x ∈ A, p x) * budget) :
    ∃ x ∈ A, (∑ i ∈ live, if membership x i then cost i else 0) ≤ budget := by
  let estimate (x : X) := ∑ i ∈ live, if membership x i then cost i else 0
  have eq : ∑ x ∈ A, p x * estimate x =
      ∑ i ∈ live, (∑ x ∈ A, if membership x i then p x else 0) * cost i := by
    simp only [estimate, mul_sum, sum_mul]
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro x _
    cases h : membership x i <;> simp
  rw [← eq, sum_mul] at bound
  by_contra h
  have hlarge (x : X) (hx : x ∈ A) : budget < estimate x :=
    lt_of_not_ge fun hle => h ⟨x, hx, hle⟩
  obtain ⟨y, hy, hy'⟩ := exists_ne_zero_of_sum_ne_zero ha.ne'
  have hpos : 0 < p y := lt_of_le_of_ne (hp y hy) (Ne.symm hy')
  exact (not_lt_of_ge bound) (sum_lt_sum
    (fun x hx => mul_le_mul_of_nonneg_left (hlarge x hx).le (hp x hx))
    ⟨y, hy, mul_lt_mul_of_pos_left (hlarge y hy) hpos⟩)

theorem settles (R : Finset I) (w : I → ℝ) (nonneg : ∀ i, 0 ≤ w i)
    (sample : Finset X) (meets : I → X → Prop) (question : X → Prop)
    (missed : Finset I)
    (miss : ∀ i ∈ R, (∀ x ∈ sample, ¬meets i x) → i ∈ missed)
    (small : ∑ i ∈ missed, w i < 1)
    (cert : Finset I) (sub : cert ⊆ R) (unit : 1 ≤ ∑ i ∈ cert, w i)
    (complete : ∀ i ∈ cert, ∀ x, meets i x → question x) :
    ∃ x ∈ sample, question x := by
  by_contra h
  have incl : cert ⊆ missed := by
    intro i hi
    exact miss i (sub hi) fun x hx hix => h ⟨x, hx, complete i hi x hix⟩
  have le := sum_le_sum_of_subset_of_nonneg incl (fun i _ _ => nonneg i)
  exact (not_lt_of_ge (unit.trans le)) small

#print axioms select_test
#print axioms settles
end WeightedWitness
