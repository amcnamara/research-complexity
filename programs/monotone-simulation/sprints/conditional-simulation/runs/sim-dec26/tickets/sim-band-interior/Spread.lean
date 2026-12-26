import Std

namespace Spread

/- Label lists for a pair of exterior keys or a shared interior address. -/
def pairs : Nat → List Bool
  | 0 => []
  | n+1 => false :: true :: pairs n

def drops : Bool → List Bool → Nat
  | _, [] => 0
  | y, z::zs => (if y && !z then 1 else 0) + drops z zs

theorem pairCost (n : Nat) (xs : List Bool) :
    drops true (pairs n ++ xs) = n + drops true xs := by
  induction n with
  | zero => simp [pairs]
  | succ n ih =>
    simp only [pairs, List.cons_append, drops, Bool.not_false, Bool.and_self,
      Bool.false_and, Bool.not_true, ite_true, Bool.false_eq_true, ite_false]
    omega

theorem constantRun (x : Bool) (n : Nat) (xs : List Bool) :
    drops x (List.replicate n x ++ xs) = drops x xs := by
  induction n with
  | zero => simp
  | succ n ih => cases x <;> simp [List.replicate_succ, drops, ih]

/- There are a+1 distinct blocks, b shared middle addresses,
   p leading yes keys and q+1 trailing no keys there. -/
theorem recount (a b p q : Nat) :
    1 + drops false (pairs (a+1) ++ (List.replicate p true ++
      (pairs b ++ (List.replicate (q+1) false ++ pairs (a+1))))) =
    2*(a+1)+b := by
  have tail : drops false (pairs (a+1)) = a := by
    have r := pairCost a []
    simp [drops] at r
    simp [pairs, drops, r]
  rw [show pairs (a+1) = false :: true :: pairs a by rfl,
      List.cons_append, List.cons_append]
  simp only [drops, Bool.not_false, Bool.not_true, Bool.false_and, Bool.false_eq_true,
    ite_false, Nat.zero_add]
  rw [pairCost, constantRun, pairCost, List.replicate_succ, List.cons_append]
  simp only [drops, Bool.not_false, Bool.and_self, ite_true]
  rw [constantRun]
  change 1+(a+(b+(1+drops false (pairs (a+1))))) = _
  rw [tail]
  omega

theorem realize (H z W cut a : Nat) (zlo : H ≤ z) (zhi : z ≤ 3*H)
    (avail : W ≤ H) (cutpos : 0 < cut) (cutok : cut < W) (valid : a < W) :
    ∃ b, b ≤ W ∧ b ≤ z ∧ z-b ≤ 4*H-W ∧
      ((a < cut ∧ min b (cut-1) = a) ∨
       (cut ≤ a ∧ cut + min b (W-1-cut) = a)) := by
  by_cases h : a < cut
  · exact ⟨a, by omega⟩
  · exact ⟨a-cut, by omega⟩

theorem padGraph (H z y : Nat) (large : H ≥ 2) (zlo : H ≤ z+1)
    (zhi : z ≤ 3*H+1) (bit : y ≤ 1) :
    ∃ e, e ≤ 4*H ∧ z ≤ 4*H ∧ z+e+y = 4*H+1 := by
  exact ⟨4*H+1-(z+y), by omega⟩

theorem gates (F T : Nat) (L C H : Prop)
    (ordered : L → H) (low : F = T → L → C) (high : F = T → C → H) :
    (L ∨ (F ≥ T ∧ H ∧ (C ∨ F > T))) ↔
      (if F < T then L else if F = T then C else H) := by
  split
  · simp [show ¬F ≥ T by omega, show ¬F > T by omega]
  split
  · subst F
    simp
    exact ⟨fun h => h.elim (low rfl) And.right, fun h => Or.inr ⟨high rfl h,h⟩⟩
  · simp [show F ≥ T by omega, show F > T by omega]
    exact ordered

theorem cost (blocks spread L : Nat) :
    2 * blocks + spread * L < L → spread = 0 := by
  intro h
  by_cases hp : 1 ≤ spread
  · have m := Nat.mul_le_mul_right L hp
    simp at m
    omega
  omega

#print axioms recount
#print axioms realize
#print axioms padGraph
#print axioms gates
#print axioms cost

end Spread
