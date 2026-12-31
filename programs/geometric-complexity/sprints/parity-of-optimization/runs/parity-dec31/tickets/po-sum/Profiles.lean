import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Find

namespace CommonPriceProfiles
open Finset

variable {V E G : Type} [AddCommMonoid G]

/-- On fixing the entire earlier profile there are at most two choices.
    This concerns slope residues, not branch bits chosen at a tie. -/
def Binary (r : ℕ → V → G) : Prop :=
  ∀ i x, ∃ a b, ∀ y, (∀ j < i, r j y = r j x) → r i y = a ∨ r i y = b

private theorem mix {a b c d : G} (h : c = a ∨ c = b) (k : d = a ∨ d = b)
    (ne : c ≠ d) : c + d = a + b := by
  rcases h with rfl | rfl <;> rcases k with rfl | rfl
  · contradiction
  · rfl
  · exact add_comm _ _
  · contradiction

/-- One edge per distinct nonzero difference. The endpoint values may be
    repeated in every other coordinate, and the endpoints need not have
    distinct output words across different edges. Applies hereditarily. -/
theorem forest (r : ℕ → V → G) (bin : Binary r)
    (u v : E → V) (delta : E → G) (distinct : Function.Injective delta)
    (hit : ∀ e, ∃ i, r i (u e) ≠ r i (v e))
    (fixed : ∀ e i, r i (u e) ≠ r i (v e) →
      r i (u e) + r i (v e) = delta e)
    (X : Finset V) (F : Finset E) (live : X.Nonempty)
    (ends : ∀ e ∈ F, u e ∈ X ∧ v e ∈ X) : F.card + 1 ≤ X.card := by
  classical
  induction X using Finset.strongInductionOn generalizing F with
  | _ X ih =>
    by_cases hs : F.Nonempty
    · obtain ⟨e, he⟩ := hs
      obtain ⟨k, hk⟩ := hit e
      let varying := fun i => ∃ x ∈ X, ∃ y ∈ X, r i x ≠ r i y
      have hv : ∃ i, varying i :=
        ⟨k, u e, (ends e he).1, v e, (ends e he).2, hk⟩
      let i := Nat.find hv
      obtain ⟨x, hx, y, hy, hxy⟩ := (show varying i from Nat.find_spec hv)
      obtain ⟨a, b, hab⟩ := bin i x
      have two (z : V) (hz : z ∈ X) : r i z = a ∨ r i z = b := by
        apply hab z
        intro j hj
        exact by_contra fun ne => Nat.find_min hv hj ⟨z, hz, x, hx, ne⟩
      let q := fun z => r i z = r i x
      let p := fun f => r i (u f) = r i (v f)
      let inner := F.filter p
      let same := fun f => q (u f)
      have one (f : E) (hf : f ∈ F.filter fun z => ¬p z) : delta f = a+b := by
        obtain ⟨hf', ne⟩ := mem_filter.mp hf
        rw [← fixed f i ne]
        exact mix (two _ (ends f hf').1) (two _ (ends f hf').2) ne
      have cross : (F.filter fun z => ¬p z).card ≤ 1 :=
        card_le_one.mpr fun f hf g hg => distinct ((one f hf).trans (one g hg).symm)
      have hqx : q x := rfl
      have hqy : ¬q y := Ne.symm hxy
      have left := ih (X.filter q) (filter_ssubset.mpr ⟨y,hy,hqy⟩)
        (inner.filter same) ⟨x, mem_filter.mpr ⟨hx,hqx⟩⟩ (by
          intro f hf
          obtain ⟨h, hq⟩ := mem_filter.mp hf
          obtain ⟨hf', hp⟩ := mem_filter.mp h
          exact ⟨mem_filter.mpr ⟨(ends f hf').1, hq⟩,
            mem_filter.mpr ⟨(ends f hf').2, Eq.trans (Eq.symm hp) hq⟩⟩)
      have right := ih (X.filter fun z => ¬q z)
        (filter_ssubset.mpr ⟨x,hx,not_not.mpr hqx⟩)
        (inner.filter fun f => ¬same f) ⟨y, mem_filter.mpr ⟨hy,hqy⟩⟩ (by
          intro f hf
          obtain ⟨h, hq⟩ := mem_filter.mp hf
          obtain ⟨hf', hp⟩ := mem_filter.mp h
          exact ⟨mem_filter.mpr ⟨(ends f hf').1, hq⟩,
            mem_filter.mpr ⟨(ends f hf').2, fun eq => hq (Eq.trans hp eq)⟩⟩)
      have vx := filter_card_add_filter_neg_card_eq_card (s := X) q
      have fi := filter_card_add_filter_neg_card_eq_card (s := inner) same
      have fe := filter_card_add_filter_neg_card_eq_card (s := F) p
      change inner.card + _ = F.card at fe
      omega
    · rw [not_nonempty_iff_eq_empty.mp hs, card_empty]
      exact card_pos.mpr live


-- Doubled entries in the product table denote the same single
-- coordinates, since the entries are bits.
private theorem recoverBit : ∀ a b c d x y z w : Bool,
    a ≠ b → a = c → (a ^^ b) = (c ^^ d) → (x ^^ y) = (z ^^ w) →
    ((a && x) ^^ (b && y)) = ((c && z) ^^ (d && w)) → x = z ∧ y = w := by
  decide

theorem recover {I : Type} (x y z w : I → Bool) (ne : x ≠ y)
    (singles : ∀ i, (x i ^^ y i) = (z i ^^ w i))
    (pairs : ∀ i j, ((x i && x j) ^^ (y i && y j)) =
      ((z i && z j) ^^ (w i && w j))) :
    (x = z ∧ y = w) ∨ (x = w ∧ y = z) := by
  classical
  obtain ⟨i, hi⟩ : ∃ i, x i ≠ y i := by
    by_contra! he
    exact ne (funext he)
  have choice : x i = z i ∨ x i = w i := by
    have almost : ∀ a b c d : Bool, a ≠ b → (a ^^ b) = (c ^^ d) → a = c ∨ a = d := by
      decide
    exact almost _ _ _ _ hi (singles i)
  rcases choice with h | h
  · have bits (j : I) := recoverBit _ _ _ _ _ _ _ _ hi h (singles i) (singles j) (pairs i j)
    exact Or.inl ⟨funext fun j => (bits j).1, funext fun j => (bits j).2⟩
  · have rev (a b : Bool) : (a ^^ b) = (b ^^ a) := by cases a <;> cases b <;> rfl
    have bits (j : I) : x j = w j ∧ y j = z j :=
      recoverBit _ _ _ _ _ _ _ _ hi h ((singles i).trans (rev _ _))
        ((singles j).trans (rev _ _)) ((pairs i j).trans (rev _ _))
    exact Or.inr ⟨funext fun j => (bits j).1, funext fun j => (bits j).2⟩

#print axioms forest
#print axioms recover
end CommonPriceProfiles
