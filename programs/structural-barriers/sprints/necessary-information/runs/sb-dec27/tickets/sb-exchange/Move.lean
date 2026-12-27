import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Restrict a partition to the Boolean subcube on the maximum fixed
coordinates. The first piece is now the singleton at zero. Another
singleton, forced by parity, is at distance at least two. -/
namespace LocalMove
open Finset

/-- Dyadic piece counts after restricting to the selected axes.
A second nonempty piece must be a singleton. -/
theorem partner {P : Type} [Fintype P] (m : ℕ) (pos : 0 < m)
    (size : P → ℕ) (total : ∑ p, size p = 2^m)
    (pieces : ∀ p, size p = 1 ∨ 2 ∣ size p)
    (a : P) (ha : size a = 1) : ∃ b, b ≠ a ∧ size b = 1 := by
  classical
  by_contra! fail
  have rest : 2 ∣ ∑ p ∈ univ.erase a, size p := by
    apply dvd_sum
    intro i hi
    exact (pieces i).resolve_left (fail i (mem_erase.mp hi).1)
  have all : 2 ∣ 2^m := dvd_pow_self _ (Nat.ne_of_gt pos)
  rw [← total, ← add_sum_erase _ _ (mem_univ a), ha] at all
  omega

/-- Name two distinct singleton pieces in a subcube partition.
Splicing any two points of a piece coordinate by coordinate stays in it. -/
theorem many {I P : Type} [Fintype I] [Fintype P]
    (label : (I → Bool) → P) (a b : P) (neq : a ≠ b)
    (closed : ∀ x y z, label x = label y → (∀ i, z i = x i ∨ z i = y i) → label z = label x)
    (first : ∀ x, label x = a ↔ x = fun _ => false)
    (far : ∀ x, label x = b → ∃ i j, i ≠ j ∧ x i = true ∧ x j = true) :
    Fintype.card I + 2 ≤ Fintype.card P := by
  classical
  let one : I → I → Bool := fun i j => decide (j = i)
  have notA (i : I) : label (one i) ≠ a := by
    intro h
    have bad := congrFun ((first _).mp h) i
    simp [one] at bad
  have notB (i : I) : label (one i) ≠ b := by
    intro h
    obtain ⟨j, k, diff, hj, hk⟩ := far _ h
    simp [one] at hj hk
    exact diff (hj.trans hk.symm)
  have inj : Function.Injective (fun i => label (one i)) := by
    intro i j h
    by_contra bad
    apply notA i
    have hz := closed (one i) (one j) (fun _ => false) h (by
      intro k
      by_cases eq : k = i
      · subst k
        exact Or.inr (by simp [one, bad])
      · exact Or.inl (by simp [one, eq]))
    exact hz.symm.trans ((first _).mpr rfl)
  let f : Option (Option I) → P
    | none => b
    | some none => a
    | some (some i) => label (one i)
  have finj : Function.Injective f := by
    rintro (_ | (_ | i)) (_ | (_ | j)) h <;> simp [f] at h ⊢
    · exact neq h.symm
    · exact notB j h.symm
    · exact neq h
    · exact notA j h.symm
    · exact notB i h
    · exact notA i h
    · exact inj h
  simpa using Fintype.card_le_of_injective f finj

#print axioms partner
#print axioms many
end LocalMove
