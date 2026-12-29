import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Physical subword order. "live" is included in "valid". -/
namespace Support
variable {X : Type} [Preorder X]

def up (valid bit : X → Prop) (x : X) :=
  ∃ w, w ≤ x ∧ valid w ∧ bit w

theorem lift (valid bit : X → Prop) : Monotone (up valid bit) := by
  intro x y xy
  rintro ⟨w,hw,hv,hb⟩
  exact ⟨w,hw.trans xy,hv,hb⟩

theorem least (valid bit f : X → Prop) (inc : Monotone f)
    (forced : ∀ x, valid x → bit x → f x) :
    ∀ x, up valid bit x → f x := by
  rintro x ⟨w,hw,hv,hb⟩
  exact inc hw (forced w hv hb)

theorem exactAt (valid bit : X → Prop)
    (constant : ∀ u v, u ≤ v → valid u → valid v → bit u → bit v)
    (x : X) (hx : valid x) :
    up valid bit x ↔ bit x := by
  constructor
  · rintro ⟨w,hw,hv,hb⟩
    exact constant w x hw hv hx hb
  · exact fun h => ⟨x, le_refl _, hx, h⟩

/-- Only the matched sign of the transported witness is needed. -/
theorem transfer (valid bit : X → Prop) (x y : X) (move : X → X)
    (sub : ∀ w, w ≤ x → move w ≤ y)
    (matchAt : ∀ w, w ≤ x → valid w → valid (move w))
    (same : ∀ w, w ≤ x → valid w → bit w → bit (move w)) :
    up valid bit x → up valid bit y := by
  rintro ⟨w,hw,hv,hb⟩
  exact ⟨move w,sub w hw,matchAt w hw hv,same w hw hv hb⟩

/-- An entry drops on a deletion exactly when every supporting
    witness is lost. No interpolation of ranks enters. -/
theorem deletion (valid bit : X → Prop) (small big : X) (sub : small ≤ big) :
    ¬ up valid bit small ↔
    ∀ w, w ≤ big → valid w → bit w → ¬ w ≤ small := by
  constructor
  · exact fun h w _ hv hb hw => h ⟨w,hw,hv,hb⟩
  · rintro h ⟨w,hw,hv,hb⟩
    exact h w (hw.trans sub) hv hb hw

variable {I J : Type}
open Finset

/-- Combining rank support tables over independent groups. -/
theorem productStep {Y : Type} [Preorder Y] (a : X → Prop) (b : Y → Prop)
    (r : X → ℕ) (s : Y → ℕ) (x : X) (y : Y) (h : ℕ) :
    (∃ u v, u ≤ x ∧ v ≤ y ∧ a u ∧ b v ∧ r u + s v = h) ↔
    ∃ i j, i+j=h ∧ (∃ u, u ≤ x ∧ a u ∧ r u = i) ∧
      (∃ v, v ≤ y ∧ b v ∧ s v = j) := by
  constructor
  · rintro ⟨u,v,xu,yv,au,bv,hs⟩
    exact ⟨r u,s v,hs,⟨u,xu,au,rfl⟩,v,yv,bv,rfl⟩
  · rintro ⟨i,j,hs,⟨u,xu,au,h₁⟩,v,yv,bv,h₂⟩
    exact ⟨u,v,xu,yv,au,bv,by rw [h₁,h₂,hs]⟩

/-- Actual sign dominations force a covering mask. -/
theorem hit (request : Finset J) (mask : I → Finset J)
    (x y : I → Prop) (inc : ∀ i, ¬ request ⊆ mask i → x i → y i)
    (f : (I → Prop) → Prop) (mono : Monotone f)
    (yes : f x) (no : ¬ f y) : ∃ i, request ⊆ mask i := by
  by_contra h
  exact no (mono (show x ≤ y from fun i => inc i (fun hi => h ⟨i,hi⟩)) yes)

theorem price [DecidableEq J] (pool : Finset J) (uses : Finset I)
    (mask : I → Finset J) (g : ℕ)
    (hits : ∀ a ∈ pool.powersetCard g, ∃ i ∈ uses, a ⊆ mask i) :
    pool.card.choose g ≤ ∑ i ∈ uses, (mask i).card.choose g := by
  classical
  have sub : pool.powersetCard g ⊆ uses.biUnion (fun i => (mask i).powersetCard g) := by
    intro a ha
    obtain ⟨i,hi,hm⟩ := hits a ha
    exact mem_biUnion.mpr ⟨i,hi,mem_powersetCard.mpr ⟨hm,(mem_powersetCard.mp ha).2⟩⟩
  rw [← card_powersetCard]
  apply (card_le_card sub).trans
  apply card_biUnion_le.trans
  simp only [card_powersetCard, le_refl]

#print axioms lift
#print axioms least
#print axioms exactAt
#print axioms transfer
#print axioms deletion
#print axioms productStep
#print axioms hit
#print axioms price
end Support
