import Rows

/-! Fix a good destination map and a single destination bit.
The exact set of surviving sources may depend on the old map.
Protect the branch before OR, then protect the list before OR. -/
namespace WidthReview
open JoinedWeights
variable {K J B M : Type*}
  (maps : Finset J) (tries : Finset M)
  (wire : K → J → B → M → Prop)
  (idealBit : K → J → B → Prop)
  (goodMap : K → J → Prop) (goodTry : K → J → B → M → Prop)
  (major : ∀ k, wins maps (goodMap k))
  (enough : ∀ k j, goodMap k j → ∀ b, wins tries (goodTry k j b))
  (exactRoute : ∀ k j, goodMap k j → ∀ b m, goodTry k j b m →
    (wire k j b m ↔ idealBit k j b))

def combined :=
  ∃ k, wins maps fun j => ∃ b, wins tries (wire k j b)

include enough exactRoute in
theorem perBranch (k : K) (j : J) (ok : goodMap k j) (b : B) :
    wins tries (wire k j b) ↔ idealBit k j b :=
  vote _ _ _ (enough k j ok b) _ (exactRoute k j ok b)

include major enough exactRoute in
theorem upperBit (target : Prop)
    (valid : ∀ k j, goodMap k j → ∀ b, idealBit k j b → target) :
    combined maps tries wire → target := by
  rintro ⟨k,w⟩
  refine voteUpper _ _ _ (major k) _ ?_ w
  rintro j ok ⟨b,h⟩
  exact valid k j ok b ((perBranch tries wire idealBit goodMap goodTry
    enough exactRoute k j ok b).mp h)

include major enough exactRoute in
theorem trueBit (k : K)
    (required : ∀ j, goodMap k j → ∃ b, idealBit k j b) :
    combined maps tries wire := by
  refine ⟨k, voteLower _ _ _ (major k) True ?_ trivial⟩
  intro j ok _
  obtain ⟨b,h⟩ := required j ok
  exact ⟨b, (perBranch tries wire idealBit goodMap goodTry
    enough exactRoute k j ok b).mpr h⟩

variable {N L : Type*} (present : K → J → N → L → Prop)
  (attained : K → N → Prop)

def guard :=
  ∃ k, ∀ n, wins maps fun j => ∃ l, present k j n l

include major in
theorem guardUpper
    (sound : ∀ k j, goodMap k j → ∀ n l, present k j n l → attained k n) :
    guard maps present → ∃ k, ∀ n, attained k n := by
  rintro ⟨k,w⟩
  refine ⟨k, fun n => voteUpper _ _ _ (major k) _ ?_ (w n)⟩
  rintro j ok ⟨l,h⟩
  exact sound k j ok n l h

include major in
theorem guardLower (k : K)
    (hit : ∀ j, goodMap k j → ∀ n, ∃ l, present k j n l) :
    guard maps present := by
  refine ⟨k, fun n => voteLower _ _ _ (major k) True ?_ trivial⟩
  exact fun j ok _ => hit j ok n

#print axioms perBranch
#print axioms upperBit
#print axioms trueBit
#print axioms guardUpper
#print axioms guardLower
end WidthReview
