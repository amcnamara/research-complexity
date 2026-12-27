import Std

/- A tape cell records a subset of {false,true}. The map may identify
   coordinates or omit them entirely. -/
namespace TapeFold

variable {ι : Type}

def push (f : ι → ι) (v : ι → Bool → Prop) (y : ι) (b : Bool) : Prop :=
  ∃ x, f x = y ∧ v x b

theorem compose (g f : ι → ι) (v : ι → Bool → Prop) (y : ι) (b : Bool) :
    push g (push f v) y b ↔ push (g ∘ f) v y b := by
  constructor
  · rintro ⟨x, hx, z, hz, hb⟩
    exact ⟨z, by simpa [Function.comp, hz] using hx, hb⟩
  · rintro ⟨x, hx, hb⟩
    exact ⟨f x, hx, x, rfl, hb⟩

def clean (v : ι → Bool → Prop) : Prop :=
  ∀ y, ¬ (v y true ∧ v y false)

theorem consistency (v : ι → Bool → Prop) :
    clean v ↔ ∃ seed : ι → Bool, ∀ y b, v y b → seed y = b := by
  classical
  constructor
  · intro h
    refine ⟨fun y => decide (v y true), ?_⟩
    intro y b hb
    cases b with
    | false =>
      have hn : ¬ v y true := fun ht => h y ⟨ht, hb⟩
      simp [hn]
    | true => simp [hb]
  · rintro ⟨s, hs⟩ y ⟨ht, hf⟩
    have both := (hs y true ht).symm.trans (hs y false hf)
    contradiction

theorem recover (f : ι → ι) (obs : ι → Bool) :
    clean (push f (fun x b => obs x = b)) ↔ ∃ s : ι → Bool, ∀ x, s (f x) = obs x := by
  rw [consistency]
  constructor
  · rintro ⟨s, hs⟩
    exact ⟨s, fun x => hs (f x) (obs x) ⟨x, rfl, rfl⟩⟩
  · rintro ⟨s, hs⟩
    refine ⟨s, ?_⟩
    rintro _ b ⟨x, rfl, h⟩
    exact (hs x).trans h

#print axioms compose
#print axioms consistency
#print axioms recover
end TapeFold
