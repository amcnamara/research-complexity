import Even

namespace FirstCap

open Winding EvenWinding

set_option maxHeartbeats 1100000

/-- At this scale the winding must be odd. The remaining test checks a run
    of one bits in the sum. -/
def hit (m x v : ℤ) : ℕ :=
  if v%2=1 ∧ (x+H v+1)%m=0 then 1 else 0

/-- Count hits before taking parity. The three relevant regions have
    either zero or exactly one. Division of integers rounds down. -/
def hits : ℕ → ℤ → ℤ → ℕ
  | 0, _, _ => 0
  | n+1, x, v => hit (2^(n+1)) x v + hits n (x/2) (v/2)

lemma half (n : ℕ) (z k : ℤ) : (z+2^(n+1)*k)/2 = z/2+2^n*k := by
  rw [show (2:ℤ)^(n+1)*k = 2^n*k*2 by ring, Int.add_mul_ediv_right _ _ (by decide)]

theorem periodic (n : ℕ) (x v a b : ℤ) :
    hits n (x+2^n*a) (v+2^n*b) = hits n x v := by
  induction n generalizing x v with
  | zero => rfl
  | succ n ih =>
    rw [hits, hits, half, half, ih]
    obtain ⟨r, hr⟩ := Winding.shift (n+1) v b
    have e : (v+2^(n+1)*b)%2=v%2 := by
      rw [show (2:ℤ)^(n+1)*b=2^n*b*2 by ring]
      omega
    unfold hit
    rw [e, hr, show x+2^(n+1)*a+(H v+2^(n+1)*r)+1 =
      x+H v+1+(a+r)*2^(n+1) by ring, Int.add_mul_emod_self_right]

lemma oddNegative (v : ℤ) (neg : v < 0) (odd : v%2=1) :
    (v = -1 ∧ H v = 1) ∨ (v ≤ -3 ∧ -v ≤ H v ∧ H v ≤ -3*v-4) := by
  have u := size ((v+1)/4)
  have h := size v
  rw [step v] at h ⊢
  omega

lemma interior (m y : ℤ) (lo : 0 < y) (hi : y < m) : y%m ≠ 0 := by
  rw [Int.emod_eq_of_lt (by omega) hi]
  omega

theorem below (n : ℕ) (x v : ℤ) (hx : 0 ≤ x) (hv : 0 ≤ v) (edge : x+2*v < 2^n) :
    hits n x v = 0 := by
  induction n generalizing x v with
  | zero => rfl
  | succ n ih =>
    have h : hit (2^(n+1)) x v = 0 := by
      unfold hit
      apply if_neg
      rintro ⟨odd, z⟩
      have t := size v
      exact interior _ _ (by omega) (by omega) z
    rw [hits, h, zero_add]
    rw [pow_succ] at edge
    exact ih _ _ (by omega) (by omega) (by omega)

theorem above (n : ℕ) (x v : ℤ) (hv : v < 0) (hx : x < 2^n)
    (start : 2^n ≤ x-v) (edge : x-3*v ≤ 2*(2^n)+2) :
    hits n x v = 0 := by
  induction n generalizing x v with
  | zero => rfl
  | succ n ih =>
    have h : hit (2^(n+1)) x v = 0 := by
      unfold hit
      apply if_neg
      rintro ⟨odd, z⟩
      have m : (2:ℤ)^(n+1) ≥ 2 := by
        have pos : (0:ℤ) < 2^n := by positivity
        rw [pow_succ]
        omega
      have t := oddNegative v hv odd
      rw [show x+H v+1 = (x+H v+1-2^(n+1))+2^(n+1) by omega, Int.add_emod_self] at z
      exact interior _ _ (by omega) (by omega) z
    rw [hits, h, zero_add]
    rw [pow_succ] at hx start edge
    exact ih _ _ (by omega) (by omega) (by omega) (by omega)

/-- A unique hit occurs just before halving moves the row into 'above'. -/
theorem once (n : ℕ) (x v : ℤ) (hv : v < 0) (hx : 0 ≤ x)
    (last : x+2 ≤ 2^n) (edge : x-3*v ≤ 2^n+2) :
    hits n x v = 1 := by
  induction n generalizing x v with
  | zero => rw [pow_zero] at last; omega
  | succ n ih =>
    rw [hits]
    by_cases e : x+2 = 2^(n+1)
    · have z : v = -1 := by omega
      have u : H v = 1 := (oddNegative v hv (by omega)).resolve_right (by omega) |>.2
      have h : hit (2^(n+1)) x v = 1 := by
        unfold hit
        rw [if_pos ⟨by omega, by rw [u, show x+1+1=2^(n+1) by omega, Int.emod_self]⟩]
      rw [pow_succ] at e
      rw [h, above n _ _ (by omega) (by omega) (by omega) (by omega)]
    · have h : hit (2^(n+1)) x v = 0 := by
        unfold hit
        apply if_neg
        rintro ⟨odd, z⟩
        have t := oddNegative v hv odd
        exact interior _ _ (by omega) (by omega) z
      rw [h, zero_add]
      rw [pow_succ] at last edge e
      exact ih _ _ (by omega) (by omega) (by omega) (by omega)

#print axioms periodic
#print axioms oddNegative
#print axioms below
#print axioms above
#print axioms once
end FirstCap
