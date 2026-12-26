import Std

/- Rank fibres on partial choices. Bigger inputs have fewer forced positions. -/
namespace HostGlobal

variable {α β : Type}

/-- A total code at equal rank is stable if every active label wire
    persists and the code is single-valued. -/
theorem stable (le : α → α → Prop) (rank : α → Nat)
    (wire : α → β → Prop) (code : α → β)
    (one : ∀ x i, wire x i ↔ code x = i)
    (mono : ∀ x y i, le x y → rank x = rank y → wire x i → wire y i)
    {x y : α} (h : le x y) (e : rank x = rank y) : code y = code x :=
  (one _ _).mp (mono x y (code x) h e ((one x _).mpr rfl))

/-- A shared upper neighbour connects the two choices unless the
    rank increased on at least one of the two edges. -/
theorem crossing (rx ry ru : Nat) (h : rx ≤ ru) (k : ry ≤ ru)
    (disconnected : ¬(rx = ru ∧ ry = ru)) :
    1 ≤ (ru - rx) + (ru - ry) := by omega

/-- Sum over erasures. D is the common denominator of the expectations.
    The initial number of forced positions exceeds the log capacity by m.
    hstep is the edge-count inequality at each level. -/
private theorem telescope (D n m : Nat) (mass : Nat → Nat)
    (hstep : ∀ j, j < m →
      D * (m-j) + 2*n*mass j ≤ 2*n*mass (j+1))
    (j : Nat) (hj : j ≤ m) :
    D * (m*(m+1)) + 4*n*mass 0 ≤
      D * ((m-j)*(m-j+1)) + 4*n*mass j := by
  induction j with
  | zero => simp
  | succ j ih =>
    have h := hstep j hj
    have prev := ih (by omega)
    have e : m-j = (m-(j+1)) + 1 := by omega
    rw [e] at h prev
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one,
      Nat.mul_assoc] at h prev ⊢
    omega

theorem capacity (D n m B : Nat) (mass : Nat → Nat)
    (hd : 0 < D) (cap : mass m ≤ D * B)
    (hstep : ∀ j, j < m →
      D * (m-j) + 2*n*mass j ≤ 2*n*mass (j+1)) :
    m*(m+1) ≤ 4*n*B := by
  have h := telescope D n m mass hstep m (Nat.le_refl _)
  simp only [Nat.sub_self, Nat.zero_mul, Nat.mul_zero, Nat.zero_add] at h
  have b := Nat.mul_le_mul_left (4*n) cap
  rw [Nat.mul_left_comm] at b
  apply Nat.le_of_mul_le_mul_left _ hd
  exact Nat.le_trans (Nat.le_trans (Nat.le_add_right _ _) h) b

/-- Even if a site need only specify a code on an active input,
    two uses with a common upper neighbour share that code.
    The slot chosen in the code's list may depend on the input. -/
theorem guarded (le : α → α → Prop) (R : α → Nat)
    (wire : α → β → Prop)
    (mono : ∀ x y i, le x y → R x = R y → wire x i → wire y i)
    (unique : ∀ x i j, wire x i → wire x j → i = j)
    (decode : β → Nat → α) (a b u : α) (slot : Nat) (i j : β)
    (ai : wire a i) (bj : wire b j) (da : decode i slot = a) (db : decode j slot = b)
    (au : le a u) (bu : le b u) (ea : R a = R u) (eb : R b = R u) :
    a = b := by
  have e := unique u i j (mono a u i au ea ai) (mono b u j bu eb bj)
  exact da.symm.trans ((congrArg (fun c => decode c slot) e).trans db)

#print axioms stable
#print axioms crossing
#print axioms capacity
#print axioms guarded
end HostGlobal
