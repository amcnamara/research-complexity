import Std

namespace HiddenNames

variable {I W C A : Type}
variable (legal : I → W → Prop) (lists : C → List W)

-- A code is a whole transcript. A member of lists c can include a test
-- made on the negative continuation ending at that transcript.
def Accept (i : I) (c : C) : Prop := ∃ w ∈ lists c, legal i w

theorem persistent :
    (∃ code : W → C, ∀ w i, legal i w → Accept legal lists i (code w)) ↔
      ∀ w, ∃ c, ∀ i, legal i w → Accept legal lists i c := by
  constructor
  · rintro ⟨code, h⟩ w
    exact ⟨code w, h w⟩
  · intro h
    exact ⟨fun w => Classical.choose (h w), fun w => Classical.choose_spec (h w)⟩

-- In the favourable case the chosen name itself can be in the list,
-- even if the requirement only asked for some legal name.
theorem designated [Nonempty C] :
    (∃ pick : I → W, ∃ code : W → C, ∀ i,
       legal i (pick i) ∧ pick i ∈ lists (code (pick i))) ↔
      ∀ i, ∃ c, Accept legal lists i c := by
  classical
  constructor
  · rintro ⟨pick,code,h⟩ i
    exact ⟨code (pick i),pick i,(h i).2,(h i).1⟩
  · intro cover
    have hits (i : I) : ∃ w, legal i w ∧ ∃ c, w ∈ lists c := by
      obtain ⟨c,w,mem,ok⟩ := cover i
      exact ⟨w,ok,c,mem⟩
    let pick := fun i => Classical.choose (hits i)
    let code := fun w => if h : ∃ c, w ∈ lists c then Classical.choose h
                         else Classical.ofNonempty
    refine ⟨pick,code,?_⟩
    intro i
    have hi : legal i (pick i) ∧ ∃ c, pick i ∈ lists c := Classical.choose_spec (hits i)
    refine ⟨hi.1,?_⟩
    simp only [code, dif_pos hi.2]
    exact Classical.choose_spec hi.2

theorem unanimous (overlap : ∀ i j, ∃ w, legal i w ∧ legal j w)
    (f : W → A) (name : I → A)
    (forced : ∀ i w, legal i w → f w = name i) (i j : I) :
    name i = name j := by
  obtain ⟨w,hi,hj⟩ := overlap i j
  exact (forced i w hi).symm.trans (forced j w hj)

#print axioms persistent
#print axioms designated
#print axioms unanimous
end HiddenNames
