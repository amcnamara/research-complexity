import Std

/-! Damage to a coarse source and the order of retained port pairs. -/
namespace LiftProducts.Loss

variable {V : Type} {E : V → V → Prop}

/-- Reachability by a finite walk, including length zero. -/
inductive Walk (E : V → V → Prop) : V → V → Prop where
  | refl (v : V) : Walk E v v
  | cons {x y z : V} : E x y → Walk E y z → Walk E x z

def dropLink (E : V → V → Prop) (a b x y : V) : Prop :=
  E x y ∧ ¬ ((x = a ∧ y = b) ∨ (x = b ∧ y = a))

/-- Every vertex in the old component can still reach an endpoint,
even if the sacrificed edge was a bridge. -/
theorem endpoint (a b : V) {v w : V} (p : Walk E v w) (last : w = a ∨ w = b) :
    Walk (dropLink E a b) v a ∨ Walk (dropLink E a b) v b := by
  induction p with
  | refl v =>
    rcases last with h|h
    · exact .inl (h ▸ Walk.refl v)
    · exact .inr (h ▸ Walk.refl v)
  | @cons x y z edge _ ih =>
    by_cases cut : (x = a ∧ y = b) ∨ (x = b ∧ y = a)
    · rcases cut with h|h
      · rw [h.1]
        exact .inl (Walk.refl _)
      · rw [h.1]
        exact .inr (Walk.refl _)
    · have stay : dropLink E a b x y := ⟨edge,cut⟩
      rcases ih last with h|h
      · exact .inl (.cons stay h)
      · exact .inr (.cons stay h)

/-- If every component has at most half the vertices, summing expansion
over the components costs at most twice all deleted edges. -/
theorem giant (t lost : Int) (positive : 0 < t) (damage : 640*lost ≤ t)
    (allSmall : t ≤ 80*lost) : False := by omega

/-- u is the smaller side of the final middle cut, b its surviving size. -/
theorem middle (t alive u b lost : Int) (majority : t < 2*alive)
    (balanced : alive ≤ 3*u) (expand : u ≤ 40*(b+lost))
    (damage : 640*lost ≤ t) : t < 384*b := by omega

/-- Rounding the shifted subgrid. Here e is the error multiplied
by m*l, and u,v are the successive quotient remainders. -/
theorem scaled (q m l u v e : Int) (hq : 0 ≤ q) (hl : 0 < l)
    (hu : 0 ≤ u ∧ u < l) (hv : 0 ≤ v ∧ v < m)
    (eq : e = 3*(q*l) - u*q - v*l) :
    2*(q*l)-m*l ≤ e ∧ e ≤ 3*(q*l) := by
  have p := Int.mul_le_mul_of_nonneg_right hu.1 hq
  have r := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hu.2) hq
  have s := Int.mul_le_mul_of_nonneg_right hv.1 (Int.le_of_lt hl)
  have t := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hv.2) (Int.le_of_lt hl)
  rw [Int.mul_comm l q] at r
  omega

/-- Q=q*l, C=m*l and B=q*m. Consecutive incoming port pairs
straddle the selected outgoing pair before reducing modulo q. -/
theorem interlace (Q C B x y z w : Int) (positive : 0 < Q)
    (spacing : 9*C ≤ Q) (skip : 16*Q ≤ B)
    (hx : 2*Q-C ≤ x ∧ x ≤ 3*Q) (hy : 2*Q-C ≤ y ∧ y ≤ 3*Q)
    (hz : 2*Q-C ≤ z ∧ z ≤ 3*Q) (hw : 2*Q-C ≤ w ∧ w ≤ 3*Q) :
    z < x+2*y ∧ x+2*y < B+w := by omega

#print axioms endpoint
#print axioms giant
#print axioms middle
#print axioms scaled
#print axioms interlace
end LiftProducts.Loss
