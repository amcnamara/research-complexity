import Std

namespace Quarter

-- Nearest positive integer to sqrt(2)*y, with no real arithmetic.
def Near (x y : Nat) := x*x < 2*(y*y)+x ∧ 2*(y*y) ≤ x*x+x

private theorem sqStep {a b : Nat} (h : a < b) : a*a < b*b :=
  Nat.mul_lt_mul_of_lt_of_lt h h

private theorem parity (a : Nat) (h : a*a % 2 = 0) : a % 2 = 0 := by
  rw [Nat.mul_mod] at h
  by_cases e : a%2 = 0
  · exact e
  · rw [show a%2 = 1 by omega] at h
    contradiction

-- The strict inequality at the boundary matters for one extra point.
theorem noTie (x y : Nat) (hy : 0 < y) : x*x ≠ 2*(y*y) := by
  induction y using Nat.strongRecOn generalizing x with
  | ind y ih =>
    intro h
    have even := parity x (by omega)
    have e : y*y = 2*(x/2*(x/2)) := by
      rw [show x = x/2+x/2 by omega, Nat.add_mul, Nat.mul_add] at h
      omega
    have ey := parity y (by omega)
    apply ih (y/2) (by omega) (x/2) (by omega)
    rw [show y = y/2+y/2 by omega, Nat.add_mul, Nat.mul_add] at e
    omega

private theorem split (a b r : Nat) :
    a*a + b*b ≤ 2*(a*b) + r*r ↔ a ≤ b+r ∧ b ≤ a+r := by
  have lemma1 (x y : Nat) (xy : y ≤ x) :
      x*x + y*y ≤ 2*(x*y) + r*r ↔ x ≤ y+r ∧ y ≤ x+r := by
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le xy
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm d y]
    by_cases dr : d ≤ r
    · have := Nat.mul_le_mul dr dr
      omega
    · have := sqStep (show r < d by omega)
      omega
  rcases Nat.le_total b a with h|h
  · exact lemma1 a b h
  · rw [Nat.add_comm (a*a), Nat.mul_comm a b, and_comm]
    exact lemma1 b a h

private theorem hits (a b v w : Nat) (eq : w+1 = a+b) (vv : v*v = 4*a) :
    w*w ≤ 4*(a*b) ↔ a+1 ≤ b+v ∧ b ≤ a+1+v := by
  rw [← split]
  have h := congrArg (fun z => z*z) eq
  dsimp at h
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, Nat.mul_comm b a] at h ⊢
  omega

private theorem strictGap (a b : Nat) (h : a ≠ b) : 4*(a*b) < (a+b)*(a+b) := by
  have f := split a b 0
  simp only [Nat.mul_zero, Nat.add_zero] at f
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm b a]
  omega

-- Deduce the keyed length comparison from the actual disagreement test.
private theorem reduce (n b w u : Nat) (hb : b = 4*u) (hn : n = w + 4*b) :
    n*n ≤ 8*(b*(n-b)) ↔ w*w ≤ 128*(u*u) := by
  have bb : b*b = 16*(u*u) := by
    rw [hb, show (16:Nat) = 4*4 from rfl]
    ac_rfl
  have h1 : n*n = w*w + 8*(b*w) + 16*(b*b) := by
    rw [hn]
    simp only [Nat.mul_add, Nat.add_mul]
    rw [show w*(4*b) = 4*(b*w) by ac_rfl,
        show 4*b*w = 4*(b*w) by ac_rfl,
        show 4*b*(4*b) = 16*(b*b) by rw [show (16:Nat) = 4*4 from rfl]; ac_rfl]
    omega
  rw [h1, show n-b = w+3*b by omega, Nat.mul_add b w, show b*(3*b) = 3*(b*b) by ac_rfl]
  omega

private theorem grow (w u : Nat) (h : w*w ≤ 128*(u*u)) :
    (w+1)*(w+1) < 128*((u+1)*(u+1)) := by
  have size : w ≤ 12*u := by
    apply Nat.le_of_not_gt
    intro bad
    have hh := sqStep (show 12*u < w by omega)
    rw [show 12*u*(12*u) = 144*(u*u) by rw [show (144:Nat) = 12*12 from rfl]; ac_rfl] at hh
    omega
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
  omega

-- x,y are the shifted populations, u accounts for credited cross pairs,
-- and e counts excess vertices after reserving the required squares.
theorem audit (x y u e n b : Nat) (hy : 0 < y) (hu : u ≤ x*y)
    (hb : b = 4*u)
    (hn : n+1 = 4*(x*x)+8*(y*y)+16*u+e) :
    n*n ≤ 8*(b*(n-b)) ↔ e = 0 ∧ u = x*y ∧ Near x y := by
  let a := 4*(x*x)
  let d := 8*(y*y)
  have pos : 0 < d := Nat.mul_pos (by decide) (Nat.mul_pos hy hy)
  have diff : a ≠ d := by
    have := noTie x y hy
    unfold a d
    omega
  have prod : 4*(a*d) = 128*((x*y)*(x*y)) := by
    unfold a d
    rw [show (128:Nat) = 4*(4*8) from rfl]
    ac_rfl
  have strict := strictGap a d diff
  rw [prod] at strict
  let w := n-4*b
  change n+1 = a+d+16*u+e at hn
  have hw : w+1 = a+d+e := by unfold w; omega
  rw [reduce n b w u hb (by unfold w; omega)]
  have tight (he : e = 0) :
      w*w ≤ 128*((x*y)*(x*y)) ↔ Near x y := by
    have v : 4*x*(4*x) = 4*a := by unfold a; ac_rfl
    rw [← prod, hits a d (4*x) w (by omega) v]
    unfold a d Near
    omega
  constructor
  · intro le
    have he : e = 0 := by
      by_cases hz : e = 0
      · exact hz
      · have h := show a+d ≤ w by omega
        have := Nat.mul_le_mul h h
        have := Nat.mul_le_mul hu hu
        omega
    have eq : u = x*y := by
      by_cases ht : u+1 ≤ x*y
      · have := grow w u le
        have := Nat.mul_le_mul ht ht
        have hsum : w+1 = a+d := by omega
        rw [← hsum] at strict
        omega
      · omega
    rw [eq] at le
    exact ⟨he, eq, (tight he).mp le⟩
  · rintro ⟨he, rfl, near⟩
    exact (tight he).mpr near

private theorem rank (x y : Nat) : y ≤ x → y*y ≤ x*x := fun h => Nat.mul_le_mul h h

theorem existsNear (y : Nat) (hy : 0 < y) :
    ∃ x, y ≤ x ∧ x ≤ 2*y ∧ Near x y := by
  have find (j : Nat) (hj : 2*(y*y) ≤ j*j+j) : ∃ x, x ≤ j ∧ Near x y := by
    induction j with
    | zero =>
      have := Nat.mul_pos hy hy
      omega
    | succ j ih =>
      by_cases ok : 2*(y*y) ≤ j*j+j
      · obtain ⟨x, hx, hn⟩ := ih ok
        exact ⟨x, by omega, hn⟩
      · refine ⟨j+1, Nat.le_refl _, ?_, hj⟩
        simp only [Nat.mul_add,Nat.add_mul,Nat.one_mul,Nat.mul_one]
        omega
  obtain ⟨x, hx, hn⟩ := find (2*y) (by
    rw [show 2*y*(2*y) = 4*(y*y) by rw [show (4:Nat)=2*2 from rfl]; ac_rfl]
    omega)
  refine ⟨x, ?_, hx, hn⟩
  have h := hn.2
  apply Nat.le_of_not_gt
  intro bad
  have := rank y (x+1) bad
  simp only [Nat.mul_add,Nat.add_mul,Nat.one_mul,Nat.mul_one] at this
  omega

theorem uniqueNear (x z y : Nat) (a : Near x y) (b : Near z y) : x = z := by
  have f (i j : Nat) (hi : Near i y) (hj : Near j y) : i ≤ j := by
    apply Nat.le_of_not_gt
    intro bad
    have g := Nat.mul_le_mul (show j ≤ i-1 by omega) (show j+1 ≤ i by omega)
    rw [Nat.mul_add, Nat.mul_one, Nat.sub_mul, Nat.one_mul] at g
    unfold Near at hi hj
    omega
  exact Nat.le_antisymm (f x z a b) (f z x b a)

-- Direct form with the actual structural, X, Y, Z and square budgets.
theorem counted (m x y z e n b : Nat) (hm : 0 < m) (hz : z ≤ x*y)
    (nn : n+1 = 28*(m*m) + 24*(m*x) + 32*(m*y) + 16*z + 4*(x*x) + 8*(y*y) + e)
    (bb : b = 4*(m*m) + 4*(m*x) + 4*(m*y) + 4*z) :
    n*n ≤ 8*(b*(n-b)) ↔ e = 0 ∧ z = x*y ∧ Near (x+m) (y+m) := by
  let u := m*m + m*x + m*y + z
  have xy : (x+m)*(y+m) = x*y + m*x + m*y + m*m := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm x m]
    omega
  have hu : u ≤ (x+m)*(y+m) := by unfold u; omega
  have hb : b = 4*u := by unfold u; omega
  have hn : n+1 = 4*((x+m)*(x+m))+8*((y+m)*(y+m))+16*u+e := by
    unfold u
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm x m, Nat.mul_comm y m]
    omega
  rw [audit _ _ _ _ _ _ (by omega) hu hb hn]
  have eq : u = (x+m)*(y+m) ↔ z = x*y := by unfold u; omega
  rw [eq]

#print axioms counted
#print axioms noTie
#print axioms audit
#print axioms existsNear
#print axioms uniqueNear
end Quarter
