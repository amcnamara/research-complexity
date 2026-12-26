import Std

namespace Programmable

/- p roles, p² buckets of p positions. -/
theorem body (p : Nat) (hp : 2 ≤ p) :
    2*(p*p*p) + p*p*(p+1) + p*(p*p+2) ≤ 6*(p*p*p) := by
  have a := Nat.mul_le_mul_right p hp
  have b := Nat.mul_le_mul_right (p*p) hp
  have c : p*(p*p) = p*p*p := by ac_rfl
  simp only [Nat.mul_add, Nat.mul_one,c]
  omega

theorem fit (rows cols slots m t v : Nat)
    (a : 32*rows ≤ v) (b : 32*(cols*slots) ≤ v)
    (c : cols ≤ cols*slots) (s : 4*(2*m+4*t+2) ≤ v) :
    rows + cols + 2*m + 4*t + 2 + cols*(6*slots) ≤ v/2 := by
  rw [show cols*(6*slots)=6*(cols*slots) by ac_rfl]
  omega

/- Two distinct uniformly sampled slots have probability (p-1)/(p³-1)
   of matching buckets. Bound the union over unordered pairs. -/
theorem collisions (p : Nat) (hp : 2 ≤ p) :
    p*(p-1)*(p-1) ≤ p*p*p-1 := by
  have u := Nat.mul_le_mul_left (p-1) (Nat.sub_le p 1)
  have t := Nat.mul_lt_mul_of_pos_left (show (p-1)*p < p*p from
    Nat.mul_lt_mul_of_pos_right (by omega) (by omega)) (show 0 < p by omega)
  rw [Nat.mul_assoc, Nat.mul_assoc p p p]
  exact Nat.le_trans (Nat.mul_le_mul_left _ u) (by omega)

/- The selected role of value one forces the demanded edge. -/
theorem demand {B A : Type} (which : B) (slot : B → A)
    (use : B → Prop) (hit available : A → Prop)
    (chosen : use which)
    (needed : ∀ i, use i → hit (slot i))
    (legal : ∀ x, hit x → available x) :
    available (slot which) := legal _ (needed _ chosen)

theorem extend {P B A : Type} (bucket : P → B) (slot : B → A)
    (on : P → Prop) (available : A → Prop)
    (ok : ∀ i, on i → available (slot (bucket i))) :
    ∃ (use : B → Prop) (hit : A → Prop),
    (∀ i, on i → use (bucket i)) ∧ (∀ j, use j → hit (slot j)) ∧
    (∀ x, hit x → available x) := by
  refine ⟨fun j => ∃ i, on i ∧ bucket i = j, available, ?_, ?_, fun _ h => h⟩
  · exact fun i h => ⟨i, h, rfl⟩
  · rintro _ ⟨i, hi, rfl⟩
    exact ok i hi

#print axioms body
#print axioms fit
#print axioms collisions
#print axioms demand
#print axioms extend

end Programmable
