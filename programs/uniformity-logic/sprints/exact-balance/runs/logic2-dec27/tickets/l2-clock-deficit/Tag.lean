import Std

/-! The tag changes one of 64 equally sized prefix classes. -/
namespace DeadlineTag

theorem low {z a t : Nat} (pos : 0 < z) (small : 8*a ≤ z) (tag : t ≤ z) :
    3*(16*z+31*a+t) < 64*z := by omega

theorem high {z a t : Nat} (pos : 0 < z) (large : 7*z ≤ 8*a) :
    2*(64*z) < 3*(16*z+31*a+t) := by omega

theorem residue {q u v a b : Nat} (hu : u < q) (hv : v < q)
    (same : u + q*a = v + q*b) : u = v := by
  have h := congrArg (fun i => i % q) same
  simpa only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hu, Nat.mod_eq_of_lt hv] using h

theorem capacity {N base Q u t M j : Nat}
    (low : N ≤ base) (hi : base+Q ≤ 2*N)
    (res : u < Q) (copy : t < Q)
    (little : 2*Q+M+5+j ≤ 2*N) :
    4*N ≤ 4*base+t ∧ 4*base+t < 8*N ∧
      2*(base+u)+M+5+j ≤ 4*base+t := by omega

theorem recover {r Q t : Nat} (ht : t < Q) :
    Q * ((4*(Q*(r/Q)) + t)/(4*Q)) + r%Q = r := by
  have eq : (4*(Q*(r/Q)) + t)/(4*Q) = r/Q := by
    rw [← Nat.mul_assoc, Nat.mul_add_div (by omega : 4*Q > 0),
        Nat.div_eq_of_lt (by omega : t < 4*Q), Nat.add_zero]
  rw [eq, Nat.div_add_mod]

-- An integer budget E, with strictly more than E copies per protected label.
theorem disjoint {E labels slots : Nat}
    (h : labels * (E+1) ≤ slots) : labels ≤ slots / (E+1) :=
  (Nat.le_div_iff_mul_le (Nat.succ_pos E)).mpr h

#print axioms low
#print axioms high
#print axioms residue
#print axioms capacity
#print axioms recover
#print axioms disjoint
end DeadlineTag
