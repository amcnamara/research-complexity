import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Order.WellFounded
import Mathlib.Order.WellFoundedSet
import Mathlib.Tactic.NormNum

/-! A row per order array, with arbitrary nonnegative column offsets
attaining zero. Negative optimizers do not have to be common. -/
namespace MixtureOrders

open Finset
variable {m d b : ℕ}
abbrev OrderArray (m d : ℕ) := Fin d → Equiv.Perm (Fin m)
abbrev Word (m : ℕ) := Fin m → Bool

/-- For the mask i+, j-, the selector is on iff j comes first.
The factor 2 clears the denominator of g. -/
theorem hit (x y rev : Bool) :
    let h : ℤ := (x.toNat : ℤ) + (1 - (y.toNat : ℤ)) + (rev.toNat : ℤ)
    (h - 1) * (h - 2) =
      if (rev = false ∧ x = false ∧ y = true) ∨
         (rev = true ∧ y = false ∧ x = true) then 2 else 0 := by
  cases x <;> cases y <;> cases rev <;> decide

def Initial (p : Equiv.Perm (Fin m)) (x : Word m) : Prop :=
  ∀ i j, p i < p j → x j = true → x i = true

/-- Sum of inversions, before normalization by the number of unordered pairs. -/
noncomputable def cost (p : Equiv.Perm (Fin m)) (x : Word m) : ℝ :=
  ∑ i, ∑ j, if p i < p j ∧ x i = false ∧ x j = true then (1 : ℝ) else 0

theorem cost_nonneg (p : Equiv.Perm (Fin m)) (x : Word m) : 0 ≤ cost p x := by
  apply sum_nonneg
  intro i _
  apply sum_nonneg
  intro j _
  split <;> simp

theorem cost_zero (p : Equiv.Perm (Fin m)) (x : Word m) :
    cost p x = 0 ↔ Initial p x := by
  have nn (i j : Fin m) :
      0 ≤ if p i < p j ∧ x i = false ∧ x j = true then (1 : ℝ) else 0 := by
    split <;> simp
  unfold cost
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => sum_nonneg (fun j _ => nn i j))]
  simp only [sum_eq_zero_iff_of_nonneg (fun j _ => nn _ j), mem_univ, true_implies]
  constructor
  · intro h i j hij hj
    cases hi : x i with
    | true => rfl
    | false => simpa [hij, hi, hj] using h i j
  · intro h i j
    split
    · next e => exact absurd (h i j e.1 e.2.2) (by simp [e.2.1])
    · rfl

theorem order_eq {p q : Equiv.Perm (Fin m)}
    (incl : ∀ x, Initial p x → Initial q x) : p = q := by
  have mono : StrictMono (fun i => p (q.symm i)) := by
    intro i j hij
    let x : Word m := fun k => decide (p k ≤ p (q.symm j))
    have hx : Initial p x := by
      simp only [Initial, x, decide_eq_true_eq]
      exact fun _ _ h h' => le_trans h.le h'
    have he := incl x hx (q.symm i) (q.symm j) (by simpa using hij) (by simp [x])
    have le : p (q.symm i) ≤ p (q.symm j) := by simpa [x] using he
    exact lt_of_le_of_ne le (fun e => hij.ne (q.symm.injective (p.injective e)))
  apply Equiv.ext
  intro k
  have h := le_antisymm (mono.apply_le (x := q k)) (mono.le_apply (x := q k))
  simpa using h

/-- Width counts physical indices even with an arbitrary offset on each
row, arbitrary ties and a new choice of the zero offset in every row. -/
theorem width {Z : Type*} (T : OrderArray m d → Z → ℝ)
    (hT : ∀ p z, 0 ≤ T p z) (att : ∀ p, ∃ z, T p z = 0)
    (c : OrderArray m d → Fin b → ℝ)
    (f : Fin d → Word m → Z → Fin b → ℝ)
    (hc : ∀ p l, 0 ≤ c p l) (hf : ∀ a x z l, 0 ≤ f a x z l)
    (fac : ∀ p a x z, cost (p a) x + T p z = ∑ l, c p l * f a x z l) :
    Nat.factorial m ^ d ≤ 2 ^ b := by
  let supp (p : OrderArray m d) : Set (Fin b) := {l | c p l ≠ 0}
  have inj : Function.Injective supp := by
    intro p q he
    funext a
    apply order_eq
    intro x hx
    obtain ⟨z, hz⟩ := att p
    have eq : (∑ l, c p l * f a x z l) = 0 := by
      rw [← fac, (cost_zero _ _).mpr hx, hz, add_zero]
    have each := (sum_eq_zero_iff_of_nonneg
      (fun l _ => mul_nonneg (hc p l) (hf a x z l))).mp eq
    have eq' : cost (q a) x + T q z = 0 := by
      rw [fac]
      apply sum_eq_zero
      intro l hl
      by_cases h : c q l = 0
      · rw [h, zero_mul]
      · have hp : l ∈ supp p := by rw [he]; exact h
        rw [(mul_eq_zero.mp (each l hl)).resolve_left hp, mul_zero]
    apply (cost_zero _ _).mp
    exact le_antisymm ((le_add_of_nonneg_right (hT q z)).trans eq'.le) (cost_nonneg _ _)
  simpa only [OrderArray, Fintype.card_fun, Fintype.card_set, Fintype.card_perm,
    Fintype.card_fin] using Fintype.card_le_of_injective supp inj

#print axioms hit
#print axioms cost_nonneg
#print axioms cost_zero
#print axioms order_eq
#print axioms width
end MixtureOrders
