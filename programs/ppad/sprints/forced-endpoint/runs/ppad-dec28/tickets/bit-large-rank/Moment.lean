import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Ring

/- Finite rational weights. Good k P asserts that P is a product of
   observables on k indices with a direct sum of the selected spans.
   A fresh index preserves this property and factors in expectation.
   Skips may be completely dependent. -/
namespace WeightedExposure

variable {X I : Type} [Fintype X] [Fintype I]

def mass (f : X → ℚ) : ℚ := ∑ x, f x

theorem moment
    (Y : I → X → ℚ) (v : I → ℚ) (R A : ℚ) (q : ℕ)
    (good : ℕ → (X → ℚ) → Prop) (start : good 0 (fun _ => 1))
    (nonneg : ∀ j x, 0 ≤ Y j x) (vpos : ∀ j, 0 ≤ v j)
    (rpos : 0 ≤ R) (apos : 0 ≤ A)
    (cost : (∑ j, v j) ≤ A)
    (bound : ∀ j x, Y j x ≤ R * v j)
    (step : ∀ k P, k < q → good k P → ∃ skip : I → Bool,
      (∑ j, if skip j then R * v j else 0) ≤ A ∧
      ∀ j, skip j = false →
        good (k+1) (fun x => P x * Y j x) ∧
        mass (fun x => P x * Y j x) = mass P * v j) :
    (∑ x, (∑ j, Y j x)^q) ≤ mass (fun _ : X => 1) * (2*A)^q := by
  let Z := fun x => ∑ j, Y j x
  have zpos : ∀ x, 0 ≤ Z x := fun x => Finset.sum_nonneg (fun j _ => nonneg j x)
  have grow : ∀ t k P, k + t ≤ q → good k P → (∀ x, 0 ≤ P x) →
      (∑ x, P x * Z x ^ t) ≤ mass P * (2*A)^t := by
    intro t
    induction t with
    | zero =>
      intro k P _ _ _
      simp [mass]
    | succ t ih =>
      intro k P hk hp pn
      obtain ⟨skip, price, extend⟩ := step k P (by omega) hp
      have B := mul_nonneg (Finset.sum_nonneg (s := Finset.univ) (fun x _ => pn x))
         (pow_nonneg (mul_nonneg (by decide : (0 : ℚ) ≤ 2) apos) t)
      change 0 ≤ mass P * (2*A)^t at B
      let w := fun j => v j + if skip j then R * v j else 0
      have budget : (∑ j, w j) ≤ 2*A := by
        dsimp [w]
        rw [Finset.sum_add_distrib, two_mul]
        exact add_le_add cost price
      have one : ∀ j, (∑ x, (P x * Y j x) * Z x ^ t) ≤
          mass P * (2*A)^t * w j := by
        intro j
        cases h : skip j with
        | false =>
          obtain ⟨more, fac⟩ := extend j h
          have hi := ih (k+1) _ (by omega) more (fun x => mul_nonneg (pn x) (nonneg j x))
          rw [fac] at hi
          simpa [w, h, mul_assoc, mul_comm, mul_left_comm] using hi
        | true =>
          have old := ih k P (by omega) hp pn
          calc
            _ ≤ ∑ x, P x * Z x ^ t * (R * v j) := by
              apply Finset.sum_le_sum
              intro x _
              have h1 := mul_le_mul_of_nonneg_right
                (mul_le_mul_of_nonneg_left (bound j x) (pn x)) (pow_nonneg (zpos x) t)
              exact h1.trans_eq (by ring)
            _ ≤ mass P * (2*A)^t * (R * v j) := by
              rw [← Finset.sum_mul]
              exact mul_le_mul_of_nonneg_right old (mul_nonneg rpos (vpos j))
            _ ≤ _ := by
              apply mul_le_mul_of_nonneg_left _ B
              simp [w, h, vpos j]
      calc
        _ = ∑ j, ∑ x, (P x * Y j x) * Z x ^ t := by
          rw [Finset.sum_comm]
          apply Finset.sum_congr rfl
          intro x _
          rw [← Finset.sum_mul, ← Finset.mul_sum, pow_succ]
          change P x * (Z x ^ t * Z x) = P x * Z x * Z x ^ t
          ring
        _ ≤ ∑ j, mass P * (2*A)^t * w j := Finset.sum_le_sum (fun j _ => one j)
        _ ≤ mass P * (2*A)^(t+1) := by
          rw [← Finset.mul_sum, pow_succ, ← mul_assoc]
          exact mul_le_mul_of_nonneg_left budget B
  simpa [Z] using grow q 0 _ (by omega) start (fun _ => by decide)

#print axioms moment
end WeightedExposure
