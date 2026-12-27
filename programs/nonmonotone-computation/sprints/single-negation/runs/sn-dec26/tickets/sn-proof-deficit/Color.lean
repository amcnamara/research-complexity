import Mathlib.Data.Finset.Card

/- Transfer of the short-support test (15) from colors to labels. -/
namespace LabelColors

variable {X I : Type*} [DecidableEq I]
variable (U : Finset X → Prop) (a r : ℕ)

def short {W : Type*} (B : Finset W → Prop) (k : ℕ) (z : Finset W) :=
  ∃ s ⊆ z, s.card ≤ k ∧ B s

def lift (z : Finset X) (f : X → I) (w : Finset I) :=
  U (z.filter fun i => f i ∈ w)

theorem persistent (pos : Monotone U) (z : Finset X) (f : X → I)
    (small : short U a z) : short (lift U z f) a (z.image f) := by
  obtain ⟨s,sub,card,yes⟩ := small
  refine ⟨s.image f, Finset.image_subset_image sub, Finset.card_image_le.trans card, ?_⟩
  apply pos _ yes
  intro i hi
  exact Finset.mem_filter.mpr ⟨sub hi, Finset.mem_image_of_mem f hi⟩

theorem recover (z : Finset X) (f : X → I) (inj : Set.InjOn f z)
    (small : short (lift U z f) a (z.image f)) : short U a z := by
  obtain ⟨w,_,card,yes⟩ := small
  let s := z.filter fun i => f i ∈ w
  have sub : s ⊆ z := Finset.filter_subset _ _
  have hit : s.image f ⊆ w := by
    intro j hj
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hj
    exact (Finset.mem_filter.mp hi).2
  have eq : (s.image f).card = s.card :=
    Finset.card_image_of_injOn (inj.mono (show (s : Set X) ⊆ z from sub))
  exact ⟨s, sub, eq ▸ ((Finset.card_le_card hit).trans card), yes⟩

theorem combine {C : Type*} (pos : Monotone U) (z : Finset X)
    (colors : C → X → I) (test : C → Prop)
    (keeps : ∀ j, short (lift U z (colors j)) a (z.image (colors j)) → test j)
    (exactOn : ∀ j, (z.image (colors j)).card ≤ r → test j →
      short (lift U z (colors j)) a (z.image (colors j)))
    (cover : z.card ≤ r → ∃ j, Set.InjOn (colors j) z) :
    (short U a z → ∀ j, test j) ∧
    (z.card ≤ r → (∀ j, test j) → short U a z) := by
  constructor
  · exact fun h j => keeps j (persistent U a pos z _ h)
  · intro le all
    obtain ⟨j,inj⟩ := cover le
    exact recover U a z _ inj (exactOn j (Finset.card_image_le.trans le) (all j))

end LabelColors
#print axioms LabelColors.persistent
#print axioms LabelColors.recover
#print axioms LabelColors.combine
