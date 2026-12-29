import Mathlib.Data.Finset.Card
import Mathlib.Order.Basic
import Mathlib.Logic.Relation

/-! A proposed member can check its own eligibility using only the
reachable vertices and their edges. -/
namespace Terminal
variable {α : Type} [LinearOrder α] (edge : α → α → Prop)

abbrev Reach := Relation.ReflTransGen edge

def Picks (s : Finset α) (x : α) : Prop :=
  x ∈ s ∧ ∀ y ∈ s, Reach edge x y → Reach edge y x ∧ x ≤ y

private theorem winner (s : Finset α) (h : s.Nonempty)
    (both : ∀ x ∈ s, ∀ y ∈ s, x ≠ y → edge x y ∨ edge y x) :
    ∃ x ∈ s, ∀ y ∈ s, Reach edge y x ∧ (Reach edge x y → x ≤ y) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp at h
  | @insert a s ha ih =>
    by_cases old : s.Nonempty
    · obtain ⟨b,hb,best⟩ := ih old (fun x hx y hy =>
        both x (Finset.mem_insert_of_mem hx) y (Finset.mem_insert_of_mem hy))
      have ab : Reach edge a b ∨ Reach edge b a := by
        have diff : a ≠ b := by rintro rfl; contradiction
        exact (both a (by simp) b (by simp [hb]) diff).imp
          Relation.ReflTransGen.single Relation.ReflTransGen.single
      by_cases takeA : Reach edge b a ∧ (Reach edge a b → a ≤ b)
      · refine ⟨a,by simp,?_⟩
        intro y hy
        rcases Finset.mem_insert.mp hy with rfl | ys
        · exact ⟨.refl,fun _ => le_rfl⟩
        obtain ⟨yb,ord⟩ := best y ys
        exact ⟨yb.trans takeA.1,fun ay =>
          le_trans (takeA.2 (ay.trans yb)) (ord (takeA.1.trans ay))⟩
      · have toB : Reach edge a b := by
          by_contra bad
          exact takeA ⟨ab.resolve_left bad,fun yes => (bad yes).elim⟩
        refine ⟨b,by simp [hb],?_⟩
        intro y hy
        rcases Finset.mem_insert.mp hy with rfl | ys
        · exact ⟨toB,fun ba => le_of_not_ge (fun bad => takeA ⟨ba,fun _ => bad⟩)⟩
        exact best y ys
    · rw [Finset.not_nonempty_iff_eq_empty.mp old]
      refine ⟨a,by simp,?_⟩
      intro y hy
      have : y = a := by simpa using hy
      subst y
      exact ⟨.refl, fun _ => le_rfl⟩

theorem unique (s : Finset α) (h : s.Nonempty)
    (both : ∀ x ∈ s, ∀ y ∈ s, x ≠ y → edge x y ∨ edge y x) :
    ∃! x, Picks edge s x := by
  obtain ⟨x,hx,all⟩ := winner edge s h both
  refine ⟨x,⟨hx,fun y hy xy => ⟨(all y hy).1,(all y hy).2 xy⟩⟩,?_⟩
  rintro y ⟨hy,wins⟩
  have yx := wins x hx (all y hy).1
  exact le_antisymm yx.2 ((all y hy).2 yx.1)

#print axioms unique
end Terminal
