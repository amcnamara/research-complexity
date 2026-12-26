import Cores
import Colors

namespace CoreCounts
variable {X J I K B : Type}

def answers (H : J → K → Family X) (b : J → K → Nat)
    (read : J → Word K → Bool) (w : Word X) (j : J) :=
  read j (fun z => decide (b j z ≤ cnt w (H j z)))

/-- The control and private rows are supplied by the joint sampling
    argument. A slot may use its own cores. Only the point to omit is
    common to all slots of an observer for a given row. -/
theorem compare [DecidableEq X] (first : J) (js : List J) (allJ : ∀ j, j ∈ js)
    (cs : List (Word J)) (xs : List I) (distinct : xs.Nodup)
    (many : cs.length * (js.length - 1) < xs.length)
    (h : Word X → Prop) (g : Word X → B)
    (H : J → K → Family X) (b : J → K → Nat) (read : J → Word K → Bool)
    (mono : ∀ j v w, (∀ z, v z = true → w z = true) → read j v = true → read j w = true)
    (W : I → Word X) (N : (I → J) → Word X) (R : Word X) (pt : I → J → X)
    (cover : ∀ i ∈ xs, answers H b read (W i) ∈ cs)
    (win : ∀ i ∈ xs, h (W i)) (lose : ∀ f, ¬h (N f))
    (fixed : ∀ i ∈ xs, ∀ f, g (W i) = g (N f))
    (hole : ∀ i ∈ xs, ∀ f, keeps (N f) (W i) (pt i (f i)))
    (back : ∀ f, covers (N f) R)
    (ok : ∀ i ∈ xs, ∀ j z, good (H j z) (b j z) (W i) R (pt i j)) :
    ∃ p n, h p ∧ ¬h n ∧ g p = g n ∧
      ∀ j, answers H b read p j = true → answers H b read n j = true := by
  apply WitnessColor.simultaneous first js allJ cs xs distinct many h g (answers H b read)
    W N cover win lose fixed
  intro i hi f
  apply mono
  intro z
  simp only [decide_eq_true_eq]
  exact keep (hole i hi f) (back f) (ok i hi (f i) z)

#print axioms compare
end CoreCounts
