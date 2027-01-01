import Mathlib.Algebra.Group.Defs
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureColors

section
variable {G : Type*} [AddCommGroup G] (h : ∀ x : G, x + x = 0)
include h

theorem pair (x y z : G) : x + y + z = 0 ↔ z = x + y := by
  constructor
  · intro ha
    exact add_left_cancel (ha.trans (h (x+y)).symm)
  · rintro rfl
    exact h _

theorem two (x y z u v : G) (h0 : x + y + z = 0) :
    u + v + z = 0 ↔ x + u = y + v := by
  have hz := (pair h _ _ _).mp h0
  rw [pair h, hz]
  constructor
  · intro h1
    calc
      _ = (x + y) + (y + u) := by
        rw [add_assoc, ← add_assoc y y, h, zero_add]
      _ = u + u + (y + v) := by rw [h1]; abel
      _ = _ := by rw [h, zero_add]
  · intro h1
    calc
      _ = (x + u) + (u + y) := by
        rw [add_assoc, ← add_assoc u u, h, zero_add]
      _ = y + y + (u + v) := by rw [h1]; abel
      _ = _ := by rw [h, zero_add]

abbrev Six (G : Type*) := (G × G × G) × (G × G × G)

def retained (z : Six G) : Prop :=
  let (x, y, t) := z.1
  let (u, v, w) := z.2
  (x + y + t = 0) ∧ (u + v + t = 0) ∧ (u + y + w = 0) ∧ (x + v + w = 0)

theorem common (x y t u v w : G) :
    retained ((x,y,t),(u,v,w)) ↔
      t = x + y ∧ x + u = y + v ∧ x + u = t + w := by
  change (x + y + t = 0 ∧ u + v + t = 0 ∧ u + y + w = 0 ∧ x + v + w = 0) ↔ _
  constructor
  · rintro ⟨h0,h1,h2,_⟩
    have hx : x+t+y=0 := by rw [← h0]; abel
    have hu : u+w+y=0 := by rw [← h2]; abel
    exact ⟨(pair h _ _ _).mp h0, (two h _ _ _ _ _ h0).mp h1,
      (two h _ _ _ _ _ hx).mp hu⟩
  · rintro ⟨ht,hv,hw⟩
    have h0 := (pair h _ _ _).mpr ht
    have hx : x+t+y=0 := by rw [← h0]; abel
    have hy : y+t+x=0 := by rw [← h0]; abel
    have hu := (two h _ _ _ _ _ hx).mpr hw
    have hz := (two h _ _ _ _ _ hy).mpr (hv.symm.trans hw)
    refine ⟨h0, (two h _ _ _ _ _ h0).mpr hv, ?_, ?_⟩
    · rw [← hu]; abel
    · rw [← hz]; abel

theorem invol (x y : G) : x + (x + y) = y := by rw [← add_assoc, h, zero_add]

/-- Exactly three free colors remain on retaining these four triples. -/
def parametrization : (G × G × G) ≃ {z : Six G // retained z} where
  toFun := fun ⟨x,y,d⟩ =>
    ⟨((x,y,x+y),(x+d,y+d,(x+y)+d)),
      (common h _ _ _ _ _ _).mpr (by simp only [invol h, and_self])⟩
  invFun := fun z => (z.val.1.1, z.val.1.2.1, z.val.1.1 + z.val.2.1)
  left_inv := by
    rintro ⟨x,y,d⟩
    exact congrArg (fun i => (x,y,i)) (invol h x d)
  right_inv := by
    rintro ⟨⟨⟨x,y,t⟩,⟨u,v,w⟩⟩,hz⟩
    obtain ⟨rfl,hv,hw⟩ := (common h _ _ _ _ _ _).mp hz
    apply Subtype.ext
    change ((x,y,x+y),(x+(x+u),y+(x+u),(x+y)+(x+u))) = _
    rw [invol h, hv, invol h, ← hv, hw, invol h]

end

theorem count {G : Type*} [AddCommGroup G] [Fintype G] (h : ∀ x : G, x+x = 0)
    [DecidablePred (@retained G _)] :
    Fintype.card {z : Six G // retained z} = (Fintype.card G)^3 := by
  rw [← Fintype.card_congr (parametrization h)]
  simp only [Fintype.card_prod]
  ring

/-- One candidate uses only old edges in its own displacement blocks. -/
theorem risk (d p : ℝ) (single : p ≤ 1/1000)
    (cubic : d^2*p^3 ≤ 1/1000000) (quad : d*p^2 ≤ 1/10000) :
    3*p + (24*p*d^2 + 6*d)*p^2 ≤ 1/64 := by linarith

/-- After dividing by the expected number of ordered retained comparisons,
    charge contacts, exceptional centers, and distinct vertex supports. -/
theorem charge (contacts exceptions weight : ℝ)
    (total : 1/4 ≤ 2*contacts + 64*exceptions + 32*weight)
    (small : contacts ≤ 1/16) (sparse : exceptions ≤ 1/1024) :
    1/512 ≤ weight := by linarith

#print axioms two
#print axioms common
#print axioms count
#print axioms risk
#print axioms charge
end MixtureColors
