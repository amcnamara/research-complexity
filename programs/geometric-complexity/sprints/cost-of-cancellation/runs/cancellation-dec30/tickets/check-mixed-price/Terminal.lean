import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

namespace MixedPrice

variable {A I B J G : Type*}

/-- A terminal graph with all unused vertices removed. The root and
the two input slots per physical maximum cover all reachable vertices. -/
theorem slots [Fintype J] [Fintype G]
    (root : J ⊕ G) (left right : G → J ⊕ G)
    (used : ∀ v, v = root ∨ (∃ g, left g = v) ∨ (∃ g, right g = v)) :
    Fintype.card J ≤ Fintype.card G + 1 := by
  let slot : Unit ⊕ G ⊕ G → J ⊕ G :=
    Sum.elim (fun _ => root) (Sum.elim left right)
  have onto : Function.Surjective slot := by
    intro v
    rcases used v with h | ⟨g, h⟩ | ⟨g, h⟩
    · exact ⟨.inl (), h.symm⟩
    · exact ⟨.inr (.inl g), h⟩
    · exact ⟨.inr (.inr g), h⟩
  have h := Fintype.card_le_of_surjective slot onto
  simp only [Fintype.card_sum, Fintype.card_unit] at h
  omega

def x (v : A × I × I) := (v.1, v.2.1)
def y (v : A × I × I) := (v.1, v.2.2)
def c (s : A → B) (v : A × I × I) := (s v.1, v.2.1, v.2.2)

/-- Values on one-hot inputs. Each alternative is small on inconsistent
triples of markers. No regularity is required within any of the groups. -/
theorem separate [Fintype A] [Fintype I] [Fintype J] [Fintype G]
    (s : A → B) (P Q : J → A × I → ℝ) (R : J → B × I × I → ℝ)
    (lo hi : ℝ) (strict : lo < hi)
    (small : ∀ j a b d, (¬ ∃ v, x v = a ∧ y v = b ∧ c s v = d) →
      P j a + Q j b + R j d ≤ lo)
    (wins : ∀ v, ∃ j, hi ≤ P j (x v) + Q j (y v) + R j (c s v))
    (root : J ⊕ G) (left right : G → J ⊕ G)
    (used : ∀ v, v = root ∨ (∃ g, left g = v) ∨ (∃ g, right g = v)) :
    Fintype.card A * Fintype.card I ^ 2 ≤ Fintype.card J ∧
      Fintype.card A * Fintype.card I ^ 2 - 1 ≤ Fintype.card G := by
  classical
  have fixX (u v : A × I × I) (ne : x u ≠ x v) (j : J) :
      P j (x u) + Q j (y v) + R j (c s v) ≤ lo := by
    apply small
    rintro ⟨w, hx, hy, hc⟩
    apply ne
    rw [← hx]
    have fst := congrArg Prod.fst hy
    have snd := congrArg (fun d => d.2.1) hc
    exact Prod.ext fst snd
  have fixY (u v : A × I × I) (ne : y u ≠ y v) (j : J) :
      P j (x v) + Q j (y u) + R j (c s v) ≤ lo := by
    apply small
    rintro ⟨w, hx, hy, hc⟩
    apply ne
    rw [← hy]
    have fst := congrArg Prod.fst hx
    have snd := congrArg (fun d => d.2.2) hc
    exact Prod.ext fst snd
  let pick := fun v => Classical.choose (wins v)
  have inj : Function.Injective pick := by
    intro u v eq
    have best (z) : hi ≤ P (pick z) (x z) + Q (pick z) (y z) + R (pick z) (c s z) :=
      Classical.choose_spec (wins z)
    have hu := best u
    rw [eq] at hu
    have hx : x u = x v := by
      apply Classical.byContradiction
      intro h
      linarith only [strict, hu, best v, fixX u v h (pick v), fixX v u (Ne.symm h) (pick v)]
    have hy : y u = y v := by
      apply Classical.byContradiction
      intro h
      linarith only [strict, hu, best v, fixY u v h (pick v), fixY v u (Ne.symm h) (pick v)]
    have ha := congrArg Prod.fst hx
    have hi' := congrArg Prod.snd hx
    have hj := congrArg Prod.snd hy
    exact Prod.ext ha (Prod.ext hi' hj)
  have h := Fintype.card_le_of_injective pick inj
  simp only [Fintype.card_prod, ← sq] at h
  exact ⟨h, Nat.sub_le_iff_le_add.mpr (h.trans (slots root left right used))⟩

#print axioms slots
#print axioms separate
end MixedPrice
