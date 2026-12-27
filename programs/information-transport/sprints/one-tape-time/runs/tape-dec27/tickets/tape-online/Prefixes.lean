import Std

/-! A finite estimate for the number of right halves selected by possibly
    different, data-dependent prefix lengths on the leaves of a binary tree.
    The list head is the most significant bit. -/

namespace TapeOnline

/-- Sum over all binary lists of length p, once each. -/
def total : Nat → (List Bool → Nat) → Nat
  | 0, f => f []
  | p+1, f => total p (fun u => f (false :: u) + f (true :: u))

def ones : Nat → List Bool → Nat
  | 0, _ => 0
  | _+1, [] => 0
  | k+1, b :: u => b.toNat + ones k u

/-- Read complete pairs. A zero pair adds one and all others subtract
    one, truncated at zero, from the value on the suffix. -/
def excess : List Bool → Nat
  | [] => 0
  | [_] => 0
  | a :: b :: u => if a || b then excess u - 1 else excess u + 1

private theorem prefix_bound : ∀ k u, k ≤ List.length u →
    k ≤ 4 * ones k u + 2 * excess u + 1
  | 0, _, _ => by omega
  | 1, _, _ => by omega
  | _+2, [], h => by simp at h
  | _+2, [_], h => by simp at h
  | k+2, a :: b :: u, h => by
    have ih := prefix_bound k u (by simp at h; omega)
    cases a <;> cases b <;> simp [ones, excess, Bool.toNat] <;> omega

private theorem add_bound (p : Nat) (f g t : List Bool → Nat) (a b c d : Nat)
    (h : ∀ u, List.length u = p → a * f u ≤ b * g u + c * t u + d) :
    a * total p f ≤ b * total p g + c * total p t + d * 2^p := by
  induction p generalizing f g t d with
  | zero => simpa [total] using h [] rfl
  | succ p ih =>
    rw [total, total, total, Nat.pow_succ, Nat.mul_comm (2^p) 2, ← Nat.mul_assoc d 2]
    apply ih
    intro u hu
    have hl := h (false :: u) (by simp [hu])
    have hr := h (true :: u) (by simp [hu])
    simp only [Nat.mul_add]
    omega

private def moment (u : List Bool) := 2 ^ excess u

private theorem step (d : Nat) : 2 * (2^(d+1) + 3 * 2^(d-1)) ≤ 7 * 2^d + 3 := by
  cases d with
  | zero => decide
  | succ d => simp only [Nat.succ_sub_one, Nat.pow_succ]; omega

private theorem moment_bound : ∀ p, total p moment ≤ 3 * 2^p
  | 0 => by decide
  | 1 => by decide
  | p+2 => by
    have ih := moment_bound p
    let f := fun u =>
      moment (false :: false :: u) + moment (true :: false :: u) +
        (moment (false :: true :: u) + moment (true :: true :: u))
    have h := add_bound p f moment moment 2 7 0 3 (by
      intro u _
      have s := step (excess u)
      simp [f, moment, excess]
      omega)
    change total p f ≤ _
    rw [Nat.pow_succ, Nat.pow_succ]
    omega

private theorem to_power (d : Nat) : d+1 ≤ 2^d := by
  induction d with
  | zero => decide
  | succ d ih => rw [Nat.pow_succ]; omega

/-- No independence between each word and its selected prefix is needed. -/
theorem selectedPrefixes (p : Nat) (k : List Bool → Nat)
    (hk : ∀ u, u.length = p → k u ≤ p) :
    total p k ≤ 4 * total p (fun u => ones (k u) u) + 6 * 2^p := by
  have m := moment_bound p
  have h := add_bound p k (fun u => ones (k u) u) moment 1 4 2 0 (by
    intro u hu
    have a := prefix_bound (k u) u (by rw [hu]; exact hk u hu)
    have b := to_power (excess u)
    simp only [moment]
    omega)
  omega

#print axioms selectedPrefixes
end TapeOnline
