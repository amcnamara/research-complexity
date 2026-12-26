import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Adversarial
open Finset

variable {I E : Type} [DecidableEq E]

/-- Lower each variable threshold to what the positive leaves force.
    At most one deletion per group is necessary. -/
theorem trim (d : ℕ) (X P : Finset E) (sub : P ⊆ X)
    (small : X.card ≤ d+1) :
    ∃ Z, P ⊆ Z ∧ Z ⊆ X ∧ X.card ≤ Z.card + 1 ∧
      (d < Z.card ↔ d < P.card) := by
  by_cases h : X.card ≤ d
  · refine ⟨X, sub, Subset.rfl, by omega, ?_⟩
    have := card_le_card sub
    omega
  by_cases p : d < P.card
  · exact ⟨X, sub, Subset.rfl, by omega, by omega⟩
  obtain ⟨e, hx, hp⟩ := exists_mem_not_mem_of_card_lt_card
    (show P.card < X.card by omega)
  refine ⟨X.erase e, ?_, erase_subset e X, ?_, ?_⟩
  · intro i hi
    exact mem_erase.mpr ⟨by rintro rfl; exact hp hi, sub hi⟩
  · rw [card_erase_of_mem hx]
    omega
  · rw [card_erase_of_mem hx]
    omega

def active (U : Finset I) (d : ℕ) (X : I → Finset E) :=
  U.filter (fun i => d < (X i).card)

def weight (U : Finset I) (X : I → Finset E) := ∑ i ∈ U, (X i).card

/-- 'sound' applies only at the exact upper total. Fixed coordinates and
    all unchanged negative leaves are abstracted into that premise. -/
theorem force (U : Finset I) (X P : I → Finset E) (D T : Finset E)
    (d g : ℕ) (f : Finset I → Prop) (sub : ∀ i, P i ⊆ X i)
    (small : ∀ i, (X i).card ≤ d+1) (room : T.card + U.card + g ≤ D.card)
    (sound : ∀ Z : I → Finset E, (∀ i, P i ⊆ Z i) → (∀ i, Z i ⊆ X i) →
      ∀ R : Finset E, R ⊆ D → Disjoint R T →
      weight U Z + R.card = weight U X + g → f (active U d Z)) :
    f (active U d P) := by
  choose Z hZ using fun i => trim d (X i) (P i) (sub i) (small i)
  have le : weight U Z ≤ weight U X :=
    sum_le_sum fun i _ => card_le_card (hZ i).2.1
  have bound : weight U X ≤ weight U Z + U.card := by
    have s := sum_le_sum (s := U) fun i _ => (hZ i).2.2.1
    rw [sum_add_distrib, sum_const, Nat.nsmul_eq_mul, Nat.mul_one] at s
    exact s
  have avail : weight U X + g - weight U Z ≤ (D \ T).card := by
    have := card_le_card_sdiff_add_card (s := D) (t := T)
    omega
  obtain ⟨R, clear, size⟩ := exists_subset_card_eq avail
  have agree : active U d P = active U d Z := by
    ext i
    simp only [active, mem_filter, (hZ i).2.2.2]
  rw [agree]
  exact sound Z (fun i => (hZ i).1) (fun i => (hZ i).2.1) R
    (clear.trans sdiff_subset) (disjoint_left.mpr fun _ h => (mem_sdiff.mp (clear h)).2)
    (by omega)

#print axioms trim
#print axioms force

end Adversarial
