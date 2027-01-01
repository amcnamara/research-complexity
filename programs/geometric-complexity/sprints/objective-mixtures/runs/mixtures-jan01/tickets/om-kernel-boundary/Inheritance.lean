import Mathlib.Topology.Closure
import Mathlib.Topology.Constructions
import Mathlib.Data.Fintype.Basic

/-!
The price space is the mixture simplex with its relative topology.
S i are the old closed winning cells. L is one fixed auxiliary cell.
K is the winning set of the specified sum vertex. The "meet" hypothesis
is supplied by a midpoint in K. The proof allows K to be empty.
-/

namespace CenteredInheritance
open Set
variable {X I : Type*}

section
variable [TopologicalSpace X] (S : I → Set X)

/-- A nonempty open set inside L covered by finitely many closed sets
has an open piece in one of them. -/
theorem piece (closed : ∀ i, IsClosed (S i)) (L : Set X) (F : Finset I)
    (U : Set X) (op : IsOpen U) (ne : U.Nonempty) (inside : U ⊆ L)
    (cover : ∀ x ∈ U, ∃ i ∈ F, x ∈ S i) :
    ∃ i, (U ∩ S i).Nonempty ∧ (interior (L ∩ S i)).Nonempty := by
  classical
  induction F using Finset.induction_on generalizing U with
  | empty =>
    obtain ⟨x,hx⟩ := ne
    obtain ⟨i,hi,_⟩ := cover x hx
    simp at hi
  | @insert j F _ ih =>
    by_cases h : U ⊆ S j
    · exact ⟨j, ne.mono (subset_inter (Subset.rfl) h),
        ne.mono (interior_maximal (subset_inter inside h) op)⟩
    · obtain ⟨x,hx,hj⟩ := not_subset.mp h
      have sub : U \ S j ⊆ U := fun _ hy => hy.1
      have cov : ∀ y ∈ U \ S j, ∃ i ∈ F, y ∈ S i := by
        intro y hy
        obtain ⟨i,hi,hy'⟩ := cover y hy.1
        rcases Finset.mem_insert.mp hi with rfl | hi
        · exact (hy.2 hy').elim
        exact ⟨i,hi,hy'⟩
      obtain ⟨i,⟨y,hy,hi⟩,full⟩ :=
        ih _ (op.sdiff (closed j)) ⟨x,hx,hj⟩ (sub.trans inside) cov
      exact ⟨i,⟨y,hy.1,hi⟩,full⟩

/-- At a contact x, keep only old cells that contain x.
Their union covers a neighborhood of x. -/
theorem at_contact [Fintype I] (closed : ∀ i, IsClosed (S i))
    (cover : ∀ x, ∃ i, x ∈ S i) {L : Set X} {x : X}
    (hx : x ∈ closure (interior L)) :
    ∃ i, x ∈ S i ∧ (interior (L ∩ S i)).Nonempty := by
  classical
  let W (i : I) : Set X := if x ∈ S i then univ else (S i)ᶜ
  have ow : IsOpen (⋂ i, W i) := by
    refine isOpen_iInter_of_finite fun i => ?_
    unfold W
    split
    · exact isOpen_univ
    exact (closed i).isOpen_compl
  have xw : x ∈ ⋂ i, W i := by
    refine mem_iInter.mpr fun i => ?_
    unfold W
    split
    · exact mem_univ x
    assumption
  have ne := mem_closure_iff.mp hx _ ow xw
  obtain ⟨i,⟨y,hy,hi⟩,full⟩ :=
    piece S closed L Finset.univ _ (ow.inter isOpen_interior) ne
      (inter_subset_right.trans interior_subset) (fun z _ => by
        obtain ⟨i,zi⟩ := cover z
        exact ⟨i,Finset.mem_univ i,zi⟩)
  refine ⟨i,?_,full⟩
  by_contra bad
  have hw : y ∈ W i := mem_iInter.mp hy.1 i
  rw [show W i = (S i)ᶜ from if_neg bad] at hw
  exact hw hi
end

/-- One point of K tests containment in all the old cells at once. -/
theorem simultaneous (S : I → Set X) {K : Set X} (ne : K.Nonempty)
    (meet : ∀ x ∈ K, ∀ y ∈ K, ∃ z ∈ K, ∀ i, z ∈ S i → x ∈ S i ∧ y ∈ S i)
    (F : Finset I) : ∃ x ∈ K, ∀ i ∈ F, x ∈ S i → K ⊆ S i := by
  classical
  induction F using Finset.induction_on with
  | empty =>
    obtain ⟨x,hx⟩ := ne
    exact ⟨x,hx,by simp⟩
  | @insert j F _ ih =>
    obtain ⟨x,hx,good⟩ := ih
    by_cases h : K ⊆ S j
    · refine ⟨x,hx,?_⟩
      intro i hi hy
      rcases Finset.mem_insert.mp hi with rfl | hi
      · exact h
      exact good i hi hy
    obtain ⟨y,hy,hj⟩ := not_subset.mp h
    obtain ⟨z,hz,f⟩ := meet x hx y hy
    refine ⟨z,hz,?_⟩
    intro i hi hzi
    rcases Finset.mem_insert.mp hi with rfl | hi
    · exact (hj (f i hzi).2).elim
    exact good i hi (f i hzi).1

/-- A single full cell with the same auxiliary label contains the
entire specified winning set, including the never-winning case. -/
theorem inherit_cell [TopologicalSpace X] [Fintype I] (S : I → Set X)
    (closed : ∀ i, IsClosed (S i)) (cover : ∀ x, ∃ i, x ∈ S i)
    {L K : Set X} (lne : L.Nonempty) (dense : L ⊆ closure (interior L))
    (sub : K ⊆ L)
    (meet : ∀ x ∈ K, ∀ y ∈ K, ∃ z ∈ K, ∀ i, z ∈ S i → x ∈ S i ∧ y ∈ S i) :
    ∃ i, (interior (L ∩ S i)).Nonempty ∧ K ⊆ L ∩ S i := by
  by_cases ne : K.Nonempty
  · obtain ⟨x,hx,good⟩ := simultaneous S ne meet Finset.univ
    obtain ⟨i,hxi,full⟩ := at_contact S closed cover (dense (sub hx))
    exact ⟨i,full,subset_inter sub (good i (Finset.mem_univ _) hxi)⟩
  obtain ⟨x,hx⟩ := lne
  obtain ⟨i,_,full⟩ := at_contact S closed cover (dense hx)
  exact ⟨i,full,fun y hy => (ne ⟨y,hy⟩).elim⟩

#print axioms piece
#print axioms at_contact
#print axioms simultaneous
#print axioms inherit_cell
end CenteredInheritance
