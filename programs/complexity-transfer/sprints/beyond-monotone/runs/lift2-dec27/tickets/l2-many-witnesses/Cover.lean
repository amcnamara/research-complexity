import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

/-! Discrete version of the hard-remainder alternative in hardness.md.
If every nonempty subset contains a cheap fraction 1/M, a list of M*k
cheap sets covers the domain whenever its cardinality is below 2^k. -/
namespace MenuCover
open Finset
variable {X : Type} [DecidableEq X]
variable (cheap : Finset X → Prop) (Y : Finset X) (M : ℕ)

def covered (U V : Finset X) (n : ℕ) : Prop :=
  ∃ L : List (Finset X), L.length ≤ n ∧ (∀ A ∈ L, cheap A) ∧
    ∀ x ∈ U, x ∈ V ∨ ∃ A ∈ L, x ∈ A

omit [DecidableEq X] in
theorem trans {U V W : Finset X} {a b : ℕ}
    (h : covered cheap U V a) (g : covered cheap V W b) :
    covered cheap U W (a + b) := by
  obtain ⟨L, hl, hc, hu⟩ := h
  obtain ⟨K, hk, hd, hv⟩ := g
  refine ⟨L ++ K, by rw [List.length_append]; omega, ?_, ?_⟩
  · intro A hA
    rcases List.mem_append.mp hA with e|e
    · exact hc A e
    · exact hd A e
  intro x hx
  rcases hu x hx with hy|⟨A, ha, ha'⟩
  · rcases hv x hy with hz|⟨B, hb, hb'⟩
    · exact Or.inl hz
    exact Or.inr ⟨B, List.mem_append.mpr (Or.inr hb), hb'⟩
  exact Or.inr ⟨A, List.mem_append.mpr (Or.inl ha), ha'⟩

variable (step : ∀ U ⊆ Y, U.Nonempty →
    ∃ A ⊆ U, cheap A ∧ U.card ≤ M*A.card)

include step in
theorem shrink (U : Finset X) (sub : U ⊆ Y) (n : ℕ) :
    ∃ V ⊆ U, covered cheap U V n ∧ (M+n)*V.card ≤ M*U.card := by
  induction n with
  | zero => exact ⟨U, Subset.rfl, ⟨[], by simp, by simp, by simp⟩, by simp⟩
  | succ n ih =>
    obtain ⟨V, hv, h, size⟩ := ih
    rcases V.eq_empty_or_nonempty with emp|ne
    · subst V
      obtain ⟨L, hl, hc, hL⟩ := h
      exact ⟨∅, empty_subset _, ⟨L, by omega, hc, hL⟩, by simp⟩
    obtain ⟨A, ha, hc, loss⟩ := step V (hv.trans sub) ne
    have take : covered cheap V (V \ A) 1 := by
      refine ⟨[A], by simp, by simpa, ?_⟩
      intro x hx
      by_cases he : x ∈ A
      · exact Or.inr ⟨A, by simp, he⟩
      exact Or.inl (mem_sdiff.mpr ⟨hx, he⟩)
    refine ⟨V \ A, sdiff_subset.trans hv, trans cheap h take, ?_⟩
    have eqn : (V \ A).card + A.card = V.card := card_sdiff_add_card_eq_card ha
    rw [← eqn, mul_add] at size
    have stay : (V \ A).card ≤ M*A.card := (card_le_card sdiff_subset).trans loss
    nlinarith only [size, stay, Nat.zero_le (n*A.card)]

include step in
theorem smallCover (hm : M > 0) (k : ℕ) (U : Finset X) (sub : U ⊆ Y)
    (small : U.card < 2^k) : covered cheap U ∅ (M*k) := by
  induction k generalizing U with
  | zero =>
    have h : U = ∅ := card_eq_zero.mp (by simpa using small)
    subst U
    exact ⟨[], by simp⟩
  | succ k ih =>
    obtain ⟨V, hv, used, size⟩ := shrink cheap Y M step U sub M
    have half : 2*V.card ≤ U.card := by
      apply Nat.le_of_mul_le_mul_left _ hm
      nlinarith only [size]
    rw [pow_succ] at small
    have rest := ih V (hv.trans sub) (by omega)
    rw [Nat.mul_succ, Nat.add_comm]
    exact trans cheap used rest

#print axioms shrink
#print axioms smallCover
end MenuCover
