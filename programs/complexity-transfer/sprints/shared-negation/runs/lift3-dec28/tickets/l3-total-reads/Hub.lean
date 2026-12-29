import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace CommonHub
open Finset

/-- Choose the pinned value even if the row is omitted after splicing.
    There is deliberately no limit on the other donor's reads. -/
theorem pin {Piece : Type} (red A D : Piece → Prop) (x y : ZMod 2)
    (firstFlip : Prop) [Decidable firstFlip]
    (first : firstFlip → ∀ t, A t → ¬ red t)
    (second : ¬ firstFlip → ∀ t, D t → red t) :
    (∀ t, A t → red t → (if firstFlip then y else x) = x) ∧
    (∀ t, D t → ¬ red t → (if firstFlip then y else x) = y) := by
  constructor
  · intro t ht hr
    exact if_neg (fun h => first h t ht hr)
  · intro t ht hb
    exact if_pos (by by_contra h; exact hb (second h t ht))

variable {E : Type} [DecidableEq E]

def word (z : E → ZMod 2) (F : Finset E) (e : E) :=
  z e + if e ∈ F then 1 else 0

/-- On each changed edge, 'rest e' is the sum of other information bits
    at the selected endpoint. It agrees for both donors by the matching.
    The term used for an unchanged edge is its known singleton bit. -/
def term (z rest : E → ZMod 2) (F D : Finset E) (e : E) : ZMod 2 :=
  if e ∈ (F \ D) ∪ (D \ F) then
    (rest e + if e ∈ F then word z D e else word z F e) - rest e
  else word z F e

variable [Fintype E]

theorem offset (F : Finset E) :
    (∑ e : E, if e ∈ F then (1 : ZMod 2) else 0) = (F.card : ZMod 2) := by
  rw [← sum_filter]
  simp

theorem common (z : E → ZMod 2) (F D : Finset E) (same : F.card = D.card) :
    ∑ e, word z F e = ∑ e, word z D e := by
  simp only [word, sum_add_distrib, offset, same]

/-- A spliced test can be accepted only if its common bit agrees with
    the sum after replacing all changed information bits by contributions
    from the selected ordinary equations. This forces even distance on one side. -/
theorem necessary (z rest : E → ZMod 2) (F D : Finset E)
    (ok : ∑ e, word z F e = ∑ e, term z rest F D e) :
    Even (F \ D).card := by
  have point (e : E) : word z F e = term z rest F D e +
      (if e ∈ F \ D then 1 else 0) := by
    by_cases hf : e ∈ F <;> by_cases hd : e ∈ D <;>
      simp [term, word, hf, hd, add_comm]
  have h := sum_congr (s₁ := univ) rfl (fun e _ => point e)
  rw [sum_add_distrib, offset, ok] at h
  have hz : (↑(F \ D).card : ZMod 2) = 0 := by
    exact left_eq_add.mp h
  exact even_iff_two_dvd.mpr ((ZMod.natCast_zmod_eq_zero_iff_dvd _ _).mp hz)

#print axioms pin
#print axioms common
#print axioms necessary
end CommonHub
