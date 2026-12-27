import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Order.Fin.Basic

/-! Extract unordered sets of positions and support indices from an ordered
triangle. No assumption of distinct draws or disjoint supports is needed. -/

namespace TaggedHole
open Finset
open scoped Classical

variable {I Q : Type} {n h D : ℕ}

theorem extract (P : I → Q → Prop) (x : Fin n → I) (z : Fin n → Q)
    (diag : ∀ i, P (x i) (z i)) (above : ∀ i j, i < j → ¬P (x i) (z j))
    (fits : 2 * h ≤ n) :
    ∃ U : Finset I, ∃ V : Finset Q,
      #U = h ∧ #V = h ∧ ∀ i ∈ U, ∀ a ∈ V, ¬P i a := by
  have xi : Function.Injective x := by
    intro i j eq
    rcases lt_trichotomy i j with l | e | g
    · exact (above i j l (eq.symm ▸ diag j)).elim
    · exact e
    · exact (above j i g (eq ▸ diag i)).elim
  have zi : Function.Injective z := by
    intro i j eq
    rcases lt_trichotomy i j with l | e | g
    · exact (above i j l (eq ▸ diag i)).elim
    · exact e
    · exact (above j i g (eq.symm ▸ diag j)).elim
  let first (j : Fin h) : Fin n := ⟨j.val, by omega⟩
  let last (j : Fin h) : Fin n := ⟨n - h + j.val, by omega⟩
  have fi : Function.Injective first := fun _ _ e => Fin.ext (congrArg (@Fin.val n) e)
  have li : Function.Injective last := by
    intro a b eq
    apply Fin.ext
    exact Nat.add_left_cancel (show n - h + a.val = n - h + b.val from congrArg Fin.val eq)
  refine ⟨univ.image (x ∘ first), univ.image (z ∘ last), ?_, ?_, ?_⟩
  · rw [card_image_of_injective _ (xi.comp fi)]
    simp
  · rw [card_image_of_injective _ (zi.comp li)]
    simp
  · intro i hi a ha
    obtain ⟨u, _, rfl⟩ := mem_image.mp hi
    obtain ⟨v, _, rfl⟩ := mem_image.mp ha
    apply above (first u) (last v)
    change u.val < n - h + v.val
    omega

theorem bound (P : I → Q → Prop)
    (noHole : ∀ U : Finset I, ∀ V : Finset Q, #U = (D+1)/2 → #V = (D+1)/2 →
      ∃ i ∈ U, ∃ a ∈ V, P i a)
    (x : Fin n → I) (z : Fin n → Q) (diag : ∀ i, P (x i) (z i))
    (above : ∀ i j, i < j → ¬P (x i) (z j)) : n ≤ D := by
  by_contra h
  obtain ⟨U, V, hu, hv, empty⟩ := extract (h := (D+1)/2) P x z diag above (by omega)
  obtain ⟨i, hi, a, ha, hit⟩ := noHole U V hu hv
  exact empty i hi a ha hit

#print axioms extract
#print axioms bound

end TaggedHole
