import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

namespace Common.Stack
open Finset
open scoped Classical

variable {X S : Type} [Fintype X]

/-- Count sequences that stay within the rank cap at every prefix. -/
noncomputable def paths (step : S → X → S) (ok : S → Prop) : ℕ → S → ℕ
  | 0, _ => 1
  | l+1, s => ∑ x : X, if ok (step s x) then paths step ok l (step s x) else 0

/-- Fuel counts how many more full blocks fit. At any state at
    most a 1/d fraction of extensions can stall and stay valid. -/
theorem exposure (step : S → X → S) (ok : S → Prop)
    (fuel : S → ℕ) (d : ℕ) (pos : 1 ≤ d)
    (mono : ∀ s x, fuel (step s x) ≤ fuel s)
    (few : ∀ s, (univ.filter fun x => ok (step s x) ∧
       fuel (step s x) = fuel s).card * d ≤ Fintype.card X)
    (l : ℕ) (s : S) :
    d^l * paths step ok l s ≤ (2 * Fintype.card X)^l * d^(fuel s) := by
  induction l generalizing s with
  | zero => simpa [paths] using one_le_pow₀ (n := fuel s) pos
  | succ l ih =>
    let f (x : X) := step s x
    let W := (2 * Fintype.card X)^l * d^(fuel s)
    let stall (x : X) := ok (f x) ∧ fuel (f x) = fuel s
    have each (x : X) (_ : x ∈ (univ : Finset X)) :
        d^(l+1) * (if ok (f x) then paths step ok l (f x) else 0) ≤
          W + (if stall x then d * W else 0) := by
      by_cases hx : ok (f x)
      · rw [if_pos hx,pow_succ',mul_assoc]
        apply (Nat.mul_le_mul_left d (ih (f x))).trans
        by_cases same : fuel (f x) = fuel s
        · rw [if_pos (show stall x from ⟨hx,same⟩),same]
          exact Nat.le_add_left _ _
        · have left : fuel (f x) ≤ fuel s := mono s x
          rw [if_neg (show ¬ stall x from fun h => same h.2),add_zero,mul_left_comm,
            ← pow_succ']
          exact Nat.mul_le_mul_left _ (pow_le_pow_right₀ pos (by omega))
      · simp [hx]
    rw [paths,mul_sum]
    apply (sum_le_sum each).trans
    rw [sum_add_distrib,← sum_filter,sum_const,sum_const,smul_eq_mul,smul_eq_mul,
      card_univ,← mul_assoc _ d W]
    have pay : (univ.filter stall).card * d * W ≤ Fintype.card X * W :=
      Nat.mul_le_mul_right W (few s)
    apply (Nat.add_le_add_left pay _).trans
    unfold W
    exact le_of_eq (by ring)

#print axioms exposure
end Common.Stack
