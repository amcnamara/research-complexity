import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.NormNum

/- A terminal code has one ternary value per active root, then a
sparse vector for the suppressed tree paths and the exceptional names.
Each zero in the sparse part gets weight 4096. -/
namespace LocalExchange
open Finset

def wt (d : Fin 3) : ℕ := if d = 0 then 4096 else 1

theorem mass (n : ℕ) :
    (∑ x : Fin n → Fin 3, ∏ i, wt (x i)) = 4098^n := by
  have h : ∑ a : Fin 3, wt a = 4098 := by decide
  rw [← Fintype.prod_sum (fun (_ : Fin n) (x : Fin 3) => wt x)]
  simp [h]

/-- Counting with a sparse error position budget. The input is any injective
code, without an assumption that every sparse code is realized. -/
theorem count {U : Type} [Fintype U] {r n q : ℕ}
    (c : U → (Fin r → Fin 3) × (Fin n → Fin 3))
    (inj : Function.Injective c)
    (err : ∀ u, (univ.filter (fun j => (c u).2 j ≠ 0)).card ≤ q) :
    Fintype.card U * 4096^(n-q) ≤ 3^r * 4098^n := by
  classical
  let w (z : (Fin r → Fin 3) × (Fin n → Fin 3)) := ∏ i, wt (z.2 i)
  have bound (u : U) : 4096^(n-q) ≤ w (c u) := by
    have h := filter_card_add_filter_neg_card_eq_card (s := univ)
      (p := fun j => (c u).2 j = 0)
    rw [card_univ,Fintype.card_fin] at h
    have a := err u
    simp only [ne_eq] at a
    unfold w wt
    rw [← prod_filter,prod_const]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have hl : Fintype.card U * 4096^(n-q) ≤ ∑ z ∈ univ.image c, w z := by
    rw [sum_image inj.injOn]
    simpa using (sum_le_sum (s := univ) (fun u _ => bound u))
  refine hl.trans ?_
  have sub := sum_le_sum_of_subset_of_nonneg (subset_univ (univ.image c)) (f := w) (fun _ _ _ => Nat.zero_le _)
  refine sub.trans ?_
  rw [Fintype.sum_prod_type]
  simp [w,mass,Fintype.card_fun]

/-- When too many old rows still distinguish the letters, the next
witness forces a decrease, even allowing missing occurrences. -/
theorem merge {m bad disagree touched lost decrease : ℕ}
    (badRows : m < 4*bad) (choice : bad ≤ 4*disagree)
    (absent : 65536*lost ≤ m) (err : disagree ≤ touched + 2*lost)
    (coalesce : touched ≤ 2*decrease) : m < 64*decrease := by omega

/-- Root plus sparse corrections recovers a binary group price
using the representative a = 1 or 2. -/
theorem readBit (a x y : ℕ) (ha : a = 1 ∨ a = 2)
    (hx : x ≤ 1) (hy : y ≤ 1)
    (same : a*x % 3 = a*y % 3) : x = y := by
  rcases ha with rfl | rfl <;> omega

#print axioms mass
#print axioms count
#print axioms merge
#print axioms readBit
end LocalExchange
