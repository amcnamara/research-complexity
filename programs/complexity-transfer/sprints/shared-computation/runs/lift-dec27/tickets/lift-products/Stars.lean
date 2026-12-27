import Std

/-! Two intact incidence families suffice to move between every pair of
tuple centers at a sacrificed vertex, regardless of dummy coordinates. -/
namespace LiftProducts.Stars

variable {I A : Type} (R : (I → A) → (I → A) → Prop)

/-- Freedom on two coordinate fibers gives full reachability. -/
theorem allTuples (i j : I) (distinct : i ≠ j)
    (alongI : ∀ x y, x i = y i → R x y)
    (alongJ : ∀ x y, x j = y j → R x y)
    (trans : ∀ x y z, R x y → R y z → R x z)
    (x y : I → A) : R x y := by
  classical
  let w : I → A := fun k => if k = i then x k else y k
  apply trans x w y
  · apply alongI
    simp [w]
  · apply alongJ
    simp [w,Ne.symm distinct]

/-- Propagate to all centers across any completely released incidence. -/
theorem propagate (i : I) (P Q : (I → A) → Prop)
    (start : ∀ x, P x) (link : ∀ x y, x i = y i → P x → Q y)
    (goal : I → A) : Q goal := by
  exact link goal goal rfl (start goal)

/-- Normalized arithmetic for a unit step inside a small window.
The common denominator is 1000 times the window size. -/
theorem intervals (W X Y : Int) (hw : 1000 ≤ W)
    (hx : 100*W ≤ X ∧ X ≤ 400*W)
    (hy : 100*W ≤ Y ∧ Y ≤ 400*W) :
    (X < 250*W → -700*W ≤ X-2*Y ∧ X-2*Y < 50*W) ∧
    (250*W ≤ X → 450*W ≤ X+2*Y+1000 ∧ X+2*Y+1000 ≤ 1201*W) := by
  omega

/-- Slots hit by forbidden wires and then one released star per residual. -/
theorem bill (lost externalSites residual damage : Nat)
    (count : residual ≤ externalSites+1+2*lost)
    (bound : damage ≤ lost+3*residual) :
    damage ≤ 3*externalSites+7*lost+3 := by omega

#print axioms allTuples
#print axioms propagate
#print axioms intervals
#print axioms bill
end LiftProducts.Stars
