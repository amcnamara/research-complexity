import Mathlib.Data.Finset.Card
import Mathlib.Logic.Equiv.Basic

namespace Incident
open Finset
variable {V : Type}

/-- A label permutation fixing the two observed endpoints and preserving
the row flags and full degree at every corresponding vertex. -/
def same (Y Z : V → Finset V) (a z : V) : Prop :=
  ∃ σ : V ≃ V, σ a = a ∧ σ z = z ∧
    ∀ i, (i ∈ Y a ↔ σ i ∈ Z a) ∧ (i ∈ Y z ↔ σ i ∈ Z z) ∧
      (Y i).card = (Z (σ i)).card

/-- At the observed row a the switch replaces the new boundary t by
the opposite deleted endpoint b. At row z both are treated alike. -/
theorem exchange [DecidableEq V] (Y Z : V → Finset V) (a z b t : V)
    (ab : a ≠ b) (at' : a ≠ t) (zb : z ≠ b) (zt : z ≠ t)
    (sizes : ∀ i, (Y i).card = (Z i).card)
    (replacement : Z a = insert b ((Y a).erase t)) (unchanged : Z z = Y z)
    (absent : b ∉ Y a) (present : t ∈ Y a)
    (alike : b ∈ Y z ↔ t ∈ Y z)
    (degrees : (Y b).card = (Y t).card) :
    same Y Z a z := by
  refine ⟨Equiv.swap b t, Equiv.swap_apply_of_ne_of_ne ab at',
    Equiv.swap_apply_of_ne_of_ne zb zt, ?_⟩
  intro i
  have diff : t ≠ b := by rintro rfl; exact absent present
  rw [replacement, unchanged]
  by_cases ib : i = b
  · subst i
    rw [Equiv.swap_apply_left]
    exact ⟨by simp [absent, diff], alike, degrees.trans (sizes t)⟩
  by_cases it : i = t
  · subst i
    rw [Equiv.swap_apply_right]
    exact ⟨by simp [present], alike.symm, degrees.symm.trans (sizes b)⟩
  rw [Equiv.swap_apply_of_ne_of_ne ib it]
  exact ⟨by simp [ib, it], Iff.rfl, sizes i⟩

theorem growth {W : Type} [Preorder W] (domain : (V → Finset V) → Prop)
    (X Y Z : V → Finset V) (a z : V) (f : (V → Finset V) → W)
    (inc : ∀ A B, domain A → domain B → (∀ i, A i ⊆ B i) → f A ≤ f B)
    (locality : ∀ A B, domain A → domain B → same A B a z → f A = f B)
    (hx : domain X) (hy : domain Y) (hz : domain Z) (super : ∀ i, X i ⊆ Z i)
    (eq : same Y Z a z) : f X ≤ f Y := by
  rw [locality Y Z hy hz eq]
  exact inc X Z hx hz super

/-- In either exclusive class, two degree-D occurrences leave, and
three new occurrences pay for both and the extra outside occurrence. -/
theorem excess (m r d : ℕ) (hd : 12 ≤ d) (hm : 16*m ≤ d) :
    let count := 3*d-1+r-6*m
    2 ≤ count ∧ count-2+3 = 3*d+r-6*m := by
  dsimp only
  omega

#print axioms exchange
#print axioms growth
#print axioms excess
end Incident
