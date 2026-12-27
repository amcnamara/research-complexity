import Mathlib.Data.Set.Insert
import Mathlib.Order.Monotone.Defs
import Mathlib.Tactic.Tauto

/-! One common ordered pair of raw positions, all signals evaluated at x.
    A,D are the two positive cofactors and G the supplied guard. -/
namespace ThreeAtOnce
open Set
open scoped Classical

variable {I : Type*} (A D G : Set I → Prop) (x E : Set I) (a b : I)

def imageOf (s : I → Prop) : Set I :=
  {i | (i ∉ E ∧ i ∈ x) ∨ (i ∈ E ∧ ¬s i)}

def reply (i : I) : Prop :=
  if i = a then A (insert a x)
  else if i = b then A (insert b (insert a x))
  else D (x \ {i})

def ans (v : Set I) := A v ∨ (D v ∧ ¬G v)

theorem upper (na : ¬A x) (dx : D x) :
    ∃ y, x ⊆ y ∧ imageOf x E (reply A D x a b) ⊆ y ∧ ¬A y := by
  have ins (i : I) (hi : i ∈ imageOf x E (reply A D x a b)) :
      i ∈ x ∨ (i = a ∧ ¬A (insert a x)) ∨ (i = b ∧ ¬A (insert b (insert a x))) := by
    rcases hi with ⟨_,h⟩ | ⟨_,h⟩
    · exact .inl h
    unfold reply at h
    split at h
    · exact .inr (.inl ⟨by assumption, h⟩)
    split at h
    · exact .inr (.inr ⟨by assumption, h⟩)
    left
    by_contra absent
    have eq : x \ {i} = x := by
      ext j
      simp only [mem_diff,mem_singleton_iff]
      exact ⟨And.left, fun hj => ⟨hj, fun e => absent (e ▸ hj)⟩⟩
    exact h (eq.symm ▸ dx)
  by_cases hb : A (insert b (insert a x))
  · by_cases ha : A (insert a x)
    · refine ⟨x, subset_rfl, fun i hi => ?_, na⟩
      have := ins i hi
      tauto
    · refine ⟨insert a x, subset_insert _ _, fun i hi => ?_, ha⟩
      have := ins i hi
      rw [mem_insert_iff]
      tauto
  · refine ⟨insert b (insert a x), fun i hi => ?_, fun i hi => ?_, hb⟩
    · simp [hi]
    · have := ins i hi
      simp only [mem_insert_iff]
      tauto

theorem low (na : ¬A x) (dx : D x) (ng : ¬G x) (mg : Monotone G)
    (mf : Monotone (ans A D G)) :
    ¬G (imageOf x E (reply A D x a b)) := by
  obtain ⟨y, xy, small, nay⟩ := upper A D x E a b na dx
  exact fun g => (Or.resolve_left (mf xy (Or.inr ⟨dx,ng⟩)) nay).2 (mg small g)

/-- If the second position is present and tested then the first is present.
All other tested present positions outside the chosen pair are confined to c. -/
theorem high (na : ¬A x) (gx : G x) (mg : Monotone G) (ma : Monotone A)
    (mf : Monotone (ans A D G)) (safe : b ∈ E → b ∈ x → a ∈ x)
    (c : I) (few : ∀ i ∈ E, i ∈ x → i ≠ a → i ≠ b → i = c) :
    G (imageOf x E (reply A D x a b)) := by
  have miss (i : I) (hi : i ∈ x) (gone : i ∉ imageOf x E (reply A D x a b)) :
      i = c ∧ D (x \ {i}) := by
    have ei : i ∈ E := by
      by_contra h
      exact gone (.inl ⟨h,hi⟩)
    have sig : reply A D x a b i := by
      by_contra h
      exact gone (.inr ⟨ei,h⟩)
    unfold reply at sig
    split at sig
    · rename_i ia
      subst i
      exact (na (ma (insert_subset hi subset_rfl) sig)).elim
    · rename_i ia
      split at sig
      · rename_i ib
        subst i
        exact (na (ma (insert_subset hi (insert_subset (safe ei hi) subset_rfl)) sig)).elim
      · exact ⟨few i ei hi ia (by assumption),sig⟩
  by_cases h : x ⊆ imageOf x E (reply A D x a b)
  · exact mg h gx
  obtain ⟨i, hi, gone⟩ := Set.not_subset.mp h
  obtain ⟨ic, d⟩ := miss i hi gone
  have sub : x \ {i} ⊆ imageOf x E (reply A D x a b) := by
    intro j hj
    refine Classical.byContradiction (fun lost => ?_)
    exact hj.2 ((miss j hj.1 lost).1.trans ic.symm)
  apply mg sub
  refine Classical.byContradiction (fun ng => ?_)
  have fx : ans A D G x := mf (diff_subset (t := {i})) (Or.inr ⟨d,ng⟩)
  exact (fx.resolve_left na).2 gx

theorem mirror (s : I → Prop) :
    imageOf xᶜ E (fun i => ¬s i) = (imageOf x E s)ᶜ := by
  ext i
  simp only [imageOf,mem_setOf_eq,mem_compl_iff]
  tauto

#print axioms upper
#print axioms low
#print axioms high
#print axioms mirror
end ThreeAtOnce
