import Siblings

/-! Construct a physical layer and slot for every gate in every rank. -/

namespace Slack.Pack
open Finset

def base (m : ℕ → ℕ) (W r : ℕ) := ∑ a ∈ range r, ((m a - 1) / W + 1)
def layer (m : ℕ → ℕ) (W r j : ℕ) := base m W r + j / W
def slot (W j : ℕ) := j % W

theorem forward (m : ℕ → ℕ) (W r j : ℕ) (hj : j < m r) :
    layer m W r j < base m W (r+1) := by
  unfold layer base
  rw [sum_range_succ]
  have h := Nat.div_le_div_right (c := W) (show j ≤ m r - 1 by omega)
  omega

theorem step (m : ℕ → ℕ) (W r j k : ℕ) (hj : j < m r) :
    layer m W r j < layer m W (r+1) k :=
  (forward m W r j hj).trans_le (Nat.le_add_right _ _)

theorem earlier (m : ℕ → ℕ) (W r j s k : ℕ) (hj : j < m r) (hrs : r < s) :
    layer m W r j < layer m W s k := by
  have b : base m W (r+1) ≤ base m W s :=
    sum_le_sum_of_subset (range_mono hrs)
  exact (forward m W r j hj).trans_le (b.trans (Nat.le_add_right _ _))

theorem distinct (m : ℕ → ℕ) (W r j s k : ℕ) (hj : j < m r) (hk : k < m s)
    (loc : layer m W r j = layer m W s k) (sl : slot W j = slot W k) :
    r = s ∧ j = k := by
  rcases lt_trichotomy r s with h|h|h
  · exact False.elim ((earlier m W r j s k hj h).ne loc)
  · subst s
    have eq := Nat.add_left_cancel loc
    rw [slot, slot] at sl
    rw [← Nat.mod_add_div j W, sl, eq, Nat.mod_add_div]
    exact ⟨rfl, rfl⟩
  exact False.elim ((earlier m W s k r j hk h).ne loc.symm)

theorem height (m : ℕ → ℕ) (W L : ℕ) (hw : 0 < W)
    (total : (∑ r ∈ range (L+1), m r) ≤ W*L) : base m W (L+1) ≤ 2*L+1 := by
  apply Nat.le_of_mul_le_mul_right _ hw
  unfold base
  rw [sum_mul]
  have h (a : ℕ) : ((m a - 1) / W + 1)*W ≤ m a + W := by
    rw [Nat.add_mul, Nat.one_mul]
    have := Nat.div_mul_le_self (m a - 1) W
    omega
  refine (sum_le_sum fun a _ => h a).trans ?_
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, Nat.cast_id, card_range]
  linarith

theorem fits (n L : ℕ) (m : ℕ → ℕ) (hlen : 2^n ≤ L)
    (total : (∑ r ∈ range (L+1), m r) + 4 ≤ (2*n+8)*2^n) :
    layer m (2*n+8) 0 0 = 0 ∧ ∀ r ≤ L, ∀ j < m r,
      layer m (2*n+8) r j ≤ 2*L ∧ slot (2*n+8) j < 2*n+8 := by
  refine ⟨by simp [layer, base], ?_⟩
  intro r hr j hj
  have h := height m (2*n+8) L (by omega)
    ((Nat.le_of_add_right_le total).trans (Nat.mul_le_mul_left _ hlen))
  have high : base m (2*n+8) (r+1) ≤ base m (2*n+8) (L+1) :=
    sum_le_sum_of_subset (range_mono (Nat.succ_le_succ hr))
  have := (forward m (2*n+8) r j hj).trans_le (high.trans h)
  exact ⟨Nat.le_of_lt_succ this, Nat.mod_lt _ (by omega)⟩

#print axioms step
#print axioms distinct
#print axioms fits
end Slack.Pack
