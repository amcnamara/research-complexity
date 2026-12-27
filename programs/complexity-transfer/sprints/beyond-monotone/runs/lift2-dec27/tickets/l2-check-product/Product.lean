import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Independent checks for two one-bit product blocks. -/
namespace ProductCheck
open scoped BigOperators

/-- Only the producer's order in its second input and the continuation's order
    in its cut bit are used. Both occurrences of F denote the SAME continuation. -/
theorem oneCut {X Y : Type} (P N : X → Prop) (U V : Y → Prop) (top : Y)
    (g : X → Y → Bool) (F : X → Y → Bool → Bool)
    (ht : U top)
    (first : ∀ x y, g x y = true → g x top = true)
    (last : ∀ x, F x top false = true → F x top true = true)
    (yes : ∀ x y, P x → U y → F x y (!(g x y)) = true)
    (no₁ : ∀ x, N x → F x top (!(g x top)) = false)
    (no₂ : ∀ x y, P x → V y → F x y (!(g x y)) = false) :
    ((∀ x, P x → F x top false = true) ∧ (∀ x, N x → F x top false = false)) ∨
    ∃ x, P x ∧ (∀ y, U y → F x y true = true) ∧ (∀ y, V y → F x y true = false) := by
  classical
  by_cases flip : ∃ x, P x ∧ g x top = false
  · obtain ⟨x,hx,off⟩ := flip
    have always : ∀ y, g x y = false := by
      intro y
      cases e : g x y with
      | false => rfl
      | true => have clash := first x y e
                simp [off] at clash
    right
    exact ⟨x,hx, fun y hy => by simpa [always y] using yes x y hx hy,
      fun y hy => by simpa [always y] using no₂ x y hx hy⟩
  · left
    constructor
    · intro x hx
      have on : g x top = true := by
        cases e : g x top with
        | false => exact (flip ⟨x,hx,e⟩).elim
        | true => rfl
      simpa [on] using yes x top hx ht
    · intro x hx
      have h := no₁ x hx
      cases e : F x top false with
      | false => rfl
      | true =>
        have other := last x e
        cases hh : g x top <;> simp [hh, e, other] at h

/-- Any supported linear contradiction rules out one common Bob column.
    The witness below needs one enabled port per vertex in the cut. -/
theorem obstruct {V E : Type} [Fintype E] (S : Finset V)
    (c : V → ZMod 2) (port : V → E → ZMod 2)
    (odd : ∑ v ∈ S, c v = 1)
    (cancel : ∀ e, ∑ v ∈ S, port v e = 0) :
    ¬ ∃ b : E → ZMod 2, ∀ v ∈ S, ∑ e, port v e * b e = c v := by
  rintro ⟨b,h⟩
  have bad : (1 : ZMod 2) = 0 := by
    calc
      1 = ∑ v ∈ S, c v := odd.symm
      _ = ∑ v ∈ S, ∑ e, port v e * b e := Finset.sum_congr rfl fun v hv => (h v hv).symm
      _ = ∑ e, (∑ v ∈ S, port v e) * b e := by
        rw [Finset.sum_comm]
        simp only [Finset.sum_mul]
      _ = 0 := by simp [cancel]
  exact one_ne_zero bad

/-- A visit is a departure from a vertex of the Euler tour. At degree four
    the partner is a distinct tour piece. At degree two it is a segment piece.
    Any ordered pair of pieces can account for at most one visit. -/
theorem visits (m A p H : ℕ) (encode : Fin m → Fin A × Fin (A + p * H))
    (uniq : Function.Injective encode) : m ≤ A * (A + p * H) := by
  simpa using Fintype.card_le_of_injective encode uniq

/-- M bounds the component order and each segment length. h is the piece
    length. The positive tour length m is at most twice M. -/
theorem distinctSegments (m A p H h M : ℕ)
    (pos : 0 < m) (hi : m ≤ 2*M)
    (tour : A*h ≤ 2*m) (parts : H*h ≤ 2*M)
    (short : 16*M ≤ h*h)
    (count : m ≤ A * (A + p * H)) : h*h ≤ 8*p*M := by
  have ha : A*h ≤ 4*M := by omega
  have hc : (A + p*H)*h ≤ 4*M + p*(2*M) := by
    rw [Nat.add_mul, Nat.mul_assoc]
    exact Nat.add_le_add ha (Nat.mul_le_mul_left p parts)
  have hm : m*(h*h) ≤ (2*m)*(4*M+p*(2*M)) := by
    calc
      _ ≤ A * (A + p*H) * (h*h) := Nat.mul_le_mul_right _ count
      _ = A*h * ((A + p*H)*h) := by ring
      _ ≤ _ := Nat.mul_le_mul tour hc
  have key : h*h ≤ 2*(4*M+p*(2*M)) := by
    apply Nat.le_of_mul_le_mul_left _ pos
    rw [← Nat.mul_assoc m 2, Nat.mul_comm m 2]
    exact hm
  nlinarith

#print axioms oneCut
#print axioms obstruct
#print axioms visits
#print axioms distinctSegments
end ProductCheck
