import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Powerset

/-! The two finite summations in the large-union proof.
The signed coefficient, cutoff and original moment together give weight.
The map drop i forgets just the mask at factor position i. -/
namespace Exterior
open Finset
variable {Ω I Y : Type*} [Fintype Ω] [Fintype Y] [DecidableEq Y]

theorem zeroFiber (drop : Ω → Y) (weight : Ω → ℝ) (g : Y → ℝ)
    (zero : ∀ y, ∑ x with drop x = y, weight x = 0) :
    ∑ x, weight x * g (drop x) = 0 := by
  rw [← sum_fiberwise univ drop]
  refine sum_eq_zero fun y _ => ?_
  calc
    _ = ∑ x with drop x = y, weight x * g y := by
      exact sum_congr rfl fun x hx => by rw [(mem_filter.mp hx).2]
    _ = 0 := by rw [← sum_mul, zero y, zero_mul]

theorem subtract (s : Finset I) (drop : I → Ω → Y) (weight : Ω → ℝ)
    (test : Finset I → Ω → ℝ)
    (zero : ∀ i ∈ s, ∀ y, ∑ x with drop i x = y, weight x = 0)
    (omitted : ∀ q ∈ s.powerset, ∀ i ∈ q, ∃ g : Y → ℝ, ∀ x, test q x = g (drop i x)) :
    ∑ x, weight x * (∑ q ∈ s.powerset, (-1 : ℝ)^q.card * test q x) =
      ∑ x, weight x * test ∅ x := by
  classical
  simp_rw [mul_sum]
  rw [sum_comm, sum_eq_single (∅ : Finset I)]
  · simp
  · intro q hq hn
    obtain ⟨i, hi⟩ := nonempty_iff_ne_empty.mpr hn
    obtain ⟨g, he⟩ := omitted q hq i hi
    calc
      _ = (-1 : ℝ)^q.card * (∑ x, weight x * g (drop i x)) := by
        rw [mul_sum]
        exact sum_congr rfl fun x _ => by rw [he, mul_left_comm]
      _ = 0 := by rw [zeroFiber (drop i) weight g (zero i (mem_powerset.mp hq hi)), mul_zero]
  · simp

#print axioms zeroFiber
#print axioms subtract
end Exterior

/-! Choose one free occurrence at each distinct occupied physical site.
Flipping the chosen occurrences toggles their pair parities independently. -/
namespace PairCount
variable {Ω J : Type*} [Fintype Ω] [Fintype J] [DecidableEq J]

theorem full (parity : Ω → J → Bool) (flip : (J → Bool) → Ω → Ω)
    (twice : ∀ a x, flip a (flip a x) = x)
    (toggle : ∀ a x j, parity (flip a x) j = (parity x j ^^ a j)) :
    Fintype.card Ω = 2^Fintype.card J *
      Fintype.card {x : Ω // parity x = fun _ => false} := by
  have heal (x : Ω) : parity (flip (parity x) x) = fun _ => false := by
    funext j
    rw [toggle]
    cases parity x j <;> rfl
  let e : Ω ≃ (J → Bool) × {x : Ω // parity x = fun _ => false} := {
    toFun := fun x => (parity x, ⟨flip (parity x) x, heal x⟩)
    invFun := fun p => flip p.1 p.2.1
    left_inv := fun x => twice (parity x) x
    right_inv := by
      rintro ⟨a,x,hx⟩
      have eq : parity (flip a x) = a := by
        funext j
        rw [toggle, hx]
        cases a j <;> rfl
      exact Prod.ext eq (Subtype.ext (show flip (parity (flip a x)) (flip a x) = x by
        rw [eq, twice]))
  }
  rw [Fintype.card_congr e, Fintype.card_prod, Fintype.card_fun, Fintype.card_bool]

#print axioms full
end PairCount
