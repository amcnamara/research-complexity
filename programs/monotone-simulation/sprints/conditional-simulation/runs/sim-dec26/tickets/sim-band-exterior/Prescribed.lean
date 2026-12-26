import Std

namespace Prescribed
def cut (r t : Nat) (y : Bool) : Prop := t ≤ 2*r+y.toNat

theorem reset (d v : Prop) (m r : Nat) (bound : r ≤ m) (y : Bool) (disjoint : d → ¬v)
    (neg : v → y = false) (t : Nat) [Decidable d] [Decidable v] :
    (v ∧ t ≤ 2*m ∨ cut r t y ∧ (¬d ∨ t ≤ y.toNat)) ↔
      cut (if d then 0 else if v then m else r) t y := by
  unfold cut
  by_cases hd : d
  · simp [hd, disjoint hd]
    omega
  by_cases hv : v
  · simp [hd, hv, neg hv]
    omega
  simp [hd, hv]

theorem incompatible (m : Nat) (h : m > 0) :
    cut 0 1 true ∧ cut m 1 false ∧
    ¬cut 0 (2*m+1) true ∧ ¬cut m (2*m+1) false ∧
      (∀ t, cut 0 t true → cut m t false) := by
  simp [cut]
  exact ⟨by omega, by omega, fun _ _ => by omega⟩

theorem weights (w a b d n P : Nat)
    (hi : n ≤ P+d-1) (pos : d ≥ 1)
    (act : a ≤ n) (graph : b ≤ n)
    (low : P ≤ (n-a)+1) (wt : P ≤ n-b+w) :
    a ≤ d ∧ b ≤ w+d-1 := by omega

theorem dense (w k v B d : Nat) (hi : k ≤ w+d-1)
    (edge : v-B ≤ 2*(k-w)) (spare : 2*d < v-B) : False := by omega

theorem incident (b n k : Nat)
    (degree : b*(b-1) + k ≤ n) (edges : n ≤ b*(b-1)) :
    k = 0 := by omega

#print axioms reset
#print axioms incompatible
#print axioms weights
#print axioms dense
#print axioms incident

end Prescribed
