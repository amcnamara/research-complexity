import Std

namespace QuarterHorizon

/- f is any implementation of the integer midpoint test. The proof only
   uses its specification at positive arguments. -/
def Fits (f : Nat → Nat) := ∀ y, 0 < y →
    f y*f y < 2*(y*y) + f y ∧ 2*(y*y) ≤ f y*f y + f y

def size (f : Nat → Nat) (y : Nat) :=
  4 * (f y*f y + 4*(f y*y) + 2*(y*y)) - 1

variable {f : Nat → Nat}

private theorem below {x y : Nat} (h : x*x < 2*(y*y) + x) {z : Nat}
    (hz : 2*(y*y) ≤ z*z+z) : x ≤ z := by
  apply Nat.le_of_not_gt
  intro bad
  have p := Nat.mul_le_mul (show z+1 ≤ x by omega) (Nat.le_refl x)
  have q := Nat.mul_le_mul_left z (show z+1 ≤ x by omega)
  rw [Nat.add_mul, Nat.one_mul] at p
  rw [Nat.mul_add, Nat.mul_one] at q
  omega

theorem lengthBound (hf : Fits f) {y : Nat} (hy : 0 < y) :
    size f y ≤ 56*(y*y) := by
  have top : 2*y*(2*y) = 4*(y*y) := by rw [show (4:Nat) = 2*2 from rfl]; ac_rfl
  have le : f y ≤ 2*y := below (hf y hy).1 (by omega)
  have a := Nat.mul_le_mul le le
  have b := Nat.mul_le_mul_right y le
  rw [Nat.mul_assoc] at b
  unfold size
  omega

theorem increasing (hf : Fits f) {y z : Nat} (hy : 0 < y) (hz : y < z) :
    size f y < size f z := by
  have sq := Nat.mul_lt_mul_of_lt_of_lt hz hz
  have above := (hf z (by omega)).2
  have le : f y ≤ f z := below (hf y hy).1 (by omega)
  have a := Nat.mul_le_mul le le
  have b := Nat.mul_le_mul le (Nat.le_of_lt hz)
  unfold size
  omega

def time (d j : Nat) := 2*j+3+(j+2)^d
def shifted (m d j : Nat) := 2*(time d j+1)*(2*time d j+1)+m
def image (f : Nat → Nat) (m d j : Nat) := size f (shifted m d j)
def bound (f : Nat → Nat) (m d J : Nat) :=
    if J = 0 then 0 else image f m d J

theorem strictImage (hf : Fits f) (m d : Nat) {i j : Nat} (h : i < j) :
    image f m d i < image f m d j := by
  have a : time d i < time d j := by
    have := Nat.pow_le_pow_left (n := i+2) (m := j+2) (by omega) d
    unfold time
    omega
  apply increasing hf
  · unfold shifted
    have := Nat.mul_pos (by omega : 0 < 2*(time d i+1)) (by omega : 0 < 2*time d i+1)
    omega
  · unfold shifted
    apply Nat.add_lt_add_right
    apply Nat.mul_lt_mul_of_lt_of_lt <;> omega

theorem inclusive (hf : Fits f) (m d j J : Nat) (pos : 0 < j) :
    0 < image f m d j ∧ (image f m d j ≤ bound f m d J ↔ j ≤ J) := by
  have := strictImage hf m d pos
  constructor
  · omega
  unfold bound
  split
  · omega
  · rcases Nat.lt_trichotomy j J with lt | eq | gt
    · have := strictImage hf m d lt
      omega
    · rw [eq]
      simp
    · have := strictImage hf m d gt
      omega

theorem through (hf : Fits f) (m d J : Nat) (W Q : Nat → Prop)
    (exactSizes : ∀ n, 0 < n → (Q n ↔ ∃ j, 0 < j ∧ W j ∧ n = image f m d j)) :
    (∃ n, 0 < n ∧ n ≤ bound f m d J ∧ Q n) ↔ (∃ j, 0 < j ∧ j ≤ J ∧ W j) := by
  constructor
  · rintro ⟨n, hn, le, hq⟩
    obtain ⟨j, pos, hw, rfl⟩ := (exactSizes n hn).mp hq
    exact ⟨j, pos, (inclusive hf m d j J pos).2.mp le, hw⟩
  · rintro ⟨j, pos, le, hw⟩
    obtain ⟨hn, conv⟩ := inclusive hf m d j J pos
    exact ⟨_, hn, conv.mpr le, (exactSizes _ hn).mpr ⟨j, pos, hw, rfl⟩⟩

#print axioms lengthBound
#print axioms increasing
#print axioms strictImage
#print axioms inclusive
#print axioms through
end QuarterHorizon
