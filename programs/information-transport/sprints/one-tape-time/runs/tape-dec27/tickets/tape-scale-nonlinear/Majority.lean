import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith

/-!
An integer version of the multiplicative weights argument. A pattern
correct up to a 1/b fraction for each weighting gives an exact majority.
-/

namespace PatternMajority

open Finset

variable {P I : Type*} [Fintype I]

def misses (x : I → Bool) (value : P → I → Bool) {t : ℕ}
    (list : Fin t → P) (i : I) : ℕ :=
  ∑ j, if value (list j) i = x i then 0 else 1

theorem cost (x : I → Bool) (value : P → I → Bool) (b : ℕ)
    (approx : ∀ w : I → ℕ, ∃ p, b * (∑ i, if value p i = x i then 0 else w i) ≤ ∑ i, w i)
    (t : ℕ) :
    ∃ list : Fin t → P, (∑ i, b ^ misses x value list i) ≤ 2^t * Fintype.card I := by
  induction t with
  | zero => exact ⟨Fin.elim0, by simp [misses]⟩
  | succ t ih =>
    obtain ⟨list, bound⟩ := ih
    let w := fun i => b ^ misses x value list i
    obtain ⟨p, hp⟩ := approx w
    let more : Fin (t+1) → P := Fin.cons p list
    have update (i : I) :
        b ^ misses x value more i ≤ w i + b * (if value p i = x i then 0 else w i) := by
      have eq : misses x value more i = (if value p i = x i then 0 else 1) +
          misses x value list i := by
        unfold misses
        rw [Fin.sum_univ_succ]
        simp [more]
      rw [eq, pow_add]
      by_cases h : value p i = x i <;> simp [h, w]
    refine ⟨more, (sum_le_sum (fun i _ => update i)).trans ?_⟩
    rw [sum_add_distrib, ← mul_sum, pow_succ]
    change (∑ i, w i) ≤ _ at bound
    nlinarith

theorem majority (x : I → Bool) (value : P → I → Bool) (b r : ℕ) (hb : 1 ≤ b)
    (approx : ∀ w : I → ℕ, ∃ p, b * (∑ i, if value p i = x i then 0 else w i) ≤ ∑ i, w i)
    (slack : 2^(2*r+1) * Fintype.card I < b^(r+1)) :
    ∃ list : Fin (2*r+1) → P, ∀ i, misses x value list i ≤ r := by
  obtain ⟨list, h⟩ := cost x value b approx (2*r+1)
  refine ⟨list, fun i => ?_⟩
  by_contra! hbad
  have single : b ^ misses x value list i ≤ ∑ j, b ^ misses x value list j :=
    single_le_sum (f := fun j => b ^ misses x value list j)
      (fun _ _ => Nat.zero_le _) (mem_univ i)
  exact not_le.mpr slack ((Nat.pow_le_pow_right hb hbad).trans (single.trans h))

#print axioms cost
#print axioms majority

end PatternMajority
