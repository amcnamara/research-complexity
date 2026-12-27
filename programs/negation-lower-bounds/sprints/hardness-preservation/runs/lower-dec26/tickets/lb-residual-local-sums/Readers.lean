import Envelope
import Colors

namespace LocalSum
open Finset
variable {X I J K : Type} [DecidableEq X]

/-- A reader may combine its slots by any increasing Boolean function.
    The statement allows a different assignment of private holes for each
    losing word. Only reader f i needs comparison at the i-th witness. -/
theorem common (first : J) (readers : List J) (allJ : ∀ j, j ∈ readers)
    (colors : List (J → Bool)) (rows : List I) (distinct : rows.Nodup)
    (many : colors.length * (readers.length - 1) < rows.length)
    (h g : Finset X → Prop) (safe : ∀ v, g v → h v)
    (P : J → K → Score X) (b : J → K → ℝ) (mono : ∀ j k, Monotone (P j k))
    (F : Finset X → J → Bool)
    (read : ∀ j W N, (∀ k, b j k ≤ P j k W → b j k ≤ P j k N) →
      F W j = true → F N j = true)
    (W : I → Finset X) (N : (I → J) → Finset X) (R : Finset X) (pt : I → J → X)
    (cover : ∀ i ∈ rows, F (W i) ∈ colors)
    (win : ∀ i ∈ rows, h (W i)) (lose : ∀ f, ¬ h (N f))
    (silent : ∀ i ∈ rows, ¬ g (W i))
    (back : ∀ f, R ⊆ N f)
    (hole : ∀ i ∈ rows, ∀ f, ∀ v ∈ W i, v ≠ pt i (f i) → v ∈ N f)
    (good : ∀ i ∈ rows, ∀ j k, Good (W i) R (pt i j) (P j k) (b j k)) :
    ∃ p n, h p ∧ ¬ h n ∧ ¬ g p ∧ ¬ g n ∧ ∀ j, F p j = true → F n j = true := by
  have step : ∀ i ∈ rows, ∀ f, F (W i) (f i) = true → F (N f) (f i) = true := by
    intro i hi f
    apply read
    intro k
    exact keep (mono (f i) k) (back f) (hole i hi f) (good i hi (f i) k)
  have neg : ∀ f, ¬ g (N f) := fun f hit => lose f (safe _ hit)
  obtain ⟨p,n,hp,hn,eq,ord⟩ :=
    WitnessColor.simultaneous first readers allJ colors rows distinct many
      (fun v => h v ∧ ¬ g v) g F W N cover
      (fun i hi => ⟨win i hi,silent i hi⟩) (fun f yes => lose f yes.1)
      (fun i hi f => propext ⟨fun hit => False.elim (silent i hi hit),
                             fun hit => False.elim (neg f hit)⟩) step
  have gn : ¬ g n := fun hit => hp.2 (eq.mpr hit)
  exact ⟨p,n,hp.1,fun hit => hn ⟨hit,gn⟩,hp.2,gn,ord⟩

#print axioms common
end LocalSum
