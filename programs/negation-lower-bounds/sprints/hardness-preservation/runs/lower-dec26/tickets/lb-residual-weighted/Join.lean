import Ranks
import Colors

namespace RankSlot
variable {X I J K B : Type}

def answers (a : J → K → Slot X) (read : J → Word K → Bool) (w : Word X) (j : J) :=
  read j (fun z => (a j z).bit w)

/-- Any sampling outcome with the local or reserved hypotheses, the shared
    hole property and constant control gives one ordered pair of answers.
    No agreement of the slot orders or of the row deletions is assumed. -/
theorem compare (first : J) (js : List J) (allJ : ∀ j, j ∈ js)
    (cs : List (Word J)) (xs : List I) (distinct : xs.Nodup)
    (many : cs.length * (js.length - 1) < xs.length)
    (h : Word X → Prop) (g : Word X → B)
    (a : J → K → Slot X) (read : J → Word K → Bool)
    (mono : ∀ j v w, (∀ z, v z = true → w z = true) → read j v = true → read j w = true)
    (W : I → Word X) (N : (I → J) → Word X) (R : Word X) (pt : I → J → X)
    (cover : ∀ i ∈ xs, answers a read (W i) ∈ cs)
    (win : ∀ i ∈ xs, h (W i)) (lose : ∀ f, ¬h (N f))
    (fixed : ∀ i ∈ xs, ∀ f, g (W i) = g (N f))
    (hole : ∀ i ∈ xs, ∀ f y, W i y = true → y ≠ pt i (f i) → N f y = true)
    (back : ∀ f y, R y = true → N f y = true)
    (b : Bounds) (D : Nat)
    (ok : ∀ i ∈ xs, ∀ j z, ∃ T, (a j z).sampled b (W i) R (pt i j) T D ∨
      (a j z).reserved b (W i) R (pt i j) T) :
    ∃ p n, h p ∧ ¬h n ∧ g p = g n ∧
      ∀ j, answers a read p j = true → answers a read n j = true := by
  apply WitnessColor.simultaneous first js allJ cs xs distinct many h g (answers a read)
    W N cover win lose fixed
  intro i hi f
  apply mono
  intro z
  obtain ⟨T, test | guard⟩ := ok i hi (f i) z
  · exact (a (f i) z).keepSampled b _ _ _ _ T D (hole i hi f) (back f) test
  exact (a (f i) z).keepReserved b _ _ _ _ T (hole i hi f) (back f) guard

#print axioms compare
end RankSlot
