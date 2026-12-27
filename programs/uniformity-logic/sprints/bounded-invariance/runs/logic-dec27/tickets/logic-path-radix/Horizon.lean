import Std

namespace RadixPath

def size (r d a : Nat) := r^(d + 2*a) - 1

/-- Choose the first positive exponent with enough transitions. -/
theorem roundUp (r p : Nat) (hr : 1 < r) (hp : 1 ≤ p) :
    ∃ k, r^k ≤ p ∧ p < r^(k+1) := by
  induction p with
  | zero => omega
  | succ p ih =>
    by_cases h : p = 0
    · exact ⟨0, by simp [h], by simpa [h] using hr⟩
    obtain ⟨k, lo, hi⟩ := ih (by omega)
    by_cases eq : p+1 = r^(k+1)
    · exact ⟨k+1, by omega, by rw [eq]; exact Nat.pow_lt_pow_succ hr⟩
    · exact ⟨k, by omega, by omega⟩

theorem unaryCost (r d p k : Nat) (hr : 1 < r) (lo : r^k ≤ p) :
    size r d (k+1) < r^(d+2)*(p+1)^2 := by
  have pos : 0 < r^(d+2)*(p+1)^2 :=
    Nat.mul_pos (Nat.pow_pos (by omega)) (Nat.pow_pos (by omega))
  have bound : r^(d+2*(k+1)) ≤ r^(d+2)*(p+1)^2 := by
    rw [show d+2*(k+1) = d+2+k*2 by omega, Nat.pow_add, Nat.pow_mul]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _)
  unfold size
  omega

/-- An inclusive query exactly at a grid size gives the corresponding deadline. -/
theorem atGrid (r d a : Nat) (hr : 1 < r) (ha : 1 ≤ a)
    (graph accepts : Nat → Prop)
    (persistent : ∀ i j, i ≤ j → accepts i → accepts j)
    (spectrum : ∀ n, graph n ↔ ∃ b, 1 ≤ b ∧ n = size r d b ∧ accepts (r^b-1)) :
    (∃ n, 0 < n ∧ n ≤ size r d a ∧ graph n) ↔ accepts (r^a-1) := by
  constructor
  · rintro ⟨n, hn, small, ok⟩
    obtain ⟨b, hb, eq, yes⟩ := (spectrum n).mp ok
    have le : b ≤ a := by
      by_cases h : b ≤ a
      · exact h
      have cmp : r^(d+2*a) < r^(d+2*b) := Nat.pow_lt_pow_of_lt hr (by omega)
      unfold size at small eq
      omega
    exact persistent _ _ (Nat.sub_le_sub_right (Nat.pow_le_pow_right (by omega) le) 1) yes
  · intro yes
    have big : r^0 < r^(d+2*a) := Nat.pow_lt_pow_of_lt hr (by omega)
    rw [Nat.pow_zero] at big
    exact ⟨size r d a, by unfold size; omega, Nat.le_refl _,
      (spectrum _).mpr ⟨a, ha, rfl, yes⟩⟩

/-- A scan visits j just if triggered and no earlier positive size was a hit. -/
def visits (hit ask : Nat → Prop) (J j : Nat) :=
  ask J ∧ 0 < j ∧ j ≤ J ∧ ∀ i, 0 < i → i < j → ¬hit i

theorem exactScan (hit ask : Nat → Prop)
    (complete : ∀ J, (∃ j, 0 < j ∧ j ≤ J ∧ hit j) → ask J) (J : Nat) :
    (∃ j, 0 < j ∧ j ≤ J ∧ hit j) ↔ (∃ j, visits hit ask J j ∧ hit j) := by
  constructor
  · intro h
    have query := complete J h
    obtain ⟨j, pos, small, yes⟩ := h
    induction j using Nat.strongRecOn with
    | ind j ih =>
      by_cases earlier : ∃ i, 0 < i ∧ i < j ∧ hit i
      · obtain ⟨i, p, l, good⟩ := earlier
        exact ih i l p (by omega) good
      · exact ⟨j, ⟨query, pos, small, fun i p l good => earlier ⟨i, p, l, good⟩⟩, yes⟩
  · rintro ⟨j, ⟨_, pos, small, _⟩, yes⟩
    exact ⟨j, pos, small, yes⟩

theorem cap (hit ask : Nat → Prop)
    (sound : ∀ J, ask J → ∃ j, 0 < j ∧ hit j) :
    ∃ c, ∀ J j, visits hit ask J j → j ≤ c := by
  by_cases h : ∃ c, 0 < c ∧ hit c
  · obtain ⟨c, p, yes⟩ := h
    refine ⟨c, ?_⟩
    rintro J j ⟨_, _, _, none⟩
    by_cases le : j ≤ c
    · exact le
    · exact (none c p (by omega) yes).elim
  · exact ⟨0, fun J _ v => (h (sound J v.1)).elim⟩

#print axioms roundUp
#print axioms unaryCost
#print axioms atGrid
#print axioms exactScan
#print axioms cap

end RadixPath
