import Std

/- Positive integer bounds after clearing denominators. a = 2^(s-m),
   r = 2^m, v is the largest displacement coordinate, d the dimension. -/
namespace Margin

theorem score (a r v d u rho delta k : Nat)
    (width : u ≤ d*r) (radius : rho ≤ 16*a*u) (dot : delta ≤ 2*v)
    (scale : 12 * (d * (4*a*r) * v) < k) :
    3 * (rho * delta) < 2 * k := by
  have ru := Nat.mul_le_mul_left (16*a) width
  have p := Nat.mul_le_mul (Nat.le_trans radius ru) dot
  have q := Nat.mul_le_mul_left 3 p
  have e : 3 * (16*a*(d*r) * (2*v)) = 2 * (12 * (d * (4*a*r) * v)) := by
    simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  rw [e] at q
  omega

theorem positive_gap (k gap shift : Int)
    (hk : 0 < k) (hg : 1 ≤ gap) (hs : 3 * shift < 2 * k) :
    0 < k*gap - shift := by
  have h := Int.mul_le_mul_of_nonneg_left hg (Int.le_of_lt hk)
  omega

#print axioms score
#print axioms positive_gap
end Margin
