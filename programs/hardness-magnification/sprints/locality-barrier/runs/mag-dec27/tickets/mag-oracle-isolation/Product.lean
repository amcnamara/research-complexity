import Mathlib.Algebra.Field.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/- Binary monomials multiplied by unit-valued product functions over a field.
   Each expanded term may use a different agreeing coordinate. -/
namespace IsolationProduct

variable {X K J : Type} [Fintype X] [DecidableEq X] [Field K]

def factor (u : K) (b : Bool) : K := if b then u else 1

def term (S : Finset X) (u : X → K) (z : X → Bool) : K :=
  ∏ i, factor (u i) (z i) * (if i ∈ S then (if z i then 1 else 0) else 1)

def weight (a : X → K) (z : X → Bool) : K :=
  ∏ i, factor (a i)⁻¹ (z i)

omit [DecidableEq X] in
theorem fullWeight (a : X → K) (nz : ∀ i, a i ≠ 0) (z : X → Bool) :
    weight a z ≠ 0 := by
  apply Finset.prod_ne_zero_iff.mpr
  intro i _
  cases h : z i <;> simp [factor, nz i]

variable [CharP K 2]

theorem kill (S : Finset X) (u a : X → K) (nz : ∀ i, a i ≠ 0)
    (i : X) (out : i ∉ S) (eq : u i = a i) :
    ∑ z : X → Bool, weight a z * term S u z = 0 := by
  let pair : X → Bool → K := fun j b =>
    factor (a j)⁻¹ b * (factor (u j) b * (if j ∈ S then (if b then 1 else 0) else 1))
  have char : (1 : K) + 1 = 0 := by
    simpa only [Nat.cast_ofNat, one_add_one_eq_two] using CharP.cast_eq_zero K 2
  calc
    _ = ∑ z : X → Bool, ∏ j, pair j (z j) := by
      apply Finset.sum_congr rfl
      intro z _
      simp only [weight, term, pair, Finset.prod_mul_distrib]
    _ = ∏ j, ∑ b, pair j b := (Fintype.prod_sum pair).symm
    _ = 0 := by
      apply Finset.prod_eq_zero (Finset.mem_univ i)
      rw [Fintype.sum_bool]
      simp [pair, factor, out, eq, inv_mul_cancel₀ (nz i), char]

/-- The coefficient-weighted sum on a point of the Boolean cube cannot be
    a sum of monomial terms of degree below every row agreement count. -/
theorem lower [Fintype J] (a : X → K) (nz : ∀ i, a i ≠ 0)
    (u : J → X → K) (S T : J → Finset X) (c : J → K)
    (agree : ∀ j i, i ∈ T j → u j i = a i)
    (x : X → Bool) (b : K) (hb : b ≠ 0)
    (identity : ∀ z, ∑ j, c j * term (S j) (u j) z = if z = x then b else 0) :
    ∃ j, (T j).card ≤ (S j).card := by
  by_contra none
  have zero (j : J) : ∑ z : X → Bool, weight a z * term (S j) (u j) z = 0 := by
    have miss : ¬ T j ⊆ S j := fun h => none ⟨j, Finset.card_le_card h⟩
    obtain ⟨i,hi,hs⟩ := Finset.not_subset.mp miss
    exact kill _ _ _ nz i hs (agree j i hi)
  have e : weight a x * b = 0 := by
    calc
      _ = ∑ z : X → Bool, weight a z * (∑ j, c j * term (S j) (u j) z) := by
        simp_rw [identity]
        simp [mul_ite]
      _ = ∑ j, c j * ∑ z : X → Bool, weight a z * term (S j) (u j) z := by
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl
          (fun z _ => mul_left_comm _ _ _))
      _ = 0 := by simp [zero]
  exact (mul_ne_zero (fullWeight a nz x) hb) e

#print axioms fullWeight
#print axioms kill
#print axioms lower
end IsolationProduct
