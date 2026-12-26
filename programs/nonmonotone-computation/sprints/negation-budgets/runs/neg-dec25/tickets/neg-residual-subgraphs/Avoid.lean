import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Finset.Sigma
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- A discrete alternative to the exponential avoidance estimate.
   Force a hit by a transposition, recording the old column.
   The finite set of permutations can be a conditional cylinder. -/
namespace Avoid

open Finset
open Equiv (Perm)
variable {α : Type} [DecidableEq α]

def force (π : Perm α) (e : α × α) : Perm α :=
  π.trans (Equiv.swap (π e.1) e.2)

def hits (L : Finset (α × α)) (π : Perm α) : Finset (α × α) :=
  L.filter fun e => π e.1 = e.2

theorem hit {L : Finset (α × α)} (π : Perm α) (e : α × α) (he : e ∈ L) :
    e ∈ hits L (force π e) :=
  mem_filter.mpr ⟨he, Equiv.swap_apply_left _ _⟩

theorem two (L : Finset (α × α)) (π : Perm α) (e : α × α) :
    (hits L (force π e)).card ≤ (hits L π).card + 2 := by
  let f := (π.symm e.2, π e.1)
  have sub : hits L (force π e) ⊆ insert e (insert f (hits L π)) := by
    intro a ha
    obtain ⟨mem, eq⟩ := mem_filter.mp ha
    change Equiv.swap (π e.1) e.2 (π a.1) = a.2 at eq
    by_cases same : π a.1 = π e.1
    · rw [same, Equiv.swap_apply_left] at eq
      exact mem_insert.mpr (Or.inl (Prod.ext (π.injective same) eq.symm))
    apply mem_insert_of_mem
    by_cases other : π a.1 = e.2
    · rw [other, Equiv.swap_apply_right] at eq
      exact mem_insert.mpr (Or.inl (Prod.ext (π.apply_eq_iff_eq_symm_apply.mp other) eq.symm))
    apply mem_insert_of_mem
    rw [Equiv.swap_apply_of_ne_of_ne same other] at eq
    exact mem_filter.mpr ⟨mem,eq⟩
  have := card_le_card sub
  have := card_insert_le e (insert f (hits L π))
  have := card_insert_le f (hits L π)
  omega

abbrev Marked (α : Type) := Σ _ : Perm α, (α × α) × α

def encode (x : Perm α × (α × α)) : Marked α :=
  ⟨force x.1 x.2, x.2, x.1 x.2.1⟩

def decode (y : Marked α) : Perm α × (α × α) :=
  (y.1.trans (Equiv.swap y.2.2 y.2.1.2), y.2.1)

theorem invert (x : Perm α × (α × α)) : decode (encode x) = x := by
  obtain ⟨π,e⟩ := x
  simp only [decode, encode, force, Equiv.trans_assoc, Equiv.swap_swap]
  rfl

def few (Ω : Finset (Perm α)) (L : Finset (α × α)) (j : ℕ) :=
  Ω.filter fun π => (hits L π).card ≤ 2*j

variable [Fintype α]

theorem step (Ω : Finset (Perm α)) (L : Finset (α × α))
    (closed : ∀ π ∈ Ω, ∀ e ∈ L, force π e ∈ Ω) (j : ℕ) :
    (few Ω L j).card * L.card ≤
      (few Ω L (j+1)).card * (2*(j+1)*Fintype.card α) := by
  classical
  let f (π : Perm α) := (hits L π) ×ˢ (univ : Finset α)
  have h : ((few Ω L j) ×ˢ L).card ≤ ((few Ω L (j+1)).sigma f).card := by
    apply card_le_card_of_injOn encode
    · rintro ⟨π,e⟩ h
      obtain ⟨hp,he⟩ := mem_product.mp h
      obtain ⟨hΩ,hj⟩ := mem_filter.mp hp
      exact mem_sigma.mpr ⟨mem_filter.mpr ⟨closed π hΩ e he, by
        have := two L π e
        change (hits L π).card ≤ 2*j at hj
        change (hits L (force π e)).card ≤ 2*(j+1)
        omega⟩, mem_product.mpr ⟨hit π e he, mem_univ _⟩⟩
    · exact (Function.LeftInverse.injective (invert (α := α))).injOn
  rw [card_product, card_sigma] at h
  refine h.trans ?_
  calc
    _ ≤ ∑ _π ∈ few Ω L (j+1), 2*(j+1)*Fintype.card α := by
      apply sum_le_sum
      intro π hp
      simp only [f, card_product, card_univ]
      exact Nat.mul_le_mul_right _ (mem_filter.mp hp).2
    _ = _ := by simp

/-- Pair the first and last steps of the interval. Their two numerators
    have fixed sum, and the product is biggest at the midpoint. -/
theorem telescope (a : ℕ → ℕ) (r : ℕ) :
    ∀ i, (∀ j, i ≤ j → j < i+r → (2*i+r+1) * a j ≤ (j+1) * a (j+1)) →
      2^r * a i ≤ a (i+r) := by
  induction r using Nat.twoStepInduction with
  | zero => intro i _; simp
  | one =>
    intro i steps
    have h := steps i le_rfl (by omega)
    apply Nat.le_of_mul_le_mul_left (c := i+1) _ (by omega)
    rw [pow_one, ← Nat.mul_assoc, show (i+1)*2 = 2*i+1+1 by omega]
    exact h
  | more r ih _ =>
    intro i steps
    let c := 2*i+(r+2)+1
    have h₀ : c * a i ≤ (i+1) * a (i+1) := steps i le_rfl (by omega)
    have h₁ : c * a (i+r+1) ≤ (i+r+2) * a (i+(r+2)) :=
      steps (i+r+1) (by omega) (by omega)
    have mid : 2^r * a (i+1) ≤ a (i+r+1) := by
      rw [show i+r+1 = i+1+r by omega]
      apply ih
      intro j lo hi
      rw [show 2*(i+1)+r+1 = 2*i+(r+2)+1 by omega]
      exact steps j (by omega) (by omega)
    have pair : 4*(i+1)*(i+r+2) ≤ c*c := by
      unfold c
      nlinarith
    apply Nat.le_of_mul_le_mul_left (c := c*c) _ (by unfold c; positivity)
    calc
      _ = 4 * 2^r * c * (c * a i) := by ring
      _ ≤ 4 * 2^r * c * ((i+1) * a (i+1)) := Nat.mul_le_mul_left _ h₀
      _ = 4 * (i+1) * c * (2^r * a (i+1)) := by ring
      _ ≤ 4 * (i+1) * c * a (i+r+1) := Nat.mul_le_mul_left _ mid
      _ = 4 * (i+1) * (c * a (i+r+1)) := by ring
      _ ≤ 4 * (i+1) * ((i+r+2) * a (i+(r+2))) := Nat.mul_le_mul_left _ h₁
      _ = 4 * (i+1) * (i+r+2) * a (i+(r+2)) := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ pair

theorem avoidance (Ω : Finset (Perm α)) (L : Finset (α × α))
    (closed : ∀ π ∈ Ω, ∀ e ∈ L, force π e ∈ Ω) (r : ℕ)
    (positive : 0 < Fintype.card α) (size : 2 * Fintype.card α * (r+1) ≤ L.card) :
    2^r * (few Ω L 0).card ≤ Ω.card := by
  suffices h : 2^r * (few Ω L 0).card ≤ (few Ω L r).card from
    h.trans (card_le_card (filter_subset _ _))
  have t := telescope (fun i => (few Ω L i).card) r 0
  simp only [Nat.mul_zero, zero_add] at t
  apply t
  intro j _ _
  apply Nat.le_of_mul_le_mul_left (c := 2 * Fintype.card α) _ (by omega)
  calc
    _ = (few Ω L j).card * (2 * Fintype.card α * (r+1)) := by ring
    _ ≤ (few Ω L j).card * L.card := Nat.mul_le_mul_left _ size
    _ ≤ _ := step Ω L closed j
    _ = _ := by ring

/-- If the closed call label fails to admit a completion Q, at least
    1/M of the full permutations extending Q must be outside the label.
    The premise 'covered' says that a hit in L suffices to enter it. -/
theorem conditional (S : Finset α) (base : Perm α) (L : Finset (α × α))
    (free : ∀ e ∈ L, e.1 ∉ S ∧ ∀ i ∈ S, base i ≠ e.2)
    (M r : ℕ) (positive : 0 < Fintype.card α)
    (size : 2 * Fintype.card α * (r+1) ≤ L.card) (eps : M < 2^r)
    (represented : Perm α → Prop) [DecidablePred represented]
    (covered : ∀ π : Perm α, (∀ i ∈ S, π i = base i) →
      ∀ e ∈ L, π e.1 = e.2 → represented π) :
    let Ω := (univ : Finset (Perm α)).filter fun π => ∀ i ∈ S, π i = base i
    M * (Ω.filter fun π => ¬ represented π).card < Ω.card := by
  intro Ω
  have nonempty : Ω.Nonempty := ⟨base, mem_filter.mpr ⟨mem_univ _, fun _ _ => rfl⟩⟩
  have closed : ∀ π ∈ Ω, ∀ e ∈ L, force π e ∈ Ω := by
    intro π hp e he
    have fix := (mem_filter.mp hp).2
    obtain ⟨fresh,other⟩ := free e he
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    intro i hi
    have ne : π i ≠ π e.1 := π.injective.ne (by rintro rfl; contradiction)
    have miss : π i ≠ e.2 := by rw [fix i hi]; exact other i hi
    exact (Equiv.swap_apply_of_ne_of_ne ne miss).trans (fix i hi)
  have sub : (Ω.filter fun π => ¬ represented π) ⊆ few Ω L 0 := by
    intro π hp
    obtain ⟨mem,no⟩ := mem_filter.mp hp
    have zero : hits L π = ∅ := by
      ext e
      simp
      intro hit
      obtain ⟨he,eq⟩ := mem_filter.mp hit
      exact no (covered π (mem_filter.mp mem).2 e he eq)
    exact mem_filter.mpr ⟨mem, by simp [zero]⟩
  have a := avoidance Ω L closed r positive size
  have pos := card_pos.mpr nonempty
  refine lt_of_le_of_lt (Nat.mul_le_mul_left M (card_le_card sub)) ?_
  by_cases hz : (few Ω L 0).card = 0
  · simpa [hz] using pos
  exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right eps (by omega)) a

end Avoid

#print axioms Avoid.two
#print axioms Avoid.invert
#print axioms Avoid.step
#print axioms Avoid.telescope
#print axioms Avoid.avoidance
#print axioms Avoid.conditional
