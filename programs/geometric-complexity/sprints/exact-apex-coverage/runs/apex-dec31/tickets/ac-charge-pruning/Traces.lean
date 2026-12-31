import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ApexTraces
open Finset

variable {I G : Type} [DecidableEq I] [Fintype I] [DecidableEq G]

/-- Marks account for physical slots. A first comparison and a used
    addition mark both slots. Each earlier visited maximum marks one. -/
def live (gates : Finset G) (marks : G → Bool → Finset (Finset I))
    (labels : Finset (Finset I)) : Finset G :=
  gates.filter fun g => ∀ i : Bool, (marks g i ∩ labels).Nonempty

omit [Fintype I] in
theorem discard (gates A : Finset G) (sub : A ⊆ gates)
    (marks : G → Bool → Finset (Finset I)) (pick : G → Bool)
    (labels : Finset (Finset I))
    (avoids : ∀ z ∈ labels, z ∉ A.biUnion (fun g => marks g (pick g))) :
    (live gates marks labels).card + A.card ≤ gates.card := by
  have incl : live gates marks labels ⊆ gates \ A := by
    intro g hg
    obtain ⟨hg, hboth⟩ := mem_filter.mp hg
    refine mem_sdiff.mpr ⟨hg, ?_⟩
    intro ha
    obtain ⟨z, hz⟩ := hboth (pick g)
    have hz' := mem_inter.mp hz
    exact avoids z hz'.2 (mem_biUnion.mpr ⟨g, ha, hz'.1⟩)
  exact (Nat.add_le_add_right (card_le_card incl) _).trans
    (card_sdiff_add_card_eq_card sub).le

omit [DecidableEq G] in
theorem large (labels : Finset (Finset I)) {n : ℕ}
    (many : (∑ j ∈ range n, (Fintype.card I).choose j) < labels.card) :
    ∃ S, labels.Shatters S ∧ S.card = n := by
  by_contra h
  have incl : Iic labels.vcDim ⊆ range n := by
    intro a ha
    apply mem_range.mpr
    by_contra! hn
    have hbound : n ≤ labels.vcDim := hn.trans (mem_Iic.mp ha)
    have ne : labels.Nonempty := card_pos.mp (lt_of_le_of_lt (Nat.zero_le _) many)
    have emp : (∅ : Finset I) ∈ labels.shatterer := by
      obtain ⟨s, hs⟩ := ne
      apply mem_shatterer.mpr
      intro z hz
      have : z = ∅ := subset_empty.mp hz
      exact ⟨s, hs, by simp [this]⟩
    obtain ⟨t, ht, he⟩ := Finset.exists_mem_eq_sup labels.shatterer ⟨∅, emp⟩ card
    change n ≤ labels.shatterer.sup card at hbound
    rw [he] at hbound
    obtain ⟨s, hs, hc⟩ := exists_subset_card_eq hbound
    exact h ⟨s, Shatters.mono_right hs (mem_shatterer.mp ht), hc⟩
  have bound := (card_le_card_shatterer labels).trans card_shatterer_le_sum_vcDim
  exact (not_lt_of_ge (bound.trans (sum_le_sum_of_subset incl))) many

theorem markBound (gates A : Finset G) (sub : A ⊆ gates)
    (marks : G → Bool → Finset (Finset I)) (pick : G → Bool) (n : ℕ)
    (small : (A.biUnion (fun g => marks g (pick g))).card +
      (∑ j ∈ range n, (Fintype.card I).choose j) < 2 ^ Fintype.card I) :
    ∃ labels : Finset (Finset I), ∃ S, labels.Shatters S ∧ S.card = n ∧
      (live gates marks labels).card + A.card ≤ gates.card := by
  let bad := A.biUnion (fun g => marks g (pick g))
  let labels := univ \ bad
  have size : labels.card + bad.card = 2 ^ Fintype.card I := by
    simpa using card_sdiff_add_card_eq_card (subset_univ bad)
  have many : (∑ j ∈ range n, (Fintype.card I).choose j) < labels.card := by
    change bad.card + _ < _ at small
    omega
  obtain ⟨S, hS, hn⟩ := large labels many
  exact ⟨labels, S, hS, hn, discard gates A sub marks pick labels
    (fun _ hz => (mem_sdiff.mp hz).2)⟩

#print axioms large
#print axioms discard
#print axioms markBound

/-- Formal slope witnesses. Unfolding a wire does not change a
    maximum's physical tag. Addition always takes both children. -/
inductive Wire (G V : Type)
| leaf (v : V)
| add (x y : Wire G V)
| cmp (g : G) (x y : Wire G V)

namespace Wire
variable {J V : Type} [AddCommMonoid V]

def prune (b : J → Option Bool) : Wire J V → Wire J V
| leaf v => leaf v
| add x y => add (prune b x) (prune b y)
| cmp g x y =>
   match b g with
   | none => cmp g (prune b x) (prune b y)
   | some false => prune b x
   | some true => prune b y

def slopes (marked : J → Bool → Prop) : Wire J V → V → Prop
| leaf v, w => w = v
| add x y, w => ∃ p q, slopes marked x p ∧ slopes marked y q ∧ w = p+q
| cmp g x y, w => (marked g false ∧ slopes marked x w) ∨
                    (marked g true ∧ slopes marked y w)

def free (_ : J) (_ : Bool) := True

theorem preserved (marked : J → Bool → Prop) (b : J → Option Bool)
    (agree : ∀ g i j, marked g i → b g = some j → i = j)
    (x : Wire J V) (w : V) (h : slopes marked x w) :
    slopes free (prune b x) w := by
  induction x generalizing w with
  | leaf v => exact h
  | add x y hx hy =>
    obtain ⟨p,q,hp,hq,rfl⟩ := h
    exact ⟨p,q,hx _ hp,hy _ hq,rfl⟩
  | cmp g x y hx hy =>
    rw [prune]
    cases hb : b g with
    | none =>
      rcases h with ⟨_,hu⟩ | ⟨_,hu⟩
      · exact Or.inl ⟨trivial,hx w hu⟩
      · exact Or.inr ⟨trivial,hy w hu⟩
    | some j =>
      rcases h with ⟨h',hu⟩ | ⟨h',hu⟩
      · have := agree g _ _ h' hb
        subst j
        exact hx w hu
      · have := agree g _ _ h' hb
        subst j
        exact hy w hu

theorem noNew (b : J → Option Bool) (x : Wire J V) (w : V)
    (h : slopes free (prune b x) w) : slopes free x w := by
  induction x generalizing w with
  | leaf v => exact h
  | add x y hx hy =>
    obtain ⟨p,q,hp,hq,rfl⟩ := h
    exact ⟨p,q,hx _ hp,hy _ hq,rfl⟩
  | cmp g x y hx hy =>
    rw [prune] at h
    cases hb : b g with
    | none =>
      rw [hb] at h
      rcases h with ⟨_,hu⟩ | ⟨_,hu⟩
      · exact Or.inl ⟨trivial,hx w hu⟩
      · exact Or.inr ⟨trivial,hy w hu⟩
    | some j =>
      rw [hb] at h
      cases j
      · exact Or.inl ⟨trivial,hx w h⟩
      · exact Or.inr ⟨trivial,hy w h⟩
#print axioms preserved
#print axioms noNew
end Wire
end ApexTraces
