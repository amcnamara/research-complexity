import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Order.WellFounded
import Mathlib.Tactic.NormNum

/- A fixed column table, with completely arbitrary nonnegative offsets attaining
   zero. The geometric realization of each row as a mixture is separate. -/
namespace SwitchOrders

open Finset
variable {m p b : ℕ}

def loss (h : ℕ) : ℕ := (h - 1) * (h - 2) / 2 + (if h = 0 then 1 else 0)

theorem opposed (x y z : Bool) :
    let h := x.toNat + (1 - y.toNat) + z.toNat
    loss h = loss (3 - h) ∧
    loss h = if (z && x && !y) || (!z && !x && y) then 1 else 0 := by
  cases x <;> cases y <;> cases z <;> decide

abbrev Orders (p m : ℕ) := Fin p → Equiv.Perm (Fin m)

def initial (π : Equiv.Perm (Fin m)) (S : Set (Fin m)) : Prop :=
  ∀ i j, π i < π j → j ∈ S → i ∈ S

theorem from_initial {π ρ : Equiv.Perm (Fin m)}
    (h : ∀ S, initial π S → initial ρ S) : π = ρ := by
  have hs : StrictMono (ρ ∘ π.symm) := by
    intro a b hab
    change ρ (π.symm a) < ρ (π.symm b)
    rcases lt_trichotomy (ρ (π.symm a)) (ρ (π.symm b)) with ha | he | hb
    · exact ha
    · exact (ne_of_lt hab (π.symm.injective (ρ.injective he))).elim
    · have hc := h {i | π i ≤ a}
        (fun i j hij hj => le_trans hij.le hj) (π.symm b) (π.symm a) hb
        (show π (π.symm a) ≤ a by simp)
      change π (π.symm b) ≤ a at hc
      rw [π.apply_symm_apply] at hc
      exact (not_le.mpr hab hc).elim
  apply Equiv.ext
  intro i
  have e := le_antisymm (hs.le_id (π i)) (hs.id_le (π i))
  simpa using e.symm

/-- The same support forces the same zeros, even on losing columns. -/
theorem zero_of_subset {u v g : Fin b → ℝ} (hu : ∀ i, 0 ≤ u i)
    (hg : ∀ i, 0 ≤ g i) (hs : ∀ i, 0 < v i → 0 < u i)
    (hv : ∀ i, 0 ≤ v i) (h : ∑ i, u i * g i = 0) :
    ∑ i, v i * g i = 0 := by
  apply sum_eq_zero
  intro i hi
  by_cases he : 0 < v i
  · have he' := single_le_sum (f := fun j => u j * g j)
      (fun j _ => mul_nonneg (hu j) (hg j)) hi
    rw [h] at he'
    have hz := le_of_not_gt fun hp => not_lt_of_ge he' (mul_pos (hs i he) hp)
    rw [le_antisymm hz (hg i), mul_zero]
  · rw [le_antisymm (le_of_not_gt he) (hv i), zero_mul]

/-- A different negative vertex can attain zero for every order. -/
theorem width {Q : Type} (c : Orders p m → Fin b → ℝ)
    (f : Fin p → Set (Fin m) → Q → Fin b → ℝ)
    (hc : ∀ π i, 0 ≤ c π i) (hf : ∀ j S q i, 0 ≤ f j S q i)
    (h : ∀ π j S, initial (π j) S ↔ ∃ q, ∑ i, c π i * f j S q i = 0) :
    (Nat.factorial m)^p ≤ 2^b := by
  classical
  let code : Orders p m → Set (Fin b) := fun π => {i | 0 < c π i}
  have hinj : Function.Injective code := by
    intro π ρ he
    funext j
    apply from_initial
    intro S ht
    obtain ⟨q,hq⟩ := (h π j S).mp ht
    refine (h ρ j S).mpr ⟨q, zero_of_subset (hc π) (hf j S q) ?_ (hc ρ) hq⟩
    intro i hi
    change i ∈ code π
    rw [he]
    exact hi
  simpa [Orders, Fintype.card_fun, Fintype.card_perm, Fintype.card_set]
    using Fintype.card_le_of_injective code hinj

#print axioms opposed
#print axioms from_initial
#print axioms zero_of_subset
#print axioms width

end SwitchOrders
