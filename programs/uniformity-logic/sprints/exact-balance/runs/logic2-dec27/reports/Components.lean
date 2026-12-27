import Std

/- Arithmetic for the component argument. Graph semantics are premises. -/
namespace ExactBalance

def Spaced (S : Nat → Prop) : Prop :=
  ∀ d : Nat, 0 < d → ∃ N : Nat, ∀ n ≥ N, S n → ¬ S (n + d)

theorem noTailPeriod {S : Nat → Prop} (h : Spaced S) (d : Nat) (hd : 0 < d)
    (closed : ∀ n, S n → S (n + d)) : ∀ n, ¬ S n := by
  obtain ⟨N, sep⟩ := h d hd
  intro n hn
  have rise : ∀ k : Nat, ∃ m ≥ k, S m := by
    intro k
    induction k with
    | zero => exact ⟨n, Nat.zero_le _, hn⟩
    | succ k ih =>
      obtain ⟨m, hm, hs⟩ := ih
      exact ⟨m + d, by omega, closed _ hs⟩
  obtain ⟨m, hm, hs⟩ := rise N
  exact sep m hm hs (closed _ hs)

/-- Repeated summands are allowed. The inclusion need only hold on a tail. -/
theorem boundedSummands {S A : Nat → Prop} (h : Spaced S) (L : Nat)
    (mix : ∀ x y, A x → A y → L ≤ x + y + 2 → S (x + y + 2)) :
    ∃ B : Nat, ∀ x, A x → x ≤ B := by
  by_cases pair : ∃ a b, A a ∧ A b ∧ a < b
  · obtain ⟨a, b, ha, hb, ab⟩ := pair
    obtain ⟨N, sep⟩ := h (b - a) (by omega)
    refine ⟨N + L, ?_⟩
    intro x hx
    apply Nat.le_of_not_gt
    intro big
    apply sep (x + a + 2) (by omega) (mix x a hx ha (by omega))
    rw [show x + a + 2 + (b - a) = x + b + 2 by omega]
    exact mix x b hx hb (by omega)
  · by_cases ex : ∃ x, A x
    · obtain ⟨x, hx⟩ := ex
      exact ⟨x, fun y hy => Nat.le_of_not_gt (fun lt => pair ⟨x,y,hx,hy,lt⟩)⟩
    · exact ⟨0, fun y hy => False.elim (ex ⟨y,hy⟩)⟩

/-- Each entry is an oriented component score. -/
theorem smallTotal (xs : List Nat) (positive : ∀ a ∈ xs, 0 < a) (limit : xs.sum ≤ 2) :
    xs = [] ∨ xs = [1] ∨ xs = [2] ∨ xs = [1,1] := by
  match xs with
  | [] => simp
  | [a] =>
    have ha := positive a (by simp)
    simp at limit ⊢
    omega
  | [a,b] =>
    have ha := positive a (by simp)
    have hb := positive b (by simp)
    simp at limit ⊢
    omega
  | a :: b :: c :: rest =>
    have ha := positive a (by simp)
    have hb := positive b (by simp)
    have hc := positive c (by simp)
    simp at limit
    omega

#print axioms noTailPeriod
#print axioms boundedSummands
#print axioms smallTotal
end ExactBalance
