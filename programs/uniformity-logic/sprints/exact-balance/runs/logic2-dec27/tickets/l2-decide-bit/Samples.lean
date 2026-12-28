import Std

namespace ClockBit

private theorem twoBits {x x' a a' b b' : Bool}
    (known : a = a') (lo : (x ^^ a) = (x' ^^ a'))
    (hi : (x ^^ b) = (x' ^^ b')) :
    x = x' ∧ b = b' := by
  subst a'
  revert lo hi
  cases a <;> cases x <;> cases x' <;> cases b <;> cases b' <;> decide

-- At fixed first j window bits, each pair of samples fixes the following
-- r bits and the mask. Remaining bits after j+r are free.
theorem windows {i j r : Nat} (ij : i < j) (x x' y y' : Nat → Bool)
    (start : ∀ a < j, y a = y' a)
    (lo : ∀ t < r, (x t ^^ y (i+t)) = (x' t ^^ y' (i+t)))
    (hi : ∀ t < r, (x t ^^ y (j+t)) = (x' t ^^ y' (j+t))) :
    (∀ a < j+r, y a = y' a) ∧ (∀ t < r, x t = x' t) := by
  have agree (a : Nat) : a < j+r → y a = y' a := by
    induction a using Nat.strongRecOn with
    | ind a ih =>
      intro h
      by_cases early : a < j
      · exact start a early
      let t := a-j
      have idx : j+t = a := by unfold t; omega
      have bound : t < r := by omega
      have small := ih (i+t) (by omega) (by omega)
      have next := (twoBits small (lo t bound) (hi t bound)).2
      rw [idx] at next
      exact next
  refine ⟨agree, ?_⟩
  intro t ht
  exact (twoBits (agree (i+t) (by omega)) (lo t ht) (hi t ht)).1

-- Only the largest positive reply and the immediately following negative
-- reply are used. Missing endpoint replies have no hypotheses.
theorem bracket {d q U A : Nat} (count : A ≤ U) (last : d < q)
    (lower : 0 < d → (d-1)*U < q*A)
    (upper : d+1 < q → q*A < (d+2)*U) :
    d*U ≤ q*A+U ∧ q*A ≤ d*U+2*U := by
  constructor
  · by_cases h : 0 < d
    · have le := lower h
      rw [Nat.sub_mul, Nat.one_mul] at le
      omega
    · rw [show d = 0 by omega, Nat.zero_mul]
      omega
  · by_cases h : d+1 < q
    · have le := upper h
      rw [Nat.add_mul] at le
      omega
    · have le := Nat.mul_le_mul_left q count
      have eq : q*U = d*U+U := by rw [show q = d+1 by omega, Nat.add_mul, Nat.one_mul]
      omega

#print axioms windows
#print axioms bracket
end ClockBit
