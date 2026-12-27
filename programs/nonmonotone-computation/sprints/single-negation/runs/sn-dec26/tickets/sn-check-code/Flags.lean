import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sets

open Finset
namespace CodeFlags
abbrev Test (I : Type*) := Finset I → Prop
variable {I : Type*} [Fintype I] [DecidableEq I]

-- Forget unused labels. This only decreases witness size.
structure Marked (I : Type*) where
  data : Finset I
  a : Bool
  b : Bool

def cost (s : Marked I) := s.data.card + s.a.toNat + s.b.toNat
def apart (s t : Marked I) :=
  Disjoint s.data t.data ∧ ¬(s.a = true ∧ t.a = true) ∧ ¬(s.b = true ∧ t.b = true)

def answer (A B : Test I) (z : Finset I) :=
  A z ∨ (B z ∧ ¬ (Fintype.card I ≤ 2 * z.card))

def U (B : Test I) (s : Marked I) := s.b = true ∧ (s.a = true ∨ B s.data)
def V (A : Test I) (t : Marked I) := t.a = true ∧ (t.b = true ∨ ¬A (t.dataᶜ))

def plus (A B : Test I) (z : Finset I) (s : Marked I) :=
  s.data ⊆ z ∧ (s.a = true → A z) ∧ (s.b = true → B z)
def minus (A B : Test I) (z : Finset I) (t : Marked I) :=
  t.data ⊆ zᶜ ∧ (t.a = true → ¬A z) ∧ (t.b = true → ¬B z)

variable {A B : Test I}
def cut (I : Type*) [Fintype I] := (Fintype.card I + 1) / 2

omit [DecidableEq I] in
theorem caps (d : ℕ) : cut I + (Fintype.card I - cut I + 1) + 1 + d =
    Fintype.card I + 2 + d := by
  unfold cut
  omega

omit [DecidableEq I] in
theorem yes (big : 3 ≤ Fintype.card I) (ord : ∀ z, A z → B z)
    (z : Finset I) (ok : answer A B z) :
    ∃ s, plus A B z s ∧ cost s ≤ cut I ∧ U B s := by
  rcases ok with a|⟨b,h⟩
  · refine ⟨⟨∅,true,true⟩,⟨empty_subset _,fun _ => a,fun _ => ord z a⟩,?_,rfl,.inl rfl⟩
    simp [cost, cut]
    omega
  · refine ⟨⟨z,false,true⟩,⟨fun _ h => h,by simp,fun _ => b⟩,?_,rfl,.inr b⟩
    simp [cost, cut]
    omega

theorem no (big : 3 ≤ Fintype.card I) (z : Finset I) (bad : ¬answer A B z) :
    ∃ t, minus A B z t ∧ cost t ≤ Fintype.card I - cut I + 1 ∧ V A t := by
  have a : ¬A z := fun h => bad (.inl h)
  by_cases b : B z
  · have h : Fintype.card I ≤ 2 * z.card :=
      Classical.byContradiction (fun h => bad (.inr ⟨b,h⟩))
    refine ⟨⟨zᶜ,true,false⟩,⟨fun _ h => h,fun _ => a,by simp⟩,?_,rfl,.inr ?_⟩
    · simp [cost,cut,card_compl]
      omega
    · simpa using a
  · refine ⟨⟨∅,true,true⟩,⟨empty_subset _,fun _ => a,fun _ => b⟩,?_,rfl,.inl rfl⟩
    simp [cost,cut]
    omega

-- No hypothesis that the two input sets are attained by the map.
theorem intersect (total : ∀ x y, x ⊆ y → answer A B x → answer A B y)
    (s t : Marked I) (small : cost s ≤ cut I)
    (short : cost t ≤ Fintype.card I - cut I + 1)
    (ok : U B s) (bad : V A t) : ¬apart s t := by
  rintro ⟨dis,na,nb⟩
  have b := ok.2.resolve_left (fun h => na ⟨h,bad.1⟩)
  have a := bad.2.resolve_left (fun h => nb ⟨ok.1,h⟩)
  have sub : s.data ⊆ t.dataᶜ := fun _ hi => mem_compl.mpr (disjoint_left.mp dis hi)
  have sb := ok.1
  have ta := bad.1
  unfold cost cut at small short
  rw [sb, show true.toNat = 1 by rfl] at small
  rw [ta, show true.toNat = 1 by rfl] at short
  have low : ¬ (Fintype.card I ≤ 2 * s.data.card) := by omega
  have high : Fintype.card I ≤ 2 * t.dataᶜ.card := by rw [card_compl]; omega
  have win := total _ _ sub (.inr ⟨b,low⟩)
  exact win.elim a (fun fail => fail.2 high)

#print axioms caps
#print axioms yes
#print axioms no
#print axioms intersect
end CodeFlags
