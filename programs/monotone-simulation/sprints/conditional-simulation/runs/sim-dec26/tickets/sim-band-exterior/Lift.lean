import Std

/- The data block is replaced by a graph of weight C+k.
   The weight of every other input is t. -/
namespace ExteriorLift

theorem shift (D Q P U C k t a : Nat)
    (lo : Q ≤ P) (hi : U ≤ D) (place : C+k ≤ Q)
    (l : a ≤ k+t) (r : k+t ≤ a+(U-P)) (ordered : P ≤ U) :
    let h := t+P-(a+C)
    h ≤ D ∧ P ≤ (C+k)+h ∧ (C+k)+h ≤ U ∧
      ∀ i, 1 ≤ i → (i ≤ h ↔ a+C+i ≤ t+P) := by
  dsimp
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  intro i ip
  omega

theorem index (P Q d k t : Nat) (cap : Q ≤ P) (valid : k ≤ Q)
    (l : P ≤ k+t) (u : k+t ≤ P+d)
    (ans : Nat → Prop) (f : Prop)
    (ok : ∀ i, i ≤ k → k ≤ i+d → (ans i ↔ f)) :
    (∃ i, i ≤ Q ∧ i ≤ k ∧ P-i ≤ t ∧ ans i) ↔ f := by
  constructor
  · rintro ⟨i,_,le,li,val⟩
    exact (ok i le (by omega)).mp val
  · intro h
    exact ⟨k,valid,Nat.le_refl k,by omega,(ok k (Nat.le_refl k) (by omega)).mpr h⟩

theorem witness {X Y : Type} (R : X → X → Prop) (self : ∀ x, R x x)
    (f : X → Prop) (inc : ∀ x y, R x y → f x → f y)
    (V : X → Y → Prop) (exactV : ∀ x, f x ↔ ∃ w, V x w) (x : X) :
    (∃ y w, R y x ∧ V y w) ↔ f x := by
  constructor
  · rintro ⟨y,w,sub,acc⟩
    exact inc y x sub ((exactV y).mpr ⟨w,acc⟩)
  · intro h
    obtain ⟨w,acc⟩ := (exactV x).mp h
    exact ⟨x,w,self x,acc⟩

#print axioms shift
#print axioms index
#print axioms witness

end ExteriorLift
