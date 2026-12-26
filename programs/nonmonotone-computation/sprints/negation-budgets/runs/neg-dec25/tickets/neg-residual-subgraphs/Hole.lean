import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Perm
import Mathlib.Logic.Equiv.Basic
import Mathlib.Data.Finset.Sigma

/- Add a dummy column to the smaller shore. In a completion π the row
   π.symm dummy is unmatched. Follow each tree using π. After a question
   hits the unmatched row its continuation may be filled arbitrarily. -/
namespace Hole

open Finset
open Equiv (Perm)
variable {α : Type} [DecidableEq α] {dummy : α} {d : ℕ}

inductive Tree (dummy : α) : ℕ → Type
  | leaf {b : ℕ} : Tree dummy b
  | row {b : ℕ} (i : α) (child : α → Tree dummy b) : Tree dummy (b+1)
  | col {b : ℕ} (j : α) (real : j ≠ dummy) (child : α → Tree dummy b) :
      Tree dummy (b+1)

/-- All rows read, including those returned in reply to column questions. -/
def trace : {b : ℕ} → Tree dummy b → Perm α → Finset α
  | _, .leaf, _ => ∅
  | _, .row i f, π => insert i (trace (f (π i)) π)
  | _, .col j _ f, π => insert (π.symm j) (trace (f (π.symm j)) π)

theorem small (t : Tree dummy d) (π : Perm α) : (trace t π).card ≤ d := by
  induction t with
  | leaf => simp [trace]
  | row i f ih =>
    simpa only [trace] using
      (card_insert_le i (trace (f (π i)) π)).trans (Nat.add_le_add_right (ih _) 1)
  | col j real f ih =>
    simpa only [trace] using
      (card_insert_le (π.symm j) (trace (f (π.symm j)) π)).trans
        (Nat.add_le_add_right (ih _) 1)

/-- Move the unmatched row to u. -/
def move (dummy : α) (π : Perm α) (u : α) : Perm α :=
  (Equiv.swap (π.symm dummy) u).trans π

theorem stays (π : Perm α) (u i : α) (hne : i ≠ π.symm dummy) (hu : i ≠ u) :
    move dummy π u i = π i := by
  simp only [move, Equiv.trans_apply, Equiv.swap_apply_of_ne_of_ne hne hu]

/-- Until the first query at the old hole, the two paths coincide if
    the new hole was outside the first trace. -/
theorem transfer (t : Tree dummy d) (π : Perm α) (u : α)
    (hit : π.symm dummy ∈ trace t π) (free : u ∉ trace t π) :
    π.symm dummy ∈ trace t (move dummy π u) := by
  induction t with
  | leaf => simp [trace] at hit
  | row i f ih =>
    simp only [trace, mem_insert, not_or] at hit free ⊢
    rcases hit with eq | later
    · exact Or.inl eq
    by_cases h : i = π.symm dummy
    · exact Or.inl h.symm
    rw [stays π u i h (Ne.symm free.1)]
    exact Or.inr (ih _ later free.2)
  | col j real f ih =>
    simp only [trace, mem_insert, not_or] at hit free ⊢
    have ne : π.symm j ≠ π.symm dummy := π.symm.injective.ne real
    have same : (move dummy π u).symm j = π.symm j := by
      apply (move dummy π u).injective
      rw [Equiv.apply_symm_apply, stays π u _ ne (Ne.symm free.1), Equiv.apply_symm_apply]
    rw [same]
    exact Or.inr (ih _ (hit.resolve_left (Ne.symm ne)) free.2)

abbrev Pair (α : Type) := Σ _ : Perm α, α

def charge (dummy : α) (x : Pair α) : Pair α :=
  ⟨move dummy x.1 x.2, x.1.symm dummy⟩

theorem twice (x : Pair α) : charge dummy (charge dummy x) = x := by
  obtain ⟨π, u⟩ := x
  have h : (move dummy π u).symm dummy = u := by
    apply (move dummy π u).injective
    simp [move]
  simp only [charge, h]
  have back : move dummy (move dummy π u) (π.symm dummy) = π := by
    unfold move
    rw [show ((Equiv.swap (π.symm dummy) u).trans π).symm dummy = u from h]
    rw [Equiv.swap_comm u (π.symm dummy), ← Equiv.trans_assoc, Equiv.swap_swap]
    rfl
  rw [back]

variable [Fintype α]

/-- Ω can be any nonempty set of completions of the prescribed row pairs,
    closed under moving the unmatched row outside the pinned rows S. -/
theorem failure (t : Tree dummy d) (S : Finset α) (Ω : Finset (Perm α))
    (closed : ∀ π ∈ Ω, ∀ u ∉ S, move dummy π u ∈ Ω) :
    let bad := Ω.filter fun π => π.symm dummy ∈ trace t π
    bad.card * (Fintype.card α - S.card - d) ≤ Ω.card * d := by
  intro bad
  let choices (π : Perm α) := univ \ (S ∪ trace t π)
  have count (π : Perm α) :
      Fintype.card α - S.card - d ≤ (choices π).card := by
    have bound := le_card_sdiff (S ∪ trace t π) (univ : Finset α)
    rw [card_univ] at bound
    have := card_union_le S (trace t π)
    have := small t π
    unfold choices
    omega
  have cost : (bad.sigma choices).card ≤ (Ω.sigma (trace t)).card := by
    apply card_le_card_of_injOn (charge dummy)
    · rintro ⟨π,u⟩ h
      simp only [bad, mem_sigma, mem_filter, choices, mem_sdiff, mem_union, not_or] at h
      exact mem_sigma.mpr ⟨closed π h.1.1 u h.2.2.1, transfer t π u h.1.2 h.2.2.2⟩
    · exact (Function.LeftInverse.injective (twice (dummy := dummy))).injOn
  rw [card_sigma, card_sigma] at cost
  calc
    _ = ∑ _π ∈ bad, (Fintype.card α - S.card - d) := by simp
    _ ≤ ∑ π ∈ bad, (choices π).card := sum_le_sum (fun π _ => count π)
    _ ≤ ∑ π ∈ Ω, (trace t π).card := cost
    _ ≤ ∑ _π ∈ Ω, d := sum_le_sum (fun π _ => small t π)
    _ = _ := by simp

variable {E : Type}

/-- One completion serves at least half the indices, even when indices
    point to the same tree. No independence across the trees is assumed. -/
theorem many (S : Finset α) (Ω : Finset (Perm α)) (D : Finset E)
    (trees : E → Tree dummy d) (nonempty : Ω.Nonempty)
    (closed : ∀ π ∈ Ω, ∀ u ∉ S, move dummy π u ∈ Ω)
    (slack : S.card + 3*d < Fintype.card α) :
    ∃ π ∈ Ω, D.card ≤ 2 * (D.filter fun e => π.symm dummy ∉ trace (trees e) π).card := by
  have single (e : E) :
      Ω.card ≤ 2 * (Ω.filter fun π => π.symm dummy ∉ trace (trees e) π).card := by
    let bad := Ω.filter fun π => π.symm dummy ∈ trace (trees e) π
    have h : bad.card * (d*2+1) ≤ Ω.card * d :=
      (Nat.mul_le_mul_left bad.card (by omega : d*2+1 ≤ Fintype.card α - S.card - d)).trans
        (failure (trees e) S Ω closed)
    have h' : 2 * bad.card ≤ Ω.card := by
      by_contra! hlt
      have h₁ := Nat.mul_le_mul_right d hlt.le
      have h₂ : bad.card * (d*2+1) = 2*bad.card*d + bad.card := by
        rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm d 2, ← Nat.mul_assoc,
          Nat.mul_comm bad.card 2]
      omega
    have eq := filter_card_add_filter_neg_card_eq_card (s := Ω)
      (fun π => π.symm dummy ∈ trace (trees e) π)
    dsimp [bad] at h'
    omega
  by_contra! all
  have strict := sum_lt_sum_of_nonempty nonempty (fun π hp => all π hp)
  have lower := sum_le_sum (s := D) (fun e _ => single e)
  simp only [card_filter, ← Finset.mul_sum] at strict lower
  rw [sum_comm, show (∑ _π ∈ Ω, D.card) = Ω.card * D.card by simp,
    Nat.mul_comm Ω.card] at strict
  rw [show (∑ _e ∈ D, Ω.card) = D.card * Ω.card by simp] at lower
  exact (not_lt_of_ge lower) strict

/-- P is represented by the restriction of π₀ to S. The premise 'labels'
    expresses success of each tree when it misses the dummy row.
    'closeCall' abstracts the separate avoidance estimate and closure rule.
    At most c indices conflict with a particular completion. -/
theorem call [DecidableEq E] (S : Finset α) (π₀ : Perm α)
    (pinned : ∀ i ∈ S, π₀ i ≠ dummy) (D : Finset E) (trees : E → Tree dummy d)
    (slack : S.card + 3*d < Fintype.card α)
    (label : E → Perm α → Prop) (accept : Perm α → Prop)
    (labels : ∀ e ∈ D, ∀ π : Perm α, (∀ i ∈ S, π i = π₀ i) →
      π.symm dummy ∉ trace (trees e) π → label e π)
    (touch : Perm α → Finset E) (c a : ℕ) (bound : ∀ π, (touch π).card ≤ c)
    (size : 2 * (a+c) < D.card)
    (closeCall : ∀ π : Perm α, (∀ i ∈ S, π i = π₀ i) →
      ∀ L : Finset E, a < L.card → (∀ e ∈ L, e ∉ touch π ∧ label e π) → accept π) :
    ∃ π : Perm α, (∀ i ∈ S, π i = π₀ i) ∧ accept π := by
  classical
  let Ω := (univ : Finset (Perm α)).filter fun π => ∀ i ∈ S, π i = π₀ i
  have pos : Ω.Nonempty := ⟨π₀, mem_filter.mpr ⟨mem_univ _, fun _ _ => rfl⟩⟩
  have closed : ∀ π ∈ Ω, ∀ u ∉ S, move dummy π u ∈ Ω := by
    intro π hp u hu
    have eq := (mem_filter.mp hp).2
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    intro i hi
    have ne : i ≠ π.symm dummy := by
      intro same
      exact pinned i hi ((eq i hi).symm.trans (by rw [same, Equiv.apply_symm_apply]))
    rw [stays π u i ne (by rintro rfl; contradiction), eq i hi]
  obtain ⟨π,hp,mass⟩ := many S Ω D trees pos closed slack
  have fix := (mem_filter.mp hp).2
  let good := D.filter fun e => π.symm dummy ∉ trace (trees e) π
  refine ⟨π, fix, closeCall π fix (good \ touch π) ?_ ?_⟩
  · have h := le_card_sdiff (touch π) good
    have hb := bound π
    change D.card ≤ 2 * good.card at mass
    omega
  · intro e he
    obtain ⟨yes, free⟩ := mem_sdiff.mp he
    obtain ⟨mem,safe⟩ := mem_filter.mp yes
    exact ⟨free, labels e mem π fix safe⟩

end Hole
#print axioms Hole.transfer
#print axioms Hole.twice
#print axioms Hole.failure
#print axioms Hole.many
#print axioms Hole.call
