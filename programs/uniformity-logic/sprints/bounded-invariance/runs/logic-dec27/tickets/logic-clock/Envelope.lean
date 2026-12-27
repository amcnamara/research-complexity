import Std

/- A one-way trace observed through both head positions. Use stuttering
   after a halt. Prefix agreement up to the first endmarker is explicit.
   Arithmetic below is conditional on a linear-gap representation. -/
namespace ClockEnvelope

def gap {S : Type} (a b : S → Nat) (x : S) :=
  max (a x) (b x) - min (a x) (b x)

/-- For any time in the shorter run the longer input has witnessed at
    least that much separation by the same time. An EOF-dependent
    transition need not be the same in both runs. -/
theorem extension {S : Type} (a b : S → Nat) (x y : Nat → S) (e : Nat)
    (start : x 0 = y 0)
    (left : ∀ t, a (x t) ≤ a (x (t+1)) ∧ a (x (t+1)) ≤ e)
    (right : ∀ t, b (x t) ≤ b (x (t+1)) ∧ b (x (t+1)) ≤ e)
    (agree : ∀ t, x t = y t → a (x t) < e → b (x t) < e → x (t+1) = y (t+1))
    (t : Nat) : ∃ u, u ≤ t ∧ gap a b (x t) ≤ gap a b (y u) := by
  have inv : x t = y t ∨
      (max (a (x t)) (b (x t)) = e ∧ ∃ u, u ≤ t ∧ gap a b (x t) ≤ gap a b (y u)) := by
    induction t with
    | zero => exact Or.inl start
    | succ t ih =>
      have l := left t
      have r := right t
      have persist (old : max (a (x t)) (b (x t)) = e) :
          max (a (x (t+1))) (b (x (t+1))) = e ∧
          gap a b (x (t+1)) ≤ gap a b (x t) := by
        unfold gap
        constructor <;> omega
      rcases ih with same | ⟨old, u, hu, hgap⟩
      · by_cases old : max (a (x t)) (b (x t)) = e
        · exact Or.inr ⟨(persist old).1, t, Nat.le_succ _,
            by rw [← same]; exact (persist old).2⟩
        · exact Or.inl (agree t same (by omega) (by omega))
      · exact Or.inr ⟨(persist old).1, u, Nat.le.step hu,
          Nat.le_trans (persist old).2 hgap⟩
  rcases inv with same | ⟨_, done⟩
  · exact ⟨t, Nat.le_refl _, Nat.le_of_eq (congrArg (gap a b) same)⟩
  · exact done

/-- A machine with every positive stop represented has length n(t) and
    observed lag g(t). The all-input promise supplies the bound at every
    larger length m by extension. For a monotone checked cap the same
    hypothesis follows from the cap at n(t) alone. -/
theorem necessary (f n g : Nat → Nat) (a B q : Nat)
    (linear : ∀ t, 0 < t → t ≤ a * (g t + 1))
    (size : ∀ t, 0 < t → n t ≤ B * (t+1)^q)
    (future : ∀ t, 0 < t → ∀ m, n t ≤ m → g t ≤ f m)
    (m : Nat) : m < B * (a+2)^q * (f m + 1)^q := by
  let t := a * (f m + 1) + 1
  have pos : 0 < t := Nat.succ_pos _
  have ht : m < n t := by
    apply Nat.lt_of_not_ge
    intro hn
    have low := linear t pos
    have high := Nat.mul_le_mul_left a (Nat.succ_le_succ (future t pos m hn))
    exact Nat.not_succ_le_self _ (Nat.le_trans low high)
  have cap : t+1 ≤ (a+2)*(f m + 1) := by
    unfold t
    rw [Nat.add_mul]
    omega
  apply Nat.lt_of_lt_of_le ht
  apply Nat.le_trans (size t pos)
  rw [Nat.mul_assoc, ← Nat.mul_pow]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left cap q)

/-- Scale both the header and the number of cycles by K. The clock
    estimate now gives K * gap^q ≤ m for every input length m. -/
theorem scaled {K q m g bound : Nat}
    (paid : K * g^q ≤ m) (floorBound : m < K * (bound+1)^q) : g ≤ bound := by
  apply Nat.le_of_not_gt
  intro gt
  exact Nat.not_le_of_lt floorBound
    (Nat.le_trans (Nat.mul_le_mul_left K (Nat.pow_le_pow_left gt q)) paid)

#print axioms extension
#print axioms necessary
#print axioms scaled
end ClockEnvelope
