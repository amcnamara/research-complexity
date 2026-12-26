import Colors
import Peel

namespace Induced
variable {X J I K B : Type}

def answers (G : J → K → Graph X) (b : J → K → Nat)
    (read : J → Word K → Bool) (w : Word X) (j : J) :=
  read j (fun z => decide (b j z ≤ edges w (G j z)))

/-- Conditional on the common sample. The deletion for one row
    may depend on the observer. It is shared by all its slots. -/
theorem compare [DecidableEq X] (first : J) (js : List J) (allJ : ∀ j, j ∈ js)
    (cs : List (Word J)) (xs : List I) (distinct : xs.Nodup)
    (many : cs.length * (js.length - 1) < xs.length)
    (h : Word X → Prop) (g : Word X → B)
    (G : J → K → Graph X) (b : J → K → Nat) (read : J → Word K → Bool)
    (mono : ∀ j v w, (∀ z, v z = true → w z = true) → read j v = true → read j w = true)
    (W : I → Word X) (N : (I → J) → Word X) (R : Word X) (pt : I → J → X)
    (cover : ∀ i ∈ xs, answers G b read (W i) ∈ cs)
    (win : ∀ i ∈ xs, h (W i)) (lose : ∀ f, ¬h (N f))
    (fixed : ∀ i ∈ xs, ∀ f, g (W i) = g (N f))
    (hole : ∀ i ∈ xs, ∀ f, Keeps (N f) (W i) (pt i (f i)))
    (back : ∀ f, Covers (N f) R)
    (ok : ∀ i ∈ xs, ∀ j z,
        localOK (G j z) (b j z) (W i) R (pt i j) ∨
        reservedOK (G j z) (b j z) (W i) R (pt i j)) :
    ∃ p n, h p ∧ ¬h n ∧ g p = g n ∧
      ∀ j, answers G b read p j = true → answers G b read n j = true := by
  apply WitnessColor.simultaneous first js allJ cs xs distinct many h g (answers G b read)
    W N cover win lose fixed
  intro i hi f
  apply mono
  intro z
  simp only [decide_eq_true_eq]
  exact keep _ (hole i hi f) (back f) (ok i hi (f i) z)

#print axioms compare
end Induced
