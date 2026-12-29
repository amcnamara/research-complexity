import Std

/-! Reordering changes on a finite time interval for positive.md. -/
namespace FourDiamonds

variable {E : Nat → Prop} {u v L K x : Nat}

def Rect (E : Nat → Prop) (u v x a b : Nat) :=
  ∀ c d, c ≤ a → d ≤ b → E (x + c*u + d*v)

def Square (E : Nat → Prop) (u v L : Nat) :=
  ∀ t, t+u+v ≤ L → E t → E (t+u+v) → E (t+u) ∧ E (t+v)

theorem swap {a b : Nat} (r : Rect E u v x a b) : Rect E v u x b a := by
  intro c d hc hd
  rw [show x + c*v + d*u = x + d*u + c*v by omega]
  exact r _ _ hd hc

theorem push {a b : Nat} (sq : Square E u v L) (h : E x)
    (r : Rect E u v (x+u) a b) (room : x+u+b*v ≤ L) : Rect E u v x (a+1) b := by
  intro c d hc hd
  cases c with
  | succ k =>
    rw [Nat.succ_mul, show x+(k*u+u) = x+u+k*u by omega]
    exact r _ _ (by omega) hd
  | zero =>
    simp only [Nat.zero_mul, Nat.add_zero]
    induction d with
    | zero => simpa
    | succ k ih =>
      have next := r 0 (k+1) (by omega) hd
      simp only [Nat.zero_mul, Nat.add_zero, Nat.succ_mul] at next
      have bound := Nat.mul_le_mul_right v hd
      rw [Nat.succ_mul] at bound ⊢
      rw [← Nat.add_assoc]
      apply (sq (x+k*v) (by omega) (ih (by omega)) _).2
      rwa [show x+k*v+u+v = x+u+(k*v+v) by omega]

theorem build (sq : Square E u v L)
    (step : ∀ t, t+K ≤ L → E t → E (t+u) ∨ E (t+v))
    (hu : u ≤ K) (hv : v ≤ K) (n : Nat) (room : x+n*K ≤ L) (h : E x) :
    ∃ a b, a+b = n ∧ Rect E u v x a b := by
  induction n generalizing x with
  | zero =>
    refine ⟨0,0,rfl,?_⟩
    intro c d hc hd
    simp [show c=0 by omega, show d=0 by omega, h]
  | succ n ih =>
    rw [Nat.succ_mul] at room
    rcases step x (by omega) h with a1 | b1
    · obtain ⟨a,b,eq,r⟩ := ih (x := x+u) (by omega) a1
      have bound := Nat.mul_le_mul (show b ≤ n by omega) hv
      exact ⟨a+1,b,by omega,push sq h r (by omega)⟩
    · obtain ⟨a,b,eq,r⟩ := ih (x := x+v) (by omega) b1
      have bound := Nat.mul_le_mul (show a ≤ n by omega) hu
      have rev : Square E v u L := by
        intro t fit existsHere far
        rw [show t+v+u=t+u+v by omega] at far
        exact (sq t (by omega) existsHere far).symm
      exact ⟨a,b+1,by omega,swap (push rev h (swap r) (by omega))⟩

theorem product (sq : Square E u v L)
    (step : ∀ t, t+K ≤ L → E t → E (t+u) ∨ E (t+v))
    (hu : u ≤ K) (hv : v ≤ K) (room : x+(u+v)*K ≤ L) (h : E x) : E (x+u*v) := by
  obtain ⟨a,b,eq,r⟩ := build sq step hu hv (u+v) room h
  by_cases ha : v ≤ a
  · simpa [Nat.mul_comm v u] using r v 0 ha (by omega)
  · simpa using r 0 u (by omega) (by omega)

#print axioms product
end FourDiamonds
