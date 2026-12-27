import Std

/-!
Each entry is the size of a component immediately after a charge.
The size before the next charge can only increase.
-/
namespace GreedyCharge

def grows : Nat → List Nat → Prop
  | _, [] => True
  | s, v :: vs => 2 * s ≤ v ∧ grows v vs

theorem chain {s n : Nat} {vs : List Nat} (h : grows s vs)
    (h₀ : s ≤ n) (hs : ∀ v ∈ vs, v ≤ n) :
    2 ^ vs.length * s ≤ n := by
  induction vs generalizing s with
  | nil => simpa using h₀
  | cons v vs ih =>
    obtain ⟨hd, hg⟩ := h
    have step := ih hg (hs v (by simp)) (fun x hx => hs x (by simp [hx]))
    rw [List.length_cons, Nat.pow_succ, Nat.mul_assoc]
    exact Nat.le_trans (Nat.mul_le_mul_left _ hd) step

theorem per_endpoint {n L : Nat} (hL : n < 2 ^ (L + 1)) (vs : List Nat)
    (h : grows 1 vs) (hn : 1 ≤ n) (hs : ∀ v ∈ vs, v ≤ n) :
    vs.length ≤ L := by
  have upper := chain h hn hs
  rw [Nat.mul_one] at upper
  by_cases hbad : vs.length ≤ L
  · exact hbad
  have hl : L + 1 ≤ vs.length := by omega
  have hm := Nat.pow_le_pow_right (show 0 < 2 by omega) hl
  omega

#print axioms chain
#print axioms per_endpoint
end GreedyCharge
