import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Algebra.Order.GroupWithZero.Unbundled.Basic

/-! On the bank, a successful proposal has a left inverse.
Coordinates wired straight from the print are constant at fixed print.
Restricting to the remaining coordinates must still distinguish successes. -/
namespace Redesign
open Finset

variable {B I : Type} [Fintype I] [DecidableEq I]

omit [Fintype I] in
theorem distinct_after_dropping (f : B → I → Bool) (recover : (I → Bool) → B)
    (ok : Finset B) (kept : Finset I)
    (rev : ∀ v ∈ ok, recover (f v) = v)
    (fixed : ∀ v ∈ ok, ∀ w ∈ ok, ∀ i ∉ kept, f v i = f w i) :
    ok.card ≤ 2 ^ kept.card := by
  let rest : B → (↥kept → Bool) := fun v i => f v i
  have inj : Set.InjOn rest ↑ok := by
    intro v hv w hw he
    have h : f v = f w := by
      funext i
      by_cases hi : i ∈ kept
      · exact congrFun he ⟨i, hi⟩
      · exact fixed v hv w hw i hi
    exact (rev v hv).symm.trans ((congrArg recover h).trans (rev w hw))
  have h := card_le_card_of_injOn rest (s := ok) (t := univ) (fun _ _ => mem_univ _) inj
  simpa [Fintype.card_fun] using h

theorem direct_wires (f : B → I → Bool) (recover : (I → Bool) → B)
    (ok : Finset B) (direct : Finset I) (m c : ℕ)
    (room : Fintype.card I = m + 1 + c)
    (many : 2 ^ m < ok.card)
    (rev : ∀ v ∈ ok, recover (f v) = v)
    (constant : ∀ v ∈ ok, ∀ w ∈ ok, ∀ i ∈ direct, f v i = f w i) :
    direct.card ≤ c := by
  let kept := univ \ direct
  have fixed : ∀ v ∈ ok, ∀ w ∈ ok, ∀ i ∉ kept, f v i = f w i := by
    intro v hv w hw i hi
    exact constant v hv w hw i (by simpa [kept] using hi)
  have h := distinct_after_dropping f recover ok kept rev fixed
  have wide : m < kept.card := by
    by_contra! hle
    exact (not_lt_of_ge (h.trans (Nat.pow_le_pow_right (by decide) hle))) many
  have parts : kept.card + direct.card = m + 1 + c := by
    rw [show kept = univ \ direct from rfl,
      card_sdiff_add_card_eq_card (subset_univ _), card_univ, room]
  omega

#print axioms distinct_after_dropping
#print axioms direct_wires
end Redesign
