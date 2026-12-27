import Std

namespace Degree

/-- The original graph supplies witnesses through an arbitrary unary horizon. -/
def Through (A : Nat → Nat → Prop) (f : Nat → Nat) (N : Nat) :=
  ∃ n, 0 < n ∧ n ≤ N ∧ A n (f n)

/-- Both the new count and the size cap must hold for the very same subgraph. -/
theorem cutoff (A : Nat → Nat → Prop) (f : Nat → Nat) (h L N : Nat)
    (weak : ∀ n i j, i ≤ j → A n j → A n i)
    (mono : ∀ v n, v ≤ n → f v ≤ f n)
    (small : ∀ n i, 0 < n → i ≤ h → A n i →
        ∃ v, 0 < v ∧ v ≤ n ∧ v ≤ L ∧ A v i)
    (lim : f L ≤ h) :
    Through A f N ↔ Through A f (min N L) := by
  constructor
  · rintro ⟨n, pos, cap, yes⟩
    have used := weak n _ _ (Nat.min_le_right h (f n)) yes
    obtain ⟨v, pv, vn, vl, ok⟩ := small n _ pos (Nat.min_le_left _ _) used
    have count : f v ≤ min h (f n) :=
      Nat.le_min.mpr ⟨Nat.le_trans (mono _ _ vl) lim, mono _ _ vn⟩
    exact ⟨v, pv, by omega, weak v _ _ count ok⟩
  · rintro ⟨v, pv, lim', ok⟩
    exact ⟨v, pv, by omega, ok⟩

private theorem product (B k : Nat) (a : 1 ≤ B) (b : 1 ≤ k) :
    B + k ≤ B*k + 1 := by
  cases B with
  | zero => omega
  | succ u =>
    cases k with
    | zero => omega
    | succ v =>
      rw [Nat.succ_mul, Nat.mul_succ]
      omega

/-- After choosing isolates there are enough positive vertices for
    the comparison and at least k usable slots. -/
theorem enough {n B D k i : Nat} (d : D+1 ≤ B) (b : 1 ≤ k)
    (space : 2*(B*k)+5 ≤ n) (bound : i ≤ max 3 k + 1) :
    B+D+2 ≤ n-i ∧ k ≤ n-i := by
  have := product B k (by omega) b
  omega

/-- With two kinds of balls we assign at most three isolates. A single
    kind may need an isolate for each requested opposite vote. -/
theorem fill {n B k p i : Nat} (a : 1 ≤ B) (b : 1 ≤ k)
    (space : 2*(B*k)+5 ≤ n)
    (cost : (p ≤ 2*(B*k) ∧ i ≤ 3) ∨ (p ≤ B*k ∧ i ≤ max 3 k)) :
    ∃ edges paths : Nat, paths ≤ 1 ∧ n = p+i+2*edges+3*paths := by
  have := product B k a b
  have room : p+i+2 ≤ n := by omega
  by_cases h : (n-(p+i))%2 = 0
  · exact ⟨(n-(p+i))/2, 0, by omega, by omega⟩
  · exact ⟨(n-(p+i)-3)/2, 1, by omega, by omega⟩

/-- Degree one. Rare isolates fix parity. For the saturated case one
    extra isolate suffices to choose the parity. -/
theorem matching {n n' k k' K I : Nat}
    (cap : 3 ≤ K) (eq : min k K = min k' K)
    (isolates : k ≤ I) (original : n%2 = I%2)
    (parity : k ≤ 2 → n%2 = n'%2) :
    ∃ i, k' ≤ i ∧ min i 3 = min I 3 ∧ i ≤ max 3 k' + 1 ∧ n'%2 = i%2 := by
  by_cases rare : I < 3
  · have h := parity (by omega)
    exact ⟨I, by omega⟩
  by_cases same : n'%2 = (max 3 k')%2
  · exact ⟨max 3 k', by omega⟩
  · exact ⟨max 3 k' + 1, by omega⟩

theorem few {n B D k M : Nat} (d : D+1 ≤ B) (b : 1 ≤ k)
    (space : 2*(B*k)+5 ≤ n) (small : M < B+D+2) :
    max 3 k ≤ n-M := by
  have := product B k (by omega) b
  omega

#print axioms cutoff
#print axioms enough
#print axioms fill
#print axioms matching
#print axioms few

end Degree
