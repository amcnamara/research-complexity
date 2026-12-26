import Levels
import Colors

namespace ScoreTree
open Finset
variable {X I J K : Type} [DecidableEq X]
noncomputable section

def ans (P : J → K → Score X) (b : J → K → ℝ)
    (read : J → (K → Bool) → Bool) (E : Finset X) (j : J) : Bool :=
  read j (fun k => decide (b j k ≤ P j k E))

/-- One witness color works for all observers. Each observer only
    has a bitwise comparison on its own designated row. -/
theorem compare (first : J) (js : List J) (allJ : ∀ j, j ∈ js)
    (cs : List (J → Bool)) (xs : List I) (distinct : xs.Nodup)
    (many : cs.length * (js.length - 1) < xs.length)
    (h : Finset X → Prop) (g : Finset X → Bool)
    (P : J → K → Score X) (b : J → K → ℝ)
    (mono : ∀ j k, Monotone (P j k))
    (read : J → (K → Bool) → Bool)
    (inc : ∀ j v w, (∀ k, v k = true → w k = true) → read j v = true → read j w = true)
    (W : I → Finset X) (N : (I → J) → Finset X) (R : Finset X) (pt : I → J → X)
    (cover : ∀ i ∈ xs, ans P b read (W i) ∈ cs)
    (win : ∀ i ∈ xs, h (W i)) (lose : ∀ f, ¬h (N f))
    (zeroW : ∀ i ∈ xs, g (W i) = false) (zeroN : ∀ f, g (N f) = false)
    (inside : ∀ i ∈ xs, ∀ j, pt i j ∈ W i)
    (hole : ∀ i ∈ xs, ∀ f, ∀ v ∈ W i, v ≠ pt i (f i) → v ∈ N f)
    (back : ∀ f, R ⊆ N f)
    (ok : ∀ i ∈ xs, ∀ j k, Good (W i) R (pt i j) (P j k) (b j k)) :
    ∃ p n, h p ∧ ¬h n ∧ g p = false ∧ g n = false ∧
      ∀ j, ans P b read p j = true → ans P b read n j = true := by
  have step : ∀ i ∈ xs, ∀ f, ans P b read (W i) (f i) = true →
      ans P b read (N f) (f i) = true := by
    intro i hi f
    apply inc
    intro k
    simp only [decide_eq_true_eq]
    exact keep (mono (f i) k) (inside i hi (f i)) (back f) (hole i hi f) (ok i hi (f i) k)
  obtain ⟨p,n,hp,hn,eq,result⟩ :=
    WitnessColor.simultaneous first js allJ cs xs distinct many
      (fun v => h v ∧ g v = false) g (ans P b read) W N cover
      (fun i hi => ⟨win i hi,zeroW i hi⟩)
      (fun f hw => lose f hw.1)
      (fun i hi f => (zeroW i hi).trans (zeroN f).symm) step
  have gn := eq.symm.trans hp.2
  exact ⟨p,n,hp.1,fun hit => hn ⟨hit,gn⟩,hp.2,gn,result⟩

#print axioms compare
end
end ScoreTree
