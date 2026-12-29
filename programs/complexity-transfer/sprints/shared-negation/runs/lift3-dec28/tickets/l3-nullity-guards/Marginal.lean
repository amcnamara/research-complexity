import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Abel

namespace NullityMarginal

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Witnesses on distinct linear forms need not be the same. -/
def probe (K : Type*) [Field K] [Module K V] (A B : Set V) (z : V) : Prop :=
  ∀ f : Module.Dual K V, ∃ x ∈ A, ∃ y ∈ B, f z = f x + f y

theorem upper (P : Submodule K V) (a b z : V) (A B : Set V)
    (ha : ∀ x ∈ A, x-a ∈ P) (hb : ∀ y ∈ B, y-b ∈ P)
    (h : probe K A B z) : z - (a+b) ∈ P := by
  by_contra hn
  obtain ⟨f, hne, hmap⟩ := Submodule.exists_dual_map_eq_bot_of_nmem hn inferInstance
  obtain ⟨x, hx, y, hy, hz⟩ := h f
  have hp : (x+y)-(a+b) ∈ P := by
    rw [show (x+y)-(a+b) = x-a+(y-b) by abel]
    exact P.add_mem (ha x hx) (hb y hy)
  apply hne
  rw [map_sub, hz, ← map_add, ← map_sub]
  have hm : f ((x+y)-(a+b)) ∈ P.map f := Submodule.mem_map.mpr ⟨_, hp, rfl⟩
  rw [hmap, Submodule.mem_bot] at hm
  exact hm

theorem exactPair (P : Submodule K V) (a b z : V) :
    probe K {x | x-a ∈ P} {y | y-b ∈ P} z ↔ z-(a+b) ∈ P := by
  constructor
  · exact upper P a b z _ _ (fun _ h => h) (fun _ h => h)
  · intro h f
    refine ⟨z-b, ?_, b, ?_, ?_⟩
    · change z-b-a ∈ P
      rw [show z-b-a = z-(a+b) by abel]
      exact h
    · change b-b ∈ P
      simp
    · rw [← map_add, sub_add_cancel]

/-- A collision can be merged coordinate by coordinate at an internal stage
    if the intermediate key is injective on the destination fiber. -/
theorem merge {X Y I Z : Type} (D : Set X) (key : X → Y) (cell : Y)
    (inj : Set.InjOn key D) (values : X → I → Z) (flags : I → Z → Prop)
    (w : X) (hw : w ∈ D) (kw : key w = cell)
    (sound : ∀ i z, flags i z → ∃ x ∈ D, key x = cell ∧ values x i = z) :
    ∀ i z, flags i z → values w i = z := by
  intro i z hz
  obtain ⟨x, hx, kx, vx⟩ := sound i z hz
  rw [inj hw hx (kw.trans kx.symm), vx]

#print axioms upper
#print axioms exactPair
#print axioms merge
end NullityMarginal
