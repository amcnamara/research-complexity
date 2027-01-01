import Mathlib.Order.Interval.Finset.Fin
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Increment differences in flags.md.
p and q may use unrelated negative vertices. Only values of their
prefix increments on the respective active indices must vanish. -/
namespace OuterFlags
open Finset

variable {s b a : ℕ}

abbrev Profile (s a : ℕ) := Fin a → Equiv.Perm (Fin s)

def pairCost (p : Equiv.Perm (Fin s)) (X : Finset (Fin s)) (j k : Fin s) : ℤ :=
  if p j < p k ∧ j ∉ X ∧ k ∈ X then 1 else 0

def inversion (p : Equiv.Perm (Fin s)) (X : Finset (Fin s)) : ℤ :=
  ∑ j, ∑ k, pairCost p X j k

theorem oneBit (p : Equiv.Perm (Fin s)) (X : Finset (Fin s)) (i : Fin s)
    (hi : i ∉ X) (j k : Fin s) :
    pairCost p (insert i X) j k - pairCost p X j k =
      (if k = i then (if p j < p i ∧ j ∉ X then (1:ℤ) else 0) else 0) -
      (if j = i then (if p i < p k ∧ k ∈ X then (1:ℤ) else 0) else 0) := by
  by_cases hj : j = i <;> by_cases hk : k = i <;>
    simp [pairCost, hj, hk, hi]

theorem step (p : Equiv.Perm (Fin s)) (X : Finset (Fin s)) (i : Fin s)
    (hi : i ∉ X) :
    inversion p (insert i X) - inversion p X =
      ∑ j, ((if p j < p i then (1:ℤ) else 0) - if j ∈ X then 1 else 0) := by
  unfold inversion
  rw [← sum_sub_distrib]
  simp_rw [← sum_sub_distrib, oneBit p X i hi]
  simp_rw [sum_sub_distrib]
  rw [sum_comm (f := fun j k => if j = i then
       (if p i < p k ∧ k ∈ X then (1:ℤ) else 0) else 0)]
  simp only [sum_ite_eq', sum_ite_eq, mem_univ, if_true, sum_ite_irrel]
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro j _
  rcases lt_trichotomy (p j) (p i) with h|h|h
  · by_cases hmem : j ∈ X <;> simp [h, not_lt_of_gt h, hmem]
  · have he : j = i := p.injective h
    simp [he, hi]
  · by_cases hmem : j ∈ X <;> simp [h, not_lt_of_gt h, hmem]

def pre (q : Equiv.Perm (Fin s)) (i : Fin s) :=
  univ.filter (fun j => q j < q i)

theorem countBefore (q : Equiv.Perm (Fin s)) (i : Fin s) :
    (∑ j, (if q j < q i then (1:ℤ) else 0)) = (q i).val := by
  rw [Equiv.sum_comp q (fun j => if j < q i then (1:ℤ) else 0)]
  simp [← sum_filter]
  have hf : univ.filter (fun j => j < q i) = Finset.Iio (q i) := by ext; simp
  rw [hf, Fin.card_Iio]

theorem atPrefix (p q : Equiv.Perm (Fin s)) (i : Fin s) :
    inversion p (insert i (pre q i)) - inversion p (pre q i) =
      ((p i).val : ℤ) - (q i).val := by
  rw [step p _ i (by simp [pre]), sum_sub_distrib, countBefore]
  simp only [pre, mem_filter, mem_univ, true_and, countBefore]

/-- A common index code is impossible for two different arrays. For a fixed p,
the last hypothesis is precisely what a basis of coordinate restrictions
to the increment-difference space guarantees, since p's own step is zero
on J(p). -/
theorem separate (d : Profile s a → Fin a → Fin s → Fin b → ℝ)
    (c : Profile s a → Fin b → ℝ)
    (code : Profile s a → Finset (Fin b))
    (active : ∀ p j, j ∈ code p → c p j ≠ 0)
    (zero : ∀ p l i j, c p j ≠ 0 → d p l i j = 0)
    (read : ∀ p q l i, (∑ j, c p j * d q l i j) =
      (((p l) i).val : ℝ) - ((q l) i).val)
    (basis : ∀ p q l i, (∀ j ∈ code p, d q l i j - d p l i j = 0) →
      ∀ j, c p j ≠ 0 → d q l i j - d p l i j = 0) :
    Function.Injective code := by
  intro p q he
  funext l
  apply Equiv.ext
  intro i
  have h := basis p q l i (by
    intro j hj
    rw [zero p l i j (active p j hj), zero q l i j (active q j (he ▸ hj)), sub_zero])
  have hsum : (∑ j, c p j * d q l i j) = 0 := by
    apply sum_eq_zero
    intro j _
    by_cases hz : c p j = 0
    · simp [hz]
    · rw [sub_eq_zero.mp (h j hz), zero p l i j hz, mul_zero]
  rw [read] at hsum
  apply Fin.ext
  exact_mod_cast sub_eq_zero.mp hsum

#print axioms oneBit
#print axioms step
#print axioms countBefore
#print axioms atPrefix
#print axioms separate
end OuterFlags
