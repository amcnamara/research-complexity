import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Filter
import Mathlib.Order.Lattice
import Mathlib.Data.Nat.Basic

namespace SameOwners

/-- One fixed law, here uniform on a finite set.
    Monotone tests only need to be closed under clamping missing inputs to zero. -/
theorem residual {α : Type} [SemilatticeInf α]
    (rows : Finset α) (neg : Set α) (cheap : (α → Prop) → Prop)
    (clamp : ∀ f z, cheap f → cheap (fun x => f (x ⊓ z)))
    (limit : ℕ) (top : α)
    (small : ∀ f : α → Prop, cheap f → (∀ y ∈ neg, ¬ f y) →
      ∀ S : Finset α, S ⊆ rows → (∀ x ∈ S, f x) → S.card ≤ limit)
    (survivors : Finset α) (sub : survivors ⊆ rows)
    (under : ∀ x ∈ survivors, x ≤ top) (big : limit < survivors.card)
    (f : α → Prop) (cost : cheap f) (reject : ∀ y ∈ neg, ¬ f (y ⊓ top)) :
    ∃ x ∈ survivors, ¬ f x := by
  by_contra! hall
  apply (Nat.not_le.mpr big)
  refine small _ (clamp f top cost) reject survivors sub ?_
  intro x hx
  simpa only [inf_eq_left.mpr (under x hx)] using hall x hx

/-- A fixed hard positive class disjoint from the added port cannot
    survive below the repair of one of its own negative columns. -/
theorem repair {α : Type} {y x : Set α} {q : α} (absent : q ∉ x)
    (opposite : ¬ x ⊆ y) : ¬ x ⊆ insert q y := by
  intro h
  apply opposite
  intro e he
  rcases Set.mem_insert_iff.mp (h he) with eq | yes
  · subst e
    exact (absent he).elim
  · exact yes

/-- The composition rule is on one actual path, with u an available negative
    label and q the permitted multiplicative loss in surviving row count. -/
theorem path {α : Type} [Preorder α] (ok : α → Prop)
    (count p u : α → ℕ) (z₀ : α) (q m : ℕ) (hq : 1 ≤ q)
    (start : ok z₀)
    (advance : ∀ z, ok z → count z₀ ≤ count z * q^m →
      ∃ y, ok y ∧ y ≤ z ∧ p y < u z ∧ u z ≤ p z ∧ count z ≤ count y * q) :
    ∃ z : ℕ → α, z 0 = z₀ ∧
      (∀ i, i ≤ m → ok (z i) ∧ count z₀ ≤ count (z i) * q^i ∧ p (z i) + i ≤ p z₀) ∧
      ∀ i, i < m → z (i+1) ≤ z i ∧ p (z (i+1)) < u (z i) ∧ u (z i) ≤ p (z i) := by
  suffices ∀ n, n ≤ m → ∃ z : ℕ → α, z 0 = z₀ ∧
      (∀ i, i ≤ n → ok (z i) ∧ count z₀ ≤ count (z i) * q^i ∧ p (z i) + i ≤ p z₀) ∧
      ∀ i, i < n → z (i+1) ≤ z i ∧ p (z (i+1)) < u (z i) ∧ u (z i) ≤ p (z i)
    from this m le_rfl
  intro n
  induction n with
  | zero =>
    intro _
    refine ⟨fun _ => z₀, rfl, ?_, by simp⟩
    intro i hi
    have : i = 0 := by omega
    simp [this, start]
  | succ n ih =>
    intro hn
    obtain ⟨z, h0, good, links⟩ := ih (by omega)
    obtain ⟨yes, weight, word⟩ := good n le_rfl
    have bigger : q^n ≤ q^m := Nat.pow_le_pow_right hq (by omega)
    obtain ⟨y, valid, down, smaller, maxle, paid⟩ :=
      advance (z n) yes (weight.trans (Nat.mul_le_mul_left _ bigger))
    let w (i : ℕ) := if i ≤ n then z i else y
    have old (i : ℕ) (hi : i ≤ n) : w i = z i := if_pos hi
    have last : w (n+1) = y := if_neg (by omega)
    refine ⟨w, (old 0 (by omega)).trans h0, ?_, ?_⟩
    · intro i hi
      by_cases h : i ≤ n
      · rw [old i h]
        exact good i h
      have : i = n+1 := by omega
      rw [this, last]
      refine ⟨valid, ?_, by omega⟩
      rw [Nat.pow_succ, Nat.mul_comm (q^n) q, ← Nat.mul_assoc]
      exact weight.trans (Nat.mul_le_mul_right _ paid)
    · intro i hi
      by_cases h : i < n
      · rw [old i (by omega), old (i+1) h]
        exact links i h
      have : i = n := by omega
      rw [this, last, old n le_rfl]
      exact ⟨down, smaller, maxle⟩

#print axioms residual
#print axioms repair
#print axioms path

end SameOwners
