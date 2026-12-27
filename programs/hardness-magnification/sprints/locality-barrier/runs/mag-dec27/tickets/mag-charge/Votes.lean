import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.BooleanAlgebra
import Mathlib.Tactic.Linarith

/-! One common predicted coefficient vector, even for arbitrarily correlated errors. -/
namespace Charge.Votes
open Finset

variable {I X J : Type} [Fintype I] [Fintype X]

/-- The i-th coefficient estimate uses only block i, and all blocks interpolate
    the same vector on the specified center. A touched block might still be correct. -/
theorem majority (p : ℕ) (count : Fintype.card I = 2 * p + 1)
    (block : I → Finset X) (disj : ∀ i k x, x ∈ block i → x ∈ block k → i = k)
    (estimate : I → (X → Bool) → J → Bool)
    (locality : ∀ i u v, (∀ x ∈ block i, u x = v x) → estimate i u = estimate i v)
    (y z : X → Bool) (coeff : J → Bool) (interp : ∀ i, estimate i y = coeff)
    (near : #{x | z x != y x} ≤ p) (j : J) :
    (p < #{i | estimate i z j = true}) ↔ coeff j = true := by
  classical
  let bad := univ.filter (fun i => estimate i z j ≠ coeff j)
  have hit (i : I) (hi : i ∈ bad) : ∃ x ∈ block i, z x ≠ y x := by
    by_contra! he
    exact (mem_filter.mp hi).2 (congrFun ((locality i z y he).trans (interp i)) j)
  let select : bad → X := fun i => (hit i.1 i.2).choose
  have spec (i : bad) : select i ∈ block i.1 ∧ z (select i) ≠ y (select i) :=
    (hit i.1 i.2).choose_spec
  let point : bad → {x // x ∈ (univ.filter (fun x => z x != y x))} :=
    fun i => ⟨select i, mem_filter.mpr ⟨mem_univ _, by simpa using (spec i).2⟩⟩
  have inj : Function.Injective point := by
    intro i k h
    have e : select i = select k := congrArg Subtype.val h
    apply Subtype.ext
    exact disj _ _ _ (spec i).1 (e.symm ▸ (spec k).1)
  have bound : bad.card ≤ p := by
    have h := Fintype.card_le_of_injective point inj
    simp only [Fintype.card_coe] at h
    exact h.trans near
  cases he : coeff j with
  | false =>
    simp only [bad, he, Bool.not_eq_false] at bound
    simp [bound.not_lt]
  | true =>
    let yes := univ.filter (fun i => estimate i z j = true)
    have all : yes ∪ bad = univ := by
      ext i
      simp [yes, bad, he]
    have h := card_union_le yes bad
    rw [all, card_univ, count] at h
    have enough : p < yes.card := by omega
    exact iff_of_true enough rfl

/-- Four gates per XOR. Calling the two smaller evaluations just once gives
    a linear bound at fixed degree. -/
def cost : ℕ → ℕ → ℕ
  | 0, _ => 0
  | _ + 1, 0 => 0
  | n + 1, d + 1 => cost n (d + 1) + cost n d + 4 * 2 ^ n

theorem cost_le (n d : ℕ) : cost n d ≤ 4 * d * 2 ^ n := by
  induction n generalizing d with
  | zero => simp [cost]
  | succ n ih =>
    cases d with
    | zero => simp [cost]
    | succ d =>
      rw [cost, pow_succ]
      linarith [ih (d + 1), ih d]

#print axioms majority
#print axioms cost_le
end Charge.Votes
