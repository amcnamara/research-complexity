import Budget

/-!
A continuation map for a fixed table. Start at a given layer and
label and follow only table gates. The report contains the state
and layer of the first address gate, or the terminal pair.
-/

namespace FullRead
abbrev Destination (n : ℕ) (S : Type) := Fin (len n+1) × S
abbrev Jump (n : ℕ) (S : Type) := S → Destination n S

namespace Machine
variable {n : ℕ} {S : Type} (M : Machine n S)

def walk (V : Table n) : ℕ → S → Destination n S
  | 0, s => (⟨len n, Nat.lt_succ_self _⟩,s)
  | u+1, s =>
    let t := len n - (u+1)
    match M.wire t s with
    | .inl _ => (⟨t,Nat.lt_succ_of_le (Nat.sub_le _ _)⟩,s)
    | .inr j => walk V u (M.move t s (V j))

def jump (V : Table n) (t : ℕ) : Jump n S := M.walk V (len n - t)

theorem walk_ok (V : Table n) (a : Addr n) (t u : ℕ) (clock : t+u = len n) :
    let z := diag a V
    let p := M.walk V u (M.run z t)
    t ≤ p.1.val ∧
    (p.1.val = len n ∨ M.address z p.1.val) ∧ M.run z p.1.val = p.2 := by
  induction u generalizing t with
  | zero =>
    have e : t = len n := by omega
    simp [walk,e]
  | succ u ih =>
    have next := ih (t+1) (by omega)
    have tm : len n - (u+1) = t := by omega
    dsimp only
    rw [walk]
    cases gate : M.wire t (M.run (diag a V) t) with
    | inl j =>
      have here : M.address (diag a V) t := by
        simp [address,gate,show t < len n by omega]
      simp [tm,gate,here]
    | inr j =>
      dsimp only at next
      have nextstep : M.run (diag a V) (t+1) = M.move t (M.run (diag a V) t) (V j) := by
        rw [run,gate]; rfl
      rw [nextstep] at next
      simp only [tm,gate]
      exact ⟨(Nat.le_succ _).trans next.1,next.2⟩

theorem jump_ok (V : Table n) (a : Addr n) (t : ℕ) (le : t ≤ len n) :
    let z := diag a V
    let p := M.jump V t (M.run z t)
    t ≤ p.1.val ∧
    (p.1.val = len n ∨ M.address z p.1.val) ∧ M.run z p.1.val = p.2 :=
  M.walk_ok V a t (len n-t) (by omega)

theorem address_step (V Y : Table n) (a : Addr n) (t : ℕ)
    (same : M.run (diag a V) t = M.run (diag a Y) t)
    (test : M.address (diag a V) t) :
    M.run (diag a V) (t+1) = M.run (diag a Y) (t+1) := by
  rw [run,run,← same]
  cases e : M.wire t (M.run (diag a V) t)
  · rfl
  · simp [address,e] at test

theorem address_tail (V Y : Table n) (a : Addr n) {t u : ℕ} (le : t ≤ u)
    (same : M.run (diag a V) t = M.run (diag a Y) t)
    (tests : ∀ v, t ≤ v → v < u → M.address (diag a V) v) :
    M.run (diag a V) u = M.run (diag a Y) u := by
  induction u, le using Nat.le_induction with
  | base => exact same
  | succ u lo ih =>
    apply M.address_step V Y a u (ih (fun v hv h => tests v hv (by omega)))
    exact tests u lo (Nat.lt_succ_self _)

#print axioms jump_ok
end Machine
end FullRead
