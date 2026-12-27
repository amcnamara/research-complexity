import Mathlib.Tactic.Ring

namespace FinitePeriod

abbrev Patch (T : Type) := Int → Int → T
def inside (h : Nat) (x : Int) := 0 ≤ x ∧ x < h
def inner (h R : Nat) (x : Int) := (R : Int) ≤ x ∧ x + R < h
def size (x y : Int) := max x.natAbs y.natAbs

variable {T : Type}

/-- A period has signed coordinates. Only pairs inside the patch matter. -/
def Period (p : Patch T) (h : Nat) (u v : Int) : Prop :=
  ∀ x y, inside h x → inside h y → inside h (x+u) → inside h (y+v) →
    p x y = p (x+u) (y+v)

/-- The finite grid argument gives two local facts in each sufficiently
    large matching square: recognition on its margin-trimmed interior,
    and a matching square decoded from aligned whole blocks. -/
structure Grid (legal : Nat → Patch T → Prop) (a R K : Nat)
    (U : T → Fin a → Fin a → T) : Prop where
  zoom : 2 ≤ a
  wide : 2*R+2 ≤ K
  inj : Function.Injective U
  recognize : ∀ h p, K ≤ h → legal h p → ∀ x y u v,
    inner h R x → inner h R y → inner h R (x+u) → inner h R (y+v) →
    (∀ i j : Int, i.natAbs ≤ R → j.natAbs ≤ R →
      p (x+i) (y+j) = p (x+u+i) (y+v+j)) →
    ∃ d e : Int, u = a*d ∧ v = a*e
  crop : ∀ h p, K ≤ h → legal h p →
    ∃ b c : Int, ∃ l q, h ≤ a*l + K ∧ legal l q ∧
      ∀ x y, inside l x → inside l y → ∀ i j : Fin a,
        inside h (b + a*x + i.val) ∧ inside h (c + a*y + j.val) ∧
        U (q x y) i j = p (b + a*x + i.val) (c + a*y + j.val)

variable {legal : Nat → Patch T → Prop} {a R K : Nat} {U : T → Fin a → Fin a → T}
variable {h : Nat} {p : Patch T} {u v : Int}

theorem divide (g : Grid legal a R K U) (large : K ≤ h) (ok : legal h p)
    (per : Period p h u v) (space : 2*R+size u v < h) :
    ∃ d e : Int, u = a*d ∧ v = a*e := by
  let x : Int := R + max 0 (-u)
  let y : Int := R + max 0 (-v)
  unfold size at space
  apply g.recognize h p large ok x y u v
  · unfold inner x; omega
  · unfold inner y; omega
  · unfold inner x; omega
  · unfold inner y; omega
  intro i j hi hj
  rw [add_right_comm x u i, add_right_comm y v j]
  apply per <;> simp only [inside, x, y] <;> omega

theorem descend (g : Grid legal a R K U) (large : K ≤ h) (ok : legal h p)
    (d e : Int) (per : Period p h (↑a*d) (↑a*e)) :
    ∃ l q, h ≤ a*l + K ∧ legal l q ∧ Period q l d e := by
  obtain ⟨b,c,l,q,loss,valid,blocks⟩ := g.crop h p large ok
  refine ⟨l,q,loss,valid,?_⟩
  intro x y hx hy tx ty
  apply g.inj
  funext i j
  obtain ⟨ix,iy,z⟩ := blocks x y hx hy i j
  obtain ⟨jx,jy,w⟩ := blocks _ _ tx ty i j
  have hor : b + a*(x+d) + i.val = b + a*x + i.val + a*d := by ring
  have ver : c + a*(y+e) + j.val = c + a*y + j.val + a*e := by ring
  rw [hor] at jx
  rw [ver] at jy
  rw [z,w,hor,ver]
  exact per _ _ ix iy jx jy

/-- The extra K in the inequality pays for the cropped boundaries at
    every scale. No assumption of extendibility to the plane occurs. -/
theorem exclude (g : Grid legal a R K U) (t : Nat) (pos : 0 < t)
    (norm : size u v = t) (room : 2*K*t ≤ h+K) (ok : legal h p)
    (per : Period p h u v) : False := by
  induction t using Nat.strong_induction_on generalizing h p u v with
  | h t ih =>
    have kw := g.wide
    have mult := Nat.mul_le_mul_right t kw
    rw [Nat.add_mul] at mult
    have margin : 2*R ≤ 2*R*t := Nat.le_mul_of_pos_right _ pos
    have base := Nat.mul_le_mul_left K pos
    have side : K*t ≤ h := by rw [Nat.mul_assoc] at room; omega
    have large : K ≤ h := by omega
    have space : 2*R + size u v < h := by omega
    obtain ⟨d,e,rfl,rfl⟩ := divide g large ok per space
    obtain ⟨l,q,loss,valid,small⟩ := descend g large ok d e per
    have factor : a * size d e = t := by
      simpa only [size, Int.natAbs_mul, Int.natAbs_ofNat, Nat.mul_max_mul_left] using norm
    have zoom := g.zoom
    have times := Nat.mul_le_mul_right (size d e) zoom
    have short : size d e < t := by omega
    have nz : 0 < size d e := by
      exact Nat.pos_of_ne_zero fun z => by
        rw [z, Nat.mul_zero] at factor
        exact (Nat.ne_of_gt pos) factor.symm
    have next : 2*K*size d e ≤ l+K := by
      apply Nat.le_of_mul_le_mul_left _ (show 0 < a by omega)
      calc
        a*(2*K*size d e) = 2*K*(a*size d e) := by ring
        _ ≤ h+K := by rw [factor]; exact room
        _ ≤ a*l+2*K := by omega
        _ ≤ a*l+a*K := Nat.add_le_add_left (Nat.mul_le_mul_right K zoom) _
        _ = a*(l+K) := (Nat.mul_add _ _ _).symm
    exact ih _ short nz rfl next valid small

#print axioms divide
#print axioms descend
#print axioms exclude
end FinitePeriod
