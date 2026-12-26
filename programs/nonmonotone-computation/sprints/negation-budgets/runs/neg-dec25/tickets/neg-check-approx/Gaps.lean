import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.Ring

/- Two successive gap differences are independent indeterminates x,y.
   The coefficient ring may itself contain all other coordinates.
   Work directly on the two requested Taylor residues. -/
namespace ApproxCheck
open Polynomial
variable {R : Type*} [CommRing R]
abbrev PairPoly (R : Type*) [CommRing R] := Polynomial (Polynomial R)

noncomputable def entry (P : PairPoly R) (i j : ℕ) : R := (P.coeff i).coeff j

theorem shift (P : PairPoly R) (i j : ℕ) :
    entry (X * (C X * P)) (i+1) (j+1) = entry P i j := by
  simp only [entry, coeff_X_mul, coeff_C_mul]

theorem outer (P : PairPoly R) {i : ℕ} (j d : ℕ) (h : i < d) :
    entry (X^d * P) i j = 0 := by
  simp [entry, coeff_X_pow_mul', not_le.mpr h]

theorem inner (P : PairPoly R) (i : ℕ) {j : ℕ} (d : ℕ) (h : j < d) :
    entry ((C X)^d * P) i j = 0 := by
  rw [← map_pow, entry, coeff_C_mul, coeff_X_pow_mul', if_neg (not_le.mpr h)]

/-- Every term of the binomial expansion misses the indicated rectangle. -/
theorem mixed (P : PairPoly R) (i j d : ℕ) (h : i+j < d) :
    entry ((X + C X)^d * P) i j = 0 := by
  rw [add_pow, Finset.sum_mul]
  unfold entry
  rw [finset_sum_coeff, finset_sum_coeff]
  apply Finset.sum_eq_zero
  intro a _
  by_cases s : i < a
  · rw [mul_assoc, mul_assoc]
    apply outer _ _ _ s
  · rw [mul_comm (X^a), mul_assoc, mul_assoc]
    apply inner _ _ _ (show j < d-a by omega)

/-- A,B,C are three consecutive gap variables. Here x=B-A and y=C-B.
   Pab,Pac,Pbc are the previous table at the three possible pairs.
   The old congruence has already been multiplied by the gap length. -/
theorem adjacent {b : ℕ} (Pab Pac Pbc Fa Fb Fc U V W L H : PairPoly R)
    (ab : X * Pab = Fb - Fa + X^(2*b+1)*U)
    (ac : (X + C X) * Pac = Fc - Fa + (X+C X)^(2*b+1)*V)
    (bc : C X * Pbc = Fc - Fb + (C X)^(2*b+1)*W)
    (left : X * L = Pbc - Pac)
    (right : C X * H = Pac - Pab)
    (i j : ℕ) (hi : i < b) (hj : j < b) :
    entry L i j = entry H i j := by
  have key : X * (C X * (L-H)) =
      X^(2*b+1)*U + (C X)^(2*b+1)*W - (X+C X)^(2*b+1)*V := by
    calc
      _ = C X * (X*L) - X*(C X*H) := by ring
      _ = C X*Pbc + X*Pab - (X+C X)*Pac := by rw [left, right]; ring
      _ = _ := by rw [ab, ac, bc]; ring
  have z : entry (L-H) i j = 0 := by
    rw [← shift, key]
    have a := outer U (i := i+1) (j+1) (2*b+1) (by omega)
    have c := inner W (i+1) (j := j+1) (2*b+1) (by omega)
    have d := mixed V (i+1) (j+1) (2*b+1) (by omega)
    simp only [entry, coeff_sub, coeff_add] at a c d ⊢
    rw [a, c, d, add_zero, sub_self]
  exact sub_eq_zero.mp (by simpa only [entry, coeff_sub] using z)

/-- For disjoint splits there are four omissions instead of three.
    The common four corner terms disappear in the alternating sum. -/
theorem separate {b : ℕ} (P0 P1 Q0 Q1 T00 T01 T10 T11 U0 U1 V0 V1 L H : PairPoly R)
    (p0 : C X * P0 = T01 - T00 + (C X)^(2*b+1)*U0)
    (p1 : C X * P1 = T11 - T10 + (C X)^(2*b+1)*U1)
    (q0 : X * Q0 = T10 - T00 + X^(2*b+1)*V0)
    (q1 : X * Q1 = T11 - T01 + X^(2*b+1)*V1)
    (left : X * L = P1 - P0)
    (right : C X * H = Q1 - Q0)
    (i j : ℕ) (hi : i < b) (hj : j < b) :
    entry L i j = entry H i j := by
  have key : X * (C X * (L-H)) =
      (C X)^(2*b+1)*(U1-U0) - X^(2*b+1)*(V1-V0) := by
    calc
      _ = C X * (X*L) - X*(C X*H) := by ring
      _ = (C X*P1 - C X*P0) - (X*Q1 - X*Q0) := by rw [left, right]; ring
      _ = _ := by rw [p1, p0, q1, q0]; ring
  have z : entry (L-H) i j = 0 := by
    rw [← shift, key]
    have a := inner (U1-U0) (i+1) (j := j+1) (2*b+1) (by omega)
    have c := outer (V1-V0) (i := i+1) (j+1) (2*b+1) (by omega)
    simp only [entry, coeff_sub] at a c ⊢
    rw [a, c, sub_self]
  exact sub_eq_zero.mp (by simpa only [entry, coeff_sub] using z)

#print axioms separate
#print axioms shift
#print axioms outer
#print axioms inner
#print axioms mixed
#print axioms adjacent
end ApproxCheck
