import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace FixedArity
open Finset
variable {V : Type} [DecidableEq V]

/-- A pattern contributes to a link only at a proper subset of its literals.
The calling theorem takes its chosen finite collection of nonempty centers. -/
def extWeight (q : ℝ) (C E : Finset V) :=
  if C ⊂ E then q ^ (E.card - C.card) else 0

def link (q : ℝ) (F : Finset (Finset V)) (C : Finset V) :=
  ∑ E ∈ F, extWeight q C E

theorem mass (q : ℝ) (hq : 0 ≤ q) (S F : Finset (Finset V)) :
    ∑ C ∈ S, q^C.card * link q F C ≤
      ∑ E ∈ F, (2:ℝ)^E.card * q^E.card := by
  unfold link
  simp only [mul_sum]
  rw [sum_comm]
  apply sum_le_sum
  intro E _
  have sub : S.filter (fun C => C ⊂ E) ⊆ E.powerset := by
    intro C hc
    exact mem_powerset.mpr (mem_filter.mp hc).2.1
  calc
    _ = ∑ _C ∈ S.filter (fun C => C ⊂ E), q^E.card := by
      rw [sum_filter]
      apply sum_congr rfl
      intro C _
      by_cases hc : C ⊂ E
      · simp only [extWeight, if_pos hc, ← pow_add, Nat.add_sub_of_le (card_le_card hc.1)]
      · simp [extWeight, hc]
    _ ≤ ∑ _C ∈ E.powerset, q^E.card :=
      sum_le_sum_of_subset_of_nonneg sub fun _ _ _ => pow_nonneg hq _
    _ = _ := by rw [sum_const, nsmul_eq_mul, card_powerset, Nat.cast_pow, Nat.cast_ofNat]

theorem oneLevel (q t : ℝ) (hq : 0 ≤ q) (ht : 0 ≤ t)
    (S F : Finset (Finset V)) (cap : ∀ C ∈ S, link q F C ≤ t) :
    ∑ C ∈ S, q^C.card * (link q F C)^2 ≤
      t * ∑ E ∈ F, (2:ℝ)^E.card * q^E.card := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (mass q hq S F) ht)
  rw [mul_sum]
  apply sum_le_sum
  intro C hc
  have hL : 0 ≤ link q F C := by
    unfold link
    apply sum_nonneg
    intro E _
    unfold extWeight
    split
    · exact pow_nonneg hq _
    · exact le_refl _
  rw [mul_left_comm t, pow_two]
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (cap C hc) hL)
    (pow_nonneg hq _)

/-- The cap and the total mass are paired within each arity. -/
theorem energy (q : ℝ) (hq : 0 ≤ q) (S : Finset (Finset V)) (I : Finset ℕ)
    (F : ℕ → Finset (Finset V)) (t : ℕ → ℝ) (ht : ∀ i ∈ I, 0 ≤ t i)
    (cap : ∀ i ∈ I, ∀ C ∈ S, link q (F i) C ≤ t i) :
    ∑ C ∈ S, q^C.card * (∑ i ∈ I, link q (F i) C)^2 ≤
      I.card * ∑ i ∈ I, t i * (∑ E ∈ F i, (2:ℝ)^E.card * q^E.card) := by
  calc
    _ ≤ ∑ C ∈ S, q^C.card * (I.card * ∑ i ∈ I, (link q (F i) C)^2) := by
      apply sum_le_sum
      intro C _
      exact mul_le_mul_of_nonneg_left sq_sum_le_card_mul_sum_sq (pow_nonneg hq _)
    _ = I.card * ∑ i ∈ I, ∑ C ∈ S, q^C.card * (link q (F i) C)^2 := by
      rw [sum_comm (s := I), mul_sum]
      apply sum_congr rfl
      intro C _
      rw [mul_left_comm, mul_sum (s := I)]
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (sum_le_sum fun i hi => oneLevel q (t i) hq (ht i hi) S (F i) (cap i hi))
      (Nat.cast_nonneg _)

end FixedArity

#print axioms FixedArity.mass
#print axioms FixedArity.oneLevel
#print axioms FixedArity.energy
