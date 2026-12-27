import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

/- A paired history has a label for each port and each target bit.
   Separate the finite counting steps from the tape and Fourier arguments. -/
namespace BudgetReview
open Finset

section Block
variable {V L : Type} [Fintype V] [DecidableEq V] [DecidableEq L]

/-- A differing shear edge comes from a split bundle or goes to a
    separated target. The largest class is split before the target scan. -/
theorem bill (T : Fin 4 → Equiv.Perm V)
    (zero y : V → L) (port : Fin 4 → V → L)
    (largest broken sep : Finset V)
    (detach : ∀ v ∈ largest, zero v ≠ y v)
    (bundle : ∀ v ∉ broken, ∀ j, port j v = zero v)
    (joined : ∀ v ∉ sep, zero v = y v ∧ ∀ j, port j ((T j).symm v) = y v)
    (gap : Fintype.card V ≤ largest.card +
      56 * ∑ j, ∑ v, if zero v ≠ zero (T j v) then 1 else 0) :
    Fintype.card V ≤ 225 * sep.card + 224 * broken.card := by
  have sub : largest ⊆ sep := by
    intro v hv
    by_contra miss
    exact detach v hv (joined v miss).1
  have edge (j : Fin 4) (v : V) :
      (if zero v ≠ zero (T j v) then 1 else 0) ≤
        (if v ∈ broken then 1 else 0) + (if T j v ∈ sep then 1 else 0) := by
    by_cases b : v ∈ broken
    · simp only [if_pos b]
      split <;> omega
    by_cases s : T j v ∈ sep
    · simp only [if_pos s]
      split <;> omega
    obtain ⟨first, other⟩ := joined (T j v) s
    have eq := other j
    rw [Equiv.symm_apply_apply, bundle v b j] at eq
    rw [if_neg (not_not.mpr (eq.trans first.symm))]
    exact Nat.zero_le _
  have component (j : Fin 4) :
      (∑ v, if zero v ≠ zero (T j v) then 1 else 0) ≤ broken.card + sep.card := by
    have step := sum_le_sum (s := univ) (fun v _ => edge j v)
    rw [sum_add_distrib, Equiv.sum_comp (T j) (fun w => if w ∈ sep then (1 : ℕ) else 0)] at step
    simpa only [sum_boole, filter_mem_eq_inter, univ_inter, Nat.cast_id] using step
  have total := sum_le_sum (s := univ) (fun j _ => component j)
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at total
  have := card_le_card sub
  omega
end Block

section Seeds
variable {U L J : Type} [Fintype U] [DecidableEq U] [DecidableEq L]

/-- On any set of coordinates separated from some checked port in
    either path, soundness of mixing one label fixes all these bits. -/
theorem projected (E : Finset (U → Bool)) (S : Finset U)
    (target : U → L) (port : U → J → L) (checked : Bool → U → J → Prop)
    (split : ∀ i ∈ S, ∃ b j, checked b i j ∧ port i j ≠ target i)
    (sound : ∀ x ∈ E, ∀ y ∈ E, ∀ c b i j, checked b i j →
      (if port i j = c then x i else y i) = (if target i = c then x i else y i)) :
    E.card ≤ 2 ^ (Fintype.card U - S.card) := by
  classical
  let rest : E → (↥(Sᶜ) → Bool) := fun x i => x.val i.val
  have inj : Function.Injective rest := by
    intro x y eq
    apply Subtype.ext
    funext i
    by_cases hi : i ∈ S
    · obtain ⟨b, j, use, diff⟩ := split i hi
      have he := sound x.val x.property y.val y.property (port i j) b i j use
      simpa only [if_pos rfl, if_neg (Ne.symm diff)] using he
    · exact congrFun eq ⟨i, mem_compl.mpr hi⟩
  simpa only [Fintype.card_coe, Fintype.card_fun, Fintype.card_bool,
    card_compl] using Fintype.card_le_of_injective rest inj
end Seeds

#print axioms bill
#print axioms projected
end BudgetReview
