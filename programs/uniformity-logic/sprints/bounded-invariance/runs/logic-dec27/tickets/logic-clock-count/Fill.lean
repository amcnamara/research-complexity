import Std

namespace CountFill

def L (t : Nat) := (t+1).log2 + 1
def paid (b D : Nat) : Nat → Nat
  | 0 => D
  | j+1 => paid b D j + b*(j+1)^2 * D^(j+2)

def width (p t : Nat) := p^2 * (L t)^2
def base (p t : Nat) := paid (p^2) (2^p) (L t) +
    width p t * (t+1) + width p t * (2^p)^(L t+1)
def target (p t : Nat) := (2^p)^4 * (t+1)^(p+2)

theorem geometric {b D h j : Nat} (hb : 0 < b) (hD : 2 ≤ D)
    (hh : 0 < h) (hj : j ≤ h) :
    paid b D j ≤ 2*(b*h^2)*D^(j+1) := by
  induction j with
  | zero =>
    rw [paid, Nat.pow_one]
    exact Nat.le_mul_of_pos_left _ (Nat.mul_pos (by decide) (Nat.mul_pos hb (Nat.pow_pos hh)))
  | succ j ih =>
    have e : 2*(b*h^2)*D^(j+1) = b*h^2*(2*D^(j+1)) := by ac_rfl
    have u : paid b D j ≤ b*h^2*D^(j+2) := by
      apply Nat.le_trans (ih (by omega))
      rw [e, Nat.pow_succ' (m := D) (n := j+1)]
      exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hD)
    have v := Nat.mul_le_mul_right (D^(j+2))
      (Nat.mul_le_mul_left b (Nat.pow_le_pow_left hj 2))
    rw [paid, Nat.mul_assoc 2]
    change _ ≤ 2*(b*h^2*D^(j+2))
    omega

private theorem timer {p : Nat} (hp : 0 < p) (t : Nat) :
    t+1 ≤ (2^p)^(L t+1) ∧ (2^p)^(L t+1) ≤ (2^p)^2*(t+1)^p := by
  constructor
  · have hh : L t ≤ p*(L t+1) :=
      Nat.le_trans (Nat.le_succ _) (Nat.le_mul_of_pos_left _ hp)
    rw [← Nat.pow_mul]
    exact Nat.le_trans (Nat.le_of_lt Nat.lt_log2_self) (Nat.pow_le_pow_right (by decide) hh)
  · rw [L, show (t+1).log2+1+1 = 2+(t+1).log2 by omega, Nat.pow_add,
        ← Nat.pow_mul 2 p (t+1).log2, Nat.mul_comm p, Nat.pow_mul]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.log2_self_le (by omega)) _)

/-- Enough bits for the original phases, history, full deterministic work
    phase and at least one more block row. -/
theorem room {p : Nat} (hp : 0 < p) (scale : 5*p^2 ≤ (2^p)^2) (t : Nat) :
    base p t + width p t ≤ target p t := by
  have hD : 2 ≤ 2^p := by
    simpa using Nat.pow_le_pow_right (n := 2) (by decide) (show 1 ≤ p by omega)
  have hL : L t ≤ t+1 := by
    have := Nat.log2_self_le (n := t+1) (by omega)
    have := Nat.lt_pow_self (n := (t+1).log2) (by decide : 1 < 2)
    unfold L
    omega
  have g := geometric (Nat.pow_pos hp (n := 2)) hD
    (show 0 < L t by unfold L; omega) (Nat.le_refl _)
  obtain ⟨lo, hi⟩ := timer hp t
  have u := Nat.mul_le_mul_left (width p t) lo
  have v := Nat.le_mul_of_pos_right (width p t) (Nat.pow_pos (a := 2^p) (n := L t+1) (by omega))
  have step : base p t + width p t ≤ 5*width p t * (2^p)^(L t+1) := by
    rw [Nat.mul_assoc 2] at g
    rw [base, Nat.mul_assoc 5]
    unfold width at *
    omega
  apply Nat.le_trans step
  have w : 5 * width p t ≤ (2^p)^2 * (t+1)^2 := by
    rw [width, ← Nat.mul_assoc]
    exact Nat.mul_le_mul scale (Nat.pow_le_pow_left hL 2)
  apply Nat.le_trans (Nat.mul_le_mul w hi)
  rw [target, show 4 = 2+2 by rfl, Nat.pow_add (2^p), Nat.pow_add (t+1)]
  exact Nat.le_of_eq (by ac_rfl)

theorem split {B G b n : Nat} (hb : 0 < b) (hn : 0 < n) (h : B+b*n ≤ G) :
    ∃ q u z : Nat, 1 ≤ q ∧ u < n ∧ z < b ∧ B + (b*n)*q + (b*u+z) = G := by
  let w := b*n
  let r := (G-B)%w
  have hw : 0 < w := Nat.mul_pos hb hn
  have hr : r < w := Nat.mod_lt _ hw
  refine ⟨(G-B)/w, r/b, r%b, ?_, ?_, Nat.mod_lt _ hb, ?_⟩
  · rw [Nat.le_div_iff_mul_le hw, Nat.one_mul]
    unfold w
    omega
  · rw [Nat.div_lt_iff_lt_mul hb, Nat.mul_comm]
    exact hr
  · rw [Nat.div_add_mod]
    have := Nat.div_add_mod (G-B) w
    unfold r w at *
    omega

/-- While finishing the tail, x bits of the old row have been inspected
    and y tail bits supplied. Gap = W + y - x. -/
theorem tail (W x y : Nat) (hx : x ≤ W) (hy : y ≤ x) :
    x ≤ W+y ∧ W+y-x ≤ W := by omega

#print axioms room
#print axioms split
#print axioms tail
end CountFill
