import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Local repairs within a single restricted domain. E is the label type,
L the link type. The finite set U allows exactly the non-clamped labels. -/
namespace NativeGroups
open Finset

variable {E L : Type*} [DecidableEq E] [DecidableEq L]
variable {F : Finset E → Finset L} {c a : ℕ}

theorem two_changes (inc : Monotone F) (mass : ∀ x, (F x).card = c + 2*x.card)
    {x : Finset E} {e : E} (he : e ∈ x) :
    (F x \ F (x.erase e)).card = 2 := by
  have := card_pos.mpr (show x.Nonempty from ⟨e, he⟩)
  rw [card_sdiff (inc (erase_subset _ _)), mass, mass, card_erase_of_mem he]
  omega

/-- Two distinct proxies falling on one deletion use all its losses. -/
theorem restore_two (inc : Monotone F) (mass : ∀ x, (F x).card = c + 2*x.card)
    {x y : Finset E} {e : E} (he : e ∈ x) (rest : x.erase e ⊆ y)
    {p q : L} (diff : p ≠ q)
    (hp : p ∈ F x \ F (x.erase e)) (hq : q ∈ F x \ F (x.erase e))
    (up : p ∈ F y) (uq : q ∈ F y) : F x ⊆ F y := by
  have both : ({p,q} : Finset L) ⊆ F x \ F (x.erase e) :=
    insert_subset hp (singleton_subset_iff.mpr hq)
  have eq := eq_of_subset_of_card_le both (by rw [two_changes inc mass he]; simp [diff])
  intro l hl
  by_cases ok : l ∈ F (x.erase e)
  · exact inc rest ok
  have lost : l ∈ F x \ F (x.erase e) := mem_sdiff.mpr ⟨hl, ok⟩
  rw [← eq, mem_insert, mem_singleton] at lost
  rcases lost with rfl | rfl
  · exact up
  · exact uq

/-- Only the two links lost at the current word need support in U minus e. -/
theorem restore_local (inc : Monotone F) (mass : ∀ x, (F x).card = c + 2*x.card)
    (small : ∀ x l, l ∈ F x → ∃ s ⊆ x, s.card ≤ a ∧ l ∈ F s)
    {U x : Finset E} {e : E} (he : e ∈ x) {W : Finset L}
    (on : W ⊆ F x) (nocert : W ⊆ F (U.erase e)) :
    ∃ B ⊆ U.erase e, B.card ≤ 2*a ∧ W ⊆ F (x.erase e ∪ B) := by
  obtain ⟨i,j,_,eq⟩ := card_eq_two.mp (two_changes inc mass he)
  have get (l : L) : ∃ s ⊆ U.erase e, s.card ≤ a ∧ (l ∈ W → l ∈ F s) := by
    by_cases h : l ∈ W
    · obtain ⟨s,sub,sz,hit⟩ := small _ _ (nocert h)
      exact ⟨s,sub,sz,fun _ => hit⟩
    · exact ⟨∅, empty_subset _, by simp, fun hl => (h hl).elim⟩
  obtain ⟨s,hs,cs,si⟩ := get i
  obtain ⟨t,ht,ct,tj⟩ := get j
  refine ⟨s ∪ t, union_subset hs ht, (card_union_le _ _).trans (by omega), ?_⟩
  intro l hl
  by_cases ok : l ∈ F (x.erase e)
  · exact inc subset_union_left ok
  have lost : l ∈ F x \ F (x.erase e) := mem_sdiff.mpr ⟨on hl, ok⟩
  rw [eq, mem_insert, mem_singleton] at lost
  rcases lost with rfl | rfl
  · exact inc (Subset.trans subset_union_left subset_union_right) (si hl)
  · exact inc (Subset.trans subset_union_right subset_union_right) (tj hl)

#print axioms two_changes
#print axioms restore_two
#print axioms restore_local
end NativeGroups

namespace NativeGroups
open Finset

/-- A different choice would require more than 2a fresh edges.
This covers both slack inside the promise and a cheaper starting word. -/
theorem forced {E L I : Type*} [DecidableEq E] [DecidableEq L]
    {F : Finset E → Finset L} {a b c w : ℕ}
    (inc : Monotone F) (mass : ∀ x, (F x).card = c + 2*x.card)
    (small : ∀ x l, l ∈ F x → ∃ s ⊆ x, s.card ≤ a ∧ l ∈ F s)
    {U x : Finset E} {e : E} (sub : x ⊆ U) (he : e ∈ x)
    (room : b ≤ (U.erase e).card)
    (paid : b ≤ (x.erase e).card + 2*a)
    (width : (x.erase e).card + 2*a < b + w)
    (req : I → Finset E) (choice : I) (need : e ∈ req choice)
    (cost : ∀ i, i ≠ choice → 2*a < (req i \ x).card)
    {W : Finset L} (on : W ⊆ F x)
    (sound : ∀ y ⊆ U, b ≤ y.card → y.card < b+w → W ⊆ F y →
      ∃ i, req i ⊆ y) :
    ∃ l ∈ W, l ∈ F U \ F (U.erase e) := by
  by_contra no
  have nc : W ⊆ F (U.erase e) := by
    intro l hl
    by_contra off
    exact no ⟨l, hl, mem_sdiff.mpr ⟨inc sub (on hl), off⟩⟩
  obtain ⟨B, fit, sz, ok⟩ := restore_local inc mass small he on nc
  let z := x.erase e ∪ B
  have zx : z ⊆ U.erase e := union_subset (erase_subset_erase e sub) fit
  have zc : z.card ≤ (x.erase e).card + 2*a :=
    (card_union_le _ _).trans (Nat.add_le_add_left sz _)
  obtain ⟨y, zy, yn, cy⟩ := exists_subsuperset_card_eq zx
    (le_max_left z.card b) (max_le (card_le_card zx) room)
  have yc : y.card ≤ (x.erase e).card + 2*a := cy.le.trans (max_le zc paid)
  obtain ⟨i, hi⟩ := sound y (Subset.trans yn (erase_subset _ _)) (by omega)
    (by omega) (Subset.trans ok (inc zy))
  by_cases eq : i = choice
  · subst i
    exact (mem_erase.mp (yn (hi need))).1 rfl
  have xy : x.erase e ⊆ y := Subset.trans subset_union_left zy
  have diff : req i \ x ⊆ y \ (x.erase e) := by
    intro r hr
    obtain ⟨f, g⟩ := mem_sdiff.mp hr
    exact mem_sdiff.mpr ⟨hi f, fun h => g (erase_subset _ _ h)⟩
  have h := card_le_card diff
  rw [card_sdiff xy] at h
  have strict := cost i eq
  omega

#print axioms forced
end NativeGroups
