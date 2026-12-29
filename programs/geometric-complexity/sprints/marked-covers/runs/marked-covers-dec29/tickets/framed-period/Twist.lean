import Std

/-! Signed two-strand actions. We keep group-valued raw products on both
physical strands, including any products accumulated before entering the box.
The geometric labels, cap interpretation and framing correction are in period.md. -/

namespace FramedPeriod

class Laws (G : Type) where
  mul : G → G → G
  e : G
  inv : G → G
  assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  idLeft : ∀ x, mul e x = x
  idRight : ∀ x, mul x e = x
  invLeft : ∀ x, mul (inv x) x = e
  invRight : ∀ x, mul x (inv x) = e

open Laws
local infixl:70 " ⋆ " => Laws.mul

variable {G : Type} [Laws G]

theorem unmul (x y : G) : inv x ⋆ (x ⋆ y) = y := by
  rw [← assoc, invLeft, idLeft]

theorem mulInv (x y : G) : x ⋆ (inv x ⋆ y) = y := by
  rw [← assoc, invRight, idLeft]

theorem inverseOf {x y : G} (h : x ⋆ y = e) : inv x = y := by
  rw [← unmul x y, h, idRight]

theorem inverseId : inv (e : G) = e := inverseOf (idLeft _)

theorem inverseProd (x y : G) : inv (x ⋆ y) = inv y ⋆ inv x := by
  apply inverseOf
  rw [assoc, mulInv, invRight]

theorem twice (x : G) : inv (inv x) = x := inverseOf (invLeft _)

attribute [local simp] assoc idLeft idRight invLeft invRight unmul mulInv
  inverseId inverseProd twice

def pow (x : G) : Nat → G
  | 0 => e
  | n+1 => pow x n ⋆ x

theorem powLeft (x : G) (n : Nat) : pow x (n+1) = x ⋆ pow x n := by
  induction n with
  | zero => simp [pow]
  | succ n ih =>
    rw [pow, ih, assoc, ← ih]
    rfl

structure State (G : Type) where
  a : G -- geometric label at the left
  b : G -- geometric label at the right
  u : G -- path of the strand currently on the left
  v : G -- path of the strand currently on the right

def pos (s : State G) : State G :=
  ⟨s.b, inv s.b ⋆ s.a ⋆ s.b, s.v, s.u ⋆ s.b⟩

def neg (s : State G) : State G :=
  ⟨s.a ⋆ s.b ⋆ inv s.a, s.a, s.v ⋆ inv s.a, s.u⟩

theorem neg_pos (s : State G) : neg (pos s) = s := by
  cases s
  simp [neg, pos]

theorem pos_neg (s : State G) : pos (neg s) = s := by
  cases s
  simp [neg, pos]

def iter {α : Type} (f : α → α) : Nat → α → α
  | 0, s => s
  | n+1, s => f (iter f n s)

theorem iter_add {α : Type} (f : α → α) (n k : Nat) (s : α) :
    iter f (n + k) s = iter f k (iter f n s) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, iter, ih, iter]

/-- Closed formula after n positive full twists. -/
def transport (s : State G) (n : Nat) : State G :=
  let h := pow (s.a ⋆ s.b) n
  ⟨inv h ⋆ s.a ⋆ h, inv h ⋆ s.b ⋆ h,
    s.u ⋆ pow (inv s.a) n ⋆ h, s.v ⋆ pow (inv s.b) n ⋆ h⟩

theorem two_more (s : State G) (n : Nat) :
    pos (pos (transport s n)) = transport s (n+1) := by
  simp only [transport, powLeft (s.a ⋆ s.b)]
  simp [pow, pos]

theorem path_formula (s : State G) (n : Nat) :
    iter pos (2*n) s = transport s n := by
  induction n with
  | zero => cases s; simp [iter, transport, pow]
  | succ n ih =>
    rw [Nat.mul_succ, iter_add, ih]
    exact two_more s n

variable {E : Nat}

theorem period (law : ∀ x : G, pow x E = e) (s : State G) :
    iter pos (2*E) s = s := by
  rw [path_formula]
  cases s
  simp [transport, law]

theorem extra (law : ∀ x : G, pow x E = e) (n k : Nat) (s : State G) :
    iter pos (n + 2*E*k) s = iter pos n s := by
  induction k with
  | zero => rw [Nat.mul_zero, Nat.add_zero]
  | succ k ih => rw [Nat.mul_succ, ← Nat.add_assoc, iter_add, ih, period law]

theorem cancel (n : Nat) (s : State G) :
    iter neg n (iter pos n s) = s := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change iter neg (n+1) (pos (iter pos n s)) = s
    rw [Nat.add_comm n 1, iter_add neg]
    change iter neg n (neg (pos (iter pos n s))) = s
    rw [neg_pos, ih]

/-- p positive letters followed by m negative ones encode p minus m.
The congruence is written with nonnegative witnesses on both sides. -/
theorem signed_congr (law : ∀ x : G, pow x E = e)
    (p m q r k j : Nat) (h : p+r+2*E*k = q+m+2*E*j) (s : State G) :
    iter neg m (iter pos p s) = iter neg r (iter pos q s) := by
  have c : iter pos (p+r) s = iter pos (q+m) s := by
    rw [← extra law (p+r) k, h, extra law]
  have c' := congrArg (iter neg (r+m)) c
  have aux (a b d : Nat) :
      iter neg (b+d) (iter pos (a+b) s) = iter neg d (iter pos a s) := by
    rw [iter_add, iter_add pos, cancel]
  rw [aux p r m, Nat.add_comm r m, aux q m r] at c'
  exact c'

theorem powAdd (x : G) (m n : Nat) : pow x (m+n) = pow x m ⋆ pow x n := by
  induction n with
  | zero => simp [pow]
  | succ n ih => rw [Nat.add_succ, pow, ih, assoc]; rfl

variable {x y : G}

theorem eitherParity (hx : x ⋆ x = e) (hy : y ⋆ y = e) (n : Nat) :
    (pow x n = e ∧ pow y n = e) ∨ (pow x n = x ∧ pow y n = y) := by
  induction n with
  | zero => exact .inl ⟨rfl, rfl⟩
  | succ n ih =>
    rcases ih with ⟨a, b⟩ | ⟨a, b⟩
    · exact .inr (by simp [pow, a, b])
    · exact .inl (by simp [pow, a, b, hx, hy])

theorem reflect (hx : x ⋆ x = e) (hy : y ⋆ y = e) (n : Nat) :
    pow (x ⋆ y) n ⋆ x ⋆ pow (x ⋆ y) n = x := by
  induction n with
  | zero => simp [pow]
  | succ n ih =>
    have mid : (x ⋆ y) ⋆ x ⋆ (x ⋆ y) = x := by
      rw [assoc, ← assoc x x y, hx, idLeft, assoc, hy, idRight]
    calc
      _ = (pow (x ⋆ y) n ⋆ (x ⋆ y)) ⋆ x ⋆ ((x ⋆ y) ⋆ pow (x ⋆ y) n) := by
        exact congrArg (fun z => pow (x ⋆ y) (n+1) ⋆ x ⋆ z) (powLeft _ n)
      _ = pow (x ⋆ y) n ⋆ ((x ⋆ y) ⋆ x ⋆ (x ⋆ y)) ⋆ pow (x ⋆ y) n := by simp
      _ = x := by rw [mid, ih]

/-- For an odd fixed pair the original first strand finishes on the right.
Its product must be read first, so the expression is v times u. -/
theorem odd_product (hx : x ⋆ x = e) (hy : y ⋆ y = e)
    (n : Nat) (h : pow (x ⋆ y) (2*n+1) = e) :
    let s := iter pos (2*n+1) (⟨x,y,e,e⟩ : State G)
    s.v ⋆ s.u = x := by
  have prod : pow (x ⋆ y) n ⋆ ((x ⋆ y) ⋆ pow (x ⋆ y) n) = e := by
    rw [Nat.two_mul, Nat.add_assoc, powAdd, powLeft] at h
    exact h
  have fixedLeft : (transport (⟨x,y,e,e⟩ : State G) n).b = x := by
    let w := pow (x ⋆ y) n
    have commute : w ⋆ x = x ⋆ inv w := by
      have r : w ⋆ x ⋆ w = x := reflect hx hy n
      calc
        w ⋆ x = (w ⋆ x ⋆ w) ⋆ inv w := by simp
        _ = x ⋆ inv w := by rw [r]
    have c : x ⋆ (inv w ⋆ y ⋆ w) = e := by
      rw [assoc, ← assoc, ← commute, assoc, ← assoc x y w]
      exact prod
    exact (inverseOf c).symm.trans (inverseOf hx)
  simp only [iter, path_formula, pos]
  rw [fixedLeft]
  simp only [transport, idLeft, inverseOf hx, inverseOf hy]
  rcases eitherParity hx hy n with ⟨a,b⟩ | ⟨a,b⟩
  · rw [a, b, idLeft, reflect hx hy]
  · rw [a, b]
    simpa using congrArg (fun z => x ⋆ z) prod

#print axioms path_formula
#print axioms period
#print axioms signed_congr
#print axioms odd_product

end FramedPeriod
