import Mathlib.Data.Set.Basic

namespace SlopeCover

variable {I : Type} [DecidableEq I]

def toggle (i : I) (x : I → Bool) : I → Bool :=
  fun j => if j = i then !(x j) else x j

def freeAt (S : Set (I → Bool)) (i : I) : Prop :=
  ∃ x ∈ S, toggle i x ∈ S

/-- All axis-aligned Boolean subcubes have this closure property. -/
def cube (S : Set (I → Bool)) : Prop :=
  ∀ i, freeAt S i → ∀ x ∈ S, toggle i x ∈ S

theorem involution (i : I) (x : I → Bool) : toggle i (toggle i x) = x := by
  funext j
  by_cases h : j = i <;> simp [toggle, h]

/-- Fix the coordinates in J and leave the other choices independent. -/
theorem masks (J : Set I) (v : I → Bool) :
    cube {x : I → Bool | ∀ j ∈ J, x j = v j} := by
  rintro i ⟨a, ha, hf⟩ x hx j hj
  have h : j ≠ i := by
    rintro rfl
    have e : toggle j a j = a j := (hf j hj).trans (ha j hj).symm
    simp [toggle] at e
  simpa [toggle, h] using (show x j = v j from hx j hj)

theorem propagate {S T : Set (I → Bool)} (hs : cube S)
    (hu : cube (S ∪ T)) (ht : T.Nonempty) (hd : ∀ x ∈ S, x ∉ T)
    (i : I) (hi : freeAt S i) : freeAt T i := by
  obtain ⟨x, hx⟩ := ht
  obtain ⟨y, hy, hf⟩ := hi
  have hm : freeAt (S ∪ T) i := ⟨y, Or.inl hy, Or.inl hf⟩
  refine ⟨x, hx, ?_⟩
  rcases hu i hm x (Or.inr hx) with h | h
  · have hh := hs i ⟨y, hy, hf⟩ (toggle i x) h
    rw [involution] at hh
    exact (hd x hh hx).elim
  · exact h

theorem sameLabels {S T : Set (I → Bool)} (hs : cube S) (ht : cube T)
    (hu : cube (S ∪ T)) (ns : S.Nonempty) (nt : T.Nonempty)
    (hd : ∀ x ∈ S, x ∉ T) (i : I) : freeAt S i ↔ freeAt T i := by
  exact ⟨propagate hs hu nt hd i,
    propagate ht (by rw [Set.union_comm]; exact hu) ns (fun x h k => hd x k h) i⟩

#print axioms masks
#print axioms sameLabels

end SlopeCover
